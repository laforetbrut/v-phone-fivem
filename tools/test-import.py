# -*- coding: utf-8 -*-
"""Writing an exported phone back, under real Lua 5.4, against a database that stores rows.

    python tools/test-import.py

`ExportPhone` and `ImportPhone` are lifted out of server/api.lua and run against SQLite standing
in for MySQL, behind a stand-in for oxmysql that answers the way oxmysql 2.x does: a TIMESTAMP
comes back as epoch milliseconds, a TINYINT(1) as a boolean, a failed insert raises, and a
transaction rolls back and answers false. `information_schema.COLUMNS` is answered from the
tables as they really are, so a column added here is a column the import sees.

What it holds the import to:

  - a backup goes back in as it came out, onto the same character or another one, and a
    column a migration adds is carried without a line of the import changing;
  - a key that is not a column of its table never reaches a statement, and one that is not
    even a plain name is refused before any SQL at all;
  - a restore that fails half way changes nothing: no row deleted, no cache dropped;
  - a backup with the wrong shape is refused before anything is written.
"""
import io
import os
import re
import sqlite3
from datetime import datetime, timezone

# Pinned: a bare `import lupa` loads the newest Lua bundled with lupa, and FiveM runs 5.4.
import lupa.lua54 as lupa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = io.open(os.path.join(ROOT, 'server', 'api.lua'), encoding='utf-8').read()

# ── The database ──────────────────────────────────────────────────────────
# The five tables the export carries, as server/main.lua and bridge/server/kv.lua create them
# once every migration has run. SQLite has no date type, so a CHECK stands in for MySQL's strict
# mode: a bare number in a TIMESTAMP column is refused there, and it is refused here.
STAMP = "CHECK ({0} IS NULL OR {0} GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9] *')"
db = sqlite3.connect(':memory:', isolation_level=None)
db.executescript('''
CREATE TABLE vphone_contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT, citizenid TEXT NOT NULL, name TEXT NOT NULL,
    number TEXT NOT NULL, favourite INTEGER NOT NULL DEFAULT 0, photo TEXT NOT NULL DEFAULT '',
    email TEXT NOT NULL DEFAULT '', address TEXT NOT NULL DEFAULT '',
    birthday TEXT NOT NULL DEFAULT '', note TEXT NOT NULL DEFAULT '');
CREATE TABLE vphone_notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT, citizenid TEXT NOT NULL, title TEXT NOT NULL DEFAULT '',
    body TEXT, pinned INTEGER NOT NULL DEFAULT 0,
    updated TEXT NULL DEFAULT NULL %s,
    at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP %s);
CREATE TABLE vphone_app_data (
    citizenid TEXT NOT NULL, app TEXT NOT NULL, k TEXT NOT NULL, v TEXT,
    PRIMARY KEY (citizenid, app, k));
CREATE TABLE vphone_kv (
    citizenid TEXT NOT NULL, "key" TEXT NOT NULL, value TEXT, PRIMARY KEY (citizenid, "key"));
CREATE TABLE vphone_mail_accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT, citizenid TEXT NOT NULL, address TEXT NOT NULL UNIQUE,
    at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP %s,
    deleted_at TEXT NULL DEFAULT NULL %s);
''' % (STAMP.format('updated'), STAMP.format('at'), STAMP.format('at'), STAMP.format('deleted_at')))
db.create_function('FROM_UNIXTIME', 1, lambda s: datetime.fromtimestamp(
    float(s), timezone.utc).strftime('%Y-%m-%d %H:%M:%S'))

# What MySQL's information_schema calls each column. Only the dates and the flags matter to the
# stand-in; everything else is text or a number either way.
TYPES = {
    'vphone_contacts': {'id': 'int', 'favourite': 'tinyint'},
    'vphone_notes': {'id': 'int', 'body': 'text', 'pinned': 'tinyint', 'updated': 'timestamp',
                     'at': 'timestamp'},
    'vphone_app_data': {'v': 'text'},
    'vphone_kv': {'value': 'longtext'},
    'vphone_mail_accounts': {'id': 'int', 'at': 'timestamp', 'deleted_at': 'timestamp'},
}

lua = lupa.LuaRuntime(unpack_returned_tuples=True)
SQL = []    # every statement the import sent, in order


def kind(table, col):
    return TYPES.get(table, {}).get(col, 'varchar')


def _run(sql, params):
    sql = str(sql)
    SQL.append(sql)
    args = [params[i + 1] if params is not None else None for i in range(sql.count('?'))]
    return db.execute(sql, args)


def _cast(table, row):
    """A row as oxmysql hands it to Lua: dates as epoch milliseconds, TINYINT(1) as a boolean."""
    out = {}
    for col, value in row.items():
        k = kind(table, col)
        if value is not None and k == 'timestamp':
            value = int(datetime.strptime(value[:19], '%Y-%m-%d %H:%M:%S')
                        .replace(tzinfo=timezone.utc).timestamp() * 1000)
        elif value is not None and k == 'tinyint':
            value = value == 1
        out[col] = value
    return out


def _columns(sql, params):
    """`information_schema.COLUMNS`, from the tables as they stand, under the query's aliases."""
    alias = lambda name: (re.search(name + r'\s+AS\s+(\w+)', sql) or [None, name])[1]
    rows = []
    for i in range(sql.count('?')):
        table = params[i + 1]
        for col in db.execute('PRAGMA table_info("%s")' % table).fetchall():
            rows.append({alias('TABLE_NAME'): table, alias('COLUMN_NAME'): col[1],
                         alias('DATA_TYPE'): kind(table, col[1])})
    return rows


def q_query(sql, params=None):
    if 'information_schema.COLUMNS' in str(sql):
        SQL.append(str(sql))
        return lua.table_from([lua.table_from(r) for r in _columns(str(sql), params)])
    cur = _run(sql, params)
    if str(sql).lstrip().upper().startswith('SELECT'):
        table = re.search(r'FROM\s+`?(\w+)', str(sql)).group(1)
        names = [d[0] for d in cur.description]
        return lua.table_from([lua.table_from(_cast(table, dict(zip(names, r))))
                               for r in cur.fetchall()])
    return cur.rowcount


def q_insert(sql, params=None):
    # oxmysql rejects the promise on a failed statement, and `.await` raises it in Lua.
    return _run(sql, params).lastrowid


def q_transaction(queries, params=None):
    db.execute('BEGIN')
    try:
        for i in range(1, len(queries) + 1):
            q = queries[i]
            _run(q['query'], q['values'] or q['parameters'])
    except (sqlite3.Error, sqlite3.Warning):
        db.execute('ROLLBACK')
        return False
    db.execute('COMMIT')
    return True


def block(text, start_marker, end_marker):
    start = text.index(start_marker)
    return text[start:text.index(end_marker, start)]


lua.execute('''
Exports, FORGOT, CLOSED = {}, {}, {}
exports = setmetatable({}, { __call = function(_, name, fn) Exports[name] = fn end })
json = { decode = function() return nil end, encode = function() return '' end }
Bridge = { KvForget = function(cid) FORGOT[#FORGOT + 1] = cid end }
Core = { GetPlayerByCitizenId = function() return { source = 7 } end }
function TriggerClientEvent(name) CLOSED[#CLOSED + 1] = name end

function makeMySQL(q, i, t)
    local function callable(f)
        return setmetatable({ await = function(...) return f(...) end },
                            { __call = function(_, ...) return f(...) end })
    end
    MySQL = { query = callable(q), insert = callable(i), transaction = callable(t) }
end

-- Multiple returns come back through lupa as a tuple; one string is one value to assert on.
function import(cid, data, replace)
    local done, ok, why = pcall(Exports.ImportPhone, cid, data, replace)
    if not done then return 'raised' end
    return tostring(why == nil and ok or why)
end
function importBackup(cid, replace) return import(cid, BACKUP, replace) end
function exportInto(cid) BACKUP = Exports.ExportPhone(cid) end
''')
g = lua.globals()
g.makeMySQL(q_query, q_insert, q_transaction)
lua.execute(block(API, 'local EXPORT_TABLES', '\n-- ══'))

fails = []


def check(ok, what, detail=''):
    print('  %s %s%s' % ('ok  ' if ok else 'FAIL', what, ('  (%s)' % detail) if detail and not ok else ''))
    if not ok:
        fails.append(what)


def stored(cid):
    """Everything this character has in the five tables, without the ids the import re-mints."""
    out = {}
    for table in TYPES:
        cur = db.execute('SELECT * FROM %s WHERE citizenid = ?' % table, (cid,))
        names = [d[0] for d in cur.description]
        out[table] = sorted(tuple((n, v) for n, v in zip(names, r) if n not in ('id', 'citizenid'))
                            for r in cur.fetchall())
    return out


def seed(cid, tag):
    """A phone with a value in every column, NULL dates included, apostrophes and accents too."""
    for i in (1, 2):
        db.execute('INSERT INTO vphone_contacts (citizenid, name, number, favourite, photo, email, '
                   'address, birthday, note) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)',
                   (cid, "Zoé O'Neil %s%d" % (tag, i), '555-01%s%d' % (tag, i), i % 2,
                    'https://r2.example/%s%d.jpg' % (tag, i), '%s%d@ifruit.lc' % (tag, i),
                    'Grove St', '1990-0%d-14' % i, "l'été\nsuite"))
        db.execute('INSERT INTO vphone_notes (citizenid, title, body, pinned, updated, at) '
                   'VALUES (?, ?, ?, ?, ?, ?)',
                   (cid, 'Note %s%d' % (tag, i), 'a body with a ? in it', i % 2,
                    None if i == 1 else '2026-11-27 10:15:00', '2026-11-2%d 09:00:00' % i))
        db.execute('INSERT INTO vphone_app_data VALUES (?, ?, ?, ?)',
                   (cid, 'notes', 'k%d' % i, '{"x":"%s%d"}' % (tag, i)))
        db.execute('INSERT INTO vphone_kv VALUES (?, ?, ?)',
                   (cid, 'pref%d' % i, '{"wallpaper":"%s%d"}' % (tag, i)))
        db.execute('INSERT INTO vphone_mail_accounts (citizenid, address, at, deleted_at) '
                   'VALUES (?, ?, ?, ?)',
                   (cid, '%s%d@ifruit.lc' % (tag, i), '2026-10-0%d 08:30:00' % i,
                    None if i == 1 else '2026-11-01 12:00:00'))


def wipe(cid):
    for table in TYPES:
        db.execute('DELETE FROM %s WHERE citizenid = ?' % table, (cid,))


def counted():
    return len(SQL), len(g.FORGOT), len(g.CLOSED)


print('the runtime')
check(lua.eval('_VERSION') == 'Lua 5.4', 'the Lua that FiveM runs', lua.eval('_VERSION'))

print('')
print('a backup goes back in as it came out')
seed('ALICE', 'a')
before = stored('ALICE')
g.exportInto('ALICE')
res = g.importBackup('ALICE', True)
check(res == 'true', 'a restore over the same character is accepted', res)
check(stored('ALICE') == before, 'and leaves every row as it was, dates and flags included')
check(len(g.FORGOT) == 1 and len(g.CLOSED) == 1,
      'the cache is dropped and the phone closed once, after the write',
      '%d / %d' % (len(g.FORGOT), len(g.CLOSED)))
check(g.BACKUP.contacts[1].id is not None and g.BACKUP.contacts[1].citizenid == 'ALICE',
      'the backup handed in is not rewritten by the import')

g.exportInto('ALICE')
wipe('ALICE')
res = g.importBackup('CAROL', True)
check(res == 'true', 'a transfer onto another character is accepted', res)
check(stored('CAROL') == before, 'and gives that character the same phone')
wipe('CAROL')

print('')
print('a column the table grows is carried without a line changing here')
db.execute("ALTER TABLE vphone_contacts ADD COLUMN nickname TEXT NOT NULL DEFAULT ''")
seed('ALICE', 'n')
db.execute("UPDATE vphone_contacts SET nickname = 'Doc' WHERE citizenid = 'ALICE'")
before = stored('ALICE')
g.exportInto('ALICE')
res = g.importBackup('ALICE', True)
check(res == 'true' and stored('ALICE') == before, 'a column added by a migration survives a restore', res)
wipe('ALICE')

print('')
print('a key that is not a column never reaches a statement')
seed('ALICE', 'a')
before = stored('ALICE')
trap = "x`) VALUES (1); DROP TABLE vphone_kv; -- "
lua.execute('TRAP = %s' % repr(trap).replace("\\'", "'"))
sent = counted()
res = lua.eval('''import('ALICE', { contacts = { { name = 'A', number = '1', [TRAP] = 'y' } } }, true)''')
check(res == 'column', 'a key carrying SQL is refused', res)
check(counted() == sent, 'before a single statement, and with nothing dropped or closed',
      '%s -> %s' % (sent, counted()))
check(not any(trap in s for s in SQL), 'no statement ever held it')
check(db.execute("SELECT count(*) FROM sqlite_master WHERE name = 'vphone_kv'").fetchone()[0] == 1,
      'the table it named is still there')
sent = len(SQL)
res = lua.eval('''import('ALICE', { contacts = { { name = 'A', number = '1', nickname2 = 'y' } } }, true)''')
check(res == 'column', 'a plain name the table does not have is refused too', res)
check(not any(s.lstrip().upper().startswith(('DELETE', 'INSERT')) for s in SQL[sent:]),
      'having written nothing', '; '.join(SQL[sent:]))
check(stored('ALICE') == before, 'so the character is untouched')

print('')
print('a restore that fails half way changes nothing')
seed('BOB', 'b')
bob = stored('BOB')
g.exportInto('ALICE')
forgot = len(g.FORGOT)
# Alice still holds her addresses, so writing them under Bob breaks the UNIQUE key. Every other
# table in the backup is valid, and `replace` asks for Bob's rows to go first.
res = g.importBackup('BOB', True)
check(res == 'sql', 'the import answers that the database refused it', res)
check(stored('BOB') == bob, 'and Bob keeps every row he had, in every table')
check(stored('ALICE') == before, 'and Alice keeps hers')
check(len(g.FORGOT) == forgot, 'with no cache dropped for a write that never happened')

print('')
print('a malformed backup is refused before anything is written')
shapes = [
    ('{ contacts = { first = { name = "A", number = "1" } } }', 'data',
     'a section that is an object, which would import nothing after `replace` emptied it'),
    ('{ notes = { "a note" } }', 'data', 'a row that is not a row'),
    ('{ contacts = { { name = { "A" }, number = "1" } } }', 'data', 'a value that is a table'),
    ('{ version = 2, contacts = {} }', 'version', 'a backup from a format this build does not know'),
]
for data, why, what in shapes:
    sent = len(SQL)
    res = lua.eval('import("ALICE", %s, true)' % data)
    check(res == why and len(SQL) == sent, what, '%s, %d statement(s)' % (res, len(SQL) - sent))
check(stored('ALICE') == before, 'and Alice still has every row after all of them')

print('')
if fails:
    print('%d failure(s)' % len(fails))
    raise SystemExit(1)
print('0 failure(s)')
