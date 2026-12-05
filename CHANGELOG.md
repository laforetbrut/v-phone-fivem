# Changelog

All notable changes to v-phone are documented here.

---

## [Unreleased]

### Added

- **Save a caller straight from Recents.** A call from a number that is not in your contacts
  gets an add button in Recents, which opens the new contact form with the number already filled
  in. A tap on the row still calls back, and once the contact is saved the call shows its name.
  ([#33](https://github.com/laforetbrut/v-phone-fivem/issues/33))

### Fixed

- **`ImportPhone` writes a backup whole or not at all.** Column names came from the backup's own
  keys and went into the statement as they were, and with `replace` the old rows were deleted
  before anybody knew the new ones would fit, so a failure half way lost data. Every key now has
  to be a column its table really has, read from the database so a column a migration adds
  imports the day it ships; the whole backup is checked before anything is written; and the
  deletes and inserts run in one transaction. An export also goes back in as it came out: the
  dates oxmysql reads back as milliseconds are written as dates again, where they used to make
  every note and mail address fail to import. Reported by a server that runs v-phone.

### Ajouts

- **Enregistrer un appelant depuis Récents.** Un appel d'un numéro qui n'est pas dans vos
  contacts a un bouton d'ajout dans Récents, qui ouvre la fiche de nouveau contact avec le numéro
  déjà rempli. Un appui sur la ligne rappelle toujours, et une fois le contact enregistré
  l'appel affiche son nom. ([#33](https://github.com/laforetbrut/v-phone-fivem/issues/33))

### Correctifs

- **`ImportPhone` écrit une sauvegarde en entier ou pas du tout.** Les noms de colonnes venaient
  des clés de la sauvegarde et partaient tels quels dans la requête, et avec `replace` les
  anciennes lignes étaient supprimées avant de savoir si les nouvelles passeraient : un échec en
  cours de route perdait des données. Chaque clé doit maintenant être une vraie colonne de sa
  table, lue dans la base pour que la colonne qu'ajoute une migration s'importe dès sa sortie ;
  toute la sauvegarde est vérifiée avant la moindre écriture ; et suppressions et insertions
  passent dans une seule transaction. Un export se réimporte aussi tel quel : les dates
  qu'oxmysql relit en millisecondes sont réécrites comme des dates, alors qu'elles faisaient
  échouer l'import de chaque note et de chaque adresse mail. Signalé par un serveur qui utilise
  v-phone.

---

## [1.7.27] - 2026-11-10

### Fixed

- **The wallet printed whatever the framework had instead of a date of birth.** The value was
  passed through as text, so a character creator that writes `none` when the player skips the
  field put that word on the identity card, under "Date of birth". A date is now recognised in
  the shapes a framework or a driver can hand over - `YYYY-MM-DD`, with a time after it,
  `DD/MM/YYYY`, or an epoch in seconds or milliseconds - and anything that is not one takes the
  line off the card rather than showing a value nobody wrote.

### Correctifs

- **Le portefeuille affichait ce que le framework avait, à la place d'une date de naissance.**
  La valeur était transmise telle quelle, donc un créateur de personnage qui écrit `none` quand
  le joueur saute le champ mettait ce mot sur la carte d'identité, sous « Date de naissance ».
  Une date est désormais reconnue dans les formes qu'un framework ou un pilote peut renvoyer -
  `AAAA-MM-JJ`, avec une heure à la suite, `JJ/MM/AAAA`, ou un horodatage en secondes ou en
  millisecondes - et tout ce qui n'en est pas une retire la ligne de la carte au lieu d'afficher
  une valeur que personne n'a écrite.

---

## [1.7.26] - 2026-11-10

### Fixed

- **A social account could not be created on a server whose folder is not named `v-phone`.**
  The phone called itself through `exports['v-phone']` and gave up when a resource by that name
  was not started - which is every server that cloned the repository, since that gives a folder
  called `v-phone-fivem`. Sign-up asked for the player's number, got nothing back and answered
  "that number does not exist", with the verification text silently going nowhere. The phone
  now calls itself by its own name, in all thirteen places. The boot summary warns when the
  folder is not `v-phone`, because other scripts and every example in the docs use that name.
- **Company accounts on ox_core were never credited or debited.** `AddSociety` and
  `RemoveSociety` had a branch for every banking script and none for ox, so a tax on a Fruitee
  gift, a VineMarket posting fee or any payout aimed at a society answered false on an ox
  server. Nothing was lost - a failed credit is treated as a sink, and the seller is refunded -
  but nothing arrived either. Both go through ox_core's own accounts now, found by group the
  same way their balance already was.

### Correctifs

- **Impossible de créer un compte social si le dossier ne s'appelle pas `v-phone`.** Le
  téléphone s'appelait lui-même via `exports['v-phone']` et abandonnait si aucune ressource de
  ce nom n'était démarrée, ce qui est le cas de tout serveur ayant cloné le dépôt, puisque cela
  donne un dossier `v-phone-fivem`. L'inscription demandait le numéro du joueur, n'obtenait
  rien et répondait « Ce numéro n'existe pas », le SMS de vérification partant dans le vide. Le
  téléphone s'appelle désormais par son vrai nom, aux treize endroits concernés. Le résumé de
  démarrage prévient quand le dossier n'est pas `v-phone`, car les autres scripts et tous les
  exemples de la doc utilisent ce nom.
- **Les comptes d'entreprise n'étaient ni crédités ni débités sur ox_core.** `AddSociety` et
  `RemoveSociety` avaient une branche pour chaque script bancaire et aucune pour ox : la taxe
  d'un don Fruitee, les frais de publication VineMarket ou tout versement vers une société
  répondaient faux sur un serveur ox. Rien n'était perdu, un crédit échoué est traité comme un
  puits et le vendeur est remboursé, mais rien n'arrivait non plus. Les deux passent maintenant
  par les comptes d'ox_core, trouvés par groupe comme l'était déjà leur solde.

---

## [1.7.25] - 2026-11-05

### Changed

- **A FaceTime call looks like one.** The other person's photograph now sits behind the whole
  screen, blurred and darkened until it is a mood rather than a portrait, with their avatar
  large above it, the name and timer under that, and your own card in the corner. A contact
  with no photograph on file keeps the plain gradient, so nothing looks half-loaded. The live
  picture, when a server turns it on, still covers all of it.

### Modifications

- **Un appel FaceTime ressemble à un appel FaceTime.** La photo du correspondant occupe
  maintenant tout le fond, floutée et assombrie jusqu'à n'être qu'une ambiance plutôt qu'un
  portrait, avec son avatar en grand par-dessus, le nom et le chrono en dessous, et votre propre
  carte dans le coin. Un contact sans photo garde le dégradé sobre, donc rien n'a l'air
  à moitié chargé. L'image en direct, quand un serveur l'active, recouvre toujours le tout.

---

## [1.7.24] - 2026-11-05

### Fixed

- **The message box was half the row and its placeholder was cut in two.** `.field` is
  `width: 100%`, which in a flex row is a basis the four buttons then squeeze: the box ended up
  108 pixels of text width while the French placeholder alone needs 127, so it wrapped onto a
  second line the box was too short to show. The box takes the row now, the buttons give back
  what they do not need, and the composer has its own short placeholder rather than borrowing
  the one written for a button.

### Added

- **A choice of how a size above 100% is drawn, `Config.DeviceScaleMode`.** `transform`, the
  default, draws the handset once and stretches it: exact where clicks land, slightly soft text
  where it is dense. `zoom` lays the page out again at the real size, so text is drawn at that
  size and stays crisp. `zoom` was blamed once for a handset where nothing worked above 100%;
  that was the entrance animation throwing the size away, fixed in 1.7.17, so it is offered
  again as a choice. The control probe now runs over all 38 apps in both modes.

### Correctifs

- **La zone de saisie prenait la moitié de la rangée et son texte d'invite était coupé en
  deux.** `.field` est en `width: 100%`, ce qui dans une rangée flex est une base que les quatre
  boutons compriment : il restait 108 pixels de texte alors que « Écrire un message » en demande
  127, donc l'invite passait à la ligne et la boîte était trop courte pour l'afficher. La boîte
  prend la rangée, les boutons rendent ce dont ils n'ont pas besoin, et la barre d'écriture a son
  propre texte d'invite au lieu d'emprunter celui d'un bouton.

### Ajouts

- **Un choix pour la façon dont une taille supérieure à 100% est dessinée,
  `Config.DeviceScaleMode`.** `transform`, par défaut, dessine le téléphone une fois puis
  l'étire : les clics tombent au pixel près, le texte dense est légèrement adouci. `zoom` refait
  la mise en page à la taille réelle, donc le texte est dessiné à cette taille et reste net.
  `zoom` avait été accusé d'un téléphone où plus rien ne marchait au-dessus de 100% ; c'était
  l'animation d'entrée qui jetait la taille, corrigée en 1.7.17, donc il revient comme option.
  La sonde des contrôles parcourt les 38 apps dans les deux modes.

---

## [1.7.23] - 2026-10-26

### Fixed

- **A tap just above the message box closed the app.** The home indicator's invisible hit area
  reached 26 pixels above the pill, which inside Messages is the composer: a tap meant for the
  text field went to the home indicator instead. It reaches 10 pixels now, and the swipe up is
  untouched - that gesture is read from the bottom edge of the screen, not from this halo.
- **The update check could announce the version already running.** Both ways of reading the
  version can be a build behind, in opposite situations, and one stale reading was enough to
  report an update to the version installed. The newer of the two is taken now, so a stale
  reading can only be ignored. The manifest's `version` line is also found when it opens the
  file, which the pattern could never match.

### Correctifs

- **Un clic juste au-dessus de la zone de saisie fermait l'app.** La zone cliquable invisible de
  la barre d'accueil montait 26 pixels au-dessus du trait, ce qui, dans Messages, correspond à
  la barre d'écriture : un clic destiné au champ de texte partait sur la barre d'accueil. Elle
  monte maintenant de 10 pixels, et le geste de balayage ne change pas, puisqu'il est lu depuis
  le bord bas de l'écran et non depuis cette zone.
- **La vérification de version pouvait annoncer la version déjà installée.** Les deux façons de
  lire la version peuvent être en retard d'une build, dans des situations opposées, et une seule
  lecture périmée suffisait à annoncer une mise à jour vers la version en place. On prend
  désormais la plus avancée des deux. La ligne `version` du manifeste est aussi trouvée quand
  elle ouvre le fichier, ce que le motif ne savait pas faire.

---

## [1.7.22] - 2026-10-26

### Added

- **A route colour per job, `Config.RouteColour`.** The line the game draws to a waypoint the
  phone set is yellow for everybody, which stops being useful the moment five services are
  navigating at once. Each job can have its own GTA blip colour; a job with no entry takes the
  default, and no default leaves the game's own colour alone, so nothing changes until it is
  filled in. The colour is decided on the server from the job the framework reports, so it
  follows a character who clocks on as something else. `/phonedebug route` prints what this
  character resolves to.
- Every part of the phone that sends somebody somewhere now goes through one function, so the
  route is coloured whether it came from Maps, a 911 alert, a repair call, a taxi or a
  delivery.

### Ajouts

- **Une couleur de tracé par métier, `Config.RouteColour`.** La ligne que le jeu dessine vers un
  point posé par le téléphone est jaune pour tout le monde, ce qui ne sert plus à grand-chose
  quand cinq services naviguent en même temps. Chaque métier peut avoir sa couleur de blip GTA ;
  un métier sans entrée prend la valeur par défaut, et sans valeur par défaut la couleur du jeu
  est laissée telle quelle : rien ne change tant que ce n'est pas rempli. La couleur est décidée
  sur le serveur à partir du métier rapporté par le framework, donc elle suit un personnage qui
  prend son service ailleurs. `/phonedebug route` affiche ce que ce personnage obtient.
- Tout ce qui envoie quelqu'un quelque part passe désormais par une seule fonction, donc le
  tracé est coloré qu'il vienne de Plans, d'une alerte 911, d'un appel mécano, d'un taxi ou
  d'une livraison.

---

## [1.7.21] - 2026-10-26

### Fixed

- **Message bubbles no longer animate `transform`.** A bubble that does gets its own layer, and
  a layer inside a handset drawn above 100% is rastered once and then stretched, which is the
  likeliest reason the text inside a conversation read as soft while the list of conversations
  beside it did not. The entrance uses the standalone `translate` and `scale` properties now
  and leaves nothing behind. A browser without them fades the bubble in instead.

### Correctifs

- **Les bulles de message n'animent plus `transform`.** Une bulle qui le fait obtient sa propre
  couche, et une couche dans un téléphone dessiné au-dessus de 100% est rendue une fois puis
  étirée : c'est l'explication la plus probable du texte flou dans une conversation alors que la
  liste juste à côté restait nette. L'entrée utilise maintenant les propriétés `translate` et
  `scale` et ne laisse rien derrière elle. Un navigateur qui ne les a pas se contente d'un
  fondu.

---

## [1.7.20] - 2026-10-26

### Fixed

- **The FaceTime screen was piling its own controls on top of each other.** One rule gave every
  child of the call screen `position: relative` so it would sit above the video panes, which
  also dropped the three that are positioned - the speaker row, the hang-up row and the corner
  button - back into the flow, landing them on the name and the timer. Only the stacking is
  changed now; nothing is moved.
- **The corner of a FaceTime call is no longer an empty rectangle.** With the live picture off,
  which is the default, it showed a blank dark frame that reads as something that failed to
  load. It carries the photograph from your own card, or your initial, and a real frame still
  replaces it the moment one arrives.

### Correctifs

- **L'écran FaceTime empilait ses propres commandes.** Une règle donnait `position: relative` à
  tous les enfants de l'écran d'appel pour qu'ils passent au-dessus des images, ce qui remettait
  aussi dans le flux les trois qui sont positionnés : la rangée du haut-parleur, celle de
  raccrochage et le bouton de coin. Ils atterrissaient sur le nom et le chrono. Seul l'ordre
  d'empilement change désormais, plus rien n'est déplacé.
- **Le coin d'un appel FaceTime n'est plus un rectangle vide.** Sans image en direct, ce qui est
  le réglage par défaut, il affichait un cadre sombre vide qui ressemble à un chargement raté.
  Il porte maintenant la photo de votre carte, ou votre initiale, et une vraie image la remplace
  dès qu'elle arrive.

---

## [1.7.19] - 2026-10-26

### Fixed

- **A social account could not be finished on ox_core: the sign-up code never arrived.** The
  phone turns whatever identifier a script holds - a source, a phone number, a citizen id -
  into the citizen id everything else is keyed on, and it recognised sources first because a
  source is a small integer and a citizen id is not. On qb and ESX that holds. On ox_core a
  character id IS a small integer, so a character id was read as a server slot and the text
  went to whoever was connected on it, or nowhere. The phone's own tables are asked first now,
  and the source is the last guess rather than the first. It affected every export that texts a
  character by id on ox, not only the sign-up code. A test covers both framework shapes.

### Correctifs

- **Impossible de finaliser un compte social sur ox_core : le code d'inscription n'arrivait
  jamais.** Le téléphone convertit l'identifiant qu'un script a sous la main - un id serveur, un
  numéro, un citizenid - vers le citizenid dont tout dépend, et il reconnaissait les id serveur
  en premier, au motif qu'un id serveur est un petit entier et pas un citizenid. Sur qb et ESX
  c'est vrai. Sur ox_core un identifiant de personnage EST un petit entier : il était donc lu
  comme un numéro de slot et le SMS partait vers le joueur connecté sur ce slot, ou nulle part.
  Les tables du téléphone sont désormais interrogées d'abord, et l'id serveur n'est tenté qu'en
  dernier. Cela touchait tous les exports qui écrivent à un personnage par son id sur ox, pas
  seulement le code d'inscription. Un test couvre les deux familles de framework.

---

## [1.7.18] - 2026-10-26

### Fixed

- **The index at the top of `config.lua` was cutting its own section titles.** It was rebuilt
  as two columns when the fold markers moved every line, and a title cut at thirty-three
  characters loses exactly the part in brackets that says what the section is for. One title
  per line now, in full, and every line number was checked against the title it points at.
- **A section header that had been broken for a long time.** `POLICE FORENSICS` and
  `THE HEALTH RECORD` shared one frame, so the forensics title sat above the health record and
  its own section, two hundred lines further down, had a bare rule and no name. The title is
  back where its content is.

### Correctifs

- **L'index en tête de `config.lua` coupait ses propres titres de section.** Il avait été
  reconstruit sur deux colonnes quand les marqueurs de pliage ont décalé toutes les lignes, et
  un titre coupé à trente-trois caractères perd justement la partie entre parenthèses qui dit à
  quoi sert la section. Un titre par ligne désormais, en entier, et chaque numéro de ligne a été
  vérifié contre le titre qu'il désigne.
- **Un en-tête de section cassé depuis longtemps.** `POLICE FORENSICS` et `THE HEALTH RECORD`
  partageaient un même encadré : le titre des enquêtes se retrouvait au-dessus du dossier
  médical, et sa propre section, deux cents lignes plus bas, n'avait qu'un trait sans nom. Le
  titre est revenu là où est son contenu.

---

## [1.7.17] - 2026-10-21

### Fixed

- **Handset sizes above 100% are usable again, and `zoom` is gone.** The sizes were built on
  CSS `zoom`, which lays the page out again rather than magnifying it, and in a desktop browser
  that is exactly right. In CEF it is not: what reads a position and what draws one disagreed,
  and the symptoms came one at a time - a top edge that could not be grabbed, a lock screen
  notification that swallowed its own tap, then nothing working at all above 100% on 2K and 4K.
  Three fixes in a row moved the mismatch about instead of removing it, because the mismatch
  was `zoom` itself. The size is a plain transform now, which the browser hit-tests correctly,
  so a click lands where the pixel is.
- **The entrance animation was throwing the size away.** `ph-rise` animates `transform`, and an
  animation owns that property outright: its last keyframe said `transform: none`, so every
  handset settled back to 100% however it was configured, and the page then believed a size the
  screen did not have. The keyframes carry the handset's own scale now.
- **Auto was picked and then lost** to the same two faults, so a 4K screen ended up with a
  phone drawn at 100%.

### Changed

- Text above 100% is scaled rather than laid out again, so it is very slightly softer than it
  was with `zoom`. On the screens these sizes exist for there are enough device pixels that it
  is hard to see, and a phone whose buttons are where the cursor is beats a crisper one that
  cannot be used.

### Correctifs

- **Les tailles au-dessus de 100% sont de nouveau utilisables, et le `zoom` a disparu.** Les
  tailles reposaient sur le `zoom` CSS, qui refait la mise en page au lieu d'agrandir, et dans
  un navigateur de bureau c'est exactement ce qu'il faut. Dans CEF, non : ce qui lit une
  position et ce qui en dessine une n'étaient pas d'accord, et les symptômes sont arrivés un par
  un, le bord supérieur impossible à attraper, la notification de l'écran verrouillé qui avalait
  son propre clic, puis plus rien du tout au-dessus de 100% en 2K et 4K. Trois correctifs
  successifs ont déplacé le désaccord au lieu de le supprimer, parce que le désaccord, c'était
  le `zoom`. La taille est maintenant une simple transformation, que le navigateur sait
  localiser, donc un clic tombe là où est le pixel.
- **L'animation d'entrée jetait la taille.** `ph-rise` anime `transform`, et une animation
  possède cette propriété entièrement : sa dernière image disait `transform: none`, donc chaque
  téléphone revenait à 100% quelle que soit la configuration, et la page croyait alors à une
  taille que l'écran n'avait pas. Les images clés portent maintenant l'échelle du téléphone.
- **Le mode auto était choisi puis perdu** par les deux mêmes défauts : un écran 4K se
  retrouvait avec un téléphone dessiné à 100%.

### Modifications

- Au-dessus de 100%, le texte est agrandi au lieu d'être remis en page, donc très légèrement
  moins net qu'avec le `zoom`. Sur les écrans auxquels ces tailles s'adressent, il y a assez de
  pixels pour que ça ne se voie quasiment pas, et un téléphone dont les boutons sont là où est
  le curseur vaut mieux qu'un téléphone plus net mais inutilisable.

---

## [1.7.16] - 2026-10-20

### Fixed

- **Turning the lock off did nothing.** The server only ever handled security being switched
  ON: a phone asking for it to be switched off was read and dropped, the stored digest stayed,
  and the lock was computed back from it on the next read - so the phone kept asking for a code
  somebody had just been told they no longer needed. Switching it off now clears the passcode
  with it, and the server proves the current code itself before it does, rather than trusting
  the page that asked.

### Changed

- **The Security screen says where things stand.** Its first line is now the lock, on or off,
  and the row that turns it off describes what it will do rather than reading like the state.
  A report said it was impossible to tell whether security was on, and it was right.
- A Question form was added to the issue chooser, for setup help and "how is this meant to
  work" - the place Discussions used to be.

### Correctifs

- **Désactiver le verrouillage ne faisait rien.** Le serveur ne traitait que l'activation : une
  demande de désactivation était lue puis jetée, l'empreinte du code restait en base et le
  verrouillage était recalculé à partir d'elle à la lecture suivante. Le téléphone continuait
  donc de réclamer un code dont on venait d'annoncer au joueur qu'il n'en avait plus besoin. La
  désactivation supprime maintenant le code avec elle, et le serveur vérifie lui-même le code
  actuel avant de le faire, au lieu de croire la page qui le demande.

### Modifications

- **L'écran Sécurité dit où on en est.** Sa première ligne est désormais le verrouillage, activé
  ou désactivé, et la ligne qui le désactive décrit ce qu'elle va faire au lieu de ressembler à
  un état. Un rapport disait qu'on ne pouvait pas savoir si la sécurité était active, et c'était
  vrai.
- Un formulaire Question a été ajouté au menu d'ouverture de ticket, pour l'aide à
  l'installation et les « comment c'est censé marcher », à la place des Discussions.

---

## [1.7.15] - 2026-10-20

### Fixed

- **Edge gestures still went wrong above 100% after the phone was put away and taken out
  again.** 1.7.14 replaced a measured scale with one announced by the code that draws the
  handset, which is true at the instant it runs and can stop being true afterwards: close the
  phone straight after changing the size and take it out again, and the figure left behind no
  longer described what was on screen, so the top edge split and the shade went with it. The
  scale is taken from the screen's live box against a size written down in the stylesheet
  (`--screen-w`), so it is re-measured whenever the handset is re-drawn and cannot drift. A
  hidden handset, whose box is all zeros, is never remembered as a measurement either.

### Correctifs

- **Les gestes de bord étaient encore faux au-dessus de 100% après avoir rangé puis ressorti le
  téléphone.** La 1.7.14 remplaçait une échelle mesurée par une échelle annoncée par le code qui
  dessine le téléphone : vraie à l'instant où il tourne, elle peut cesser de l'être ensuite.
  Fermez le téléphone juste après avoir changé la taille, ressortez-le, et le chiffre laissé
  derrière ne décrivait plus ce qui était à l'écran : le partage du bord supérieur et le panneau
  des notifications suivaient. L'échelle est maintenant prise sur la boîte réelle de l'écran,
  comparée à une taille écrite dans la feuille de style (`--screen-w`), donc elle est remesurée
  à chaque fois que le téléphone est redessiné et ne peut plus dériver. Un téléphone rangé, dont
  la boîte ne vaut que des zéros, n'est jamais retenu comme mesure non plus.

---

## [1.7.14] - 2026-10-16

### Added

- **The lock screen can be skipped, `Config.Settings.lockScreen`.** A phone with no passcode and
  no Face Unlock still opened on the lock screen and a swipe took it away without asking
  anything. Off, that character opens straight on the home screen. A character who set a
  passcode is always asked for it, whatever this says.

### Fixed

- **Taps and edge gestures went wrong above 100%.** Every gesture on the page is measured in
  the phone's own pixels, and the conversion from window pixels was worked out as
  `clientWidth / rect.width` - which is only right where a browser reports an unzoomed
  `clientWidth` for an element with `zoom`. Where it reports the zoomed one the conversion came
  back as 1, so the top edge band shrank to nothing and a press on a lock screen notification
  was read as starting inside it and had its tap swallowed. The scale is published by the code
  that draws the handset now, which knows it exactly, instead of being measured. A lock screen
  notification is also treated as the control it is, so a captured press hands it its tap.

- **The phone no longer fits underglow to a car that has none.** There is no neon kit in the
  engine: a strip is on or it is off, so picking a colour in the Vehicle app did not change
  underglow, it gave the car underglow - free, on a server where the mechanic sells it. The app
  now drives only the neons a vehicle already has, and says so when there are none. Switching
  them off is still allowed, and so is switching back on what the phone itself switched off.
  `Config.VehicleRemote.neonFitting = true` restores the old behaviour for a server with no
  mechanic script.
- Four French strings were missing their accents.

### Ajouts

- **L'écran de verrouillage peut être sauté, `Config.Settings.lockScreen`.** Un téléphone sans
  code et sans Face Unlock sortait quand même sur l'écran de verrouillage, et un swipe le
  faisait disparaître sans rien demander. Désactivé, ce personnage ouvre directement sur
  l'accueil. Un personnage qui a mis un code se le voit toujours demander, quel que soit ce
  réglage.

### Correctifs

- **Les clics et les gestes de bord étaient faux au-dessus de 100%.** Chaque geste de la page
  est mesuré dans les pixels du téléphone, et la conversion depuis les pixels de la fenêtre
  était calculée avec `clientWidth / rect.width`, ce qui n'est juste que si le navigateur
  renvoie un `clientWidth` non zoomé pour un élément avec `zoom`. Quand il renvoie le zoomé, la
  conversion valait 1 : la bande du bord supérieur se réduisait à rien et un clic sur une
  notification de l'écran verrouillé était pris pour un geste qui y commençait, donc avalé.
  L'échelle est maintenant publiée par le code qui dessine le téléphone, qui la connaît
  exactement, au lieu d'être mesurée.
- **Le téléphone ne pose plus de néons sur une voiture qui n'en a pas.** Le moteur n'a pas de
  kit de néons : un tube est allumé ou éteint, donc choisir une couleur dans l'app Véhicule ne
  changeait pas les néons, elle en donnait à la voiture, gratuitement, là où le mécano les
  vend. L'app ne pilote plus que les néons déjà présents et le dit quand il n'y en a pas.
  Éteindre reste possible, rallumer ce que le téléphone a éteint aussi.
  `Config.VehicleRemote.neonFitting = true` remet l'ancien comportement.
- Quatre chaînes françaises avaient perdu leurs accents.

---

## [1.7.13] - 2026-09-25

### Added

- **ox_banking, and a bank history on ox in general.** ox_banking is a face on ox_core's
  accounts rather than a bank of its own, so the balance and the transfers already worked; what
  was missing was the history, and a player on an ox server saw a balance with no movements
  under it. Both the personal statement and a company's in Bank Pro are read from ox_core's
  `accounts_transactions` now, whether or not ox_banking is installed.
- **A 12 or 24 hour setting, `Config.Clock.hour24`.** Every screen that printed a time asked the
  browser with no locale, and CEF usually answers as American English, so a French server showed
  "10:37 PM" in its own emergency alerts while the status bar two centimetres above showed
  "22:37". One setting decides now: `true` for 24 hour, `false` for AM/PM, `'auto'` to follow the
  phone's language.
- **An emergency alert says who took it and who closed it.** `takenBy`, `takenByCid`, `takenAt`,
  `closedBy`, `closedByCid` and `closedAt` are on the alert itself, so `GetAlerts` and
  `GetEmergencyQueue` carry them. Two server events go with it, `v-phone:emergency:taken` and
  `v-phone:emergency:closed`, each with the alert id, the service, the citizen id and the name,
  so a bridge to another dispatch script hears about it instead of polling.
- **`config.lua` folds by section.** Every one of its 47 sections is wrapped in a `--#region`,
  so the whole file collapses to a list of its own titles in an editor and a section opens on
  its own. They are comments, so nothing about how the file is read changes. The index at the
  top was regenerated with the line numbers this moved.

### Fixed

- **No state bag is written from the client any more.** The one that was, `phoneAtHome`, is how
  the phone knew you were inside your property. `sv_stateBagStrictMode` is on by default and
  refuses those, so on a strict server charging at home did not work at all and every player's
  console took a warning once a minute. The client reports it to the server now, rate limited,
  and the server still reads the old state bag underneath so a mixed build keeps working.
- **The mouse wheel no longer flicks through the car radio.** The phone keeps game input alive
  on purpose, which is what lets a player walk while reading a message, so the wheel reached
  both the page and the game: scrolling a list in the phone also changed the station. The wheel
  and the radio controls are blocked while the phone is up, by the phone rather than through
  `Config.Hold.block`, so a server that keeps its own config.lua gets it.
- **Shift and the wheel pans a shelf sideways.** The store's Discover shelf answered the wheel
  with nothing: a tall shelf deliberately leaves the wheel to the page it sits in, so the only
  way across was to drag it. Shift is the browser's own convention for sideways, it cannot be
  pressed by accident, and the plain wheel still scrolls the page exactly as before.
- **The version could stay a build behind until a full reboot.** `GetResourceMetadata` answers
  from what the server parsed at start-up, and a refresh plus restart does not always replace
  it. The manifest is read from disk instead, with the metadata as the fallback.

### Ajouts

- **ox_banking, et l'historique bancaire sur ox en général.** ox_banking est une interface sur
  les comptes d'ox_core plutôt qu'une banque à part, donc le solde et les virements
  fonctionnaient déjà ; il manquait l'historique, et un joueur sur un serveur ox voyait un solde
  sans aucun mouvement en dessous. Le relevé personnel et celui d'une entreprise dans Bank Pro
  sont lus dans `accounts_transactions` d'ox_core, qu'ox_banking soit installé ou non.
- **Un réglage 12 ou 24 heures, `Config.Clock.hour24`.** Chaque écran affichant une heure
  interrogeait le navigateur sans langue, et CEF répond le plus souvent en anglais américain :
  un serveur français affichait « 10:37 PM » dans ses propres alertes pendant que la barre
  d'état, deux centimètres plus haut, affichait « 22:37 ». Un seul réglage décide désormais :
  `true` pour 24 heures, `false` pour AM/PM, `'auto'` pour suivre la langue du téléphone.
- **Une alerte 911 dit qui l'a prise et qui l'a clôturée.** `takenBy`, `takenByCid`, `takenAt`,
  `closedBy`, `closedByCid` et `closedAt` sont portés par l'alerte, donc `GetAlerts` et
  `GetEmergencyQueue` les transmettent. Deux events serveur les accompagnent,
  `v-phone:emergency:taken` et `v-phone:emergency:closed`, avec l'id de l'alerte, le service, le
  citizenid et le nom, pour qu'un pont vers un autre script de dispatch soit prévenu au lieu
  d'interroger en boucle.
- **`config.lua` se replie par section.** Chacune de ses 47 sections est encadrée par un
  `--#region`, donc le fichier entier se replie en une liste de ses propres titres et une
  section s'ouvre seule. Ce sont des commentaires : la façon dont le fichier est lu ne change
  pas. L'index en tête a été régénéré avec les lignes que cela a décalées.

### Correctifs

- **Plus aucun state bag n'est écrit depuis le client.** Le seul qui l'était, `phoneAtHome`,
  servait à savoir si vous étiez chez vous. `sv_stateBagStrictMode` est actif par défaut et
  refuse ces écritures : sur un serveur strict, la recharge à la maison ne fonctionnait pas du
  tout et la console de chaque joueur recevait un avertissement par minute. Le client le
  signale au serveur, à fréquence limitée, et le serveur lit toujours l'ancien state bag en
  second recours pour qu'une mise à jour en deux temps ne casse rien.
- **La molette ne fait plus défiler la radio de la voiture.** Le téléphone garde volontairement
  les commandes du jeu actives, ce qui permet de marcher en lisant un message, donc la molette
  partait des deux côtés : faire défiler une liste changeait aussi de station. La molette et les
  commandes de radio sont bloquées tant que le téléphone est ouvert, par le téléphone lui-même
  et non via `Config.Hold.block`, pour que les serveurs gardant leur config.lua en profitent.
- **Maj et la molette font défiler une étagère latéralement.** L'étagère « Découvrir » du store
  ne répondait pas à la molette : une étagère haute laisse volontairement la molette à la page
  qui la contient, et il ne restait que le glisser. Maj est la convention du navigateur pour le
  défilement horizontal, ne peut pas être pressé par accident, et la molette seule fait défiler
  la page exactement comme avant.
- **La version affichée pouvait rester en retard jusqu'à un redémarrage complet.**
  `GetResourceMetadata` répond avec ce que le serveur a lu au démarrage, et un refresh suivi
  d'un restart ne le remplace pas toujours. Le manifeste est lu sur le disque, l'ancienne
  méthode servant de secours.

---

## [1.7.12] - 2026-09-23

### Added

- **Optional VineMarket posting fees.** The server sets the publication fee and the recipient
  society account; the form shows the fee before posting. A failed recipient credit refunds
  the seller, and listings stay hidden until payment and publication succeed. Retrying the
  same form within ten minutes returns the original listing without another charge. Free
  posting remains the default.

### Ajouts

- **Frais de publication facultatifs sur VineMarket.** Le serveur définit le montant et le
  compte d'entreprise bénéficiaire ; le formulaire affiche le tarif avant publication. Si
  le crédit échoue, le vendeur est remboursé et l'annonce reste invisible jusqu'à la réussite
  du paiement et de la publication. Un nouvel essai depuis le même formulaire dans les dix
  minutes retrouve l'annonce sans nouveau débit. La gratuité reste le réglage par défaut.

---

## [1.7.11] - 2026-09-23

### Added

- **VineMarket classifieds for local sales and rentals.** The free FruitStore download supports
  items, vehicles, furniture, apartments, houses and services. Listings can include a gallery
  photo, neighborhood, price and rental period. Search and filters use bounded pages; authors
  can close their own listings. Payment and ownership transfer are arranged in game.
- **Private buyer-seller conversations and calls.** Each listing has separate conversations
  with interested buyers, with unread counts and phone notifications. Seller numbers are hidden
  by default and appear only after explicit opt-in. A server-routed private call hides both
  numbers on the call screen, in history, on reconnect and in the call roster; it cannot be
  turned into a conference or voicemail that exposes the contact.

### Performance

- **Bounded marketplace reads with no background polling.** The feed loads at most 18 listings
  per page by default, a conversation loads its 60 most recent messages, and listing images
  are decoded lazily. Limits and authorization are enforced on every server request.

### Ajouts

- **Annonces VineMarket pour les ventes et locations locales.** Cette application gratuite du
  FruitStore accepte objets, véhicules, meubles, appartements, maisons et services. Une annonce
  peut contenir une photo de la galerie, un quartier, un prix et une durée de location. La
  recherche et les filtres utilisent des pages limitées ; l'auteur peut clôturer ses annonces.
  Paiement et transfert de propriété s'organisent en jeu.
- **Conversations et appels privés entre acheteur et vendeur.** Chaque annonce possède une
  conversation distincte par acheteur, avec compteur de messages non lus et notification sur
  le téléphone. Le numéro du vendeur est masqué par défaut et n'apparaît qu'après un choix
  explicite. Un appel privé routé par le serveur masque les deux numéros sur l'écran, dans
  l'historique, après reconnexion et dans la liste des participants ; il ne peut pas devenir
  une conférence ni un message vocal qui dévoile le contact.

### Performance

- **Lectures VineMarket limitées, sans interrogation en arrière-plan.** Le fil charge au plus
  18 annonces par page par défaut, une conversation charge ses 60 derniers messages et les
  images sont décodées à la demande. Limites et autorisations sont revérifiées côté serveur
  pour chaque requête.

---

## [1.7.10] - 2026-09-23

### Added

- **Bleeter posts can share the author's current position.** Location sharing is an explicit
  composer choice, available with text, photos, or by itself. The server reads coordinates from
  the author's ped when the post is published; submitted coordinates are ignored. Readers can
  tap the location card to set a waypoint. Older posts and Snapmatic remain unchanged.

### Changed

- **Clearer iOS 27 inspired system panels.** Control Center and Notification Center now use an
  opaque, static tinted material, so home screen icons no longer show through the controls.
  No blur layer, animation loop, or background request was added.

### Ajouts

- **Les posts Bleeter peuvent partager la position actuelle de leur auteur.** Le partage est
  un choix explicite dans l'éditeur, avec du texte, des photos ou seul. Le serveur lit les
  coordonnées sur le personnage au moment de publier ; les coordonnées envoyées par la page
  sont ignorées. Les lecteurs peuvent toucher la carte de position pour poser un repère. Les
  anciens posts et Snapmatic restent inchangés.

### Modifications

- **Panneaux système plus lisibles, inspirés d'iOS 27.** Le Centre de contrôle et le Centre de
  notifications utilisent maintenant une matière teintée, opaque et statique : les icônes de
  l'accueil ne transparaissent plus derrière les commandes. Aucune couche de flou, boucle
  d'animation ou requête en arrière-plan n'a été ajoutée.

---

## [1.7.9] - 2026-09-23

### Fixed

- **SMS conversations no longer turn into a server timeout after loading.** When an outbox
  reply arrived while a conversation was still loading, the page started the same read again.
  The cancelled read could then time out and replace the loaded messages with an error. The
  outbox now waits for the existing read to paint its queue, and late replies from older direct
  or group conversation views cannot repaint the current one.

### Correctifs

- **Les conversations SMS ne se changent plus en erreur de délai après le chargement.** Une
  réponse de la boîte d'envoi reçue pendant le chargement relançait la lecture de la conversation.
  La lecture annulée pouvait ensuite expirer et remplacer les messages affichés par une erreur.
  La boîte d'envoi attend désormais la fin de la lecture en cours pour afficher sa file, et les
  réponses tardives des anciennes conversations privées ou de groupe ne remplacent plus la vue
  actuelle.

---

## [1.7.8] - 2026-09-20

### Fixed

- **Rearranging the home screen was broken at any size but 100%.** A pointer is in the window's
  pixels and the handset is drawn at a size, and the two were mixed: the dragged icon was placed
  at the raw window offset, so it sat far from the finger, and the page-flip edge compared that
  offset against the screen's own 372, so the screen thought the pointer was at its right edge
  from about the middle onwards and kept flipping or making pages. Pointer positions are now
  converted once, wherever they are read. The same mix affected dragging a sheet down, pulling
  the music player away, swiping a message to reply and pulling an app to refresh.
- **The Delete button on an OnlyFruits post did nothing.** The card is drawn on three screens
  and the button was only wired inside a creator's page, so on your own tab - where you would
  actually use it - clicking it did nothing at all. There is one handler now and every screen
  calls it. The confirmation also had its two arguments the wrong way round, which put the
  whole warning sentence on the button; it reads "Delete" now, with the warning above it.

### Correctifs

- **Réorganiser l'accueil était cassé à toute taille autre que 100%.** La position de la souris
  est en pixels de la fenêtre et le téléphone est dessiné à une taille : les deux étaient
  mélangés. L'icône déplacée était posée à la position brute, donc loin du curseur, et le bord
  qui change de page comparait cette position aux 372 pixels de l'écran du téléphone, si bien
  qu'à partir du milieu l'écran croyait le curseur sur son bord droit et enchaînait les
  changements et créations de pages. La conversion se fait désormais une fois, partout où la
  position est lue. Le même mélange touchait le glissement d'une feuille vers le bas, le
  lecteur de musique tiré vers le bas, le balayage d'un message pour répondre et le tirer vers
  le bas pour actualiser une app.
- **Le bouton Supprimer d'une publication OnlyFruits ne faisait rien.** La carte est dessinée sur
  trois écrans et le clic n'était branché que dans la page d'un créateur, donc sur votre propre
  onglet, là où on s'en sert, il ne se passait rien. Il n'y a plus qu'un seul gestionnaire,
  appelé par chaque écran. La confirmation avait aussi ses deux arguments inversés, ce qui
  mettait toute la phrase d'avertissement sur le bouton : il affiche « Supprimer », et
  l'avertissement est au-dessus.

---

## [1.7.7] - 2026-09-20

### Changed

- **Refined glass home screen.** Rounder app icons scale with the selected grid, the dock uses a cooler static glass finish, and widgets have softer shadows, a deeper weather palette and a quieter calendar heading. Existing layouts, wallpaper choices and glass preferences remain available.
- App and home transitions use 220/320 ms timings. Icon presses use a smaller scale change; icon and widget hover feedback no longer animates filters or shadows. Reduced-motion settings still apply.

### Performance

- Simplified icon and dock paint layers without adding dependencies, backdrop filters or timers. No gameplay or server callback changes. Browser regression checks do not establish FiveM frame-time performance; an in-game check remains necessary.

### Fixed

- Refit home icons after an asynchronous widget response changes the strip layout, preventing labels from overlapping the next row. Ordinary widget data refreshes retain the cached grid. Removing every widget also invalidates pending replies.

### Modifications

- **Accueil en verre affiné.** Les icônes plus arrondies suivent la grille choisie, le dock adopte un verre statique aux tons froids et les widgets présentent des ombres plus douces, une météo aux bleus plus profonds et un titre de calendrier plus discret. Les dispositions, fonds d'écran et préférences de transparence restent disponibles.
- Les transitions des applications et de l'accueil utilisent des durées de 220/320 ms. La réduction des icônes au clic est plus discrète ; le survol des icônes et widgets n'anime plus les filtres ou les ombres. Les réglages de réduction des animations restent respectés.

### Performance (français)

- Simplification des couches graphiques des icônes et du dock sans ajout de dépendance, de filtre de flou ou de minuterie. Aucun changement du gameplay ou des callbacks serveur. Les contrôles dans le navigateur ne mesurent pas les temps de rendu FiveM ; une vérification en jeu reste nécessaire.

### Correctifs

- Recalcul de la taille des icônes après une réponse asynchrone modifiant la disposition des widgets, pour éviter le chevauchement des libellés avec la rangée suivante. Les simples actualisations de données conservent la grille en cache. Retirer tous les widgets invalide aussi les réponses en attente.

---

## [1.7.6] - 2026-09-20

### Added

- **More handset sizes, and Auto.** Eight sizes from 85% to 250%, and an Auto setting that
  picks one from the height of the game window: 1080p gets 100%, 1440p 125%, 4K 200%. Auto is
  now the default for a new character (`Config.DeviceSize = 'auto'`), because a 4K player
  reported that even 150% was only just enough. Every size still uses `zoom`, so all of them
  are as sharp as 100%. The picker moved to a single row in Display that opens the list,
  because nine choices do not fit side by side.
- **OnlyFruits: take a post down.** A creator's own post now has a Delete button on their page.
  The server had always accepted the request and nothing on screen ever made it, so a picture
  posted by mistake was permanent. The unlocks of everybody who bought it go with it.
- **OnlyFruits: cancel a subscription.** A subscriber can end it from the creator's page. There
  is no recurring charge to stop, so what ends is the access, and the app says so before it
  asks: nothing is refunded. The page also shows the date the subscription runs to.

### Fixed

- **A battery that goes back up after a restart.** The drain tick assumed 100% for a player
  whose saved level had not been read yet, and it persists what it computes, so reaching
  somebody before their row was loaded wrote a full battery over their real one. On a resource
  restart no load event fires and the catch-up pass waits ten seconds, so the tick could get
  there first - which is why it hit some players and not others. The tick now loads that player
  instead, and writes nothing at all if it still has no level for them.
- Four French strings were missing their accents.

### Changed

- The test suite runs the control probe at 250%, the largest size, instead of 150%.

---

## [1.7.5] - 2026-09-17

### Added

- **Four handset sizes.** Compact, normal, large and extra large, chosen in Settings. They use
  `zoom`, so the page is laid out again at the chosen size and the text is drawn rather than
  stretched: all four are as sharp as 100% was. This is the answer to a phone that looks tiny
  on a 2K or 4K screen. `Config.DeviceSize` sets what a new character starts on, and
  `Config.DeviceSizePlayer = false` keeps the choice with the operator.
- `node tools/run-probe.js --size 1.5` runs the control probe at a chosen handset size, and
  the test suite now runs it at the largest one.

## [1.7.4] - 2026-09-17

### Added

- **A boot summary in the console.** One framed block at start: the version, the framework,
  the database, how many apps are configured, and which inventory, banking, garage and housing
  scripts the phone picked. A missing oxmysql or a standalone start is flagged as a warning.

### Fixed

- **v-park compatibility.** v-park only spawns a parked car near a player, so the Garage app
  could not find a car left across the map. With v-park started, the phone asks it where the
  car stands before searching the world.

## [1.7.3] - 2026-09-16

### Fixed

- **Anonymous gifts on Fruitee are anonymous again.** oxmysql returns `TINYINT(1)` columns as
  booleans, and those flags were read as numbers, so every one fell back to its default. An
  anonymous gift showed the giver's name, a closed page still took gifts, and a page could not
  turn off messages or anonymous gifts.
- The same reading fixed for OnlyFruits subscriber-only posts, disarmed exports and flagged
  reminders.

## [1.7.2] - 2026-09-16

### Added

- **The phone says what you missed.** A short while after a character loads, it announces what
  arrived while they were offline: unread messages, missed calls, unread mail and social
  notifications. One card per app, so tapping it opens the app it is about. Only what landed
  **after their last disconnect** is counted, so nothing a player has already read is announced
  again at every connect. It obeys Do Not Disturb, a muted app and needing the handset on you,
  like any other notification. `Config.CatchUp` sets whether it runs, how long after the load
  (45 seconds by default) and the window used for a character with no recorded disconnect yet.

### Performance

- **The network and charging tick stops allocating.** It measured every player against every dead
  zone and every charger by building a position for each row, for each player, twice a minute:
  a few hundred short-lived objects a second on a busy server, all of which the collector pays
  for. The rows do not move, so their positions are built once and kept.

---

### Ajouts (miroir francais)

- **Le telephone dit ce que vous avez manque.** Peu apres le chargement d'un personnage, il
  annonce ce qui est arrive pendant son absence : messages non lus, appels manques, mails non lus
  et notifications sociales. Une carte par application, donc un appui ouvre l'application
  concernee. Seul ce qui est arrive **apres sa derniere deconnexion** est compte, donc rien de
  deja lu n'est reannonce a chaque connexion. Le mode ne pas deranger, une application muette et
  l'obligation d'avoir le combine sur soi sont respectes comme pour toute notification.
  `Config.CatchUp` regle son activation, le delai apres le chargement (45 secondes par defaut) et
  la fenetre utilisee pour un personnage dont aucune deconnexion n'est encore enregistree.

### Performances (miroir francais)

- **La boucle reseau et recharge n'alloue plus.** Elle mesurait chaque joueur contre chaque zone
  morte et chaque chargeur en construisant une position par ligne, pour chaque joueur, deux fois
  par minute : quelques centaines d'objets ephemeres par seconde sur un serveur charge, tous a la
  charge du ramasse-miettes. Ces lignes ne bougent pas : leurs positions sont construites une
  fois et gardees.

---

## [1.7.1] - 2026-09-13

### Fixed

- **The phone works from the moment the character loads, not from its first open.** On qb-core,
  qbx_core, ESX and ox_core the phone only prepared a player when they opened it: until then their
  number was not routed, so calls and messages could not reach them, their language was not set
  and their saved battery was not loaded. Players were being told to open the phone once after
  connecting. The bridge now tells the phone as soon as the framework loads a character, and a
  resource restart prepares everybody already connected.

### Performance

- **The network and charging tick no longer asks the framework about every player every two
  seconds.** Checking that a character is loaded crossed into qb-core and serialised the whole
  player object, for every player, on every pass: it was the phone's largest share of server
  time in a live profile. The answer is now remembered for thirty seconds and updated at once when
  a character loads or a player leaves. The staff admin view check is not cached, so a session
  still ends at the exact second it runs out.

---

### Correctifs (miroir francais)

- **Le telephone fonctionne des le chargement du personnage, plus seulement a sa premiere
  ouverture.** Sur qb-core, qbx_core, ESX et ox_core, le telephone ne preparait un joueur qu'a
  l'ouverture : jusque-la son numero n'etait pas route, donc appels et messages ne le trouvaient
  pas, sa langue n'etait pas definie et sa batterie enregistree n'etait pas chargee. Le pont
  previent maintenant le telephone des que le framework charge un personnage, et un redemarrage
  de la ressource prepare tous les joueurs deja connectes.

### Performances (miroir francais)

- **La boucle reseau et recharge ne demande plus au framework, toutes les deux secondes, si chaque
  joueur est la.** Cette verification passait par qb-core et serialisait l'objet joueur complet,
  pour chaque joueur, a chaque passe : c'etait la plus grosse part du temps serveur du telephone
  dans un profil reel. La reponse est gardee trente secondes et mise a jour aussitot au chargement
  d'un personnage ou au depart d'un joueur. La verification de la vue admin n'est pas mise en
  cache : une session se termine toujours a la seconde exacte.

---

## [1.7.0] - 2026-09-13

### Added

- **A mail address can be deleted (#11).** In Mail, tap the address at the top of the inbox, then
  **Delete this address** at the bottom of the accounts sheet, and confirm. The mail in that address
  goes with it. A copy of the same mail somebody else holds stays where it is, because it is theirs.
  **A deleted address is retired, not freed.** Nobody else can register it, and mail sent to it is
  refused exactly like mail to an address that never existed: whoever took it next would otherwise
  receive every reply still meant for the previous owner, which is an easy way to impersonate
  somebody. Its owner can create it again, and it then counts against `Config.Mail.maxAccounts` like
  a new one; while it is retired it counts against nothing. The only thing that frees it is a staff
  data wipe, the `WipePhone` export or `phoneclean mail confirm`, which remove every row, retired
  ones included.
  `Config.Mail.deleteAccounts` switches it, on by default. Off hides the button and the server
  refuses the request, so a forged one gets nowhere either. The address at the top of the inbox now
  opens the accounts sheet on a server that allows a single address too, because that sheet is
  where the button lives; it keeps its share button, so nothing is lost by the extra tap.
  The database needs one new column, `deleted_at` on `vphone_mail_accounts`, and it is added on
  boot. Every existing address stays live and no row is rewritten. If your database user may not
  alter tables, the console prints the one statement to run by hand.

- **A post can be deleted from every place a post is shown (#12).** Your own posts carry a
  **...** button beside your name. It opens **Post options**, where **Delete post** sits above a
  line saying what goes with it, its likes, comments and reposts, and then it asks you to confirm.
  It is there in nine places: the Bleeter feed, a profile, a hashtag feed and Saved, and the
  Snapmatic feed, a profile, a hashtag feed, Saved and Explore. A post that is not yours offers
  neither the dots nor the trash. The small trash in the card's footer stays and leads to the same
  confirmation; the dots are simply where a player looks for "delete this", which that glyph never
  was.

### Fixed

- **Deleting a post opened from Saved or Explore did nothing.** A tile in those tabs opens the post
  on its own in a sheet, and that sheet wired the like, the save, the comments and the name by hand
  and nothing else: the trash drew, took the press and did nothing, on the only path to a single
  post from those two tabs. It now gets the same wiring as every other card, so delete works there,
  and so do repost, share, hashtags and mentions.
  **Cancel goes back to the post.** Cancel on the post options or on the delete confirmation of a
  post shown in a sheet closed it and dropped you on whatever was underneath. It now raises the post
  again, with the like or the save you just gave it still showing.
- **Bleeter's Saved tab drew text posts as empty squares.** The grid paints a post's picture as the
  tile, and a bleet with no picture had nothing to paint. A post without a picture now shows its
  opening words.
- **Mail acted as an address the page named but the character does not hold.** The server fell back
  to the character's first address instead of refusing, so a page still showing a deleted address
  listed a different mailbox under its header and sent mail from an address nobody chose. A request
  naming an address this character does not hold, a retired one included, is now refused, and the
  app starts again from a live address. The FruitDrop email share follows the same rule and can no
  longer share a different address from the one asked for. A request naming no address at all still
  acts as the first one, so an older page keeps working.
- **An admin view never ran out while the staff member stayed connected.** `viewSeconds` is there so
  a forgotten session does not last all night, but the server's state tick asked every two seconds
  who each player was, that question counted as the session being used, and use pushed the clock
  back. A clock no longer counts: the state tick, its call check, the bank balance poll and a
  FruitBrawl payout all read a held phone without extending the session. It now runs out at
  `viewSeconds`, and a genuine request from the staff member still extends it.
  **And a session that ends without being asked closes the handset.** Run out, caught by the sweep,
  or the viewed player disconnecting: the staff member's phone is closed at once, and the first
  request after an end nobody noticed is refused, so an action can never land on the staff member's
  own character under a banner still naming somebody else. That refusal is cleared when a player
  disconnects, so the next player given the same server id is not refused for nothing.
- **An admin view wrote the staff member's battery into the viewed player's saved row.** The drain
  tick found the player through the same redirect every request uses, so a staff member holding
  somebody's phone saved their own level into that character's row, and the save on resource stop
  did the same. The disconnect save had its own version: a staff member who left at the moment a
  session ran out had no level saved at all. Battery is always saved to the real character on that
  source now.
- **ox_core: every player still on the character selection screen shared one battery.** ox_core
  hands back a player object before a character is chosen, with no `charId`, and the missing id
  became the string "nil": one saved row for all of them, each writing over the others. A player
  with no character id is no longer treated as a loaded character.
- **Changing language pushed the old strings.** FiveM runs a state bag change handler before it
  stores the new value, and the handler read the bag, so the page received the previous language's
  table labelled with the new one until the next time the phone opened hid it. The table is built
  from the value the handler is handed.
- **`tools/test-all.py` crashed on Windows when its output was redirected to a file.** Redirected
  output falls back to the ANSI code page, and the first character outside it ended the run, so a
  suite that passed read as a crash. It writes UTF-8 whatever the console says.

### Performance

Every figure below was measured from the repository with the real files. Frame times in game were
not measured, and nothing here claims a number of milliseconds on your server. To see what this
release changes there, compare `resmon` before and after the update with the phone closed, with it
open, and while notifications are arriving.

- **The string table stopped riding on messages that did not need it.** The whole locale table,
  127 KB of JSON in French and 117 KB in English, was attached to most messages sent to the page,
  which almost always already held it and threw the copy away. It is now sent only until the page
  confirms it holds the current language, and that belief is built from what the page itself says,
  because NUI drops a message sent to a page that is still loading without a word. Bytes sent to
  the page:
  - a notification received with the phone away: 255,169 to 325
  - a Zuber order update with the phone away: 382,688 to 349
  - a 911 alert with its banner: 255,233 to 395
  - opening the phone: about 127,500 to 124

  Each copy saved is an estimated half millisecond of JSON encoding on the game thread, plus a
  similar parse in the page. That half millisecond is an estimate, because FiveM's encoder is
  written in C and its absolute time differs. The byte counts are not estimates.

- **A translation stopped re-reading the state bag.** Every lookup read the player's language from
  the state bag again: 592 bytes of garbage and a decoded native read per call, 60 times a second
  near a payphone or a verification desk and 240 times a second in the selfie camera. After the
  first lookup it reads nothing, and a change handler keeps the value current.

- **The open phone allocates nothing per frame.** The loop that holds the controls while the phone
  is open built a table every frame, 60 a second; it builds none. The hold animation is checked
  every 250 ms instead of every frame, which is still shorter than the blend that brings it back,
  and closing the phone twice quickly no longer starts a second pause guard.

- **The server's state tick, every two seconds, does less per player.** Per minute, for 64 players:
  - player wrappers built only to find out whether a player exists: 1,920 to 0, and with them 5,760
    closures and 1,920 convar reads to 0
  - cross-resource calls: ox_core 3,840 to 1,920, ESX 5,760 to 1,920
  - natives for a player on foot: 13,470 to 7,770 (standalone 21,150 to 7,770)
  - whether v-world is started, for the dead zones, is read once per pass instead of once per
    player: 3,840 natives to 60
  - the charger check stopped calling an export back into the phone itself for a battery level it
    already holds: 1,920 calls to 0 for players in a car or at home

  The players ticked and every value pushed are identical to 1.6.4, and a test runs the old code and
  the new side by side on one fixture to check it.

### Notes

- **Upgrading from 1.6.4.** Nothing to import: the `deleted_at` column is added on boot.
  `Config.Mail.deleteAccounts` is new, and an edited `config.lua` that does not have it behaves as
  `true`. To keep the old behaviour, where an address could not be deleted, set it to `false`.

- **Three new suites, each shown to fail when the code it guards is broken.**
  `tools/test-mail-delete.py` runs the Mail code under real Lua against a database that stores rows,
  and holds that a deleted address is retired and never handed to somebody else.
  `tools/test-strings.py` holds that the string table travels only when the page lacks it and that a
  language change pushes the new one. `tools/test-hotpath.py` counts what the state tick costs
  against the previous code, and covers the admin view clocks and whose row a battery is saved to.
  All three run from `tools/test-all.py`. `tools/probe-input.js` gains a section that presses the
  footer trash and the three dots for real, in a feed and in the post sheet, and ends on Cancel
  every time.

---

### Ajouts (miroir francais)

- **Une adresse mail peut être supprimée (#11).** Dans Mail, touchez l'adresse en haut de la boîte
  de réception, puis **Supprimer cette adresse** en bas de la feuille des comptes, et confirmez. Les
  mails de cette adresse partent avec elle. La copie d'un même mail que détient quelqu'un d'autre
  reste où elle est, parce que c'est la sienne.
  **Une adresse supprimée est retirée, pas libérée.** Personne d'autre ne peut l'enregistrer, et un
  mail qui lui est envoyé est refusé exactement comme un mail vers une adresse qui n'a jamais
  existé : sinon, celui qui la prendrait ensuite recevrait toutes les réponses encore destinées à
  l'ancien titulaire, ce qui est un moyen facile de se faire passer pour quelqu'un. Son titulaire
  peut la recréer, et elle compte alors dans `Config.Mail.maxAccounts` comme une nouvelle ; tant
  qu'elle est retirée, elle ne compte nulle part. La seule chose qui la libère est un effacement de
  données par le staff, l'export `WipePhone` ou `phoneclean mail confirm`, qui retirent toutes les
  lignes, adresses retirées comprises.
  `Config.Mail.deleteAccounts` l'active, activé par défaut. Désactivé, le bouton disparaît et le
  serveur refuse la requête, donc une requête forgée n'aboutit pas non plus. L'adresse en haut de
  la boîte de réception ouvre désormais la feuille des comptes aussi sur un serveur qui n'autorise
  qu'une adresse, parce que c'est là que se trouve le bouton ; la feuille garde son bouton de
  partage, donc l'appui de plus ne fait rien perdre.
  La base de données a besoin d'une nouvelle colonne, `deleted_at` sur `vphone_mail_accounts`, et
  elle est ajoutée au démarrage. Toutes les adresses existantes restent actives et aucune ligne
  n'est réécrite. Si votre utilisateur de base de données n'a pas le droit de modifier une table,
  la console affiche l'unique requête à lancer à la main.

- **Une publication peut être supprimée partout où une publication s'affiche (#12).** Vos propres
  publications portent un bouton **...** à côté de votre nom. Il ouvre **Options de la
  publication**, où **Supprimer la publication** est suivi d'une ligne qui dit ce qui part avec
  elle, ses J'aime, ses commentaires et ses republications, puis une confirmation est demandée. Il
  est présent à neuf endroits : le fil Bleeter, un profil, un fil de hashtag et les Enregistrés,
  puis le fil Snapmatic, un profil, un fil de hashtag, les Enregistrés et Explorer. Une publication
  qui n'est pas la vôtre n'offre ni les points ni la corbeille. La petite corbeille du pied de
  carte reste et mène à la même confirmation ; les points sont simplement l'endroit où un joueur
  cherche « supprimer », ce que ce petit pictogramme n'a jamais été.

### Correctifs (miroir francais)

- **Supprimer une publication ouverte depuis les Enregistrés ou Explorer ne faisait rien.** Une
  vignette de ces onglets ouvre la publication seule dans une feuille, et cette feuille branchait à
  la main le J'aime, l'enregistrement, les commentaires et le nom, et rien d'autre : la corbeille
  s'affichait, prenait l'appui et ne faisait rien, sur le seul chemin vers une publication isolée
  depuis ces deux onglets. Elle reçoit maintenant le même branchement que toutes les autres cartes :
  la suppression y fonctionne, tout comme la republication, le partage, les hashtags et les
  mentions.
  **Annuler ramène à la publication.** Annuler sur les options ou sur la confirmation de
  suppression d'une publication affichée dans une feuille la fermait et laissait le joueur sur ce
  qu'il y avait dessous. La publication revient désormais, avec le J'aime ou l'enregistrement qu'on
  vient de lui donner toujours affiché.
- **Les Enregistrés de Bleeter dessinaient les publications texte comme des carrés vides.** La
  grille peint l'image d'une publication comme vignette, et un bleet sans image n'avait rien à
  peindre. Une publication sans image affiche maintenant ses premiers mots.
- **Mail agissait au nom d'une adresse que la page nommait mais que le personnage ne détient pas.**
  Le serveur se rabattait sur la première adresse du personnage au lieu de refuser : une page qui
  affichait encore une adresse supprimée listait une autre boîte sous son en-tête et envoyait des
  mails depuis une adresse que personne n'avait choisie. Une requête qui nomme une adresse que ce
  personnage ne détient pas, adresse retirée comprise, est maintenant refusée, et l'application
  repart d'une adresse active. Le partage d'adresse par FruitDrop suit la même règle et ne peut plus
  partager une autre adresse que celle demandée. Une requête qui ne nomme aucune adresse agit
  toujours au nom de la première, pour qu'une page plus ancienne continue de fonctionner.
- **Une consultation admin n'expirait jamais tant que le membre du staff restait connecté.**
  `viewSeconds` existe pour qu'une session oubliée ne dure pas toute la nuit, mais la boucle d'état
  du serveur demandait toutes les deux secondes qui était chaque joueur, cette question comptait
  comme une utilisation de la session, et une utilisation repoussait l'échéance. Une horloge ne
  compte plus : la boucle d'état, sa vérification d'appel, le relevé du solde bancaire et un gain
  FruitBrawl lisent un téléphone consulté sans prolonger la session. Elle expire maintenant à
  `viewSeconds`, et une vraie requête du membre du staff la prolonge toujours.
  **Et une session qui se termine sans qu'on l'ait demandé ferme le téléphone.** Expirée, relevée
  par le balayage, ou le joueur consulté qui se déconnecte : le téléphone du membre du staff se
  ferme aussitôt, et la première requête après une fin que personne n'a remarquée est refusée, pour
  qu'une action ne puisse jamais toucher le propre personnage du membre du staff sous un bandeau
  qui nomme encore quelqu'un d'autre. Ce refus est effacé quand un joueur se déconnecte, pour que le
  joueur suivant qui reçoit le même identifiant serveur ne soit pas refusé pour rien.
- **Une consultation admin écrivait la batterie du membre du staff dans la ligne du joueur
  consulté.** La boucle de décharge trouvait le joueur par la même redirection que chaque requête,
  donc un membre du staff qui tenait le téléphone de quelqu'un enregistrait son propre niveau dans
  la ligne de ce personnage, et la sauvegarde à l'arrêt de la ressource faisait de même. La
  sauvegarde à la déconnexion avait sa propre variante : un membre du staff parti au moment où une
  session expirait n'avait aucun niveau enregistré. La batterie est désormais toujours enregistrée
  pour le vrai personnage de cette source.
- **ox_core : tous les joueurs encore sur l'écran de sélection de personnage partageaient une seule
  batterie.** ox_core renvoie un objet joueur avant qu'un personnage soit choisi, sans `charId`, et
  l'identifiant manquant devenait la chaîne "nil" : une seule ligne enregistrée pour tous, chacun
  écrasant les autres. Un joueur sans identifiant de personnage n'est plus traité comme un
  personnage chargé.
- **Changer de langue envoyait les anciens textes.** FiveM exécute un gestionnaire de changement de
  state bag avant d'enregistrer la nouvelle valeur, et ce gestionnaire relisait le state bag : la
  page recevait la table de la langue précédente étiquetée avec la nouvelle, jusqu'à ce que la
  prochaine ouverture du téléphone le masque. La table est construite à partir de la valeur transmise
  au gestionnaire.
- **`tools/test-all.py` plantait sous Windows quand sa sortie était redirigée vers un fichier.** Une
  sortie redirigée retombe sur la page de code ANSI, et le premier caractère hors de celle-ci
  arrêtait l'exécution : une suite qui passait ressemblait à un plantage. La sortie est en UTF-8
  quoi qu'en dise la console.

### Performances (miroir francais)

Tous les chiffres ci-dessous ont été mesurés depuis le dépôt, avec les vrais fichiers. Les temps
d'image en jeu n'ont pas été mesurés, et rien ici n'annonce un nombre de millisecondes sur votre
serveur. Pour voir ce que cette version y change, comparez `resmon` avant et après la mise à jour,
téléphone fermé, téléphone ouvert, et pendant que des notifications arrivent.

- **La table des textes ne voyage plus avec des messages qui n'en avaient pas besoin.** Toute la
  table de locale, 127 Ko de JSON en français et 117 Ko en anglais, accompagnait la plupart des
  messages envoyés à la page, qui la détenait presque toujours déjà et jetait la copie. Elle n'est
  plus envoyée que jusqu'à ce que la page confirme détenir la langue en cours, et cette certitude
  ne se fonde que sur ce que dit la page elle-même, parce que NUI jette sans rien dire un message
  envoyé à une page encore en chargement. Octets envoyés à la page :
  - une notification reçue téléphone rangé : de 255 169 à 325
  - une mise à jour de commande Zuber téléphone rangé : de 382 688 à 349
  - une alerte 911 avec sa bannière : de 255 233 à 395
  - ouvrir le téléphone : d'environ 127 500 à 124

  Chaque copie évitée représente environ une demi-milliseconde estimée d'encodage JSON sur le fil du
  jeu, plus une analyse comparable dans la page. Cette demi-milliseconde est une estimation, parce
  que l'encodeur de FiveM est écrit en C et que son temps absolu diffère. Les nombres d'octets n'en
  sont pas.

- **Une traduction ne relit plus le state bag.** Chaque recherche relisait la langue du joueur dans
  le state bag : 592 octets de déchets et une lecture native décodée par appel, 60 fois par seconde
  près d'une cabine ou d'un guichet de certification et 240 fois par seconde dans la caméra selfie.
  Après la première recherche, plus rien n'est lu, et un gestionnaire de changement tient la valeur
  à jour.

- **Le téléphone ouvert n'alloue plus rien à chaque image.** La boucle qui retient les commandes
  pendant que le téléphone est ouvert construisait une table à chaque image, 60 par seconde ; elle
  n'en construit plus aucune. L'animation de tenue est vérifiée toutes les 250 ms au lieu de chaque
  image, ce qui reste plus court que la transition qui la rétablit, et fermer le téléphone deux fois
  rapidement ne lance plus une seconde garde de pause.

- **La boucle d'état du serveur, toutes les deux secondes, en fait moins par joueur.** Par minute,
  pour 64 joueurs :
  - objets joueur construits seulement pour savoir si un joueur existe : de 1 920 à 0, et avec eux
    5 760 closures et 1 920 lectures de convar à 0
  - appels entre ressources : ox_core de 3 840 à 1 920, ESX de 5 760 à 1 920
  - natives pour un joueur à pied : de 13 470 à 7 770 (standalone de 21 150 à 7 770)
  - l'état de v-world, pour les zones mortes, est lu une fois par passage au lieu d'une fois par
    joueur : de 3 840 natives à 60
  - la vérification du chargeur n'appelle plus un export du téléphone lui-même pour un niveau de
    batterie qu'il détient déjà : de 1 920 appels à 0 pour les joueurs en voiture ou chez eux

  Les joueurs traités et chaque valeur envoyée sont identiques à la 1.6.4, et un test exécute
  l'ancien code et le nouveau côte à côte sur le même jeu de données pour le vérifier.

### Notes (miroir francais)

- **Mise à jour depuis la 1.6.4.** Rien à importer : la colonne `deleted_at` est ajoutée au
  démarrage. `Config.Mail.deleteAccounts` est nouveau, et un `config.lua` modifié qui ne le contient
  pas se comporte comme `true`. Pour garder l'ancien comportement, où une adresse ne pouvait pas
  être supprimée, réglez-le sur `false`.

- **Trois nouvelles suites, chacune montrée en échec quand le code qu'elle protège est cassé.**
  `tools/test-mail-delete.py` exécute le code de Mail sous un vrai Lua contre une base qui stocke
  réellement des lignes, et vérifie qu'une adresse supprimée est retirée et jamais donnée à
  quelqu'un d'autre. `tools/test-strings.py` vérifie que la table des textes ne voyage que lorsque
  la page ne l'a pas et qu'un changement de langue envoie la nouvelle. `tools/test-hotpath.py`
  compte ce que coûte la boucle d'état face à l'ancien code, et couvre les horloges de la
  consultation admin et la ligne dans laquelle une batterie est enregistrée. Les trois tournent
  depuis `tools/test-all.py`. `tools/probe-input.js` gagne une section qui appuie pour de vrai sur
  la corbeille du pied de carte et sur les trois points, dans un fil et dans la feuille d'une
  publication, et termine chaque fois sur Annuler.

---

## [1.6.4] - 2026-08-06

### Changed

- **A real licence.** The project shipped under something called "MIT License with Attribution
  Requirement", which is not the MIT licence: adding a condition to MIT makes it a bespoke
  licence, and a bespoke licence is what makes a scanner flag a resource and a cautious server
  owner walk away. It is now the **Apache License 2.0**, unmodified, with an SPDX identifier and
  a patent grant, and the attribution lives in a `NOTICE` file where section 4(d) of that licence
  puts it. Section 4(d) obliges a derivative work to carry that file and to show its contents
  wherever the work normally displays the notices of what it is built on. For this phone that
  place is Settings > About, where the author is already shown.

  What changes for you: nothing, if you run it as it ships. If you redistribute a modified copy,
  keep `NOTICE` and keep the credit reachable. What changed against the old terms: the old wording
  said removing the credit terminated your rights outright, which was stronger. In exchange the
  licence is now one people recognise.

- **The interface has a name of its own: FruitOS.** Every part of the phone that borrowed a name
  from a real product now uses its own. The custom-property prefix is `--fruitos-`, sharing is
  **FruitDrop**, unlocking with your face is **Face Unlock**, the panel of switches is **Quick
  Settings**, the pill at the top is **the Island**, searching from the home screen is **Search**,
  message reactions are **reactions**, and the app shop was always **FruitStore**. 925 occurrences
  across 24 files, including 36 locale keys, several CSS classes, four network events and two NUI
  callbacks.

  **If you keep an edited `config.lua` across this update:** `Config.Airdrop` is now
  `Config.FruitDrop`. Any range or lifetime you tuned there falls back to the default until you
  rename the table. Nothing else in the config moved.

  A saved preference is migrated for you: `prefs.faceId` is read once as `faceUnlock` and rewritten
  on the next save, so nobody has to set up Face Unlock again. The inventory item `iphone` is
  **deliberately still accepted**, because it sits in existing servers' item catalogues and in
  players' inventories, and dropping it would lock those players out of their phone with nothing
  on screen to explain why. It is matched, never displayed.

- **The Bleeter icon is drawn rather than borrowed.** It was a bird silhouette in a brand blue
  that belong to somebody else. It is now a hash mark in this resource's own house style, which is what the app is actually about: it has hashtags, a tag feed and a trending list, and the
  app's accent is a colour of its own. Bleeter itself is Rockstar's fiction and stays.

### Notes

- No third-party asset is included in this repository, and `NOTICE` now says so and shows the
  working: the tones are generated by a script that ships with the source, the icons are inline
  paths, the wallpapers are CSS gradients, and no font file is distributed.

- `CHANGELOG.md` and `ERROR_LOG.md` still contain the old vocabulary in the entries for releases
  that already shipped. That is deliberate. They are the record of what was released and when, and
  editing what a past version said would make them worth less than nothing.

---

### Changements (miroir francais)

- **Une vraie licence.** Le projet etait sous une licence intitulee "MIT License with Attribution
  Requirement", qui n'est pas la licence MIT : ajouter une condition a MIT en fait une licence
  maison, et c'est une licence maison qui fait qu'un outil d'analyse signale une ressource et
  qu'un proprietaire de serveur prudent passe son chemin. C'est desormais la **licence Apache
  2.0**, non modifiee, avec un identifiant SPDX et une clause de brevet, et l'attribution vit dans
  un fichier `NOTICE`, la ou l'article 4(d) de cette licence la place. Cet article oblige un
  travail derive a transporter ce fichier et a en afficher le contenu partout ou ce travail montre
  normalement les mentions des logiciels dont il depend. Pour ce telephone, cet endroit est
  Reglages > A propos, ou l'auteur est deja affiche.

  Ce qui change pour vous : rien, si vous l'utilisez tel quel. Si vous redistribuez une copie
  modifiee, gardez `NOTICE` et gardez le credit accessible. Ce qui change par rapport aux anciens
  termes : l'ancienne formulation disait que retirer le credit mettait fin a vos droits, ce qui
  etait plus fort. En echange, la licence est maintenant une licence que les gens reconnaissent.

- **L'interface porte son propre nom : FruitOS.** Chaque partie du telephone qui empruntait son nom
  a un vrai produit utilise desormais le sien. Le prefixe des proprietes est `--fruitos-`, le
  partage est **FruitDrop**, le deverrouillage par le visage est **Face Unlock**, le panneau
  d'interrupteurs est **Quick Settings**, la pilule en haut de l'ecran est **l'ile**, la recherche
  depuis l'accueil est **Search**, les reactions aux messages sont des **reactions**, et la
  boutique s'appelait deja **FruitStore**. 925 occurrences dans 24 fichiers, dont 36 cles de
  locale, plusieurs classes CSS, quatre evenements reseau et deux callbacks NUI.

  **Si vous conservez un `config.lua` modifie a travers cette mise a jour :** `Config.Airdrop`
  s'appelle maintenant `Config.FruitDrop`. La portee et la duree de vie que vous y aviez reglees
  retombent sur les valeurs par defaut tant que la table n'est pas renommee. Rien d'autre n'a
  bouge dans la configuration.

  Une preference enregistree est migree pour vous : `prefs.faceId` est relue une fois comme
  `faceUnlock` puis reecrite a la sauvegarde suivante, donc personne n'a a reconfigurer Face
  Unlock. L'objet d'inventaire `iphone` reste **volontairement accepte**, parce qu'il figure dans
  le catalogue d'objets des serveurs existants et dans l'inventaire des joueurs : le retirer
  enfermerait ces joueurs dehors sans rien afficher pour l'expliquer. Il est reconnu, jamais
  affiche.

- **L'icone de Bleeter est dessinee, plus empruntee.** C'etait une silhouette d'oiseau dans un
  bleu de marque appartenant a quelqu'un d'autre. C'est maintenant un diese dans le style
  maison de la ressource, et l'accent de l'application a sa propre couleur. Bleeter lui-meme est
  de la fiction Rockstar et reste.

### Notes (miroir francais)

- Aucun element appartenant a un tiers n'est present dans ce depot, et `NOTICE` le dit desormais
  en montrant le raisonnement : les tonalites sont generees par un script livre avec la source,
  les icones sont des chemins en ligne, les fonds d'ecran sont des degrades CSS, et aucun fichier
  de police n'est distribue.

- `CHANGELOG.md` et `ERROR_LOG.md` contiennent toujours l'ancien vocabulaire dans les entrees des
  versions deja sorties. C'est volontaire. Ce sont les registres de ce qui a ete publie et quand,
  et modifier ce qu'une version passee disait les rendrait moins que sans valeur.

---

## [1.6.3] - 2026-08-05

### Added

- **Two badges on a social account, and they are two different things.** The blue tick is now
  BOUGHT: `Config.SocialVerify` puts a verification desk in the world, a player walks to it,
  interacts, and the phone raises a sheet listing Bleeter and Snapmatic with a price each. The
  orange mark is the other one, granted with `/phoneadmin official @handle` and by nothing else -
  no callback writes that column, so there is no message a client could send that would. They are
  separate columns rather than two levels of one, because they are independent facts: an account
  can hold both, revoking one leaves the other exactly where it was, and each is per app, so a
  badge on Bleeter is not a badge on Snapmatic. Where both are held the mark beside the name is
  the orange one - two discs after a name is clutter, not two badges - and the profile, which has
  room for words, says both.
  **Every refusal is answered before a single unit moves.** Already verified, not enough money,
  the app not installed, no account on that app, the wrong app, a purchase already in flight and
  standing nowhere near a desk are all decided first, in that order, and the payment is the last
  thing that happens. Range is answered before anything about the account, so a forged request
  cannot learn whether a handle exists from which refusal comes back.
  **And the purchase is the server's.** The price comes from the config, the desk comes from the
  ped's real position read on the server, and the badge is written only after `Bridge.RemoveMoney`
  confirms the debit - which means qb-core, qbx_core, ox_core and ESX all work without a branch.
  The page names an app and that is the whole of its say. Everything else is configurable:
  whether it is on, the coordinates, the blip and whether it shows at all, the marker, the key,
  the price per app, which purse pays, the society account credited, and how close a player has
  to stand. The desk registers an ox_target or qb-target zone when one is running, and the key
  press is live either way, because a target script whose zone silently fails to register must
  not be the only route to a place the map has a blip for.
  `tools/test-verify.py` drives the whole decision under real Lua - every refusal, the distance
  from the desk, the two colours staying out of each other's way, and a check that a refusal
  charged nothing at all.

- **Media in your own S3 bucket.** `Config.Media.provider = 's3'` puts photographs in an
  S3-compatible bucket instead of a hosted CDN: Amazon, MEGA S4, MinIO, Cloudflare R2. Signing
  is AWS Signature V4, written from scratch and exercised against real buckets on Amazon S3 and
  MEGA S4 with `vphone_s3_test`. The two secrets go in `server.cfg` as convars, never in the
  tracked config.
  It is a small JS server script rather than Lua, and not by preference: `PerformHttpRequest`
  hands its body to curl without a length so it stops at the first NUL byte, which every encoded
  image contains; that same path disables TLS peer verification, and this request carries the
  bucket secret; and CfxLua has no SHA-256 or HMAC at all. Node has all three, and screencapture
  is already a JS server script on any server that uses the camera.
  **The objects have to be public, and that is a decision rather than a shortcut.** A phone shows
  a photograph a year after it was taken and a presigned link expires after seven days at the
  outside, so there is no signed-URL arrangement that survives the retention below. MEGA S4 needs
  one more setting than the rest for the same reason: it serves an object publicly from the same
  host as its S3 API with the account id as the first path segment, and without that segment the
  request is read as an unsigned API call and answered 403 - which looks exactly like a bucket
  that is not public and sends an operator to change settings that were already right.
- **`vphone_s3_test`.** Two settings cannot be read out of any documentation and have to be
  discovered against the real bucket: the region string the signature must carry, and whether
  the service wants the bucket in the hostname or the path. A wrong region answers
  `SignatureDoesNotMatch`, which reads exactly like a wrong secret key. The command uploads one
  pixel under each combination, prints the pair that worked with the lines to paste into
  server.cfg, and deletes the pixel again.
- **`phoneclean`, emptying an app from the console.** Twenty-four names, one per app or per
  group of apps that share their tables, plus `media` for every uploaded file and `all` for
  everything. **Nothing deletes on the first call**: it counts and prints what would go, and only
  a second call with `confirm` acts. These destroy content players made and there is no undo, so
  a typo in a console must not cost a server its feed. The tables are listed by hand rather than
  found by prefix, because a sweep that matches `vphone_` eventually matches `vphone_characters`
  and `vphone_kv`, and the day it does there are no phones left.
- **Per-provider retention.** `Config.Media.retentionDays` keeps a hosted CDN's files 30 days
  and a bucket's for a year, because one is somebody else's monthly quota and the other is
  storage the operator rents. The expiry is stamped on the row at upload, so changing the config
  later does not move files that are already stored, and a server that switches provider keeps
  its old files on the clock they were uploaded under. **The post has its own clock, and it follows
  the same decision**: how long a bleet, a comment, a story or a social DM lives is the four
  `Config.Settings.socialRetention*` numbers - 60 / 60 / 1 / 30 days - and with `provider = 's3'`
  the four in `socialRetentionS3` are read instead, 180 / 180 / 1 / 180. Moving to a bucket
  therefore takes the pictures from thirty days to a year and the feed from two months to six. A
  `phone_socialRetention*` convar still wins over both, because following the provider must not
  silence an operator who has said a number out loud. And the ordering holds whatever the two are
  set to: the media sweep asks whether a post, a message, an avatar or a gallery still shows a file
  before deleting it and pushes the expiry a week out when one does, so a photograph cannot go
  while the post that shows it is still there.

- **A seventeenth static check: no locale key may be defined twice.** A Lua table keeps the LAST
  assignment of a repeated key and says nothing, so a string can be written, be correct, be in
  both languages, and never once reach a screen. Five were in exactly that state - `ph.err_gone`,
  `ph.err_notyours`, `ph.soc_avatar`, `ph.soc_bio` and `ph.hush_say_hi` each had a first
  definition nothing could ever read - and they are gone. The pattern reads all three prefixes
  the locales actually use, a capital inside a name, and a line that declares more than one key,
  because a pattern that reads none of those misses precisely the keys nobody is watching.
  Comments are stripped per line first, so a key written out in prose or deliberately commented
  away is not counted as a definition. The check reports the number of keys it looked at, 5474
  today, so coverage falling away is visible rather than silent, and `--selftest` fails if any of
  those shapes stops matching.

- **Three more browser assertions, and all three measure instead of photographing.** Each covers
  a failure where the broken screen and the correct one are the same picture: an app label
  squeezed to a third of a pixel, a dead photograph that occupies no space at all, and a
  composer thumbnail zero pixels wide. They run with the screenshots and keep no image in the
  documentation.

- **The Camera app has no interface, and leaving the viewfinder now closes it.** The icon stays on
  the home screen and in the app list; opening it goes straight into the game's camera mode. GTA
  draws the frame itself and its own help box names the keys - Enter photographs, arrow up flips
  to the selfie, Backspace leaves - so there was nothing for the phone to add. Everything the app
  used to draw over the picture is gone: the shutter, the roll thumbnail, the selfie flip, the mode
  strip, the close and help chips, the keyboard hint and the rule-of-thirds grid. A NUI page is an
  overlay and cannot show the game inside itself, so any control it painted floated over the shot
  the player was composing - and both capture paths grab the whole viewport with no crop, so it
  landed in the photograph too. Measured in the real page: with the app open and framing, a
  screenshot with the handset in the document is byte-identical to one taken with it removed.
  **And the exit is fixed, which is the bug behind the black rectangle.** Camera mode ending sent
  the page a message that nothing acted on, so Backspace put the player back on an app with no
  controls, no wallpaper and nothing to look at. The app now closes itself the moment the engine
  gives the camera back, whatever ended it, and the phone returns to the home screen.
  Video recording goes with the mode strip that selected it; photo mode is the whole app.

- **Bleeter and Snapmatic say what is new.** At most one banner an hour, per app, per player,
  telling that player how many posts have appeared since they last opened it. A quiet feed is a
  feed nobody opens, and nobody posts to a feed nobody opens; this is what breaks that circle.
  **It only earns the interruption by being true**, so it holds itself to two rules. It is never
  sent when nothing is new to THAT player - a notification that fires on a feed they have already
  read is the notification that teaches them to ignore the next one - and the same posts are never
  announced twice, so ignoring one does not mean receiving it again every hour. Those are two
  different numbers and both are kept: the count is measured from the newest post they have looked
  at, whether to speak at all from the newest post they have already been told about.
  Opening the feed marks it read, which is the rule the notifications tab already states: opening
  it is reading it. Somebody who has never opened the app is marked where the feed stands and told
  nothing, rather than handed the whole history as a number on their first hour.
  **The hour is a ceiling and not a schedule.** Nothing fires on the hour: every player carries
  their own clock, started when they connect and spread by a few seconds, so a restart that brings
  everybody back in the same minute does not make every handset on the server buzz in the same
  second. The marks are in the database and the clocks are not, so a restart costs at most one
  delayed nudge and a reconnection can never produce a duplicate.
  It takes the path every other notification on this phone takes, so do not disturb, an app
  silenced in Settings, an app they uninstalled, a flat battery and a phone they are not carrying
  all stop it, and the app's own alert tone is the one it plays. An app set to silent still gets
  the banner without the sound, which is what silent means. The silence spends the turn rather
  than banking it, so switching do-not-disturb off cannot release an hour of held-back banners.
  `Config.Social.nudge` carries an on/off switch and an interval for each of the two apps, on by
  default, and `set phone_socialNudge false` turns the whole thing off without a restart. The
  decision is held to account outside the game by `tools/test-nudge.py`.

### Fixed

- **Tapping a tab moved the bar 55 pixels under the finger that was pressing it.** Measured with a
  real dispatched click on Mail's "Sent", the bar's own rect sampled every frame: 33 px up on the
  press, then a 22 px slide back. Two separate faults. The press: `.tabbar button > span` is
  specificity (0,1,2) and `.touch-flare` is (0,1,0), so a rule meant for the label and the icon
  won against the press flare - which IS a span, and IS a direct child of the button - and forced
  it from `position: absolute` to `relative`. A 76 px box then joined the button's flex column,
  the button grew 48 to 81, the bar 73 to 106, and because the footer is pinned to the bottom of
  the screen all of that growth went upward. The slide: `tabbar()` rewrote the whole footer on
  every call, so a tab tap destroyed the bar and built a new one, and CSS sees a new element as an
  element arriving - the bar replayed its entry animation from 22 px below its resting place at
  zero opacity. The bar now survives a tab change and only the selection moves; the flare is
  declared beyond the reach of whatever it lands in. Measured after: 0.00 px of travel, 0.00 px of
  height, one animation, on the first tap and on the second.
  Two more surfaces were being restyled by the same hole and are fixed with it: the flare drew as
  a solid 34 px pink square on Music's library tiles, and as nothing at all on Cipher's burn
  options, which had no press feedback whatsoever.

- **A tab tap re-animated the whole screen, and so did every render after a push.** Changing which
  folder Mail is showing is a change of content, not a change of screen, but it replayed the
  staggered entry over the body. It is suppressed for the render a tab hands off to. Separately,
  `pushAnim()` added a class that nothing ever removed, so a screen that had once pushed - a
  thread, a store page, a profile - replayed the push over its whole body on every render
  afterwards. It is cleared where the other one-shot classes are cleared, in `body()`.

- **The two circular buttons in an app's header sat below the title they flank.** By 6 px in a
  conversation, 7 px on a plain bar, and 56 px with a call parked in the Dynamic Island. The
  collapsed title was pinned at `top: 58px` counted from the top of the bar, while the row it
  heads starts at 54 and is 44 tall because the buttons in it are - so its centre was at 70 and
  theirs at 76, and a bar that moved down for a parked call left its own title behind. The bar's
  geometry is two variables now, the inset above the row and the row's height, and the title, the
  hairline and the top of the body are all read from them rather than restated. Measured after:
  0.00 px in all three cases.

- **A collapsed header reserved 54 pixels of nothing and drew its divider under the lot.** The
  large title fades out on scroll but kept its box, so in OnlyFruits the row of controls ended at
  147.88 and the rule under the header was drawn at 201.88, with the first row of content clipped
  behind the gap for as long as you kept scrolling. The bar hands that block back when it
  collapses and the body takes exactly the same number as scroll padding, so the two cancel:
  nothing already on screen moves and 54 px of content that was behind the bar becomes visible.
  The number is read from the title rather than written in the stylesheet, because it depends on
  the type, on the width of the bar and on whether a long name wrapped - a two-line title hands
  back 100 px, measured. Verified over 60 frames crossing the threshold in both directions in two
  apps: 0.00 px of content drift, and the scroll extent unchanged to the pixel.
  **The bar keeps ten pixels below its last row, and ten is measured.** `Examples/Toolbars -
  Top.svg` in the iOS 26 kit draws a compact top toolbar as a 402 x 116 chrome band with its two
  circular buttons at y 62 to 106, so the band ends ten pixels below the bottom of the buttons,
  and `Scroll Edge Effect - Hard.svg` puts the hairline on that band's inner edge. Confirmed
  independently in `Examples/Menus.svg`, same band and same buttons. Cross-checked in the
  large-title state against `Examples/List.svg`, a bar over a grouped list, whose first card
  starts 121 px below its status bar where ours now starts 122 below the same inset. Measured on
  the shipped page: the divider sits 10.00 px under the buttons in OnlyFruits, Messages, Settings,
  Health, FruitStore, Maps, with a call parked in the island, and in fifteen more apps.

- **A group conversation's name could not be tapped, and had never been able to be.** Tapping it is
  how you see who is in the group, and the handler was put on two elements that can neither of
  them receive one: the collapsed title is `pointer-events: none`, and the large title is
  `display: none` on exactly the screens that wired it. The `cursor: pointer` was a promise the
  page could not keep. The name is a real button inside the title now - it has to be a button and
  not the title itself, because the title is a box the full width of the bar lying over both
  circular controls, and a title that answered the pointer would answer for them.

- **The guards that keep the phone out of the photograph no longer assume anything.** The page used
  to drop its own hold 220 ms after a shutter press, which was decoration rather than a guard: the
  class that hides the handset for the camera session was doing the work, and 220 ms is nowhere
  near a grab that happens inside another resource's browser after a server round trip. The hold
  now lasts until the capture answers - `shutterDone` on every photograph path, success or
  failure - and `recording` and `recordDone`, which the client has always sent at the start and end
  of a clip, had no handler in the page whatsoever; grep returned zero hits for either. Each hold
  keeps a ceiling past its own path's timeout, so a lost answer cannot leave a player with an
  invisible phone. The wait before a grab stays unconditional for the same reason: it is a tenth of
  a second, and it is the one place a class that failed to land would show.

- **`imageEncoding = 'jpg'` quietly uploaded a lossless PNG of the whole screen instead, and
  `imageQuality` did nothing at all.** A value the config has offered since the setting existed, and
  taking it multiplied every photograph by ten: one to two and a half megabytes where the same
  picture as JPEG or WebP is one to three hundred kilobytes, on somebody's metered host, with
  nothing anywhere saying why. Nobody would look for the cause in the spelling.
  It is a file extension used as a media subtype. `Config.Media.imageEncoding` names an extension,
  `screencapture` builds the canvas type by writing `image/` in front of whatever it is handed, and
  `image/jpg` is not a type any canvas accepts - so per the HTML spec the browser falls back to
  `image/png` and drops the quality argument with it. `webp` hid it for as long as it was the
  default, because its extension and its subtype happen to be the same word.
  The phone now translates the extension into the subtype a canvas accepts - `jpeg`, never `jpg` -
  and keeps the extension for naming the object, so the two cannot drift apart again. `jpg` and
  `jpeg` are the same format and not the same string, and the one place that difference was
  invisible is the default that made it invisible.
  **That was also a crash, and it is why the guards around the new capture path are what they
  are.** This release moves the capture back through the server so the CDN key stops travelling to
  players, which means the encoded image now crosses the JS/Lua boundary and crosses back to the
  uploader, synchronously, on the server's main thread. Ten times the bytes through two runtime
  boundaries with nothing measuring their length took the server process down on a SIGSEGV, with an
  empty managed stack and a two-second freeze reported on the sync and network threads at once. It
  never reached a release - the default was flipped and put back inside this one - and it stays
  unreachable by construction rather than by the default being right: a payload ceiling refuses an
  oversized or non-string capture before either upload export is called and says which it was,
  every numeric in the capture options is clamped before it leaves the Lua runtime, and
  `server/s3.js` drops its fetch deadline from 20 s to 9 s - an 18.5 s worst case with its one
  retry - so it finishes inside the Lua poll waiting above it instead of calling back up to twenty
  seconds after that poll gave up, with every callback wrapped, every promise chain terminated and
  every response body drained.

- **A photograph that took too long was reported as failed and then appeared anyway.** The three
  ceilings on the capture path were in the wrong order, so the layer furthest from the work gave
  up first. The server's own guard was armed for eight seconds and then disarmed by the capture
  callback before the upload had even started, which left the slow half with nothing that could
  answer the caller; the client gave up at ten; and the upload was allowed twenty more after that.
  A slow host therefore produced "the server did not answer", no way to take another picture, and
  the photograph in the gallery a few seconds later. One guard now covers the whole handler and
  the ceilings are ordered innermost-first: the server answers at 25 s, the client at 28 s, the
  request at 30 s, the page at 35 s. Measured under real Lua on a fake clock, a slow grab followed
  by a dead host is answered at 25.0 s where the old arrangement took 27.0 s.
- **And a player could be locked out of their own camera for the rest of the session.** The upload
  slot was a boolean cleared only when the handler resolved, so anything that stopped it resolving
  held the slot for ever and every later photograph answered "busy". It is a lease now, released by
  the guard and expiring on a wall clock regardless. The message was `ph.err_busy` as well, which
  is the Phone app's string and reads "You are already on a call" - shown to somebody standing in
  a viewfinder pressing a shutter. The camera has its own.
- **Every photograph taken through the recommended provider lost its location.** The Gallery files
  a picture under where it was taken, and the media handler stores captures itself - it has to,
  because the URL it produced would be refused by the wallpaper host allowlist the paste path uses
  - so it inserted a row with no `place` at all. The Places view was therefore empty for exactly
  the servers that upload. It is read at the moment of the shutter, not when the upload lands, so
  it names where the player was standing rather than wherever they walked to while it sent.
- **Nothing at all was shown between the shutter and the result.** The handset is off screen for
  the whole camera session and `#toast` lives inside it, so every message this path raised -
  including every error - was written into an invisible element, the HUD was hidden, and the one
  cue in the entire operation was the shutter click at the start. A photograph that worked and one
  that was lost were indistinguishable. There is a line on screen while it sends, two distinct
  tones at the end, and a framework notification carrying the reason when it fails.
- **A recording could not have succeeded.** The page allowed two minutes and the server budgeted
  the clip's length plus twenty-five seconds, but the request underneath both gave up at a
  hardcoded ten - so with the default fifteen-second clip every recording reported a timeout while
  the server was still recording it. Requests take their own ceiling now. Unreachable today
  because `Config.Media.video` ships nil, and config.lua invites operators to switch it back on.
- **An upload could hang for ever, and one dropped connection lost the picture.** None of the
  three HTTP calls in the bucket and CDN paths had a timeout, a retry or an abort signal: a host
  that accepted the connection and then went quiet held the request open with nobody left to hand
  it to, and a reset mid-upload - the `write EPIPE` this resource already prints an explanation of
  - lost the photograph outright. Measured against a real local server: a 503 and a socket reset
  are each retried once and succeed, a 401 is not retried at all, and a host that never answers
  gives up at 20.0 s. A timeout is deliberately not retried, because two would put the worst case
  past the guard above it.
- **An avatar whose photograph failed showed a blank disc.** Every avatar in the phone is meant
  to draw its owner's initial underneath the picture, so a photograph that stops answering
  reveals the letter. Two things had taken that away. The letter was white on a disc with no
  colour of its own, because `background:` is a shorthand and setting a photograph over it left
  the circle transparent, or because the disc was painted with the translucent `--app-fill`;
  measured, that is between 1.12:1 and 1.28:1 in light theme, which is a white letter on a white
  card. And four screens wrote their own avatar markup with the letter in only one of the two
  branches, so the contact card, the OnlyFruits faces and both Hush screens emitted nothing at
  all where the picture was. The disc and the letter are now one declared pair, `--av-bg` and
  `--av-label`, at 7.54:1 in both themes, and all four screens go through the single helper that
  writes a round face.
- **A deleted photograph took screens down with it.** An uploaded file expires, and the phone
  had no answer for that anywhere. The sweep deleted on the clock alone with no reference check,
  while files expired at 30 days and posts lived 60 - so a photo post older than a month has
  always been able to lose its picture and keep its caption. Now nothing is deleted while
  something still shows it: the expiry is pushed out instead, and only a file nothing points at
  is removed. The check is fragment-insensitive, which is the whole trick - the gallery appends
  its edit recipe to the URL, so `WHERE image = ?` answers "unused" for every photograph a
  player has retouched. `tools/test-mediaref.py` covers all twenty reference sites.
- **Deleting a photograph in the Gallery left the file exactly where it was.** The entry went and
  the picture stayed on the operator's storage until its own retention ran out, which on a bucket
  is a year - so somebody deleting a photograph they regretted taking went on paying for it, and
  it stayed readable to anybody who had the address. Delete has to mean deleted. It asks the same
  question the sweep asks before it goes, because it is the same question: a photograph in the
  gallery may also be in a post, a message or somebody's avatar. Referenced, it stays and expires
  on its own clock; unreferenced, it goes now.
- **A dead wallpaper made the phone permanently black, and unrepairable.** The linked-image
  branch painted black under the picture and dropped the gradient, so a 404 left a black
  rectangle with the icons floating on it - every session. And tapping a built-in wallpaper did
  not fix it: that handler sent the new id and left the link in place, so the very next paint
  took the URL branch again. The gradient now stays underneath, and choosing a wallpaper clears
  the link.
- **A broken image drew nothing at all.** `photoImg` carries `alt=""`, and Blink draws no glyph,
  no box and no space for a broken image with an empty alt - so a photo message collapsed to an
  empty pill and a Snapmatic post became a header sitting on its own like row. It reads as a
  phone that failed to draw. The element is replaced by a placeholder that keeps the card's
  shape and says what happened.
- **A clip whose file had gone was a squat black rectangle, and a live one made the feed jump.**
  A `<video>` with no ratio falls back to 300x150, so a card resized itself every time metadata
  arrived and a dead clip kept that shape for good. The card gives it 16:9 up front, and a clip
  that cannot load is replaced by the same placeholder a dead photograph gets.
- **The helper that was meant to catch a dead photograph caught almost none of them.** It queried
  one container with a list of classes most of its targets were not inside, and it kept its record
  of what it had already asked about per call and wrote to it only in the callbacks, which are
  asynchronous - so a grid of sixty tiles fired sixty requests, which is the exact thing its own
  comment said it was avoiding. It ran, it cost, and it marked nothing, which is worse than not
  running at all: the screen looks handled. It sweeps the whole page now, remembers across calls,
  and the list of photograph tiles reaches the contact card and the card photo, the profile cover
  banner, the store's screenshots and its shelf and featured stills, the wallpaper preview in
  Settings and Fruitee's banner and face, none of which had a caller of its own. A refusal is
  forgotten after thirty seconds and whenever the phone is opened, so a two-second network blip
  no longer costs a player every picture in the resource until they reload it.
- **A failed host delete was indistinguishable from a successful one**, so the row was dropped
  either way and the file stayed on the operator's bill with nothing left that knew its name.
  The sweep now retries.
- **The sweep stopped entirely when one retention was zero.** It returned early on a global
  `autoDeleteDays`, which with a per-provider retention means one provider set to keep for ever
  froze the other provider's files too. Every row already carries its own expiry.

- **Two sweeps deleted the same posts on different clocks, and the shorter one won without saying
  so.** `Config.Settings.socialRetentionPosts` said sixty days, `Config.Retention.socialPosts` said
  thirty, and both files ran an hourly `DELETE` over `vphone_social_posts` - so a bleet was gone at
  thirty whatever the setting above it read, and the same for comments. Nothing logged the
  disagreement, because neither sweep knew the other had an opinion. `socialRetentionS3` could
  never have worked at all: a hundred and eighty days of feed on a server that pays for its own
  bucket, against a thirty-day delete in another file.
  **One function answers it now and both sweeps ask it.** `SocialKeepDays` in server/social.lua
  reads, in order, a `phone_socialRetention*` convar, a `Config.Retention.social*` key a server set
  for itself, `socialRetentionS3` when the media provider is s3, and `Config.Settings` last;
  server/retention.lua carries no number of its own for those four tables any more. The four
  `Config.Retention` social keys are gone from the shipped config so that the settings can apply,
  and are still read first when a server has set one, so an existing config decides exactly as it
  did.
  **What changes on an upgrade:** a server on the defaults keeps posts and comments for sixty days
  rather than thirty, and a hundred and eighty on s3. Nothing is deleted that was not deleted
  before - the change is only ever in the direction of keeping more - and the ordering against the
  media clock is untouched, because it was never these numbers that held it: a file a post still
  shows is not deleted whatever either says. `tools/test-social-retention.py` drives the order and
  both call sites under real Lua, against the real config.lua, and was run against both halves of
  the old arrangement put back to check it can tell them apart.

- **OnlyFruits charged for a photograph that was no longer there.** A row outlives its file, and
  a paid post whose picture had expired still had a price, still took the money, still said
  "Unlocked", and showed an empty card. Buying it again answered "already unlocked", so there was
  no way back and no refund either. The purchase is refused before any money moves, against the
  phone's own record of what it uploaded - and with the gallery's edit recipe stripped off first,
  because an exact match on a URL carrying `#vp=` would read every retouched photograph as
  expired and make those posts unsellable for ever.
  The refusal needed a sentence, and the obvious name for it was already taken two thousand lines
  further down by a verification code. Lua keeps the last definition of a repeated key without a
  word, so the message would have existed, been correct, been in both languages, and told the
  buyer "Code expired, send a new one". That is the check above, written because of this.

- **A profile could not be saved once one of its photographs expired.** The host gate judged every
  picture in the payload on every save, including the ones nobody was editing, so a file that had
  gone refused a change to the name or the bio beside it. On Hush it was worse than a locked form:
  the switch that turns a profile off rides in the same payload, so a player whose photograph had
  expired could not turn their profile off and could not leave the app. An unchanged value is
  allowed through now and only a genuinely new address is judged - asking again later does not
  test the player's honesty, it tests whether a file still exists.

- **The composer showed nothing of what was attached to a post.** The thumbnail was written as a
  block child with a height and no width, and the multi-photo composer puts it in a flex row,
  where it collapsed to zero pixels wide. The element was in the tree, its photograph was set, and
  the strip was empty while the same picture drew perfectly in the posted card.

- **Entering arrange mode resized every app on the screen you were arranging.** The add-widget
  control was a tile inside the widget grid, two columns wide with a 108px floor, so it almost
  always started a row of its own: the strip grew by more than a row of icons the instant the
  jiggle began, the page overflowed, and the fitter shrank every app on the screen trying to win
  back room the apps had not taken. Done was 56px tall against the 45px the search pill it stands
  in for gives back.
  Both sit in one bar now, occupying exactly the pill's slot, so entering arrange mode costs the
  grid nothing. Measured: the app grid used to go from 417px to 403px on the way in, which a 4x4
  grid absorbs and a 6x7 one shows as icons resizing under the finger.
- **And every app name disappeared while it happened.** A tile is a flex column. The icon has
  visible overflow, so its automatic minimum is its own height and it will not shrink; the label
  has `overflow: hidden`, so its minimum is zero. Any row too short for its contents was therefore
  paid for entirely by the label, which collapsed to a fraction of a pixel with nothing in the
  layout reporting anything wrong. The label is held at its natural height, so a bad fit overflows
  the row instead - which is the thing the fitter looks for and can correct.
- **The first drop took every icon from 60px to 44 and never gave them back.** The guard that
  stops a drag resizing the apps keyed on a class the repaint had already removed, and Done never
  measured them up again because nothing repainted the grid on the way out of arrange mode.
- **The lifted icon floated over a different app.** The ghost kept the coordinates the press began
  at, and the grid moves down when the strip above it grows, so the one label still readable
  during a drag sat over somebody else's icon. It is corrected once, when the drag starts.
- **A folder's preview vanished into its own padding on a tight grid.** The folder box has tracked
  the icon size for a long time; the padding, the gap and the corners of the four cells inside it
  were fixed at the numbers that suit a 60px icon, so at the 22px floor the fitter is allowed to
  reach, a cell came out 3px. They scale with the box now, reproducing today's numbers at the
  default size. The remove badge inside an open folder was anchored to the tile rather than to the
  icon, which is a whole grid cell wide, so every badge floated out in the gap to the left of the
  app it belonged to.
- **Pressing a folder pressed its contents.** `.tile:active .ic` reached the four mini icons
  inside a folder as well as a top-level app, so the box stayed still while everything in it
  shrank, and the folder itself got no feedback at all. Press, hover and drop-target feedback are
  scoped to the tile's own icon, and the folder box takes the press the way an app does.

- **The Lua compile gate in `tools/test-all.py` had never once reported a broken file.** `load`
  answers `nil, err` on failure and lupa hands that back as a two-element tuple, which the gate
  compared against `None` - and a tuple never is. It was green whatever it was given, and a real
  syntax error in `server/media.lua` walked straight past it and stopped the resource loading on
  a live server. It reads the tuple now and prints the error beside the filename. A gate that
  cannot fail is worse than no gate, because it is a gate everybody trusts. `server/s3.js` joined
  the JS parse list at the same time: it is the one server script that is not Lua, which is
  exactly how it would have shipped unparsed.
- **`the add button appears` was measuring the HTML file.** The plus and Done are permanent
  markup, so `getElementById('waddbtn')` is true at every moment of the phone's life, locked or
  unlocked, and the assertion could not fail. What decides whether a player can see or press the
  plus is `.home.arrange .arrangebar`, so the probe reads the computed display and the height the
  bar actually occupies, at rest and after the long press, and it reads the button's own height
  and whether it is enabled. It also asserts that arrange mode is still on underneath the picker,
  which is a regression that had shipped: the plus opened the picker and dropped out of arrange
  mode on the same pointerup, because the press had not been marked as beginning inside the bar
  and the home screen read the lift as a tap on the wallpaper. Everything downstream still worked,
  so nothing failed - the strip simply stopped jiggling, and the next thing the player wanted to
  move needed another long press.

### Security

- **The media file's own header promised the CDN API key never reaches a client. Both upload
  paths handed it over.** screencapture's `remoteUpload` emits its whole options table to the
  capturing client and the phone passed `headers = { Authorization = <key> }` inside it, so every
  photograph anybody took sent the operator's key to that player's machine. The capture now comes
  back to the server through `serverCapture`, which carries no headers, and the upload is made
  from the server. The video path did the same thing through `startVideoCaptureUpload` and was
  missed when the photo path was moved, escaping notice only because `Config.Media.video` ships
  unset - and the config invites an operator to switch it back on, so "unreachable today" is not
  a fix. It sends no headers at all now: an unauthenticated POST to an endpoint that wants one
  fails honestly and says so, which is the right outcome until that path is rebuilt on
  `serverCaptureStream` the way the photo path was rebuilt on `serverCapture`.

### Performance

- **Taking a photograph, from the shutter to the picture.** The whole path was reworked, and the
  measurements are from this machine's Chromium, the same engine FiveM's CEF is built on.
  - **WebP encoding is eight to ten times slower than JPEG at every resolution**, and the shutter
    pays for it on the player's own CPU beside the game's render loop, before a single byte moves:
    176 ms against 17 ms at 1080p, 705 ms against 72 ms at 4K. That is what makes
    `Config.Media.imageEncoding` worth knowing about. **The shipped default is still `webp`**, and
    that is a decision rather than an oversight: `jpg` was made the default during this release and
    crashed a server, because `screencapture` composes the canvas type by writing `image/` in
    front of whatever it is handed and `image/jpg` is not a type any canvas accepts. That is fixed
    at the source now - the phone translates the extension into the subtype a canvas wants - so
    setting `imageEncoding = 'jpg'` is safe and buys the faster shutter, while `webp` stays the
    default because it is the value that was running when the camera was last known good and the
    one spelling that is correct however it is composed. Quality is passed explicitly at 0.7 rather
    than left to the browser, on either format.
  - **The capture was never given a size**, and on the shipped encoding this is the half that
    matters. A player on a 4K monitor encoded and uploaded a 3840x2160 frame - thirty times the
    pixels the phone can draw - and paid for it twice, once in encode time and once in a base64
    string that crosses to the server as one event. Capped at 1280x720, which is above what the
    gallery shows at any size, and a ninth of the pixels of a 4K frame: both the encode and the
    payload fall with the pixel count. The paired figures - 176 ms and 309 KB to 8 ms and 165 KB at
    1080p, 702 ms and 1207 KB to 9 ms and 204 KB at 4K - were measured with the cap AND
    `imageEncoding = 'jpg'`, so they are the ceiling of what the two can win together rather than
    what a stock server gets.
  - **The phone asked for the whole gallery again after every shot.** The answer already carried
    the photograph and the page threw it away, then made a full NUI, client, server and back trip
    to re-read a list whose only new row was the one just discarded. The server now answers with
    the row exactly as it stored it and the page puts it at the front of the list it already
    holds. Counted in the real page: two calls per shutter press became one.
  - **The viewfinder was frozen until the upload finished.** The HUD, the minimap and the camera
    were all held from the shutter press until the host answered - seconds, on a slow one - when
    everything after the grab is network and needs none of them. The server signals the instant
    the frame exists and the camera is the player's again from there.
  - **A fixed 120 ms wait before every capture**, so the handset could leave the screen. In camera
    mode it left when the viewfinder opened. Skipped there.
  - **The completion poll ran every 50 ms** in the shutter loop and **every 100 ms** in the
    upload wait, adding up to 50 ms of doing nothing to the end of each. Per frame and 5 ms.

- **The Dynamic Island's four audio bars animated for ever, on an island with nothing in it.** The
  bars are in the static markup and their keyframes were unconditional, so four elements animated
  permanently on a pill whose content is `visibility: hidden` unless a call is up - nobody could
  see any of it. Said plainly rather than sold as a win: it is a `transform`, it runs on the
  compositor, and at true idle it measured LayoutCount 1 and 0.1 ms of style over three seconds.
  It is not a cause of anything. But this is a page drawn over a running game, and four layers
  that never stop are worth not having when the condition for having them is one selector. They
  run while a call is parked and not otherwise; the stagger between the four is unchanged.

- **Changing a widget from inside Settings rebuilt the home screen behind the app.** Every tile's
  markup thrown away and written again, every listener re-attached, and a forced layout to measure
  the result, on a grid nobody could see. The rebuild is correct there - measured, `.home` keeps
  its box under an open app, the same 419x352 with Settings open as with nothing open - it is
  simply not needed until the player is looking at it. It is remembered and taken on the way out
  of an app instead, on both routes and synchronously, so the grid is right on the first frame of
  the zoom-out. Dropping it outright is not an option and the probe says why: nothing else
  repaints the grid on the way out, so a widget added in Settings would leave 60px icons on a
  strip that had grown under them.

### Ajouts et correctifs (miroir francais)

- **Deux certifications sur un compte social, et ce sont deux choses différentes.** La pastille
  bleue s'ACHÈTE désormais : `Config.SocialVerify` place un guichet dans le monde, le joueur s'y
  rend, interagit, et le téléphone ouvre une feuille listant Bleeter et Snapmatic avec un prix
  chacun. La marque orange est l'autre, attribuée par `/phoneadmin official @handle` et par rien
  d'autre - aucun callback n'écrit cette colonne, donc aucun message client ne peut le faire. Ce
  sont deux colonnes distinctes plutôt que deux niveaux d'une seule, parce que ce sont deux faits
  indépendants : un compte peut porter les deux, en retirer une laisse l'autre exactement où elle
  était, et chacune est par application. Quand les deux sont portées, la marque affichée à côté
  du nom est l'orange - deux pastilles après un nom, ce n'est pas deux badges, c'est du désordre -
  et le profil, qui a la place de l'écrire, affiche les deux.
  **Chaque refus est prononcé avant qu'une seule unité ne bouge.** Déjà certifié, pas assez
  d'argent, application non installée, aucun compte sur cette application, mauvaise application,
  achat déjà en cours et se tenir loin du guichet sont tous décidés d'abord, dans cet ordre, et le
  paiement est la dernière chose qui arrive. La distance est vérifiée avant tout ce qui concerne
  le compte, pour qu'une requête forgée ne puisse pas apprendre l'existence d'un handle à partir
  du refus renvoyé.
  **Et l'achat appartient au serveur.** Le prix vient de la configuration, le guichet vient de la
  position réelle du ped lue sur le serveur, et la certification n'est écrite qu'une fois le débit
  confirmé par `Bridge.RemoveMoney` - donc qb-core, qbx_core, ox_core et ESX fonctionnent sans
  embranchement. La page nomme une application, et c'est tout ce qu'elle décide. Tout le reste est
  configurable : l'activation, les coordonnées, le blip et son affichage, le marqueur, la touche,
  le prix par application, la bourse qui paie, le compte de société crédité, et la distance
  d'interaction. Le guichet enregistre une zone ox_target ou qb-target quand l'une tourne, et la
  touche reste active dans tous les cas.
  `tools/test-verify.py` exécute toute la décision sous un vrai Lua : chaque refus, la distance au
  guichet, les deux couleurs qui ne se touchent jamais, et la vérification qu'un refus n'a rien
  facturé.

- **Les photos dans votre propre bucket S3.** `Config.Media.provider = 's3'` range les photos dans
  un bucket compatible S3 plutot que sur un CDN heberge : Amazon, MEGA S4, MinIO, Cloudflare R2. La
  signature est AWS Signature V4, ecrite de zero et eprouvee contre de vrais buckets Amazon S3 et
  MEGA S4 avec `vphone_s3_test`. Les deux secrets vont dans `server.cfg` en convars, jamais dans la
  config suivie par git. C est un script
  serveur JS et non du Lua, et ce n est pas un gout : `PerformHttpRequest` passe son corps a curl
  sans longueur, donc il s arrete au premier octet nul, que contient toute image encodee ; ce meme
  chemin desactive la verification TLS alors que la requete porte le secret du bucket ; et CfxLua
  n a ni SHA-256 ni HMAC. **Les objets doivent etre publics, et c est une decision plutot qu un
  raccourci** : un telephone affiche une photo un an apres, et un lien signe expire au mieux au bout
  de sept jours. MEGA S4 demande un reglage de plus pour la meme raison : il sert un objet public
  depuis l hote de son API S3 avec l identifiant de compte en premier segment, et sans ce segment la
  requete est lue comme un appel API non signe et repond 403 - ce qui ressemble exactement a un
  bucket qui ne serait pas public et envoie un operateur changer des reglages deja corrects.
- **`vphone_s3_test`.** Deux reglages ne se lisent dans aucune documentation et doivent etre
  decouverts contre le vrai bucket : la region que la signature doit porter, et si le service veut
  le bucket dans l hote ou dans le chemin. Une mauvaise region repond `SignatureDoesNotMatch`, ce
  qui se lit exactement comme une mauvaise cle. La commande envoie un pixel sous chaque combinaison,
  affiche celle qui a marche avec les lignes a coller dans server.cfg, et supprime le pixel.
- **`phoneclean`, vider une application depuis la console.** Vingt-quatre noms, un par application
  ou par groupe d applications partageant leurs tables, plus `media` pour tous les fichiers envoyes
  et `all` pour tout. **Rien n est supprime au premier appel** : il compte et affiche ce qui
  partirait, et seul un second appel avec `confirm` agit. Ces suppressions detruisent du contenu
  fait par des joueurs et rien ne les annule, donc une faute de frappe dans une console ne doit pas
  couter son fil a un serveur. Les tables sont listees a la main plutot que trouvees par prefixe,
  parce qu un balayage sur `vphone_` finit par attraper `vphone_characters` et `vphone_kv`, et ce
  jour-la il ne reste plus un telephone.
- **Une retention par fournisseur.** `Config.Media.retentionDays` garde les fichiers d un CDN 30
  jours et ceux d un bucket un an, parce que l un est le quota mensuel de quelqu un d autre et
  l autre du stockage que l operateur loue. L echeance est inscrite sur la ligne au moment de
  l envoi, donc changer la config ensuite ne deplace pas ce qui est deja stocke, et un serveur qui
  change de fournisseur garde ses anciens fichiers sur l horloge sous laquelle ils sont partis.
  **Le post a sa propre horloge, et elle suit la meme decision** : la duree de vie d un bleet, d un
  commentaire, d une story ou d un message prive social est celle des quatre nombres
  `Config.Settings.socialRetention*`, soit 60 / 60 / 1 / 30 jours, et avec `provider = 's3'` ce
  sont les quatre de `socialRetentionS3` qui sont lus a la place, 180 / 180 / 1 / 180. Passer sur
  un bucket fait donc passer les images de trente jours a un an et le fil de deux mois a six. Une
  convar `phone_socialRetention*` l emporte toujours sur les deux, parce que suivre le fournisseur
  ne doit pas faire taire un operateur qui a annonce un nombre. Et l ordre tient quels que soient
  les reglages : le balayage des medias demande si un post, un message, un avatar ou une galerie
  affiche encore un fichier avant de le supprimer, et recule l echeance d une semaine quand c est
  le cas, donc une photo ne peut pas partir tant que le post qui l affiche est la.
- **Une dix-septieme verification statique : aucune cle de locale ne peut etre definie deux fois.**
  Une table Lua garde la DERNIERE affectation d une cle repetee et ne dit rien, donc une chaine peut
  etre ecrite, etre juste, etre dans les deux langues, et n atteindre jamais un ecran. Cinq etaient
  exactement dans cet etat - `ph.err_gone`, `ph.err_notyours`, `ph.soc_avatar`, `ph.soc_bio` et
  `ph.hush_say_hi` avaient chacune une premiere definition que rien ne pouvait lire - et elles sont
  parties. Les commentaires sont retires ligne par ligne d abord, pour qu une cle citee en prose ou
  volontairement commentee ne compte pas comme une definition. La verification annonce le nombre de
  cles regardees, 5474 aujourd hui, pour qu une couverture qui s effondre soit visible plutot que
  silencieuse, et `--selftest` echoue si l une de ces formes cesse de correspondre.
- **Trois assertions de navigateur de plus, et toutes les trois mesurent au lieu de
  photographier.** Chacune couvre une panne dont l ecran casse et l ecran correct sont la meme
  image : un libelle d application ecrase au tiers de pixel, une photo morte qui n occupe aucune
  place, et une vignette de compositeur large de zero pixel. Elles tournent avec les captures
  d ecran et ne gardent aucune image dans la documentation.
- **L application Photo n a plus d interface, et quitter le viseur la ferme.** L icone reste sur
  l ecran d accueil et dans la liste ; l ouvrir passe directement en mode camera du jeu. GTA dessine
  le cadrage lui-meme et sa propre boite d aide nomme les touches - Entree photographie, fleche haut
  retourne, retour arriere ferme - donc le telephone n avait rien a ajouter. Tout ce que
  l application dessinait par-dessus l image est parti : le declencheur, la vignette de pellicule,
  le retournement selfie, la bande de modes, les pastilles fermer et aide, l indice clavier et la
  grille des tiers. Une page NUI est une surcouche et ne peut pas afficher le jeu a l interieur
  d elle-meme, donc chaque controle flottait sur la prise en cours - et les deux chemins de capture
  prennent tout l ecran sans recadrage, donc il finissait aussi dans la photo. Mesure dans la vraie
  page : en cadrage, une capture avec le combine dans le document est identique octet pour octet a
  une capture prise sans lui.
  **Et la sortie est reparee, c est le bug derriere le rectangle noir.** La fin du mode camera
  envoyait a la page un message que rien ne traitait, donc retour arriere ramenait le joueur sur une
  application sans controles, sans fond d ecran et sans rien a regarder. L application se ferme
  maintenant des que le moteur rend la camera, quelle que soit la maniere dont cela s est termine, et
  le telephone revient a l ecran d accueil. L enregistrement video part avec la bande de modes qui le
  selectionnait : le mode photo est toute l application.
- **Bleeter et Snapmatic disent ce qui est nouveau.** Au plus une banniere par heure, par
  application et par joueur, qui dit a ce joueur combien de publications sont parues depuis sa
  derniere visite. Un fil silencieux est un fil que personne n ouvre, et personne ne publie sur un
  fil que personne n ouvre : c est ce cercle-la que cela casse.
  **Elle ne merite l interruption qu en etant vraie**, donc elle se tient a deux regles. Elle n est
  jamais envoyee quand rien n est nouveau pour CE joueur - une notification qui part sur un fil
  qu il a deja lu est celle qui lui apprend a ignorer la suivante - et les memes publications ne
  sont jamais annoncees deux fois, donc en ignorer une ne revient pas a la recevoir de nouveau
  toutes les heures. Ce sont deux nombres differents et les deux sont gardes : le compte se mesure
  depuis la publication la plus recente qu il a regardee, le fait de parler ou non depuis la plus
  recente dont on lui a deja parle.
  Ouvrir le fil le marque comme lu, ce qui est la regle que l onglet des notifications enonce
  deja : l ouvrir, c est le lire. Celui qui n a jamais ouvert l application est repere la ou en est
  le fil et ne recoit rien, plutot que de se voir tendre tout l historique sous forme de nombre des
  sa premiere heure.
  **L heure est un plafond et non un horaire.** Rien ne part a l heure pile : chaque joueur porte
  sa propre horloge, demarree a sa connexion et decalee de quelques secondes, donc un redemarrage
  qui ramene tout le monde dans la meme minute ne fait pas vibrer tous les combines du serveur dans
  la meme seconde. Les reperes sont en base de donnees et les horloges non, donc un redemarrage
  coute au pire une notification retardee et une reconnexion ne peut jamais en produire une en
  double.
  Elle emprunte le chemin que prend toute autre notification de ce telephone : ne pas deranger, une
  application coupee dans les Reglages, une application desinstallee, une batterie a plat et un
  telephone qu on n a pas sur soi l arretent tous, et c est le son d alerte propre a l application
  qui est joue. Une application reglee sur silencieux recoit la banniere sans le son, ce qui est le
  sens de silencieux. Le silence depense le tour au lieu de le mettre de cote, donc desactiver ne
  pas deranger ne peut pas liberer une heure de bannieres retenues. `Config.Social.nudge` porte un
  interrupteur et un intervalle pour chacune des deux applications, actifs d origine, et
  `set phone_socialNudge false` coupe l ensemble sans redemarrage. La decision est tenue a distance
  du jeu par `tools/test-nudge.py`.
- **Un avatar dont la photo echouait affichait un disque vide.** Chaque avatar du telephone doit
  dessiner l initiale de son proprietaire sous l image, pour qu une photo qui ne repond plus laisse
  la lettre. Deux choses l avaient retiree. La lettre etait blanche sur un disque sans couleur
  propre, parce que `background:` est un raccourci et qu y poser une image laissait le cercle
  transparent, ou parce que le disque etait peint avec `--app-fill` translucide - mesure, entre
  1,12:1 et 1,28:1 en theme clair, soit une lettre blanche sur une carte blanche. Et quatre ecrans
  ecrivaient leur propre avatar avec la lettre dans une seule des deux branches, donc la fiche
  contact, les visages OnlyFruits et les deux ecrans Hush n affichaient rien la ou etait l image. Le
  disque et la lettre sont maintenant une paire declaree, `--av-bg` et `--av-label`, a 7,54:1 dans
  les deux themes, et les quatre ecrans passent par l unique fonction qui dessine un visage rond.
- **Une photo supprimee emportait des ecrans avec elle.** Un fichier envoye expire, et le telephone
  n avait de reponse a cela nulle part : le balayage supprimait a l horloge sans verifier les
  references, les fichiers expiraient a 30 jours et les posts vivaient 60, donc un post en photo de
  plus d un mois a toujours pu perdre son image et garder sa legende. Plus rien n est supprime tant
  que quelque chose l affiche : l echeance est repoussee, et seul un fichier que rien ne designe
  part. Le controle ignore le fragment, ce qui est toute l astuce - la galerie ajoute sa recette de
  retouche a l URL, donc `WHERE image = ?` repond « inutilise » pour toute photo retouchee.
  `tools/test-mediaref.py` couvre les vingt endroits qui referencent une image. Deux defauts du
  meme balayage sont fermes avec : un effacement rate chez l hebergeur etait indiscernable d un
  effacement reussi, donc la ligne partait quand meme et le fichier restait sur la facture de
  l operateur sans que plus rien ne connaisse son nom, et il reessaie maintenant ; et le balayage
  s arretait entierement quand une retention valait zero, donc un fournisseur regle sur « garder
  toujours » gelait aussi les fichiers de l autre, alors que chaque ligne porte deja sa propre
  echeance.
- **Deux balayages supprimaient les memes posts sur des horloges differentes, et le plus court
  gagnait sans le dire.** `Config.Settings.socialRetentionPosts` annoncait soixante jours,
  `Config.Retention.socialPosts` en annoncait trente, et les deux fichiers lancaient chaque heure
  un `DELETE` sur `vphone_social_posts` : un bleet partait donc a trente jours quoi qu affiche le
  reglage au-dessus, et pareil pour les commentaires. Rien ne signalait le desaccord, puisque aucun
  des deux balayages ne savait que l autre avait un avis. `socialRetentionS3` n aurait jamais pu
  fonctionner du tout : cent quatre-vingts jours de fil sur un serveur qui paie son propre bucket,
  contre une suppression a trente jours dans un autre fichier.
  **Une seule fonction repond maintenant, et les deux balayages la consultent.** `SocialKeepDays`
  dans server/social.lua lit, dans l ordre, une convar `phone_socialRetention*`, une cle
  `Config.Retention.social*` qu un serveur a reglee lui-meme, `socialRetentionS3` quand
  l hebergeur media est s3, et `Config.Settings` en dernier ; server/retention.lua ne porte plus
  aucun nombre a lui pour ces quatre tables. Les quatre cles sociales de `Config.Retention` ont
  quitte la config livree pour que les reglages puissent s appliquer, et elles restent lues en
  premier quand un serveur en a defini une, donc une config existante decide exactement comme
  avant.
  **Ce qui change a la mise a jour :** un serveur sur les valeurs d origine garde les posts et les
  commentaires soixante jours au lieu de trente, et cent quatre-vingts sur s3. Rien n est supprime
  qui ne l etait pas deja - le changement ne va jamais que dans le sens de garder plus - et l ordre
  face a l horloge des medias ne bouge pas, parce que ce n etait pas ces nombres qui le tenaient :
  un fichier qu un post affiche encore n est pas supprime, quoi qu ils disent.
  `tools/test-social-retention.py` verifie l ordre et les deux points d appel sous du vrai Lua,
  contre le vrai config.lua, et a ete lance contre les deux moities de l ancien montage remises en
  place pour verifier qu il sait les distinguer.
- **Supprimer une photo dans la Galerie laissait le fichier exactement ou il etait.** L entree
  partait et l image restait sur le stockage de l operateur jusqu au bout de sa propre retention,
  soit un an sur un bucket : quelqu un qui supprimait une photo qu il regrettait continuait de la
  payer, et elle restait lisible pour qui en avait l adresse. Supprimer doit vouloir dire supprime.
  La suppression pose la meme question que le balayage avant de partir, parce que c est la meme
  question : une photo de la galerie peut aussi etre dans un post, un message ou l avatar de
  quelqu un. Referencee, elle reste et expire a son propre rythme ; sans reference, elle part tout
  de suite.
- **Un fond d ecran mort rendait le telephone noir, et irreparable.** La branche image peignait du
  noir sous l image et laissait tomber le degrade, donc un 404 laissait un rectangle noir avec les
  icones flottant dessus, a chaque session. Et toucher un fond d ecran integre ne reparait rien : ce
  gestionnaire envoyait le nouvel identifiant et laissait le lien en place, donc le dessin suivant
  reprenait la branche URL. Le degrade reste dessous, et choisir un fond d ecran efface le lien.
- **Une image cassee ne dessinait rien du tout**, et un clip dont le fichier avait disparu etait un
  rectangle noir ecrase. `photoImg` porte `alt=""`, et Blink ne dessine ni glyphe, ni cadre, ni
  place pour une image cassee dont l alt est vide : un message photo se reduisait a une pastille
  vide et un post Snapmatic devenait un en-tete pose sur une ligne toute seule, ce qui se lit comme
  un telephone qui n a pas su dessiner. Un `<video>` sans ratio retombe sur 300x150, donc une carte
  se redimensionnait a chaque arrivee de metadonnees et un clip mort gardait cette forme pour de
  bon. La carte donne 16:9 d avance, et les deux cas sont remplaces par un substitut qui garde la
  forme de la carte et dit ce qui s est passe.
- **L aide censee reperer une photo morte n en reperait presque aucune.** Elle interrogeait un seul
  conteneur avec une liste de classes dont la plupart de ses cibles ne faisaient pas partie, et elle
  tenait sa memoire de ce qu elle avait deja demande par appel, en n ecrivant dedans que dans les
  callbacks, qui sont asynchrones : une grille de soixante tuiles declenchait soixante requetes,
  exactement ce que son propre commentaire disait eviter. Elle tournait, elle coutait, et elle ne
  marquait rien, ce qui est pire que de ne pas tourner du tout, parce que l ecran a l air pris en
  charge. Elle balaye toute la page maintenant, se souvient d un appel a l autre, et sa liste de
  tuiles atteint la fiche contact et sa photo, la banniere de profil, les captures du magasin et ses
  images en rayon, l apercu de fond d ecran dans les Reglages et la banniere comme le visage de
  Fruitee, dont aucun n avait d appelant propre. Un refus est oublie au bout de trente secondes et a
  chaque ouverture du telephone, donc une coupure reseau de deux secondes ne coute plus a un joueur
  toutes les images de la ressource jusqu au rechargement.
- **OnlyFruits faisait payer une photo qui n existait plus.** Une ligne survit a son fichier, et un
  post payant dont l image avait expire avait toujours un prix, prenait toujours l argent, disait
  toujours « Debloque » et affichait une carte vide. Le racheter repondait « deja debloque », donc
  il n y avait ni retour en arriere ni remboursement. L achat est refuse avant que l argent ne
  bouge, contre le registre du telephone lui-meme, et apres avoir retire la recette de retouche : une
  comparaison exacte sur une URL portant `#vp=` lirait toute photo retouchee comme expiree et
  rendrait ces posts invendables pour toujours. Le refus avait besoin d une phrase, et le nom evident
  etait deja pris deux mille lignes plus bas par un code de verification, donc l acheteur aurait lu
  « Code expire, envoyez-en un nouveau » : c est la verification ci-dessus, ecrite a cause de cela.
- **Un profil ne pouvait plus etre enregistre des qu une de ses photos avait expire.** Le controle
  d hote jugeait toutes les images de la charge a chaque enregistrement, y compris celles que
  personne ne modifiait, donc un fichier disparu refusait un changement de nom ou de biographie a
  cote. Sur Hush c etait pire qu un formulaire bloque : l interrupteur qui desactive un profil
  voyage dans la meme charge, donc un joueur dont une photo avait expire ne pouvait ni desactiver son
  profil ni quitter l application. Une valeur inchangee passe maintenant et seule une adresse
  vraiment nouvelle est jugee : redemander plus tard ne teste pas l honnetete du joueur, cela teste
  si un fichier existe encore.
- **Le compositeur ne montrait rien de ce qui etait attache a un post.** La vignette etait ecrite en
  bloc avec une hauteur et sans largeur, et le compositeur multi-photos la place dans une rangee
  flex, ou elle s ecrasait a zero pixel de large. L element etait dans l arbre, sa photo etait posee,
  et la bande restait vide pendant que la meme image s affichait parfaitement dans la carte publiee.
- **Entrer en mode reorganisation redimensionnait toutes les applications de l ecran, et effacait
  tous les noms pendant ce temps.** Le bouton d ajout de widget etait une tuile dans la grille des
  widgets, large de deux colonnes avec un plancher de 108 px, donc il ouvrait presque toujours une
  rangee a lui seul : la bande grandissait de plus d une rangee d icones des le debut du tremblement,
  la page debordait, et l ajusteur retrecissait toutes les applications pour recuperer une place
  qu elles n avaient pas prise. Mesure : la grille passait de 417 px a 403 px a l entree, ce qu une
  grille 4x4 absorbe et qu une 6x7 montre comme des icones qui changent de taille sous le doigt. Les
  deux commandes tiennent maintenant dans une seule barre qui occupe exactement la place de la
  pastille de recherche. Quant aux noms : une tuile est une colonne flex, l icone a un debordement
  visible donc son minimum automatique est sa propre hauteur et elle ne se comprime pas, tandis que
  le libelle a `overflow: hidden` donc son minimum est zero - toute rangee trop courte etait donc
  entierement payee par le libelle, qui s ecrasait a une fraction de pixel sans que rien dans la mise
  en page ne signale quoi que ce soit. Le libelle est tenu a sa hauteur naturelle, donc un mauvais
  ajustement deborde de la rangee, ce que l ajusteur sait voir et corriger.
- **Le premier depot faisait passer toutes les icones de 60 px a 44 sans jamais les rendre.** Le
  garde-fou qui empeche un glissement de redimensionner les applications s appuyait sur une classe
  que le redessin avait deja retiree, et Termine ne les remesurait jamais parce que rien ne
  repeignait la grille a la sortie du mode reorganisation. Trois voisins du meme ecran suivent :
  l icone soulevee flottait au-dessus d une autre application, le fantome gardant les coordonnees du
  debut de l appui alors que la grille descend quand la bande au-dessus grandit ; l apercu d un
  dossier disparaissait dans sa propre marge sur une grille serree, la marge, l ecart et les coins
  des quatre cases etant restes aux valeurs qui conviennent a une icone de 60 px, ce qui donne une
  case de 3 px au plancher de 22 px ; et presser un dossier pressait son contenu, `.tile:active .ic`
  atteignant les quatre mini-icones aussi bien qu une application de premier niveau.
- **La verification de compilation Lua de `tools/test-all.py` n avait jamais signale un seul fichier
  casse.** `load` repond `nil, err` en cas d echec et lupa rend cela sous forme de tuple, que la
  verification comparait a `None` - et un tuple ne l est jamais. Elle etait verte quoi qu on lui
  donne, et une vraie erreur de syntaxe dans `server/media.lua` est passee devant et a empeche la
  ressource de charger sur un serveur en production. Elle lit le tuple maintenant et affiche l erreur
  a cote du nom de fichier : une verification qui ne peut pas echouer est pire que pas de
  verification, parce que c est une verification a laquelle tout le monde se fie. `server/s3.js` a
  rejoint la liste d analyse JS au meme moment, etant le seul script serveur qui n est pas du Lua.
  De la meme facon, l assertion `the add button appears` mesurait le fichier HTML : le plus et
  Termine sont du balisage permanent, donc la sonde lit maintenant l affichage calcule et la hauteur
  reellement occupee par la barre, au repos et apres l appui long - ce qui a revele une regression
  deja livree, le plus ouvrant le selecteur et sortant du mode reorganisation dans le meme pointerup.
- **Securite :** l en-tete du fichier media promettait que la cle API du CDN n atteint jamais un
  client, et les deux chemins d envoi la donnaient. Le `remoteUpload` de screencapture emet toute sa
  table d options vers le client qui capture, et le telephone y mettait `Authorization`, donc chaque
  photo prise envoyait la cle de l operateur sur la machine de ce joueur. La capture revient
  maintenant au serveur par `serverCapture`, qui ne porte aucun en-tete, et l envoi part du serveur.
  Le chemin video faisait la meme chose et avait ete oublie quand le chemin photo a ete deplace, ne
  passant inapercu que parce que `Config.Media.video` est livre desactive - et la config invite un
  operateur a le rallumer, donc « inatteignable aujourd hui » n est pas un correctif. Il n envoie
  plus aucun en-tete du tout.
- **Performances :** changer un widget depuis les Reglages reconstruisait l ecran d accueil derriere
  l application - tout le balisage jete et reecrit, tous les ecouteurs rattaches, et une mise en page
  forcee pour mesurer le resultat, sur une grille que personne ne voyait. La reconstruction est juste
  a cet endroit, elle n est simplement pas necessaire tant que le joueur ne regarde pas : elle est
  retenue et effectuee a la sortie d une application, sur les deux chemins et de facon synchrone,
  pour que la grille soit bonne des la premiere image du dezoom. La retirer n est pas une option et
  la sonde dit pourquoi : rien d autre ne repeint la grille a la sortie, donc un widget ajoute dans
  les Reglages laisserait des icones de 60 px sur une bande qui a grandi sous elles.

- **Prendre une photo, du declencheur a l image.** Tout le chemin a ete repris, et les chiffres
  viennent du meme moteur Chromium que celui du CEF de FiveM. L encodage WebP est huit a dix fois
  plus lent que le JPEG a toutes les resolutions : 176 ms contre 17 ms en 1080p, 705 ms contre
  72 ms en 4K, payes sur le processeur du joueur avant qu un seul octet ne bouge. C est ce qui rend
  `Config.Media.imageEncoding` interessant a connaitre. **Le defaut livre reste `webp`**, et c est
  une decision : `jpg` a ete mis en defaut pendant cette version et a fait tomber un serveur,
  parce que `screencapture` compose le type du canvas en ecrivant `image/` devant ce
  qu on lui donne et que `image/jpg` n est un type accepte par aucun canvas. C est corrige a la
  source - le telephone traduit l extension vers le sous-type que veut un canvas - donc mettre
  `imageEncoding = 'jpg'` est sans danger et gagne le declencheur rapide, tandis que `webp` reste le
  defaut parce que c est la valeur qui tournait quand l appareil photo etait connu bon et la seule
  orthographe correcte quelle que soit la composition. La qualite est envoyee explicitement a 0,7
  plutot que laissee au navigateur, sur les deux formats. La capture recoit aussi une taille
  maximale de 1280x720, qu elle n avait jamais eue : un joueur en 4K encodait et envoyait trente
  fois plus de pixels que ce que le telephone sait afficher, et c est la moitie qui compte sur
  l encodage livre, un neuvieme des pixels d une image 4K. Les chiffres apparies - 176 ms et 309 Ko
  vers 8 ms et 165 Ko en 1080p - ont ete mesures avec le plafond ET `imageEncoding = 'jpg'`, donc
  ils sont le plafond de ce que les deux peuvent gagner ensemble, pas ce qu obtient un serveur
  d origine. Le telephone redemandait aussi toute la galerie apres chaque photo alors que la reponse
  portait deja l image ; c est un aller-retour de moins par declencheur, compte dans la page reelle.
  Et le viseur restait fige jusqu a la fin de l envoi, alors que tout ce qui suit la prise est du
  reseau : la camera revient au joueur des que l image existe.

- **`imageEncoding = 'jpg'` envoyait en silence un PNG sans perte de tout l ecran, et `imageQuality`
  ne servait plus a rien.** C est une valeur que la config propose depuis que le reglage existe, et
  la choisir multipliait chaque photo par dix : un a deux megaoctets et demi la ou la meme image en
  JPEG ou en WebP fait cent a trois cents kilooctets, chez un hebergeur facture au volume, sans que
  rien nulle part n en dise la raison. Personne n irait chercher la cause dans l orthographe.
  C est une extension de fichier utilisee comme sous-type media. `Config.Media.imageEncoding` nomme
  une extension, `screencapture` construit le type du canvas en ecrivant `image/` devant ce qu on
  lui donne, et `image/jpg` n est un type accepte par aucun canvas : selon la specification HTML le
  navigateur retombe donc sur `image/png` et abandonne au passage l argument de qualite. `webp` l a
  masque aussi longtemps qu il etait le defaut, parce que son extension et son sous-type sont le
  meme mot.
  Le telephone traduit maintenant l extension vers le sous-type qu accepte un canvas - `jpeg`,
  jamais `jpg` - et garde l extension pour nommer l objet, donc les deux ne peuvent plus diverger.
  **C etait aussi un plantage, et c est ce qui explique les garde-fous du nouveau chemin de
  capture.** Cette version fait repasser la capture par le serveur pour que la cle du CDN cesse de
  voyager jusqu aux joueurs, donc l image encodee traverse maintenant la frontiere JS/Lua puis la
  retraverse vers l envoi, de facon synchrone, sur le fil principal du serveur. Dix fois les octets
  a travers deux frontieres de moteur sans que rien n en mesure la longueur a fait tomber le
  processus sur un SIGSEGV, avec une pile geree vide et un gel de deux secondes signale a la fois
  sur le fil de synchronisation et sur celui du reseau. Cela n a jamais atteint une version publiee
  - le defaut a ete bascule puis remis a l interieur de celle-ci - et cela reste hors d atteinte par
  construction plutot que parce que le defaut est bon : un plafond de charge utile refuse une
  capture trop grosse ou qui n est pas une chaine avant meme d appeler l un des deux exports
  d envoi et dit laquelle des deux, chaque nombre de la table d options est borne avant de quitter
  le moteur Lua, et `server/s3.js` ramene son delai de requete de 20 s a 9 s - 18,5 s au pire avec
  son unique reessai - pour finir a l interieur du sondage Lua qui l attend au lieu de rappeler
  jusqu a vingt secondes apres son abandon, avec chaque rappel enveloppe, chaque chaine de promesses
  terminee et chaque corps de reponse vide.

- **Une photo trop lente etait annoncee comme ratee, puis apparaissait quand meme.** Les trois
  limites du chemin etaient dans le mauvais ordre et la garde du serveur etait desarmee juste avant
  la moitie lente. Une garde unique couvre desormais tout le traitement, du plus proche du travail
  au plus loin : 25 s, 28 s, 30 s, 35 s. Le creneau d envoi etait par ailleurs un booleen qui ne
  revenait jamais si le traitement ne se terminait pas, ce qui bloquait l appareil photo pour le
  reste de la session avec le message de l application Telephone - "Vous etes deja en
  communication" - montre a quelqu un qui appuie sur un declencheur. C est un bail maintenant, et
  l appareil photo a son propre message.

- **Chaque photo prise via le fournisseur recommande perdait son lieu.** Le champ etait calcule sur
  le chemin du collage et pas sur celui de la capture, donc la vue Lieux de la Galerie etait vide
  precisement sur les serveurs qui envoient. Il est lu au moment du declencheur.

- **Rien n etait montre entre le declencheur et le resultat.** Le combine est transparent pendant
  toute la session photo et les messages du telephone y sont dessines : une photo reussie et une
  photo perdue etaient indiscernables. Il y a maintenant une ligne a l ecran pendant l envoi, deux
  sons distincts a la fin, et une notification du framework avec la raison en cas d echec.

- **Un envoi pouvait attendre indefiniment, et une coupure perdait l image.** Aucun des trois
  appels HTTP n avait de delai ni de reprise. Mesure contre un vrai serveur local : un 503 et une
  coupure de connexion sont repris une fois et aboutissent, un 401 n est jamais repris, et un hote
  qui ne repond pas abandonne a 20,0 s.

- **Un enregistrement ne pouvait pas aboutir.** La page accordait deux minutes et le serveur
  budgetait la duree du clip plus vingt-cinq secondes, mais la requete sous les deux abandonnait a
  dix, en dur : avec le clip de quinze secondes par defaut, chaque enregistrement annoncait un
  depassement de delai pendant que le serveur etait encore en train de l enregistrer. Les requetes
  prennent desormais leur propre plafond. Inatteignable aujourd hui puisque `Config.Media.video`
  est livre nil, et config.lua invite un operateur a le rallumer.

- **Les garde-fous qui tiennent le telephone hors de la photo ne supposent plus rien.** La page
  lachait sa propre retenue 220 ms apres un declenchement, ce qui etait decoratif plutot qu un
  garde-fou : c est la classe qui masque le combine pour la session photo qui faisait le travail, et
  220 ms n a aucun rapport avec une capture qui se produit dans le navigateur d une autre ressource
  apres un aller-retour serveur. La retenue dure maintenant jusqu a la reponse de la capture -
  `shutterDone` sur chaque chemin de photo, reussite ou echec - et `recording` comme `recordDone`,
  que le client envoie depuis toujours au debut et a la fin d un clip, n avaient absolument aucun
  destinataire dans la page : un grep n en trouvait aucun. Chaque retenue garde un plafond au-dela
  du delai de son propre chemin, pour qu une reponse perdue ne puisse pas laisser un joueur avec un
  telephone invisible. L attente avant une capture reste inconditionnelle pour la meme raison :
  c est un dixieme de seconde, et c est le seul endroit ou une classe qui ne serait pas arrivee se
  verrait.
- **Toucher un onglet deplacait la barre de 55 px sous le doigt.** Mesure avec un vrai clic sur
  « Envoyes » dans Mail, le rectangle de la barre echantillonne a chaque image : 33 px vers le haut
  a l appui, puis 22 px de glissement. Deux causes. L appui : `.tabbar button > span` est de
  specificite (0,1,2) et `.touch-flare` de (0,1,0), donc une regle destinee au libelle et a l icone
  l emportait sur l onde de pression, qui est un span et un enfant direct du bouton, et la forcait
  en `position: relative` - une boite de 76 px entrait alors dans la colonne flex. Le glissement :
  `tabbar()` reecrivait tout le pied de page a chaque appel, donc la barre etait detruite et
  reconstruite, et le CSS voit un nouvel element comme un element qui arrive. La barre survit
  desormais au changement d onglet et seule la selection bouge. Apres correction : 0,00 px de
  deplacement, une seule animation. La meme faille peignait l onde en carre rose de 34 px sur les
  tuiles de la bibliotheque Musique et en rien du tout sur les options de destruction de Cipher.
- **Toucher un onglet rejouait l animation de tout l ecran, et chaque rendu apres une poussee
  aussi.** Changer le dossier que Mail affiche est un changement de contenu, pas un changement
  d ecran, et pourtant l entree en cascade etait rejouee sur tout le corps. Elle est supprimee pour
  le rendu qu un onglet delegue. Par ailleurs `pushAnim()` ajoutait une classe que rien ne retirait
  jamais, donc un ecran ayant pousse une fois - un fil, une page de magasin, un profil - rejouait la
  poussee sur tout son corps a chaque rendu suivant. Elle est effacee la ou le sont les autres
  classes a usage unique, dans `body()`.
- **Les deux boutons ronds de l en-tete etaient plus bas que le titre qu ils encadrent.** De 6 px
  dans une conversation, 7 px sur une barre simple, 56 px avec un appel range dans l ile. Le titre
  replie etait fixe a `top: 58px` depuis le haut de la barre, alors que la rangee qu il coiffe
  commence a 54 et fait 44 de haut. La geometrie de la barre tient maintenant en deux variables, et
  le titre, le filet et le haut du corps s en deduisent. Apres : 0,00 px dans les trois cas.
- **Un en-tete replie reservait 54 px de vide et tracait son filet dessous.** Dans OnlyFruits la
  rangee finissait a 147,88 et le filet etait dessine a 201,88, la premiere ligne de contenu restant
  masquee derriere. La barre rend ce bloc en se repliant et le corps reprend exactement le meme
  nombre en marge de defilement : rien de ce qui est a l ecran ne bouge, et 54 px de contenu
  apparaissent. Verifie sur 60 images de part et d autre du seuil : 0,00 px de derive.
  La barre garde dix pixels sous sa derniere rangee, et ces dix sont mesures : dans le kit iOS 26,
  `Examples/Toolbars - Top.svg` dessine une barre compacte comme un bandeau de 402 x 116 dont les
  deux boutons ronds vont de 62 a 106, soit dix pixels sous les boutons, et `Scroll Edge Effect -
  Hard.svg` place le filet sur ce bord. Confirme par `Examples/Menus.svg`, recoupe en grand titre
  par `Examples/List.svg`. Mesure sur la page : 10,00 px sous les boutons dans les six ecrans
  demandes et dans quinze applications de plus.
- **Le nom d une conversation de groupe n avait jamais pu etre touche.** Le gestionnaire etait pose
  sur deux elements incapables d en recevoir un. C est un vrai bouton dans le titre maintenant.
- **Performances :** les quatre barres audio de l ile animaient sans fin sur une ile vide. Elles ne
  tournent plus que pendant un appel.

---

## [1.6.2] - 2026-08-04

### Added

- **Santé keeps the week, and shows the distance.** The store page has promised "Pas et
  distance" and "Tendances" from the start, and the app had neither. The step counter was a
  single number for the current day, set back to zero at midnight with nothing kept, so there
  was no trend to draw and there never had been one; the distance was never computed at all,
  although the client measures metres on foot and divides by a stride to produce the step count
  in the first place. Seven finished days are kept beside today's total and drawn as a chart,
  with a daily average over the finished days only, and the distance sits beside the steps
  using the same stride the client walks with so the two numbers cannot disagree. A day nobody
  played is left empty rather than filed as a day of nought steps. `tools/test-steps.py` drives
  the rollover through a week under real Lua.

- **`vphone_ox_test`, a console command that asks ox_core what it actually publishes.** Every
  ox reach in the bridge sits inside a pcall that fails closed, which is the right behaviour and
  also the reason a missing export is invisible: a transfer that cannot be confirmed is refused,
  and a refused transfer looks exactly like a player with no money. ox_core's published API
  reference lists four cross-resource server exports and none of them is one of the four the
  phone's money path reads, so whether those names answer on a given build is a question worth
  being able to settle in one command. It prints what answered and what raised, checks whether
  the account arrives with its methods or only its fields, and counts the group tables. Read
  only: nothing in it moves money.

- **`tools/check-fr.py`: the French locale may not spell a word two ways.** It needs no
  dictionary and makes no judgement about French - the file is its own authority. A word written
  with an accent in one string and without it in another is not a style choice; one of the two
  is wrong. Homographs are the exception and are listed rather than guessed at, because French
  genuinely has pairs where both spellings are real and only the sentence decides - `a` and `à`,
  `la` and `là`, `ou` and `où`, `passe` and `passé`. A check that cried wolf six hundred times
  would be switched off, which is how a check dies. It found one the two correction passes below
  had missed on its first run.

  It carries a second list beside the first, for the class the comparison cannot see: a word the
  file gets wrong EVERYWHERE leaves no contradiction to notice. `Telechargement` appeared five
  times and never once with its accents, which is exactly why it survived the first two passes.

- **Up to four photographs on one Bleeter or Snapmatic post.** The composer keeps a list
  instead of a single attachment: add, remove, reorder by removing, and the Add button counts
  down to the cap rather than quietly ignoring a fifth. The card draws them the way the apps
  this imitates do - one fills the card as before, two split it, three put a tall one beside two
  stacked, four make a square - and tapping any of them opens the full-screen viewer at that
  picture with the rest as its reel, so a swipe moves between them.
  `image` still holds the FIRST photograph, which is what makes this a contained change: the
  profile grid, the share sheet, the story row, the home widget and every export read that one
  field and none of them had to learn anything. The rest live in a new `images` column, written
  only when there is more than one, so a single-photo post is byte for byte the row it always
  was, and a row from before the column exists reads as the one picture it has.
  Every URL goes through the host gate on its own. An allowed host on the cover does not vouch
  for the fourth, and a version that checked only `image` would have made the other three a way
  straight past that gate. `Config.Social.maxImages` is the ceiling, the server truncates rather
  than refusing, and the page learns the number from the feed so its Add button stops where the
  server does. A clip stays one file: four videos decoding in a card is a frame-rate problem.
  `tools/test-multiphoto.py` covers the host gate, the cap, duplicates, an old client that only
  sends `image`, and a corrupt list.

- **A sixteenth static check: a closure where `setNav` wants a word.**
  `setNav(title, backLabel, action, onBack)` takes the label from argument 2 and the behaviour
  from argument 4. app.js already carries a paragraph about what happened when a closure went
  into argument 2 instead: the back button rendered its own source code as its text, across two
  lines of the navigation bar, and pressing it left the app entirely because argument 4 was then
  missing. Neither half throws - assigning a function to `textContent` stringifies it, and a
  missing `onBack` falls through to closing the app, which is a real thing for a button to do -
  so the screen draws, reads wrong, and goes somewhere else. Argument 3 is checked in the other
  direction: it is an action object, and a bare function there draws the word "undefined" and
  wires nothing. All 61 call sites are clean; the check is there so the sixty-second is too.
  Comments are stripped first, because app.js writes this signature out in prose and a checker
  that reads its own documentation as a call site both miscounts and can be set off by an
  example of the bug written down deliberately - which is the one place a bug is allowed to be.
  Proven by putting the original bug back at its original line, where it is caught.

- **A search field in Plans.** It was the only long list in the phone without one. Notes has a
  field, Contacts has a field, the store has a field, the export board has a field; Plans drew
  every place the server knows and offered category chips alone, so finding one named garage
  meant guessing which category it had been filed under and then reading the whole group. A
  query searches every place rather than the chosen category, because somebody typing a name
  wants that name and being told there is none because they happened to be on Garages is the
  app arguing with them. The chips step aside while a query is running instead of staying lit
  and contradicting the results, and the category comes back untouched when the field is
  cleared. Only the list is repainted, so the field is never destroyed by its own keystroke.

- **Reminders lists you can actually read back.** Four lists exist - personal, work, shopping
  and other - and the app has always let you file a reminder into one, stored the choice, and
  coloured the tick by it. Nothing anywhere filtered or grouped by them, so the choice changed
  one dot's colour and nothing else, on an app whose store page leads with "Reminder lists". A
  chip row under the tabs picks one, using the same pills the edit sheet uses and the same
  colours the ticks use. It appears only once a second list is in play, because a filter for
  four lists on a phone where everything is Personal is four buttons that do nothing. The five
  tab counts are recomputed for the chosen list rather than left describing something else.

- **Settings > Accessibility, with Reduce motion.** The store page has named an accessibility
  section for a long time and there was no such section. The stylesheet has honoured
  `prefers-reduced-motion` just as long - and that is a setting on the player's operating system,
  which nobody inside FiveM can reach. The switch is the missing half: the same rules, behind a
  class, asked for from the phone. Apps open without the zoom, panels appear instead of sliding,
  and the icons stop wobbling while you arrange them.

- **Three more Lua unit tests**, all in `tools/test-all.py`: `test-migration.py` drives the
  column-widening pass against a fake `information_schema` and checks it is idempotent, keeps
  NOT NULL and defaults, and drops nothing; `test-frameworks.py` drives the vehicle
  normalisation and the app's own decision together across all three schemas, including the two
  shapes that used to be read backwards; `test-money-notify.py` covers which money movements may
  be announced.

- **`python tools/test-all.py`** runs every check this resource has, in the order that fails
  cheapest first: Lua compiles, JS parses, fourteen static checks and their selftest, two Lua
  unit tests, the preview build, the reachability sweep over all 37 apps, real mouse input
  through the compositor, and 52 screenshots with their assertions. `--fast` skips the
  screenshots. There were several ways to test this phone and no single way to run them, so
  each was run when somebody remembered it existed.

- **Copy a picture's link.** Open any photograph full screen and there is a copy button beside
  the close button: the address goes on the clipboard, ready to paste into Discord or anywhere
  else. It is in the full-screen viewer rather than in the Gallery because every picture in the
  phone passes through that one screen - a message, a Bleeter post, a Snapmatic story, a mail,
  a Hush profile - so one button covers all of them and no app had to learn anything. The
  Gallery's Share button now offers AirDrop or the link, instead of going straight to AirDrop.
  A picture the phone has not uploaded is a `data:` URI rather than an address, so it offers no
  link and says why: copying several megabytes of base64 to a clipboard helps nobody.
- **`vphone_media_test`, a console command that asks the upload host directly.** A failed upload
  reports `write EPIPE`, which is the host closing the connection part way through the body: no
  status code, no message, and the three usual causes (a rejected key, an exhausted quota, a
  file over the plan's ceiling) all look identical. The command posts a valid one-pixel PNG to
  the configured endpoint with the configured headers, outside screencapture, and prints the
  status. 401 or 403 names the key. 413 names the size. 429 names the quota. No answer at all
  means the host hung up on a one-pixel file, which is the key and nothing else.

### Fixed

- **`a` against `à`, and the rest of the homographs.** The class no table settles, because both
  spellings are real French and only the sentence decides. 140 occurrences of `a`, 44 of `ou`,
  49 of `des`, and the answer is different for each one.
  What made it tractable was the accent passes that came first: the verb `a` is followed by a
  past participle, and `a été`, `a payé`, `a échoué` only stop looking like the infinitives
  `à être`, `à payer` once they carry their accents. So the rule was inverted - everything
  becomes `à` unless it matches a closed list of verb shapes - and every single change was
  printed and read before being written.
  That dry run is the whole reason this is safe. It caught `n’a pour l’instant` about to become
  `n’à` (the file mixes the typographic apostrophe with the ASCII one, and only the second was
  guarded), `Le téléphone a cesse` about to become `à cesse`, and eleven more verbs about to be
  turned into prepositions - `a accepte`, `a commence`, `a note`, `a verse`, `a cloture`,
  `a republie`, `a mentionne`. All of those are participles the file still spells like the
  present tense, which is exactly why a rule could not see them and a person could.
  Nine `ou` are `où` and nine only; two `des` are `dès`. Four `À` at the start of a string were
  missed by the first sweep because it was case sensitive, and found by re-reading the leftovers
  rather than by trusting the count.

- **The French locale dropped 206 apostrophes and left a space.** `Ce service n a pas d
  application sur ce telephone` is what a player read. fr.lua's own header explains how it
  happened - an apostrophe inside a Lua single-quoted string closes it, so a string that needs
  one goes in double quotes - and part of the file does exactly that while part of it dropped
  the apostrophe instead. Restored, with the strings re-quoted the way that header asks for.
  Two rules keep it from inventing French rather than restoring it: the character before the
  stump may not be a placeholder or a digit, because `"Reçu %s de %s"` looks exactly like the
  elision `s d` and would have become `%s'de`; and the next word must begin with a vowel or an
  h, because that is the only place French elides at all. One slipped through both anyway -
  `{n} m apparaît` is metres, and became `m'apparaît` - which is logged, reverted, and swept for
  across the whole file.

- **The French locale spelled the same words two ways, 380 times.** fr.lua opens with
  "v-phone | Français" and its first hundred strings are written properly - "Quelques étapes
  suffisent", "Ces noms apparaîtront dans Réglages". Further in the accents stop: `telephone`
  appeared 41 times beside `téléphone`, `numero` 32 beside `numéro`, `ecran` 10 beside `écran`.
  139 words were spelled both ways in the one file, and every one of them is on screen, in
  French, on a French server. Corrected in two passes covering only the words whose unaccented
  spelling is not a French word at all, so no replacement needed the sentence around it to be
  right; five more were read in place because their accent was certain and their ENDING was not
  - `echoue` is `échoue` in the present and `échoué` after `a`, and the file had one of each.
  What remains is the class no table can settle: `passe` against `passé`, `charge` against
  `chargé`, `a` against `à`. Those are counted, listed as homographs, and left for a pass that
  reads sentences rather than words. A fourth pass then corrected nineteen more that no pass
  could have seen: `check-fr.py` matched a Lua string by excluding both quote characters from
  its body, so the moment 186 strings moved to double quotes to carry an apostrophe, every one
  of them became invisible - including the strings that had ALWAYS been double quoted, which the
  check had therefore never looked at once. It went on printing "ok" over 119 fewer words. A
  third pass covered the words the file was uniformly wrong
  about - 58 more - and two of those were read in place rather than substituted, because the word
  alone gets them backwards: `Grille complete` is the adjective `complète`, not the participle
  `complété`, and `Je prefere ne pas dire` is the verb `préfère`, not `préféré`.

- **A dispatch alert told its SUSPECT that it had been closed.** Reported on qb-core with the
  doc scripts: commit a crime, and the 911 app announces that the alert about you has been
  closed - as if you had called it in yourself. `CreateAlert` fills a lot in from `source`, and
  a dispatch script passes the player the alert is ABOUT, because that is where help has to go.
  The export read that as the caller.
  Two more things followed from the same field, and neither was reported. The police response
  appeared on the offender's own 911 screen under their recent calls, so they could watch a unit
  accept the call about their robbery. And every alert raised against them counted towards
  `maxOpen`, the cap on how many live calls one person may have - so somebody reported four
  times could no longer ring 911 themselves, which turns a wanted player into one who cannot
  ask for an ambulance.
  `source` keeps doing what API.md says it does: the position, and the callback name and number
  on the dispatch card. It no longer claims that player as the caller. A script that genuinely
  has one names it - `callerSource = playerId`, or `callerCid` for somebody offline - and a
  script that meant the old behaviour writes `callerSource = source`.
  The same field also fed the responder's screen, which draws it under "Appelant". An officer
  opening a robbery alert was therefore told the robber had phoned it in - misinformation given
  to somebody responding to a live call, which is worse than the banner that was reported. The
  card now keeps the two apart: a Caller row when somebody called, a Concerns row for who the
  alert is about, and both when a script supplies both. The callback number still travels and
  the ring-back button still works, because a way to reach the person an alert is about is worth
  having whichever end supplied it.
  `tools/test-alert-caller.py` covers all four consequences; the old code fails its first
  assertion.

- **The stylesheet's first rule forbade something the stylesheet does seventeen times.** The
  header opens with "No `backdrop-filter`. FiveM's CEF renders it as an opaque black box", and
  the Liquid Glass primitive three hundred lines down repeats it. Both predate the iOS 27 pass,
  which is documented in the same file, introduced `--chrome-blur`, and applies a real blur to
  the navigation bar, the tab bar, sheets, the banner, the island, the control centre and the
  lock screen - saying out loud that one blur is affordable where a dozen nested ones were not.
  So the file banned the technique it then used on every piece of chrome it has. Anyone reading
  the header composes by hand a blur that already exists; anyone reading the code stops trusting
  the header, and then the rest of it. It has cost one regression already. Comments only: no
  declaration changed, and both now point at the section that decided the rule.

- **One row component, two avatars.** Messages, Contacts and Calls draw a row with a 38px
  avatar carrying a rim and a soft shadow. Bleeter's follower and following lists, Snapmatic's
  search results and Hush's matches draw the same row - the same component, the same title and
  subtitle inside it - with a 34px flat one. Four pixels and a finish, on screens a tab apart
  that are meant to read as the same kind of thing. Aligned only where the avatar sits in a row:
  the comment and story-ring avatars share that stylesheet block and 34px is right for them.
  Asserted by measurement, because four pixels is not something anybody catches in a screenshot,
  which is how it lasted.

- **Every arriving text re-ran the boot payload, and could undo a setting while it did.**
  `refresh()` is `v-phone:open` - the app catalogue merged against what the character owns,
  their preferences, their whole contact list, every conversation, the cipher count, a two-table
  join for groups, the wallpaper list, the sound list, the widget config, the number formatting
  rules. It is the right thing to run when a phone is switched on. It also ran on every message
  that arrived, every message the player sent, and every open of Messages, for one thing between
  them: the conversation list. The waste is the smaller half. `refresh()` does
  `Object.assign(state, res)`, so a text landing while somebody is in Settings puts the server's
  copy of `state.prefs` back over the switch they just moved. A narrow `inbox` read answers three
  fields and therefore cannot overwrite anything else. The assertion is on that second half,
  because a screenshot cannot see a wasted query: a preference set on the page and not yet
  written survives opening Messages now, and did not before.

- **Money notifications never fired on ox_core.** qb, qbx and ESX all announce their own money
  changes and the phone listens to them; ox_core has no such event, which is what the balance
  sampler exists for, and the sampler shipped switched off. Nine lines of config prose described
  a feature that was disabled on the one framework those nine lines name as needing it.
  `pollSeconds` now understands `'auto'` - the same word `record` beside it already uses - and
  samples only where the framework says nothing for itself. A number is still honoured exactly,
  so `0` means off and an operator who chose an interval keeps it.
- **Switching that sampler on would have notified every transfer twice.** A transfer sent from
  the phone moves the balance too, so the recipient heard about it once from the phone and again
  seconds later from the sampler noticing the phone, unlabelled. The event path recognises the
  phone's own movements by their reason string and the sampler has only a number, so the two
  functions the phone moves money through now count what they moved and the sampler subtracts
  it - hooked at the door rather than at the eight call sites, which the next app to spend money
  could have missed. A movement landing while a balance is in flight re-establishes the baseline
  instead of being guessed at. `tools/test-poll.py` covers all of it, including the double
  notification, which the naive version produces on its second sample.
- **Bank Pro showed nothing at all on ox_core.** The society balance is read from a banking
  script or from esx_addonaccount, and none of those runs on an ox server, so the app was blank
  on the framework whose groups are the thing it exists to show. The balance now comes from the
  table ox keeps it in, the way the Jobs catalogue already reads `ox_groups`. Read only and
  deliberately so: ox's account API is methods on an account instance, methods do not survive
  the export boundary, and reaching them properly would make ox_core a requirement for a
  resource that runs on four frameworks.

- **On ox_core your job read `police` and your rank read `2`.** `ox_groups.label` and
  `ox_group_grades.label` are ox_core's own columns, the Jobs catalogue has read both from the
  start, and the one job a player sees on their own card was the only place that read neither.
  qb shows the job label and the grade name, ESX shows the label and the grade label, and ox
  showed a raw key and a bare number because nothing fetched what ox already has. The tables are
  configuration, so they are read once and cached.
- **On ox_core a character in two groups had a job that changed by itself.** ox has no single
  job, so one group has to be chosen, and the choice was whichever one Lua's `pairs` handed over
  first. Two opens of the same app, nothing having happened between them, two different
  employers - and invisible in testing, because a character in one group is stable and that is
  what anybody tests with. The highest grade wins now, with the name breaking a tie, so the
  answer is the same every time. `tools/test-oxjob.py` runs the pick over sixty shuffles of the
  same two groups and asserts one answer; the old code gives two.
- **`29-map-places.png` was a picture of the Pins tab.** The screenshot before it sets the Maps
  tab and never puts it back, and module state outlives a shot, so the picture named after the
  Places tab has been photographing the wrong one. Each Maps shot sets the tab it needs; the
  order the shots happen to run in is not a fact about the phone.
- **The preview answered nothing for Health and nothing for Plans.** Neither route had an entry,
  so the fallback returned a bare ok: five vitals rings at zero, a medical record with no fields
  filled, and a map with no places at all. Plans is now built from the config's own pins the way
  the server builds them, and Health from a record with a week of steps behind it, so the two
  screens preview as what they are rather than as empty states.

- **Alerts was a store download on a new phone, and deletable** - the exact bug its own catalogue
  comment says was fixed in 1.6.1. The fix was applied to the losing side: `Config.Home` decides
  both questions and says so out loud ("this list WINS over the catalogue's own `required`
  field"), and `alerts` was in neither of its two lists. So a new character had no Alerts icon,
  the banner still fired, and tapping it led to an app that was not installed - and anybody who
  did install it could delete it again from the store page. Fixed in all three places, including
  the server-side floor that survives an operator keeping their own `config.lua`, which is the
  entire reason that table exists. Conditional on the alert system being switched on: an app
  that can neither be removed nor do anything is worse than one somebody deleted.
- **The Garage sent fuel, engine and body condition on every open and no screen ever drew
  them.** The qb and qbx query selects all three by name, the server computes them under a
  comment saying the remote sheet shows them, and the remote sheet showed the plate and the
  controls. The app's own store entry promises live condition and vehicle information. A
  condition group now draws whichever of the three arrived, so a garage script that keeps none
  of them leaves the sheet exactly as it was.
- **Five apps had no store metadata at all** - emergency, Bank Pro, OnlyFruits, Zuber and Taxi.
  Their store page drew no feature list and only their display name was searchable, so the store
  found nothing for `livraison`, `restaurant`, `entreprise` or `société`. OnlyFruits is the one
  shipped app with a price on it, which made the app a player has to DECIDE to buy the one
  telling them least about itself. `tools/check.py` gained a fifteenth check so it cannot drift
  back.

- **Dragging an app made every other icon on the page twitch in lockstep.** Moving a tile
  rewrites the page's markup whenever the insertion point changes, so every icon became a new
  element and its wobble restarted at frame zero - all of them, at the same instant, on every
  seam the finger crossed. A negative animation delay taken from each tile's own index starts it
  partway through its cycle, so a rebuild puts each icon back where it was instead of
  resynchronising the lot.
- **Property's store page promised tenants and remote payment**, and neither exists anywhere in
  the resource. Struck rather than built: a feature list is the one thing a player reads before
  deciding what an app is.

- **Three framework `playerLoaded` handlers were registered as net events**, so any client could
  fire them with `TriggerServerEvent` naming whichever player id it liked. Nothing could be
  falsified - the data written comes from the framework, not the payload - but it was an
  unauthenticated way to drive two queries per call at any rate. The ox line beside them was
  already correct.

### Performance

- **The emoji picker bound a listener to every glyph, and rebound them all on each tab tap.**
  Two hundred and thirty nodes destroyed, recreated and rewired in the middle of typing a
  message, which is where input latency is felt most. One delegated listener on the panel now.
- **The torch re-assert was lit torches TIMES players, every two seconds.** Twenty torches on a
  full server is two and a half thousand ped-and-coordinate reads per tick, for a light. Every
  player's position is read once per tick instead, whatever is alight.
- **A message asked the inventory resource twice per recipient** for an answer the line above
  had already established. On a twenty-member group that was forty cross-resource lookups where
  twenty would do.

- **Moving the mouse over the phone re-styled the whole phone, on every event.** The specular
  highlight read `getBoundingClientRect()` on `#screen` per pointer event - a synchronous forced
  layout, twice while a gesture was in flight - and then wrote two INHERITED custom properties
  onto `#screen`, which invalidates style for the entire subtree so all twenty-five glass rules
  repaint their radial gradient. Dirty the tree in one frame, force a layout read in the next
  that flushes exactly what was dirtied. The box is cached and refreshed where the geometry
  really changes, and the highlight is written in whole percent and only when it moves.
  Measured over a hundred real mouse moves on an open Messages screen: a fast flick went from a
  forced layout per event to **one for the whole sweep**, and a slow drift of forty pixels -
  what a hand actually does - from a write per event to **twelve**.
- **A feed fetched and decoded fifty full-resolution photographs at once.** One helper draws
  every photograph in every list in the phone; it now defers them and decodes off the main
  thread. A photograph taken in game is two thousand pixels wide.
- **Every wheel notch paid an ancestor style-and-layout walk before the page was allowed to
  move.** The listener is non-passive, so the compositor waits for it - and its first act was to
  climb from the event target to the screen calling `getComputedStyle` at every level, then
  return null for almost every event. One `closest()` decides that now without touching layout.
- **The home screen re-measured its grid on every repaint**, up to fourteen forced reflows, from
  eighteen call sites including an incoming message and the SDK's badge op. The answer depends
  on four numbers and is remembered until one of them moves.

- **On ESX and standalone the phone could not save anything, and this is the answer to whether
  it is really framework agnostic.** A citizen id is eight characters on qb and a small integer
  on ox, so `VARCHAR(16)` looked generous. On ESX it is `player.identifier` - `license:` plus
  forty hex, or `charN:` before that - and on standalone it is the bare forty. Forty-eight
  character-id columns across eleven files were sixteen wide. On a server in MySQL's default
  strict mode every insert raised "Data too long"; on one without it the id was cut to sixteen
  on the way in while every read used the full one, so nothing ever matched and messages
  vanished the moment a thread was closed. The phone still opened, because the two tables the
  bridge owns were always sixty-four. Every CREATE is corrected, and an idempotent pass widens
  an existing database at boot - keys widened in place, because dropping a primary key to
  recreate it opens a window with no uniqueness constraint.
- **On ox_core no bank debit could succeed, and the attempt could kill the request.** The branch
  reached `exports.ox_core.RemoveAccountBalance` as a truth test, outside any pcall - and
  FiveM's export proxy raises for a name a resource does not publish rather than answering nil.
  Buying an app, a bank transfer, a taxi fare, a lottery ticket: best case "not enough money"
  with a full account, worst case a sheet that spins for ever.
- **On ox_core a failed BANK credit was paid out as cash items and reported as success.** The
  account branch fell through to `ox_inventory:AddItem` and returned true, so a refunded
  transfer came back as notes, a Bank Pro withdrawal spawned cash, and money moved between two
  pots the server's economy assumes are separate with nothing logging it. A bank credit is the
  account and only the account now; every caller was already written for a refusal.
- **The Garage app reported every vehicle as parked on ox_core and ESX.** It reads `state`, and
  only qb fills that in. ESX's `stored` is a TINYINT, so a car that was OUT arrived as the
  number 0 and the string test on it could never be true; ox's `stored` is a VARCHAR naming the
  garage and NULL when the car is out, so being out arrived as nil and missed every branch.
  Both were read as the OPPOSITE of the truth. Normalised in the bridge, where the framework is
  already known, and ESX's `parking` column is now selected so the garage has a name.
- **Taxi, Zuber, Lottery, Alerts and Repair were a permanent error page on qbx_core.** Each
  reached doc-* through qb-core's shared object by the literal name `qb-core`, so on qbx no core
  was ever found and every request answered `noframework` - while doc mode had already been
  chosen on the doc-* resource being started, so the config provider that works was never asked.
- **On ESX nobody offline had a name.** `Bridge.CharacterName` branched for qb and ox only, so a
  bank transfer confirmation, a statement's counterparty, a police lookup, a repair callout and
  a taxi ride's other party all showed a bare number. The phone's own projection of the ESX
  `users` table was sitting there unread. Standalone still returns nil, which is what the
  original note was protecting: there the projection holds FiveM display names.

- **The phone announced CASH movements, and it has no way of knowing about them.** A phone is a
  banking app: it reads an account, it cannot see what is in somebody's pockets. It buzzed for
  every purchase, every note handed between two players and every coin picked up, and wrote a
  line into the BANK statement about money that never went near a bank.
  `QBCore:Server:OnMoneyChange` fires for both money types, and the handler took the type as an
  argument and never looked at it. ESX had the same hole written out in full, since the account
  ESX calls `money` IS cash. Bank money only now, with `Config.Bank.notify.cash` for a server
  that wants the phone to be a general money HUD. `tools/test-money-notify.py` holds both gates
  under real Lua, in both switch positions.

- **Both round buttons over the full-screen photo viewer were unpressable**, and the close
  button had been since the viewer was written. `#screen` captures the pointer for any press
  starting within fifty-six pixels of the top of the screen, so a control there sees the
  pointerdown and never the pointerup, and no pointerup means no click. The close button sits
  fifty-three pixels down. It went unnoticed because a tap ANYWHERE in that viewer dismisses
  it, so pressing close appeared to work while actually being a tap on the backdrop behind it.
  This is the same root cause as the home indicator's dead tap in 1.6.1, in a second place: a
  tap that begins on a control now reaches that control, wherever on the screen it is.

### Ajouts et correctifs (miroir francais)

- **Sante garde la semaine, et affiche la distance.** La page du magasin promet « Pas et distance »
  et « Tendances » depuis le debut, et l application n avait ni l un ni l autre : le compteur de pas
  etait un seul nombre pour la journee en cours, remis a zero a minuit sans rien conserver, donc il
  n y avait aucune tendance a dessiner et il n y en avait jamais eu ; la distance n etait jamais
  calculee, alors que le client mesure des metres a pied et les divise par une foulee pour produire
  le nombre de pas. Sept journees terminees sont gardees a cote du total du jour et dessinees en
  graphique, avec une moyenne sur les journees terminees seulement, et la distance est calculee avec
  la meme foulee, pour que les deux nombres ne puissent pas se contredire. Un jour ou personne n a
  joue reste vide plutot que classe comme un jour a zero pas.
- **Jusqu a quatre photos sur un post Bleeter ou Snapmatic.** Le compositeur tient une liste au lieu
  d une piece jointe unique : ajouter, retirer, reordonner en retirant, et le bouton Ajouter
  decompte jusqu au plafond au lieu d ignorer en silence une cinquieme. La carte les dessine comme
  le font les applications imitees - une remplit la carte, deux la partagent, trois posent une haute
  a cote de deux empilees, quatre font un carre - et toucher l une d elles ouvre la visionneuse
  plein ecran sur cette image avec les autres en bobine. `image` contient toujours la PREMIERE
  photo, ce qui rend le changement contenu : la grille du profil, la feuille de partage, la rangee
  des stories, le widget d accueil et tous les exports lisent ce seul champ et n ont rien eu a
  apprendre. Les autres vivent dans une colonne `images`, ecrite seulement au-dela d une photo.
  Chaque URL passe le controle d hote pour elle-meme : un hote autorise sur la couverture ne repond
  pas des trois suivantes, et une version qui n aurait verifie que `image` aurait fait des trois
  autres un passage direct autour du controle. `Config.Social.maxImages` est le plafond, le serveur
  tronque plutot que de refuser, et un clip reste un fichier unique.
- **`tools/check-fr.py` : la locale francaise ne peut pas ecrire un mot de deux facons.** Aucun
  dictionnaire, aucun jugement sur le francais : le fichier fait autorite sur lui-meme. Un mot ecrit
  avec un accent dans une chaine et sans dans une autre n est pas un choix de style, l un des deux
  est faux. Les homographes sont listes plutot que devines, parce que le francais a vraiment des
  paires ou les deux orthographes existent et ou seule la phrase tranche - `a` et `à`, `la` et `là`,
  `ou` et `où`, `passe` et `passé` - et une verification qui crierait au loup six cents fois serait
  desactivee, ce qui est la facon dont meurt une verification. Elle porte une seconde liste a cote
  de la premiere, pour la classe que la comparaison ne peut pas voir : un mot que le fichier ecrit
  mal PARTOUT ne laisse aucune contradiction a remarquer. `Telechargement` apparaissait cinq fois et
  jamais une seule avec ses accents, ce qui explique exactement qu il ait survecu aux deux premieres
  passes.
- **La locale francaise reparee en quatre passes.** 206 apostrophes avaient ete remplacees par une
  espace - `Ce service n a pas d application sur ce telephone` est ce que lisait un joueur - parce
  qu une apostrophe dans une chaine Lua a guillemets simples la referme, et qu une partie du fichier
  passait en guillemets doubles pendant que l autre laissait tomber l apostrophe. Et 139 mots
  etaient ecrits des deux facons, 380 fois : `telephone` 41 fois a cote de `téléphone`, `numero` 32
  a cote de `numéro`, `ecran` 10 a cote de `écran`. Deux regles ont evite d inventer du francais au
  lieu de le restaurer : le caractere avant le moignon ne peut etre ni un marqueur ni un chiffre,
  sans quoi `"Reçu %s de %s"` serait devenu `%s'de`, et le mot suivant doit commencer par une
  voyelle ou un h, seul endroit ou le francais elide. Les homographes ont ete lus phrase par phrase
  et non substitues : la regle a ete inversee - tout devient `à` sauf ce qui correspond a une liste
  fermee de formes verbales - et chaque changement a ete imprime et relu avant d etre ecrit, ce qui
  a rattrape treize verbes en passe de devenir des prepositions.
- **Un champ de recherche dans Plans.** C etait la seule longue liste du telephone sans champ :
  Notes en a un, Contacts en a un, le magasin en a un, et Plans dessinait tous les lieux que le
  serveur connait avec des pastilles de categorie pour seul tri. La recherche porte sur tous les
  lieux et non sur la categorie choisie, parce que quelqu un qui tape un nom veut ce nom, et
  s entendre dire qu il n existe pas parce qu on etait sur Garages est une application qui discute.
  Les pastilles s effacent pendant qu une requete tourne au lieu de rester allumees et de contredire
  les resultats, la categorie revient intacte quand le champ est vide, et seule la liste est
  repeinte pour que le champ ne soit jamais detruit par sa propre frappe.
- **Les listes de Rappels servent enfin a quelque chose.** Quatre listes existent - personnelle,
  travail, courses et autre - le choix etait stocke et colorait la coche, et rien nulle part ne
  filtrait ni ne regroupait par elles, sur une application dont la fiche de magasin commence par
  « Listes de rappels ». Une rangee de pastilles sous les onglets en choisit une, avec les memes
  pilules que la feuille d edition et les memes couleurs que les coches. Elle n apparait qu a partir
  du moment ou une deuxieme liste est utilisee, parce qu un filtre a quatre listes sur un telephone
  ou tout est Personnel est quatre boutons qui ne font rien. Les cinq compteurs d onglets sont
  recalcules pour la liste choisie au lieu de decrire autre chose.
- **Reglages > Accessibilite, avec Reduire les animations.** La fiche de magasin nomme une section
  accessibilite depuis longtemps et cette section n existait pas. La feuille de style respecte
  `prefers-reduced-motion` depuis tout aussi longtemps, mais c est un reglage du systeme
  d exploitation du joueur, hors d atteinte depuis FiveM. L interrupteur est la moitie manquante :
  les memes regles, derriere une classe, demandees depuis le telephone. Les applications s ouvrent
  sans zoom, les panneaux apparaissent au lieu de glisser, et les icones ne tremblent plus pendant
  qu on les range.
- **Copier le lien d une image.** Un bouton copier a cote du bouton fermer dans la visionneuse plein
  ecran, et l adresse part dans le presse-papiers. Il est la plutot que dans la Galerie parce que
  toutes les images du telephone passent par cet ecran - un message, un post Bleeter, une story
  Snapmatic, un mail, un profil Hush - donc un seul bouton les couvre toutes et aucune application
  n a rien eu a apprendre. Le bouton Partager de la Galerie propose maintenant AirDrop ou le lien au
  lieu d aller droit a AirDrop. Une image que le telephone n a pas envoyee est un `data:` et non une
  adresse : elle n offre pas de lien et dit pourquoi.
- **`vphone_media_test` et `vphone_ox_test`, deux commandes de console.** La premiere envoie un PNG
  d un pixel valide a l hebergeur configure, avec les en-tetes configures et hors de screencapture,
  et affiche le statut : un envoi rate rapporte `write EPIPE`, soit l hote qui raccroche au milieu
  du corps, sans code ni message, et les trois causes habituelles se ressemblent toutes. 401 ou 403
  designe la cle, 413 la taille, 429 le quota, et aucune reponse du tout designe la cle et rien
  d autre. La seconde demande a ox_core ce qu il publie vraiment : chaque acces ox du bridge est
  dans un pcall qui echoue en refusant, ce qui est le bon comportement et aussi la raison pour
  laquelle un export absent est invisible - un transfert qu on ne peut pas confirmer est refuse, et
  un transfert refuse ressemble exactement a un joueur sans argent. En lecture seule : rien n y
  deplace d argent.
- **`python tools/test-all.py`** lance toutes les verifications de la ressource, dans l ordre qui
  echoue au moins cher : compilations Lua, analyses JS, les verifications statiques et leur
  autotest, les tests unitaires Lua, la construction de la preview, le balayage d accessibilite sur
  les 37 applications, la souris reelle a travers le compositeur, et 52 captures avec leurs
  assertions. `--fast` saute les captures. Il y avait plusieurs facons de tester ce telephone et
  aucune facon unique de les lancer, donc chacune tournait quand quelqu un se souvenait qu elle
  existait. Trois tests unitaires Lua s ajoutent au lot, et une seizieme verification statique : une
  fermeture passee la ou `setNav` attend un mot, ce qui affichait le code source du bouton retour en
  guise de libelle, sur deux lignes de la barre de navigation, et fermait l application quand on le
  pressait, sans que ni l une ni l autre moitie ne leve la moindre erreur.
- **Une alerte de dispatch annoncait a son SUSPECT qu elle avait ete cloturee.** Rapporte sur
  qb-core avec les scripts doc : commettez un delit, et l application 911 annonce que l alerte vous
  concernant est close, comme si vous l aviez signalee vous-meme. `CreateAlert` deduit beaucoup de
  choses de `source`, et un script de dispatch y passe le joueur CONCERNE par l alerte, parce que
  c est la que les secours doivent aller. Deux consequences suivaient du meme champ sans avoir ete
  rapportees : la reponse de la police apparaissait dans les appels recents du delinquant, qui
  pouvait regarder une unite accepter l appel a propos de son propre braquage, et chaque alerte
  levee contre lui comptait dans `maxOpen`, donc quelqu un signale quatre fois ne pouvait plus
  appeler le 911 lui-meme - ce qui transforme un joueur recherche en joueur qui ne peut pas demander
  une ambulance. La fiche du repondant tenait le meme discours sous « Appelant » : elle distingue
  maintenant une ligne Appelant et une ligne Concerne, et un script qui a vraiment un appelant le
  nomme avec `callerSource` ou `callerCid`.
- **Chaque SMS recu rejouait toute la charge de demarrage**, et pouvait defaire un reglage au
  passage. `refresh()` est `v-phone:open` : le catalogue fusionne avec ce que possede le personnage,
  ses preferences, tout son repertoire, toutes ses conversations, les groupes, la liste des fonds
  d ecran, celle des sons, la config des widgets. C est ce qu il faut faire quand un telephone
  s allume, pas a chaque message recu, a chaque message envoye et a chaque ouverture de Messages,
  pour une seule chose entre eux : la liste des conversations. Et le gaspillage est la moitie la
  moins grave, parce que `Object.assign(state, res)` remet la copie du serveur par-dessus
  l interrupteur qu on venait de bouger dans les Reglages. Une lecture `inbox` etroite repond trois
  champs et ne peut donc rien ecraser d autre.
- **ox_core.** Les notifications d argent ne partaient jamais : qb, qbx et ESX annoncent leurs
  propres mouvements et le telephone les ecoute, ox n a pas d evenement equivalent, c est a cela que
  sert l echantillonneur de solde, et il etait livre desactive - neuf lignes de config decrivaient
  une fonctionnalite desactivee sur le seul framework que ces neuf lignes nomment. L allumer aurait
  annonce chaque virement deux fois, donc les deux fonctions par lesquelles le telephone deplace de
  l argent comptent ce qu elles ont deplace et l echantillonneur le soustrait, branche a la porte
  plutot qu aux huit points d appel. Bank Pro n affichait rien du tout, le solde de societe venant
  d un script bancaire ou d esx_addonaccount dont aucun ne tourne sur un serveur ox ; il est lu
  maintenant dans la table ou ox le garde. Le metier se lisait `police` et le grade `2`, alors que
  le catalogue des metiers lit les libelles depuis le debut. Un personnage dans deux groupes changeait
  d employeur tout seul, le choix etant celui que `pairs` rendait en premier : le grade le plus eleve
  gagne maintenant, le nom departageant. Enfin, un debit bancaire ne pouvait pas aboutir et pouvait
  tuer la requete, l export etant atteint comme test de verite hors de tout pcall alors que le proxy
  leve pour un nom qu une ressource ne publie pas ; et un credit bancaire echoue etait verse en
  especes puis annonce comme reussi, donc un virement rembourse revenait en billets.
- **Sur ESX et en standalone le telephone ne pouvait rien enregistrer**, et c est la reponse a la
  question de savoir s il est vraiment agnostique. Un citizen id fait huit caracteres sur qb et un
  petit entier sur ox, donc `VARCHAR(16)` semblait large ; sur ESX c est `license:` suivi de
  quarante hexadecimaux, et en standalone les quarante tout seuls. Quarante-huit colonnes
  d identifiant dans onze fichiers etaient larges de seize : en mode strict chaque insertion levait
  « Data too long », et sans lui l identifiant etait coupe a l ecriture et lu entier, donc rien ne
  correspondait jamais et les messages disparaissaient des qu un fil etait ferme. Le telephone
  s ouvrait quand meme, parce que les deux tables que possede le bridge ont toujours ete a
  soixante-quatre. Chaque CREATE est corrige, et une passe idempotente elargit une base existante au
  demarrage, les cles elargies sur place plutot que supprimees et recreees.
- **Le telephone annoncait les mouvements d ESPECES**, dont il ne peut rien savoir. Un telephone est
  une application bancaire : il lit un compte, il ne voit pas ce qu il y a dans les poches. Il
  vibrait pour chaque achat, chaque billet passe d un joueur a un autre et chaque piece ramassee, et
  ecrivait une ligne dans le RELEVE a propos d argent qui n avait jamais approche une banque.
  `QBCore:Server:OnMoneyChange` se declenche pour les deux types et le gestionnaire prenait le type
  en argument sans jamais le regarder ; ESX avait le meme trou, le compte qu il appelle `money`
  ETANT les especes. Seul l argent en banque maintenant, avec `Config.Bank.notify.cash` pour un
  serveur qui veut faire du telephone un afficheur d argent general.
- **Correctifs.** Alerts etait un telechargement du magasin sur un telephone neuf, et supprimable,
  soit exactement le bug que son propre commentaire dit corrige en 1.6.1 - le correctif avait ete
  applique du cote qui perd. Le Garage envoyait carburant, moteur et carrosserie a chaque ouverture
  et aucun ecran ne les dessinait, alors que sa fiche de magasin promet l etat en direct. Cinq
  applications n avaient aucune fiche de magasin du tout, dont la seule application payante livree.
  Deplacer une application faisait trembler toutes les autres a l unisson, chaque icone redevenant un
  element neuf a chaque changement de point d insertion. La fiche de Property promettait des
  locataires et un paiement a distance qui n existent nulle part, et a ete corrigee par retrait.
  `29-map-places.png` photographiait l onglet Pins, la capture precedente posant un onglet sans le
  remettre. La preview ne repondait rien pour Sante ni pour Plans, donc les deux s affichaient vides.
  Un meme composant de ligne dessinait deux avatars differents selon l ecran, 38 px borde d un cote
  et 34 px plat de l autre. Et l en-tete de la feuille de style interdisait `backdrop-filter`, que la
  feuille utilise dix-sept fois depuis la passe iOS 27 documentee dans le meme fichier : commentaires
  seulement, aucune declaration n a change. Les deux boutons ronds de la visionneuse plein ecran ne
  pouvaient pas etre presses, et le bouton fermer ne l avait jamais pu depuis l ecriture de la
  visionneuse.
- **Performances.** Le selecteur d emoji attachait un ecouteur a chaque glyphe et les rattachait
  tous a chaque changement d onglet, soit deux cent trente noeuds detruits, recrees et recables au
  milieu de la frappe d un message. La reaffirmation des torches allumees coutait torches fois
  joueurs toutes les deux secondes. Un message interrogeait la ressource d inventaire deux fois par
  destinataire pour une reponse deja etablie. Bouger la souris sur le telephone restylait le
  telephone entier a chaque evenement, une mise en page forcee par evenement et deux pendant un
  geste ; mesure sur cent mouvements reels, un balayage rapide est passe d une mise en page forcee
  par evenement a **une pour tout le geste**. Un fil chargeait et decodait cinquante photos pleine
  resolution d un coup. Chaque cran de molette payait une remontee de styles jusqu a l ecran avant
  que la page n ait le droit de bouger. Et l ecran d accueil remesurait sa grille a chaque
  repeinture, jusqu a quatorze mises en page forcees, depuis dix-huit points d appel.
- **Securite :** trois gestionnaires `playerLoaded` de framework etaient enregistres en evenements
  reseau, donc n importe quel client pouvait les declencher en nommant l identifiant de joueur de
  son choix. Rien ne pouvait etre falsifie, les donnees ecrites venant du framework et non de la
  charge, mais c etait une facon non authentifiee de declencher deux requetes par appel a la
  cadence choisie par l appelant.

---

## [1.6.1] - 2026-08-02

### Added

- **Blocking a number.** A blocked number cannot call, cannot add you to a call and cannot text,
  and is told none of it. Reachable from a contact, from holding a conversation in Messages, and
  from Settings > Privacy - which is also the only place to block a number nobody saved.
  Everything in `Config.RequiredContacts` is unblockable, 911 included. A block is stored
  against the CHARACTER as well as the number, so an admin renumber neither breaks it nor turns
  it into a mute on whoever is handed that number next. Four exports: `GetBlocked`, `IsBlocked`,
  `BlockNumber`, `UnblockNumber`. Group messages are deliberately not filtered.

### Fixed (second audit round)

- **The tap on the home indicator did nothing, in the shipped release.** `#screen` captures the
  pointer for any press starting in the bottom thirty-four pixels, so the bar's own pointerup
  never fired, and the gesture handler that did receive it returns early on anything that is not
  a swipe. Only the swipe ever worked, which is why nobody noticed. Found by driving real mouse
  input through the compositor; a synthetic click would have passed the whole time.
- **Content scrolled under the home indicator's invisible hit target.** That target is the
  bottom forty pixels of the screen. On an app with a tab bar the footer covers it; on an app
  without one the body ran to the bottom of the screen, so rows, fields and buttons passed
  through the band and a tap on one went to the home screen. The strip is reserved now, the way
  iOS reserves its safe area, and nothing can enter it at any scroll position.
- **Cancelling "leave without saving?" in Notes disarmed the chevron**, so the next press closed
  the app and took the note with it.
- **Health: after the Record tab the chevron read "Health" and did nothing**, on every other tab,
  for the rest of the visit.
- **Six positions outlived the app they belonged to.** Zuber reopened on a restaurant's menu,
  the Gallery inside an album, Music inside a playlist. Worse: a stale `repairOpenJob` or
  `alertsOpenId` is read by their push handlers as "a detail page is open, do not redraw", so one
  that survived a close silenced live updates for the rest of the session - on the two screens
  whose entire purpose is watching something change.
- **The highlighted tab in Bleeter and Snapmatic was a dead button** on a stranger's profile, on
  Saved and on a hashtag timeline: the tab bar was still the one the root drew, and re-tapping
  your own tab is a deliberate no-op.
- **`Phone.badge()` could not outlive the next refresh**, which on a phone in use is seconds.
- **A restore onto a connected character was silently thrown away.** `ImportPhone` writes
  `vphone_kv` behind a cache that is only dropped on disconnect, so the player kept reading their
  pre-import prefs and the next thing they changed in Settings wrote the stale copy back over the
  row just restored. `Bridge.KvForget` is the fix, and it is on the bridge for anybody else
  writing that table by hand.
- **Four exports were documented wrong**, which is worse than not documenting them: the reader
  writes the call and gets `false`, an empty table, or a delivery to the wrong player, with no
  error to follow. `FindByNumber` answers with a citizen id, not a source. `QbMail` takes two
  arguments, and calling it the documented way now says so in the console. `AdminViewOpen` takes
  two sources. `GetZuberOrders` takes a restaurant id.

### Security

- **A failed media upload could stop the camera working for the rest of the session.** The
  video path called screencapture's export unguarded, and armed its timeout after it: an export
  that throws unwinds past both, so the wrapped `resolve` that gives the upload slot back never
  ran and every later upload answered `busy`, silently. Both paths now arm the guard before the
  call it protects, and both are wrapped. `ph.err_capture` existed as an error code with no
  sentence behind it in either language, so a player would have been shown the raw key.
- **A failed upload now says what usually causes it, in the console, once every five minutes.**
  `write EPIPE` from the host means it closed the connection part way through the upload, which
  is nearly always a rejected API key - and until now the only thing in the log was
  screencapture's own stack trace, which is accurate and silent about which of the three usual
  causes it was.

- **Voicemail `leave` was an unrated number oracle with side effects.** It answered "does anybody
  hold this number", one uncached query per probe, at whatever rate the caller chose - and a
  probe carrying a body also wrote a voicemail row and buzzed the victim's handset, without
  limit. It now has the same three gates `v-phone:lookup` was given for exactly this reason.
- **The city-wide alert cooldown was checked before an await and written after it**, so a burst
  arriving in one tick all passed and all reached a full-server broadcast. Closed with an
  in-flight lock rather than by moving the stamp, because three refusals sit between the two and
  an author must not lose thirty seconds to a typo.

### Changed

- `RunRetention` returns `removed, done`. `done == false` means the sweep outlived its wait and
  the count is what it had removed so far, not a final figure.
- `tools/probe.js` judges a control at its centre rather than its edges, so a row half over the
  fold is no longer reported as unreachable when one flick of the wheel reveals it. Proven still
  to fail against a real cover before the change was trusted.
- `tools/probe-input.js` gained the home indicator band: no control may sit in it at any scroll
  position, and a press on the pill must still go home.
- `tools/check.py` gained a fourteenth check, `zero is true`: `0` is TRUE in Lua, so
  `data.flag and 1 or 0` answers 1 for a zero wherever the page can send a number.

### Fixed (English first)

- **Saving a contact silently unstarred it, and Favourites was empty on every phone.** The
  Favourites tab filters on a column the page never sent, so the server wrote a zero on every
  edit. The field travels now, there is an Add to favourites button in the contact sheet, and
  the server reads the value instead of testing it for truth. `0` is TRUE in Lua, so the
  obvious `data.favourite and 1 or 0` would have starred every contact anybody saved;
  `tools/check.py` has a `zero is true` check that catches the pattern against a numeric field.
- **Wallet threw on any server with no configured licences.** `wireCard()` was called inside
  the empty-list branch and declared after it, so the one path that had only the identity card
  to show raised a ReferenceError and drew the error screen instead.
- **MDT Lookup answered nothing unless v-police was running.** The page read a shape only
  v-police sends; the phone's own lookup answers with the rows that matched. Both are drawn now.
- **Leaving a note discarded everything typed into it, with no prompt.** The chevron went
  straight back to the list.
- **A backup carried the lock-screen passcode.** `ExportPhone` read `vphone_kv` directly, so it
  bypassed the rule `prefsOf` already follows and put the digest in every backup, transfer and
  support dump. A restore still keeps an existing code, because `savePhonePrefs` re-merges it.
- **`WipePhone` did not wipe a connected character, and the data came back.** The rows went;
  the in-memory KV cache did not, and the next prefs write put it straight back.
- **`Phone.storage.setJSON` did not serialise.** An array reached the server as a Lua table and
  came back an object, which broke the flagship example in DEVELOPERS.md. Oversized values are
  refused rather than truncated into invalid JSON.
- **`GetAlerts` is registered twice and the emergency one loses.** `GetEmergencyQueue` is the
  new, unambiguous name for the 911 queue. Neither existing name changes, so nothing that works
  today stops working; API.md now says which is which.
- **The Charging app never showed the battery level**, on an app named after it. The status bar
  and the battery widget were already drawing the same number.
- **Lottery: the chevron on My lines said "Lottery" and closed the app.**
- **The store drew a chevron on a privacy card that does not open.**

### Changed

- **Nine screens stopped rebuilding themselves when one number moved.** A push-driven redraw
  empties `#appbody`, which drops the scroll and replays the entrance animation of the whole
  screen. Now: a lottery draw repaints from the push instead of asking the server once per
  ball; a Settings switch flips in place rather than redrawing its page; the 911 queue inserts
  the alert that arrived with the event; a taxi fare in somebody else's queue no longer
  re-enters the app; the mechanic's queue skips its fifteen-second redraw when nothing moved;
  Notes and the trading board repaint only the list under the search field; and any redraw the
  server asked for puts the reader back where they were.
- **A queued message going out no longer empties the composer.** The outbox push repainted the
  whole conversation, which is exactly what somebody who was in a dead zone is typing into.
- **An incoming public alert no longer destroys the alert composer.**
- **Choosing a wallpaper framing no longer wipes the URL being typed above it.**
- **The app switcher wired six listeners to its strip every time it opened**, and `close()`
  reopens it after a card is flicked away, so one wheel notch eventually scrolled several times
  as far. Bound once now.

### Security

- **`v-phone:music:play` broadcast a page-supplied URL to every client with no host check.**
  `Config.Music.hosts` is enforced on the server. An empty list still means any host, as the
  config documents.
- **A paid app was charged again on every reinstall.** The purchase was recorded on a table
  `grant()` deliberately throws away, so `purchased` never reached the database.
- **`v-phone:brawl:invite` was an unlimited phone-number oracle** that answered with the
  holder's name. Rate limited, and it now requires owning the app.
- **Photo and video uploads had no rate limit and no in-flight guard**, on the operator's CDN
  quota with the operator's key.
- **Hush counted its daily like cap from rows written after three awaits**, so requests issued
  in the same tick all passed the cap the premium pass exists to raise.

### Documentation

- `html/sdk.js`'s own quick start pointed at two URLs that 404.
- DEVELOPERS.md promised a glob `apps/_loader.lua` says was removed on purpose.
- `tools/new-app.ps1` emitted the one meta tag `apps/example/index.html` warns against.
- The `VehicleRemote` comment named two of the four things the export bypasses.

### Correctifs (miroir francais)

- **Blocage de numeros.** Un numero bloque ne peut plus appeler, ni vous ajouter a un appel, ni
  ecrire - et n en est pas informe. Accessible depuis une fiche contact, en maintenant une
  conversation dans Messages, et depuis Reglages > Confidentialite, seul endroit pour bloquer un
  numero jamais enregistre. Tout ce qui est dans Config.RequiredContacts est inblocable, 911
  compris. Un blocage retient le PERSONNAGE en plus du numero, donc un renumerotage admin ne le
  casse pas et ne le transforme pas en sourdine sur quelqu un d autre. Quatre exports :
  GetBlocked, IsBlocked, BlockNumber, UnblockNumber. Les messages de groupe ne sont
  volontairement pas filtres.
- **L appui sur la barre d accueil ne faisait rien**, dans la version publiee. #screen capture le
  pointeur des qu un appui demarre dans les 34 px du bas, donc le pointerup de la barre n
  arrivait jamais, et le gestionnaire qui le recevait ignore tout ce qui n est pas un balayage.
  Seul le balayage fonctionnait, ce qui explique que personne ne l ait vu.
- **Du contenu defilait sous la zone tactile invisible de la barre d accueil**, soit les 40
  derniers pixels de l ecran. Sur une application sans barre d onglets, un appui sur une ligne
  qui passait dans cette bande renvoyait a l ecran d accueil. La bande est reservee maintenant,
  comme iOS reserve sa zone de securite.
- **Annuler « quitter sans enregistrer ? » dans Notes desarmait le chevron** : l appui suivant
  fermait l application et emportait la note.
- **Sante : apres l onglet Dossier, le chevron affichait « Sante » et ne faisait rien**, sur tous
  les autres onglets, pour le reste de la visite.
- **Six positions survivaient a l application qu elles concernaient.** Zuber rouvrait sur le menu
  d un restaurant, la Galerie dans un album, Musique dans une playlist. Pire : un repairOpenJob
  ou un alertsOpenId obsolete est lu comme « une fiche est ouverte, ne pas redessiner », donc les
  mises a jour en direct restaient muettes pour le reste de la session.
- **L onglet surligne de Bleeter et Snapmatic etait un bouton mort** sur un profil, sur
  Enregistres et sur un fil de hashtag.
- **Une restauration sur un personnage connecte etait jetee en silence.** ImportPhone ecrit
  derriere un cache qui n est vide qu a la deconnexion.
- **Quatre exports etaient mal documentes**, ce qui est pire que pas documentes du tout :
  FindByNumber, QbMail, AdminViewOpen, GetZuberOrders.
- **Securite :** la messagerie vocale etait un annuaire de numeros sans limite qui ecrivait une
  ligne et faisait vibrer la victime a chaque essai ; et le delai entre deux alertes municipales
  etait verifie avant un await et ecrit apres, donc une rafale passait entierement.

- **Enregistrer un contact retirait son etoile, et l onglet Favoris etait vide sur tous les
  telephones.** La page n envoyait jamais la colonne, donc le serveur ecrivait un zero a chaque
  modification. Le champ voyage maintenant, un bouton Ajouter aux favoris est dans la fiche, et
  le serveur lit la valeur au lieu de la tester. `0` est VRAI en Lua : l ecriture evidente aurait
  mis en favori tous les contacts enregistres. `tools/check.py` a un controle `zero is true`.
- **Le portefeuille plantait sur tout serveur sans permis configure**, sur le seul chemin qui n
  avait que la carte d identite a montrer.
- **La recherche MDT ne repondait rien sans v-police.** Les deux formes de reponse sont dessinees.
- **Quitter une note jetait tout ce qui venait d etre ecrit**, sans aucune question.
- **Une sauvegarde emportait le code de verrouillage.** `ExportPhone` lisait la table directement
  et contournait la regle que `prefsOf` applique deja. Une restauration conserve un code existant.
- **`WipePhone` n effacait pas un personnage connecte** : le cache memoire survivait et la
  prochaine ecriture des preferences le remettait en base.
- **`Phone.storage.setJSON` ne serialisait pas.** Un tableau revenait en objet.
- **`GetAlerts` est enregistre deux fois.** `GetEmergencyQueue` est le nom sans ambiguite pour la
  file du 911. Aucun nom existant ne change.
- **L application Recharge n affichait jamais le niveau de batterie.**
- **Loterie : le chevron de Mes grilles disait "Loterie" et fermait l application.**
- **Neuf ecrans ne se reconstruisent plus quand un seul chiffre bouge** : un tirage, un
  interrupteur des reglages, la file du 911, une course taxi, la file du garagiste, Notes et le
  marche. Un redessin demande par le serveur remet le lecteur ou il etait.
- **Un message en attente qui part ne vide plus la zone de saisie.**
- **Une alerte publique ne detruit plus le formulaire d alerte en cours d ecriture.**
- **Choisir un cadrage de fond d ecran n efface plus l adresse en train d etre tapee.**
- **Securite :** l URL de la musique est verifiee sur le serveur et non sur la page ; une
  application payante n est plus facturee a chaque reinstallation ; l invitation Fruit Brawl
  n est plus un annuaire de numeros ; les envois photo et video ont une limite ; et le quota de
  likes de Hush ne peut plus etre depasse par deux requetes dans le meme tick.

---

## [1.6.0] - 2026-07-29

### Added (English first)

- **Home screen widgets, twelve of them, arranged from the phone.** The strip above the app grid
  was two fixed tiles; it is now a four-column surface a player fills themselves. Hold anywhere on
  the home screen to arrange it, then use the minus on a tile to remove one, the plus to open the
  gallery, and drag to reorder. Weather, Calendar, Messages, Music, Battery, iFruit Store, Bank,
  Health, Garage, Reminders, Market and Alerts. **Six of them never touch the server** - they are
  drawn from what the phone already holds - and the other six share ONE request, made only when at
  least one of them is on the strip. A phone left as it ships makes no extra request at all.
  `Config.Widgets` turns any of them off, and a widget only ever appears for a player who has its
  app.
- **The Messages widget shows the sender and never the message.** A widget that flattens a text to
  one line puts a private conversation on a screen anybody standing behind the player can read.
  The Bank widget draws four dots until `Settings > Display > Show the bank balance` is turned on,
  and the figure does not leave the server while it is off.
- **An update check in the server console.** `server/update.lua` asks GitHub, twenty seconds after
  the server starts, whether a newer release has been published, and prints one block if so.
  Nothing is downloaded. The version and the repository both come from `fxmanifest.lua`, so a fork
  is checked against its own releases. Console only: telling a player which version the server runs
  tells anybody looking for a known bug exactly which one to look for. `vphone_update` re-runs it
  by hand. Everything GitHub sends is stripped of control characters and colour codes before it is
  printed, because a release title is free text on their side.
- **Hush Premium: a day pass, bought inside the app.** Three likes a day without it, twenty-five
  with, five super likes instead of one, the faces behind "somebody liked you", and undoing a like
  rather than only a pass. 50 dollars for 24 hours, all of it configurable in
  `Config.Social.hush.premium`. The money goes through the bridge, so qb-core, qbx_core, ox_core and
  ESX all work without a branch, and **it fails closed**: a debit that cannot be confirmed grants
  nothing. Buying again while one is running extends it rather than resetting it.
- **A Hush profile that is actually a profile.** The server has stored three photographs, a gender,
  who the profile is seeking and an age range since 1.4.x, and the editor offered a bio and one
  photograph - so the deck's own matching filters could never be filled in by anybody. All of it is
  editable now, plus a job, what you are looking for, up to six interests from a closed set, and a
  conversation starter. A card shows which interests the two of you share, worked out on the server.
- **Six soft tones**, and a renderer that makes every tone softer. Drift, Still and Cascade for
  ringing; Breeze, Hush and Soften for notifications. The change that matters is in the envelope:
  the attack is a raised cosine rather than a ramp, so a note fades in instead of switching on, the
  third harmonic is gone (it is the partial the ear reads as edge), notes decay past their own
  length so they overlap, and there is a small room around them. Notifications now land 3 dB below
  a ringtone and interface sounds 5 dB below that - measured, not asserted.
- **`tools/probe-input.js`** - the phone driven with real mouse input through the browser's own hit
  testing. Every assertion in `make-shots.js` runs *inside* the page, and dispatching an event at an
  element is not the same thing as a player being able to press it: it arrives whatever is drawn on
  top and whatever `pointer-events` says. This is the check that found the widget controls dead.
- **Two new static checks.** `cross-file locals` catches a file calling another file's top-level
  `local` - which compiles, lints, and is nil at runtime inside whatever pcall is nearest. It found
  three real bugs the first time it ran. `shot scripts` refuses a backtick inside a shot script,
  which closes the template literal holding it.

### Fixed

- **`prefsOf`, `requireItem` and `batteryOf` were being called from files that cannot see them.**
  All three are `local` at the top of `server/main.lua` and assigned further down, which reads like
  a global definition and is not. `prefsOf` made every server-backed widget report "unavailable".
  `requireItem` was guarded as `if not requireItem or requireItem(src)` in Music and Reminders -
  always true when the name is nil, so Music never checked that the player was carrying a phone.
  `batteryOf` in the charging offer was guarded the same way and always read 0, so the "a nearly
  full phone is not a customer" skip never skipped anybody. Its comment asserted the name was a
  global. Three named accessors now exist, and the checker refuses the pattern.
- **The widget minus and plus were drawn, were hit, and did nothing.** The strip is a sibling of
  `#pages`, so the app grid read a press on it as a tap on the wallpaper and left arrange mode -
  repainting the badge out of existence before its own click could fire. The flag that fixes it is
  set on the CAPTURE phase, because the badge stops propagation on pointerdown and would otherwise
  never set it.
- **Removing the last widget put the defaults straight back.** An empty Lua table serialises as a
  JSON object rather than an array, so "I removed them all" read as "never arranged these".
- **Dragging an app resized every icon on the page.** `fitGrid` measures and shrinks up to fourteen
  times, and it was re-running on every seam the finger crossed - where the placeholder gap can push
  the last row over and pull it back. The grid does not change while a tile is in the air.
- **The lock screen clock's preview lied about `stack`.** The picker has always drawn its demo in
  two elements so the hours can sit over the minutes; the real clock was one text node, and a text
  node cannot be stacked however the CSS is written. Both are the same markup now. The face picker
  also moved from Privacy to Display, where somebody would look for it.
- **Paying yourself from Bank Pro was an unlimited withdrawal.** Naming your own citizen id as the
  payee moved company money into your own account through the wages path, which has no daily
  ceiling and does not check `allowWithdraw`. The account branch has always refused a self-target;
  this one never did.
- **Any on-duty taxi driver could name themselves the payee for anybody's ride.** An existing
  unsettled pairing now belongs to the driver who made it, and the two of them have to be within
  twenty metres.
- **A finished taxi ride could never be paid for or rated.** `myRide` only returned rides that were
  still live, and a finished one is not - so the moment the driver pressed finish the passenger's
  app forgot it existed. The `due` field the payload has always carried for this case was
  unreachable.
- **AirDrop of a saved map pin always failed.** The preview line concatenates a name and a number,
  and a pin has neither.
- **On ox_core a bank charge came out of the player's pockets** while the matching credit went to
  their bank account - the two arms of the account choice were the same string.
- **Renewed-Banking servers showed every player as carrying no cash**, because that branch returned
  a hardcoded zero. The framework's own figure is read now, through one function both branches
  share.
- **A resource named in `Config.Compat` was lower-cased before it was matched.** Every consumer
  compares against exact-case constants - `Renewed-Banking`, `okokBanking`, `okokGarage` - so an
  operator who followed the config's own instructions got a silently dead integration while the
  resource was plainly running.
- **Two social screens had no staleness guard at all.** `beginView()` returns nothing, and both
  wrote `const epoch = beginView()` - so they captured `undefined` and guarded with the live global
  instead, which makes the test `viewEpoch === viewEpoch`. Tapping two profiles in a row could leave
  the second one's name on a screen showing the first one's, and in a DM thread the send button was
  bound to the wrong person.
- **A location button gained a listener per message received.** Six messages later, tapping it sent
  six waypoint requests.
- **A custom wallpaper URL went into `url()` unguarded**, so a quote or a backslash in the path
  killed the wallpaper with nothing to say why.
- **Three defects in the Hush pass, found the hour it was written.** It debited whoever was
  *holding* the phone rather than its owner, so under a staff phone-view session the staff member
  paid. Two taps in the same second were both charged for one day. And `RaiseAlert`, the export
  other resources use, never invalidated the cache the player-facing path does.

### Ajouts et correctifs (miroir francais)

- **Douze widgets sur l ecran d accueil, organises depuis le telephone.** Maintenez l ecran d
  accueil pour reorganiser, le moins retire une tuile, le plus ouvre la galerie, le glissement
  reordonne. Six d entre eux ne touchent jamais au serveur et les six autres partagent UNE seule
  requete, faite uniquement si l un d eux est present. `Config.Widgets` desactive ce que vous
  voulez. Le widget Messages affiche l expediteur, jamais le message ; le widget Banque affiche
  quatre points tant que vous ne l affichez pas dans les reglages, et le montant ne quitte meme pas
  le serveur.
- **Une verification de mise a jour dans la console serveur.** Vingt secondes apres le demarrage,
  le serveur demande a GitHub si une release plus recente existe et l affiche. Rien n est
  telecharge. Console uniquement. `vphone_update` la relance a la main.
- **Hush Premium : un passe a la journee, achete dans l application.** Trois likes par jour sans,
  vingt-cinq avec, cinq super likes, voir qui vous a aime, et revenir sur un like. 50 dollars pour
  24 heures, configurable. L argent passe par le bridge : qb-core, qbx_core, ox_core et ESX
  fonctionnent, et un debit non confirme n accorde rien.
- **Un profil Hush qui en est vraiment un.** Trois photos, metier, ce que vous cherchez, six
  centres d interet et une question a laquelle repondre. Le serveur calcule ce que vous avez en
  commun avec la personne affichee.
- **Six sonneries douces**, et un rendu plus doux pour toutes les autres : attaque en cosinus
  releve, harmonique dure supprimee, notes qui se chevauchent, et une petite piece autour. Les
  notifications sont 3 dB sous une sonnerie, les sons d interface 5 dB sous cela.
- **Correctifs.** Le moins et le plus des widgets ne faisaient rien ; deplacer une application
  redimensionnait toutes les icones ; l apercu de l horloge empilee mentait ; se payer soi-meme
  depuis Bank Pro etait un retrait sans plafond ; n importe quel chauffeur pouvait se declarer
  payeur de la course d autrui ; une course terminee ne pouvait plus etre payee ni notee ; le
  partage AirDrop d un point de carte echouait toujours ; sur ox_core un debit bancaire sortait des
  poches ; Renewed-Banking affichait tout le monde sans liquide ; une ressource nommee dans
  `Config.Compat` etait mise en minuscules avant d etre comparee ; et deux ecrans sociaux n avaient
  aucune protection contre une reponse en retard.

---

## [1.5.6] - 2026-07-29

### Fixed (English first)

- **Half the emoji keyboard could not be reached.** 1.5.5 grew the picker from four categories to ten and let the tab strip scroll sideways when they did not fit. That reads fine on a touchscreen and is unusable here: this is a NUI page and the player has a MOUSE CURSOR, so a horizontal scroller has no gesture behind it at all - the last categories were simply off the right edge with nothing able to bring them back. The tabs shrink to fit now, all ten of them, on the narrowest phone. **This was verified the wrong way the first time**: "the strip scrolls" was measured and called a success, when the question that mattered was whether a player could click the tenth tab. It is measured per tab now, and each one is confirmed clickable where the cursor would actually land.
- **The same fault, in six more places.** `.seg.scroll` is used for the store's categories, the gallery's albums, the camera's filters and crops, Zuber's tiers and the social trends, and every one of them had the same dead edge - the store's "Work", "On duty", "Entertainment", "Health" and "Essentials" could not be selected. One of them had already been noticed and worked around locally, which is what a bug looks like when it is fixed one instance at a time. Every sideways strip in the phone now answers the two gestures a cursor actually has: the wheel, turned sideways when the strip has no vertical scrolling of its own, and a press-and-drag with a threshold so a tap is still a tap. Added once, so a strip written next month gets it for free.
- **The home indicator's drag zone reached into the emoji tabs.** The panel arms its swipe-to-dismiss on anything pressed in its top sixty pixels, and the tabs were measured at sixty-one - one pixel of clearance, on one phone. It stops where the controls start now, computed rather than guessed.
- **"Developed by vyrriox" was printed twice** in Settings, once as a row and once as a sentence under it. The row stays, which is the attribution the licence asks for; the sentence is gone.

### Added

- **`phone:Call(source, number)` and `phone:EndCall(source)`.** A script can place and end a call. It goes THROUGH the phone's own dialler rather than around it, so every rule a player meets applies: the caller needs a phone and a signal, the other end must be connected and not already on a call, Do Not Disturb is honoured, and anybody standing near the ringing phone hears it. `{ anonymous = true }` withholds the number, `{ video = true }` makes it a video call. Ending a conference removes that one person rather than ending it for everybody.
- **`phone:GetMessages(citizenid, number, limit)`** - what was said in a conversation, oldest first. Reading does **not** mark the thread read: a script asking what was said has not read it on the player's behalf, and quietly clearing somebody's unread badge would be a side effect nobody asked for and nobody could see. Messages that character deleted from their own copy stay hidden, so this is not a way to read past the delete button.
- **A savings account that cannot be read now says why.** Three situations look identical from the app - no savings account, a table that is not there, and a read that failed - and only one of them is normal. The console names which, once, the first time it happens.
- **`tools/probe.js`** - the question no static check can ask: with the phone drawn, could a cursor actually click this? Off the screen, zero-sized, covered by something else, or only arrivable by scrolling a container sideways all count as no. It installs all thirty-three apps first, because the preview boots like a fresh install and twelve are gated - twenty-one of thirty-three is not a sweep. This is the check that would have caught the emoji tabs, and it found the store's categories the first time it ran.

### Ajouts et correctifs (miroir français)

- **La moitié du clavier émoji était inatteignable.** La 1.5.5 a fait passer le sélecteur de quatre catégories à dix et laissait la bande d'onglets défiler latéralement quand elles ne tenaient pas. C'est correct sur un écran tactile et inutilisable ici : c'est une page NUI et le joueur a une SOURIS, donc un défilement horizontal n'a aucun geste derrière lui - les dernières catégories étaient simplement hors du bord droit sans rien pour les ramener. Les onglets se compriment désormais pour tenir, tous les dix, sur le téléphone le plus étroit. **La vérification était fausse la première fois** : j'ai mesuré « la bande défile » et appelé ça une réussite, alors que la question qui comptait était de savoir si un joueur pouvait cliquer le dixième onglet. C'est mesuré onglet par onglet maintenant, et chacun est confirmé cliquable là où le curseur atterrit vraiment.
- **Le même défaut, à six autres endroits.** `.seg.scroll` sert aux catégories du magasin, aux albums de la galerie, aux filtres et cadrages de l'appareil photo, aux paliers Zuber et aux tendances sociales : tous avaient le même bord mort, et « Travail », « En service », « Divertissement », « Santé » et « Essentiels » du magasin étaient inélectionnables. L'un d'eux avait déjà été remarqué et contourné localement, ce à quoi ressemble un bug corrigé un cas à la fois. Toute bande horizontale du téléphone répond maintenant aux deux gestes qu'un curseur possède réellement : la molette, tournée sur le côté quand la bande n'a pas de défilement vertical propre, et un appui-glisser avec un seuil pour qu'une pression reste une pression. Ajouté une fois, donc une bande écrite le mois prochain en hérite.
- **La zone de glissement de la barre d'accueil mordait sur les onglets émoji.** Le panneau arme son balayage de fermeture sur tout ce qu'on presse dans ses soixante premiers pixels, et les onglets étaient mesurés à soixante et un : un pixel de marge, sur un téléphone. Elle s'arrête maintenant là où commencent les commandes, calculé plutôt que deviné.
- **« Developed by vyrriox » était écrit deux fois** dans les Réglages, une fois en rangée et une fois en phrase dessous. La rangée reste, c'est l'attribution que demande la licence ; la phrase est retirée.
- **`phone:Call(source, numero)` et `phone:EndCall(source)`.** Un script peut passer et terminer un appel. Cela passe PAR le composeur du téléphone plutôt qu'à côté, donc toutes les règles que rencontre un joueur s'appliquent : l'appelant a besoin d'un téléphone et de réseau, le destinataire doit être connecté et pas déjà en ligne, Ne pas déranger est respecté, et qui se tient près du téléphone qui sonne l'entend. `{ anonymous = true }` masque le numéro, `{ video = true }` en fait un appel vidéo. Terminer une conférence en retire cette personne plutôt que de la finir pour tout le monde.
- **`phone:GetMessages(citizenid, numero, limite)`** - ce qui a été dit dans une conversation, du plus ancien au plus récent. La lecture ne marque **pas** le fil comme lu : un script qui demande ce qui a été dit ne l'a pas lu à la place du joueur, et effacer sa pastille en silence serait un effet de bord que personne n'a demandé et que personne ne peut voir. Les messages que ce personnage a supprimés de sa propre copie restent masqués : ce n'est pas un moyen de lire au-delà du bouton supprimer.
- **Un compte épargne illisible dit maintenant pourquoi.** Trois situations sont identiques vues de l'application - pas de compte, une table absente, une lecture qui a échoué - et une seule est normale. La console dit laquelle, une fois, la première fois que ça arrive.
- **`tools/probe.js`** - la question qu'aucune vérification statique ne peut poser : le téléphone dessiné, un curseur pourrait-il vraiment cliquer ceci ? Hors écran, taille nulle, recouvert, ou seulement accessible en faisant défiler un conteneur latéralement comptent tous pour non. Il installe d'abord les trente-trois applications, parce que la préview démarre comme une installation neuve et que douze sont conditionnées : vingt et une sur trente-trois n'est pas un balayage. C'est la vérification qui aurait attrapé les onglets émoji, et elle a trouvé les catégories du magasin dès son premier passage.

---

## [1.5.5] - 2026-07-28

### Fixed (English first)

- **A folder said it was not there while it was on the screen.** Every folder action took an INDEX into the home arrangement, and that arrangement is re-derived from scratch on each call: it drops folders whose apps are all uninstalled, de-duplicates ids and normalises page breaks. So a position captured when the tile was drawn could name something else - or nothing - by the time a finger came off it, and the sheet then answered "that folder is no longer there" about a folder plainly in front of the player. The code's own comment admitted the index had already been got wrong in three separate places for the same reason, which is the sign that the index was the problem and not any of the three. A folder now carries its identity on the tile and every action resolves by that first, falling back to the position only when two folders are genuinely identical and nothing else can tell them apart. Reproduced with a deliberately stale grid, where the old path picked the wrong item and the new one opens the right folder.
- **Deleting a conversation left the contact in the list.** Clearing a thread hides every message in it, and the thread VIEW honoured that while the LIST did not: opening the conversation showed nothing while the Messages list went on naming the person and quoting the last thing they said. Both readers of that table now agree about what is in it. The unread count was the same omission, so a deleted message could still colour a badge for a conversation nobody could open, and `UnreadCount` - which a HUD outside the phone reads - has been closed the same way so the two cannot contradict each other.
- **Nobody standing nearby heard a message arrive** ([#6](https://github.com/laforetbrut/v-phone-fivem/issues/6)). A ringing phone was a sound in the room; a phone receiving a text was not, so standing next to somebody whose phone buzzed gave nothing away - which is the reporter's own reproduction, a message rather than a call. It makes one tone now, heard by whoever is close enough, silent for a phone on Do Not Disturb or with its ring turned down, and off with one switch. Unlike the ring it does not loop, so there is nothing that can outlive it. `phonedebug ringout` plays both sounds on your own ped, because "nobody hears anything" has two very different causes and guessing between them is what made this take three versions.
- **A picture you SENT arrived framed in green.** The rule that clears the bubble behind a picture and the rule that paints a sent bubble weigh exactly the same, and the second is written further down the file, so at equal specificity it won: a sent photograph kept the tint behind its four pixels of padding. The same photograph RECEIVED drew correctly, because that rule happens to sit above the one meant to override it - which is what made this look like a picture bug rather than a stylesheet ordering one. Both are named explicitly now, so it holds wherever either rule moves to. A picture with a CAPTION deliberately keeps its bubble: the caption is coloured for the tint behind it, and clearing that background left white words on the app's own background.
- **The bank announced `shop-sell` while the bank statement called the same movement "Vente produits".** The framework passes on whatever the resource that moved the money wrote, and plenty of them write an identifier: one movement was being described twice, in two registers, one of them not a language. Around forty of the codes qb-core and ESX servers actually see are translated now, `Config.Bank.reasonLabels` covers the ones only your own scripts use, and anything still unrecognised is tidied into words rather than printed raw - `car_wash` reads "Car wash". A reason that is already a sentence is somebody's own note and is passed through untouched, which is the rule that keeps "Vente produits (SA International)" intact. Resolved on the way OUT of the table as well, so today's map improves statements written yesterday.

- **A phone in a pocket never made a sound** ([#7](https://github.com/laforetbrut/v-phone-fivem/issues/7)). The only thing in the page that plays a notification is the banner, and the banner is only reached while the phone is OPEN. A closed phone was told to file the card and lift the handset, and both of those are silent - so the alert tone worked when you happened to be looking at the screen and never when the phone was away, which is not "closed phones are quiet", it is "the ringtone works sometimes". It sounds now, from the archive rather than the peek, so turning off the handset animation does not take the sound with it.
- **The ringtone restarted on every repaint.** The call screen asks for the ring whenever the call is inbound, and it is redrawn on every push the server makes about that call - the roster, the signal, the state, the timer. Asking for the ring tore it down and started it again, so a player's own MP3 never got past its first second and the built-in reset its interval before it could come round. The ring is asked for by description now and started only if that description changed: ten requests in a row play one ringtone.
- **A ringing phone could ring past the end of everything.** Every path that starts the ring stops it and every one has been checked, but "the ringtone will not stop" follows a player until they reconnect, so there is a check every two seconds as well: ringing with no call to ring for is over, whatever the reason, including one nobody has found yet. The game-side ring is also released when the resource stops - `Remote_Ring` loops until something stops it, and a restart was not something, which on a live server is the common case rather than the rare one.
- **A contact's name printed through the back button.** The small title is centred across the whole bar, which is right, and it was kept clear of "< Messages" by a fixed inset on one and a fixed width on the other. Two numbers chosen separately do not add up: measured in the real page, the back label ended at 110px and "James Thompson" began at 107. It measures now instead of guessing, and when a name genuinely cannot share the bar the back LABEL goes and the chevron stays - the chevron is the control, the word beside it is a courtesy.
- **A balance that had stopped being true.** The bank read it when the app opened and never again, so money taken by a shop or paid by a job left the old number on screen for as long as the player stayed there. Reported as "it takes ages to appear", which is what a screen that never refreshes looks like from outside. Both bank apps redraw when money moves - and the redraw sits ABOVE the notification settings on purpose, because announcing a movement and updating a screen are different questions: notifications for outgoing money are off by default, so a PURCHASE, the exact case reported, would have returned before a refresh placed with the notification code ever ran.

### Added

- **Leave a group.** There was no way out of one: a player added to a conversation they wanted no part of could delete the messages and watch the thread come back with the next one. The messages stay with the people still in it - a leaver is not entitled to take that with them - and a group nobody is left in is deleted.
- **A different sound for each app.** One tone for everything means a phone that tells you something happened and nothing about what. Money, a message, a dispatch, a social notification and a delivery are distinguishable from a pocket now without being looked at. An app with no sound of its own falls back to your alert tone, so a drop-in app is never silent, and a custom sound file still overrides all of it.
- **The savings account is read from doc-banking properly.** The first attempt guessed at export names; doc-banking publishes none for savings, and the balance reaches its own interface through an internal callback. Checked against the shipped resource and read from its table instead - a read, never a write, which is why the phone shows the figure and offers no way to move it.
- **The reason codes this server actually writes**, taken from the doc-* resources rather than guessed: the taxi's deposits and tips, the restaurant's orders and refunds, the lottery's tickets and wins, and second-hand vehicles.
- **`tools/check.py`** - the five failures that need no game and that nothing else would notice, because none of them is an error: a `post()` with no handler (the screen waits for ever), a locale key that does not exist (the key prints at the player), a class with no rule (an element drawn with no styling), a tone name that resolves nowhere (a notification answers with the call ringtone), and a query whose parameters do not match its placeholders (the wrong value bound into the wrong column). Every check carries a `--selftest` that proves it can still fail, because a checker nobody has watched fail is a checker nobody knows the shape of - and one that cries wolf is worse than none. It found a missing handler in this release's own new code before it shipped.
- **The emoji keyboard is a keyboard.** 1,079 emoji across nine categories instead of 179 across four, and Recent works: it was a plain variable, so it was correct for exactly as long as the page lived and empty again after every restart, reconnect and rejoin - which on a live server is most of the time. Recents are kept on the device now, the panel opens on them once there is anything there, and picking one moves it to the front under your finger.
- **Bank Pro shows where the money is coming from.** A deposit spends the boss's own bank account and a withdrawal spends the company's, and the figure was in the other app in both cases, so answering "can I afford this" meant leaving, looking and coming back. Both are on the sheet now, and payroll and transfers show the company balance they will actually spend. The server already sent both numbers; nothing new is trusted, and the balance is still re-checked when the button is pressed.
- **A savings account, when your banking script keeps one.** Read only, on purpose: the phone draws the figure and offers no way to move it, because moving money it cannot verify moved is how a balance and an ATM start disagreeing. Detected at runtime like every other optional integration, and a server whose script names it something else wires it in one line with `Config.Compat.hooks.savings`. No such account means no row at all rather than a confident zero.
- **`exports['v-phone']:SendSMS(who, name, text)`** - text a player from a name rather than from a number, for a dispatch, a shop or an illegal job handing out work. `who` is whichever identifier your script happens to hold: a source id, a phone number or a citizen id, all three work. `SendServiceMessage` is the same call under its older name, and **it now actually delivers**: it used to write the row and stop, so the message existed in the table and appeared only on the app's next cold open. The live thread, the badge, the tone, the buzz and the sound the room hears all happen because it goes through the same path a real message does.

### Ajouts et correctifs (miroir français)

- **Un téléphone dans la poche ne faisait aucun bruit** ([#7](https://github.com/laforetbrut/v-phone-fivem/issues/7)). La seule chose qui joue une notification dans la page est la bannière, et la bannière n'est atteinte que téléphone OUVERT. À un téléphone fermé on demandait de classer la carte et de sortir le combiné, deux gestes muets : la tonalité marchait quand on regardait l'écran et jamais quand le téléphone était rangé, ce qui n'est pas « un téléphone fermé est silencieux » mais « la sonnerie marche parfois ». Elle sonne désormais, depuis l'archive et non depuis le lever du combiné, pour que désactiver l'animation n'emporte pas le son avec elle.
- **La sonnerie redémarrait à chaque redessin.** L'écran d'appel demande la sonnerie dès que l'appel est entrant, et il est redessiné à chaque information que le serveur envoie sur cet appel : la liste, le signal, l'état, le minuteur. Demander la sonnerie la détruisait et la relançait : un MP3 personnel ne dépassait jamais sa première seconde et l'intégrée remettait son intervalle à zéro avant qu'il ne revienne. La sonnerie est maintenant demandée par description et lancée seulement si cette description a changé : dix demandes de suite jouent une sonnerie.
- **Une sonnerie pouvait survivre à tout.** Chaque chemin qui la lance l'arrête et tous ont été vérifiés, mais « la sonnerie ne s'arrête plus » poursuit un joueur jusqu'à sa reconnexion : il y a donc aussi une vérification toutes les deux secondes, et sonner sans appel à annoncer est terminé quelle qu'en soit la raison, y compris une que personne n'a encore trouvée. Le son côté jeu est aussi libéré à l'arrêt de la ressource : `Remote_Ring` boucle jusqu'à ce qu'on l'arrête, et un redémarrage ne l'arrêtait pas, ce qui sur un serveur vivant est le cas courant et non le cas rare.
- **Le nom d'un contact s'imprimait par-dessus le bouton retour.** Le petit titre est centré sur toute la barre, ce qui est juste, et il était tenu à l'écart de « < Messages » par une marge fixe d'un côté et une largeur fixe de l'autre. Deux nombres choisis séparément ne s'additionnent pas : mesuré dans la vraie page, le libellé retour finissait à 110 px et « James Thompson » commençait à 107. Cela se mesure maintenant au lieu de se deviner, et quand un nom ne peut vraiment pas partager la barre, c'est le LIBELLÉ retour qui part et le chevron qui reste : le chevron est la commande, le mot à côté est une politesse.
- **Un solde qui avait cessé d'être vrai.** La banque le lisait à l'ouverture de l'application et plus jamais : l'argent pris par une boutique ou versé par un job laissait l'ancien chiffre à l'écran tant que le joueur y restait. Rapporté comme « ça met du temps à s'afficher », ce à quoi ressemble de l'extérieur un écran qui ne se rafraîchit pas. Les deux applications bancaires se redessinent quand l'argent bouge, et ce rafraîchissement est placé AU-DESSUS des réglages de notification volontairement : annoncer un mouvement et mettre un écran à jour sont deux questions différentes, les notifications d'argent sortant sont désactivées par défaut, donc un ACHAT - le cas exact rapporté - serait sorti de la fonction avant qu'un rafraîchissement placé avec le code de notification ne s'exécute.
- **Quitter un groupe.** Il n'y avait aucune sortie : un joueur ajouté à une conversation dont il ne voulait pas pouvait supprimer les messages et voir le fil revenir au message suivant. Les messages restent avec ceux qui y sont encore - qui part n'a pas le droit de les emporter - et un groupe que plus personne n'occupe est supprimé.
- **Un son différent par application.** Une seule tonalité pour tout, c'est un téléphone qui dit que quelque chose est arrivé et rien sur quoi. L'argent, un message, un dispatch, une notification sociale et une livraison se distinguent maintenant depuis la poche sans regarder. Une application sans son propre retombe sur votre tonalité d'alerte, donc une application tierce n'est jamais muette, et un fichier son personnalisé continue de tout supplanter.
- **Le compte épargne est lu correctement depuis doc-banking.** La première tentative devinait des noms d'export ; doc-banking n'en publie aucun pour l'épargne, et le solde n'atteint sa propre interface que par un callback interne. Vérifié sur la ressource livrée et lu depuis sa table : une lecture, jamais une écriture, ce qui explique que le téléphone affiche le montant sans offrir de le déplacer.
- **Les motifs que ce serveur écrit vraiment**, relevés dans les ressources doc-* plutôt que devinés : cautions et pourboires du taxi, commandes et remboursements du restaurant, tickets et gains de la loterie, et les véhicules d'occasion.
- **`tools/check.py`** - les cinq pannes qui ne demandent pas de jeu et que rien d'autre ne remarquerait, parce qu'aucune n'est une erreur : un `post()` sans gestionnaire (l'écran attend indéfiniment), une clé de locale inexistante (la clé s'affiche au joueur), une classe sans règle (un élément dessiné sans aucun style), un nom de tonalité qui ne résout nulle part (une notification répond avec la sonnerie d'appel), et une requête dont les paramètres ne correspondent pas à ses marqueurs (la mauvaise valeur dans la mauvaise colonne). Chaque vérification a un `--selftest` qui prouve qu'elle sait encore échouer, parce qu'un vérificateur que personne n'a vu échouer est un vérificateur dont personne ne connaît la forme, et qu'un vérificateur qui crie au loup est pire que pas de vérificateur. Il a trouvé un gestionnaire manquant dans le code neuf de cette version avant qu'il ne sorte.
- **Un dossier disait ne pas exister alors qu'il était à l'écran.** Chaque action sur un dossier prenait un INDEX dans la disposition de l'accueil, et cette disposition est reconstruite à chaque appel : elle retire les dossiers dont toutes les applications sont désinstallées, dédoublonne les identifiants et normalise les sauts de page. Une position relevée au moment où la tuile a été dessinée pouvait donc désigner autre chose - ou rien - quand le doigt se levait, et la feuille répondait « ce dossier n'existe plus » à propos d'un dossier visible. Le commentaire du code reconnaissait déjà s'être trompé d'index dans trois endroits distincts pour la même raison, ce qui désigne l'index comme le problème plutôt qu'aucun des trois. Un dossier porte maintenant son identité sur la tuile et chaque action la résout en premier, ne retombant sur la position que si deux dossiers sont réellement identiques et que rien d'autre ne peut les distinguer. Reproduit avec une grille volontairement désynchronisée, où l'ancien chemin prenait le mauvais élément et le nouveau ouvre le bon dossier.
- **Supprimer une conversation laissait le contact dans la liste.** Effacer un fil masque tous ses messages, et la VUE du fil le respectait quand la LISTE ne le faisait pas : la conversation s'ouvrait vide pendant que la liste continuait de nommer la personne et de citer sa dernière phrase. Les deux lecteurs de cette table s'accordent désormais sur son contenu. Le compteur de non-lus avait le même oubli, donc un message supprimé pouvait encore colorer une pastille pour une conversation impossible à ouvrir ; `UnreadCount`, que lit un HUD hors du téléphone, est fermé de la même façon pour que les deux ne se contredisent pas.
- **Personne autour n'entendait arriver un message** ([#6](https://github.com/laforetbrut/v-phone-fivem/issues/6)). Un téléphone qui sonne était un son dans la pièce ; un téléphone qui reçoit un SMS ne l'était pas, donc se tenir à côté de quelqu'un dont le téléphone vibre ne trahissait rien - c'est exactement la reproduction du rapporteur, un message et non un appel. Il produit maintenant une tonalité, entendue par qui est assez près, muette pour un téléphone en Ne pas déranger ou dont la sonnerie est coupée, et désactivable d'un interrupteur. Contrairement à la sonnerie elle ne boucle pas : rien ne peut lui survivre. `phonedebug ringout` joue les deux sons sur votre propre personnage, parce que « on n'entend rien » a deux causes très différentes et que deviner entre elles est ce qui a fait durer ça trois versions.
- **Une photo ENVOYÉE arrivait encadrée de vert.** La règle qui efface la bulle derrière une image et celle qui peint une bulle envoyée pèsent exactement le même poids, et la seconde est écrite plus bas dans le fichier : à spécificité égale, elle gagnait, et une photo envoyée gardait la teinte derrière ses quatre pixels de marge. La même photo REÇUE s'affichait correctement, parce que sa règle se trouve au-dessus de celle censée l'écraser - ce qui faisait passer ça pour un bug d'image plutôt que d'ordre de feuille de style. Les deux sont nommées explicitement, ce qui tient où que l'une ou l'autre soit déplacée. Une photo avec LÉGENDE garde volontairement sa bulle : la légende est colorée pour la teinte derrière elle, et retirer ce fond laissait du texte blanc sur le fond de l'application.
- **La banque annonçait `shop-sell` là où le relevé appelait le même mouvement « Vente produits ».** Le framework transmet ce qu'a écrit la ressource qui a déplacé l'argent, et beaucoup écrivent un identifiant : un même mouvement était décrit deux fois, dans deux registres, dont l'un n'est pas une langue. Une quarantaine des codes que rencontrent réellement les serveurs qb-core et ESX sont traduits, `Config.Bank.reasonLabels` couvre ceux que seuls vos scripts utilisent, et ce qui reste inconnu est mis en mots plutôt qu'affiché tel quel : `car_wash` se lit « Car wash ». Un motif qui est déjà une phrase est la note de quelqu'un et passe intact, règle qui préserve « Vente produits (SA International) ». Résolu à la SORTIE de la table aussi, donc la table d'aujourd'hui améliore les relevés écrits hier.
- **Le clavier émoji est un clavier.** 1 079 émojis en neuf catégories au lieu de 179 en quatre, et les récents fonctionnent : c'était une simple variable, donc juste tant que la page vivait et vide de nouveau après chaque redémarrage, reconnexion et retour en jeu - c'est-à-dire la plupart du temps sur un serveur vivant. Les récents sont gardés sur l'appareil, le panneau s'ouvre dessus dès qu'il y en a, et choisir un émoji le remonte en tête sous le doigt.
- **Bank Pro montre d'où vient l'argent.** Un dépôt dépense le compte du patron et un retrait celui de la société, et le chiffre était dans l'autre application dans les deux cas : répondre à « est-ce que je peux » obligeait à sortir, regarder et revenir. Les deux sont sur la feuille, et la paie comme les virements affichent le solde de la société qu'ils vont dépenser. Le serveur envoyait déjà les deux nombres ; rien de nouveau n'est cru sur parole, et le solde est toujours revérifié au moment du bouton.
- **Un compte épargne, si votre script bancaire en tient un.** En lecture seule, volontairement : le téléphone affiche le montant et n'offre aucun moyen de le déplacer, parce que déplacer de l'argent sans pouvoir vérifier le mouvement est ainsi qu'un solde et un distributeur se mettent à diverger. Détecté à l'exécution comme toute intégration optionnelle, et un serveur dont le script le nomme autrement le branche en une ligne avec `Config.Compat.hooks.savings`. Pas de compte, pas de ligne du tout, plutôt qu'un zéro affirmé.
- **`exports['v-phone']:SendSMS(qui, nom, texte)`** - écrire à un joueur depuis un nom plutôt qu'un numéro, pour un dispatch, une boutique ou un job illégal qui distribue du travail. `qui` est l'identifiant que votre script a sous la main : identifiant de source, numéro de téléphone ou citizen id, les trois marchent. `SendServiceMessage` est le même appel sous son ancien nom, et **il délivre enfin** : il écrivait la ligne et s'arrêtait là, donc le message existait en base et n'apparaissait qu'à la prochaine ouverture à froid de l'application. Le fil en direct, la pastille, la tonalité, la vibration et le son que la pièce entend arrivent tous parce qu'il passe par le chemin d'un vrai message.

---

## [1.5.4] - 2026-07-28

### Fixed (English first)

- **The passcode and Face ID cleared themselves, and there were two separate reasons.** The first is why it happened *often*: `prefsOf` is a VIEW of the stored record - it applies defaults, clamps values, and leaves out the passcode digest unless it is explicitly asked for - and the app-store install path read that view and wrote it straight back over the record. The digest went with it, and the next read computes "is security on" from the digest being non-empty, so the code and the Face ID both vanished. It happened on every install and every removal. The second is why it happened *at every reboot*: the write was fired and not waited on, and an un-awaited query dies in the queue when the process tears down. Both are closed. There is now one function that writes that record, it merges the stored digest back in whatever the caller hands it, and it waits for the row to land.
- **Everything else a player would notice losing is waited on too**: the health record, Zuber favourites and the charging preferences. The step counter is deliberately left as it was - it runs on a timer while somebody walks, and losing a few paces to a restart is not something anybody can notice, which is the whole test for which of the two writes to use.
- **A ringing phone nearby could ring for ever.** `Remote_Ring` LOOPS: it plays until `StopSound` is called on its id. 1.5.2 moved that stop from the ringing loop onto a fixed timer, so the sound was no longer tied to the loop at all - clearing the ring left whatever was playing to a timer, and any id whose timer had already fired while the loop went round was simply lost. A looping sound with a lost id rings until the player reconnects, which is the endless tone the caller standing next to the phone was hearing. **This was introduced in 1.5.2 by the change that made the sound configurable.** The id is held per player now, one at a time, stopped when the loop ends however it ends, and stopped at once by the event that says the ringing is over rather than at the loop's next turn.
- **A contact's photograph appeared in one place.** It was stored, sent to the page, and drawn on the contact card - and every other list of people asked the kit for an avatar, which only knew how to draw an initial. Row avatars can be a picture now, and the contact book, the favourites, the conversation list and the call screen all use it. A conference keeps its headcount, having no single face to show, and anybody without a photograph keeps their initial.
- **The social DM bar sat on the bezel.** It had 4px at the sides and 2px at the foot while every other composer in the phone has 12 and 26, so the field ran into the left edge, the send button sat under the rounded corner, and nothing cleared the home indicator.

### Ajouts et correctifs (miroir français)

- **Le code et le Face ID s'effaçaient, et pour deux raisons distinctes.** La première explique le « souvent » : `prefsOf` est une VUE de l'enregistrement - elle applique des valeurs par défaut, borne les nombres, et laisse de côté l'empreinte du code sauf si on la demande explicitement - et le chemin d'installation de la boutique lisait cette vue puis la réécrivait telle quelle par-dessus l'enregistrement. L'empreinte partait avec, et la lecture suivante déduit « la sécurité est active » du fait que l'empreinte n'est pas vide : le code et le Face ID disparaissaient tous les deux. Cela arrivait à chaque installation et à chaque suppression. La seconde explique le « à chaque redémarrage » : l'écriture était lancée sans être attendue, et une requête non attendue meurt dans la file quand le processus s'arrête. Les deux sont fermées. Une seule fonction écrit désormais cet enregistrement, elle réinjecte l'empreinte stockée quoi que lui passe l'appelant, et elle attend que la ligne soit écrite.
- **Tout ce dont la perte se remarquerait est attendu aussi** : le dossier médical, les favoris Zuber et les préférences de recharge. Le compteur de pas reste volontairement comme il était - il tourne sur une minuterie pendant qu'on marche, et perdre quelques pas à un redémarrage n'est pas perceptible, ce qui est exactement le critère pour choisir entre les deux écritures.
- **Un téléphone qui sonne à côté pouvait sonner indéfiniment.** `Remote_Ring` est une BOUCLE : il joue jusqu'à ce que `StopSound` soit appelé sur son identifiant. La 1.5.2 a déplacé cet arrêt de la boucle de sonnerie vers une minuterie fixe : le son n'était plus lié à la boucle du tout - arrêter la sonnerie laissait ce qui jouait à une minuterie, et tout identifiant dont la minuterie avait déjà expiré pendant que la boucle continuait était simplement perdu. Un son en boucle dont l'identifiant est perdu sonne jusqu'à la reconnexion du joueur : c'est la tonalité sans fin qu'entendait l'appelant debout à côté du téléphone. **Introduit en 1.5.2 par le changement qui a rendu le son configurable.** L'identifiant est désormais gardé par joueur, un seul à la fois, arrêté quand la boucle se termine quelle qu'en soit la raison, et arrêté immédiatement par l'événement qui dit que la sonnerie est finie plutôt qu'au tour suivant de la boucle.
- **La photo d'un contact n'apparaissait qu'à un seul endroit.** Elle était stockée, envoyée à la page et dessinée sur la fiche du contact - et toutes les autres listes de personnes demandaient un avatar au kit, qui ne savait dessiner qu'une initiale. Un avatar de ligne peut maintenant être une image, et le répertoire, les favoris, la liste des conversations et l'écran d'appel l'utilisent tous. Une conférence garde son décompte, n'ayant pas un visage unique à montrer, et qui n'a pas de photo garde son initiale.
- **La barre de message des réseaux sociaux était collée au bord.** Elle avait 4 px sur les côtés et 2 px en bas là où tous les autres composeurs du téléphone ont 12 et 26 : le champ butait sur le bord gauche, le bouton d'envoi passait sous le coin arrondi, et rien ne dégageait la barre d'accueil.

---

## [1.5.3] - 2026-07-28

### Fixed (English first)

- **Every social account was created with the verified badge.** The word does two jobs and the sign-up used the wrong one: registering VERIFIES YOUR NUMBER - the code texted to the phone, which is the gate on reaching the last step at all - while the `verified` COLUMN is the blue tick, granted by `/phoneadmin verify @handle` and by nothing else. The INSERT wrote a literal `1` into the column of the second, so every account on Bleeter and Snapmatic came out ticked, which is the same as no tick: telling accounts apart is the only thing it is for. New accounts are created plain. **Accounts already made keep the badge** - that is somebody else's database and somebody else's decision, so an update does not touch it. `/phoneadmin unverifyall` takes it off every account, or off one app with `unverifyall bleeter`.
- **An unread bubble survived reading the messages** ([#5](https://github.com/laforetbrut/v-phone-fivem/issues/5)). Opening a conversation clears its count and the server marks the rows seen, and the icon went on showing the number it was drawn with - the home screen is only rendered when the phone opens, and closing an app does not repaint it. The counts are now repainted in place, which is cheaper than a full redraw and does not throw away the arrange state. **The dock as well as the pages**: Messages, Phone and Contacts are the three apps that carry a count and all three ship in the dock, so the first version of this reached every tile except the ones it was for - found by watching the badge not move in the real page.
- **The torch was invisible to everybody else** ([#3](https://github.com/laforetbrut/v-phone-fivem/issues/3)). `DrawLightWithRange` is a draw call: it exists for one frame on one machine, so a torch nobody relayed was a torch only its owner could see. The state now travels the same way the ring heard by the room does - the client that owns the phone says what it is doing and the server decides who is close enough to be told. What is sent is the effective state rather than the switch, so putting the handset away puts the light out for everybody; it is sent only when it changes, because a phone out in the dark would otherwise be an event every frame; and a tick re-sends the torches already lit, because a state sent only on change is a state you miss by walking up late.

### Added

- **See who is in a message group** ([#4](https://github.com/laforetbrut/v-phone-fivem/issues/4)). Tap the group's name, or the button in the corner. Each row is drawn the way every other list of people in this phone is drawn - a saved contact's name, or the masked number if they are not in your contacts - and the person who created the group is marked. **Only a member may ask**: the check is the same one the server makes before it will deliver a message to a group, because being in it is what entitles you to know who else is. Without that, guessing an id would read the membership of any group on the server. Numbers travel and citizen ids do not, so nothing is disclosed that being in the group had not already disclosed.
- `/phoneadmin unverifyall [bleeter|snap]`, and `exports['v-phone']:ClearVerified(app)` behind it.

### Ajouts et correctifs (miroir français)

- **Chaque compte social était créé avec le badge vérifié.** Le mot fait deux métiers et l'inscription a utilisé le mauvais : s'inscrire VÉRIFIE VOTRE NUMÉRO - le code envoyé par SMS, qui conditionne l'accès à la dernière étape - tandis que la COLONNE `verified` est la pastille bleue, accordée par `/phoneadmin verify @handle` et par rien d'autre. L'INSERT écrivait un `1` en dur dans la colonne du second : tous les comptes Bleeter et Snapmatic sortaient certifiés, ce qui revient à aucune certification, puisque distinguer les comptes est sa seule raison d'être. Les nouveaux comptes sont créés sans badge. **Les comptes déjà créés le gardent** - c'est la base de données de quelqu'un d'autre et sa décision, donc une mise à jour n'y touche pas. `/phoneadmin unverifyall` le retire de tous les comptes, ou d'une seule application avec `unverifyall bleeter`.
- **Une pastille de non-lus survivait à la lecture** ([#5](https://github.com/laforetbrut/v-phone-fivem/issues/5)). Ouvrir une conversation remet son compteur à zéro et le serveur marque les lignes comme lues, mais l'icône continuait d'afficher le nombre avec lequel elle avait été dessinée : l'écran d'accueil n'est rendu qu'à l'ouverture du téléphone, et fermer une application ne le repeint pas. Les compteurs sont désormais repeints sur place, ce qui coûte moins qu'un redessin complet et ne jette pas l'état du mode réorganisation. **Le dock autant que les pages** : Messages, Téléphone et Contacts sont les trois applications qui portent un compteur et les trois sont dans le dock, donc la première version atteignait toutes les tuiles sauf celles qui comptaient - vu en regardant la pastille ne pas bouger dans la vraie page.
- **La lampe torche était invisible aux autres** ([#3](https://github.com/laforetbrut/v-phone-fivem/issues/3)). `DrawLightWithRange` est un appel de dessin : il existe une image sur une machine, donc une torche non relayée n'est visible que de son propriétaire. L'état circule maintenant comme la sonnerie entendue par la pièce - le client qui possède le téléphone dit ce qu'il fait, le serveur décide qui est assez près pour l'apprendre. Ce qui est envoyé est l'état effectif et non l'interrupteur, pour que ranger le combiné éteigne la lumière pour tout le monde ; c'est envoyé seulement au changement, sinon un téléphone sorti dans le noir serait un événement par image ; et un tick renvoie les torches déjà allumées, parce qu'un état envoyé au seul changement est un état qu'on rate en arrivant en retard.
- **Voir qui est dans un groupe de messages** ([#4](https://github.com/laforetbrut/v-phone-fivem/issues/4)). Touchez le nom du groupe, ou le bouton dans le coin. Chaque ligne est dessinée comme toutes les listes de personnes du téléphone - le nom d'un contact enregistré, ou le numéro masqué sinon - et la personne qui a créé le groupe est signalée. **Seul un membre peut demander** : le contrôle est celui que le serveur fait déjà avant de délivrer un message au groupe, parce qu'en faire partie est ce qui donne le droit de savoir qui d'autre en est. Sans cela, deviner un identifiant lirait la composition de n'importe quel groupe du serveur. Les numéros circulent, les citizen ids non : rien n'est divulgué que l'appartenance au groupe n'ait déjà divulgué.
- `/phoneadmin unverifyall [bleeter|snap]`, et `exports['v-phone']:ClearVerified(app)` derrière.

---

## [1.5.2] - 2026-07-27

### Fixed (English first)

- **The Hush profile tab did nothing.** `socialRender` has always routed the third tab to `hushProfile()` and the definition had been lost, so from 1.4.4 onwards tapping it threw a ReferenceError and the screen stayed where it was. Nothing pointed at it: a missing function is not a syntax error, the other two tabs worked, and the failure was one silent line in a console nobody had open. Restored - the bio, the photo, and the switch that takes you off the deck without losing your matches.
- **A ringtone from a link could not be stopped.** The one handle the tone player kept was for the ringing LOOP, so a one-shot preview had none - and with a player's own MP3 that is a whole song started from the Settings sheet with nothing anywhere able to stop it: not closing the sheet, not picking another tone, not answering a call. A one-shot file now has a handle of its own, deliberately separate from the ring's, because the ring plays a looping tone and a one-shot together and one shared handle would have this fix silence the ring it stands next to. A preview is also capped at five seconds, which is what previewing a tone means.
- **Zuber showed food nobody could order.** A line the restaurant had switched off was sent to the phone anyway, greyed and unbuyable, on the reasoning that the dish exists and will be back. Three rows reading "Indisponible" read as a broken app rather than as a kitchen that ran out, so they are no longer sent. `Config.Zuber.showSoldOut = true` puts them back for a server that preferred a menu keeping its shape whatever is in stock.
- **A giant black arrow over every Hush match**, and **Hush messages with no bubbles** - both shipped in 1.5.1 and repeated here because a server on 1.5.0 has them: the match row emitted a bare `<svg>` where the size and the colour live on a `.rchev` wrapper, and the Hush thread was the one place in the phone drawing `.bubble`, a class that appears nowhere in the stylesheet.

### Changed

- **The nearby-phone ring is configurable, and testable in one command.** `Remote_Ring` in Michael's phone set is what every script that does this reaches for, and GTA meant it for your own ear rather than for a room - so "nobody around me hears my phone" has two very different causes and no way to tell them apart. `Config.RingOut.sound`, `.soundSet` and `.everyMs` are settings now, and `phonedebug ringout` plays whatever is configured on your own ped three times. If you hear nothing, the sound is the problem and not the event, and the config comment lists other pairs worth trying. **The cause of the original report is not confirmed**: the server-to-client chain was read and is correct, and the sound itself cannot be verified outside the game.
- A sound id is released on its own timer rather than after the caller's wait, so one no longer leaks each time a ringing ped goes out of scope mid-ring.

### Ajouts et correctifs (miroir français)

- **L'onglet profil de Hush ne faisait rien.** `socialRender` a toujours routé le troisième onglet vers `hushProfile()` et la définition avait été perdue : depuis la 1.4.4, y toucher levait une ReferenceError et l'écran ne bougeait pas. Rien ne le signalait - une fonction absente n'est pas une erreur de syntaxe, les deux autres onglets fonctionnaient, et l'échec tenait à une ligne silencieuse dans une console que personne n'avait ouverte. Restauré : la bio, la photo, et l'interrupteur qui vous retire du deck sans perdre vos matchs.
- **Une sonnerie venant d'un lien ne pouvait plus être coupée.** Le seul handle que gardait le lecteur de tons était celui de la BOUCLE de sonnerie : un aperçu ponctuel n'en avait aucun, et avec le MP3 d'un joueur c'est une chanson entière lancée depuis les Réglages sans que rien ne puisse l'arrêter - ni fermer la feuille, ni choisir un autre ton, ni décrocher. Un fichier ponctuel a désormais son propre handle, volontairement distinct de celui de la sonnerie : celle-ci joue une boucle et un ponctuel en même temps, et un handle partagé aurait fait taire la sonnerie d'à côté. Un aperçu est aussi plafonné à cinq secondes, ce qui est le sens du mot aperçu.
- **Zuber affichait des plats que personne ne pouvait commander.** Une ligne désactivée par le restaurant était quand même envoyée au téléphone, grisée et non commandable, au motif que le plat existe et reviendra. Trois lignes « Indisponible » ressemblent à une application cassée plutôt qu'à une cuisine en rupture : elles ne sont plus envoyées. `Config.Zuber.showSoldOut = true` les remet pour un serveur qui préférait un menu gardant sa forme quel que soit le stock.
- **Une flèche noire géante sur chaque match Hush**, et **des messages Hush sans bulles** - livrés en 1.5.1 et répétés ici parce qu'un serveur en 1.5.0 les a : la ligne de match produisait un `<svg>` nu là où la taille et la couleur vivent sur une enveloppe `.rchev`, et le fil Hush était le seul endroit du téléphone à dessiner `.bubble`, une classe qui n'apparaît nulle part dans la feuille de style.
- **La sonnerie entendue par les autres est configurable et testable en une commande.** `Remote_Ring` dans le set de Michael est ce que tous les scripts utilisent, et GTA l'a prévu pour votre oreille et non pour une pièce - « personne autour de moi n'entend mon téléphone » a donc deux causes très différentes et aucun moyen de les distinguer. `Config.RingOut.sound`, `.soundSet` et `.everyMs` sont désormais des réglages, et `phonedebug ringout` joue ce qui est configuré sur votre propre ped, trois fois. Si vous n'entendez rien, c'est le son et non l'événement, et le commentaire de config liste d'autres paires à essayer. **La cause du signalement d'origine n'est pas confirmée** : la chaîne serveur vers client a été relue et elle est correcte, et le son lui-même n'est pas vérifiable hors du jeu.
- Un identifiant de son est libéré par sa propre minuterie au lieu d'attendre la boucle appelante : plus de fuite chaque fois qu'un ped qui sonne sort de portée en pleine sonnerie.

---

## [1.5.1] - 2026-07-27

### Fixed (English first)

- **A staff voice broadcast left the whole server on an open microphone.** Stopping it did nothing at all: `vbRelease` leaves by asking the voice shim for channel 0, which is how pma-voice itself spells "leave the call", and the shim rejected that with a guard meant for a bad JOIN - `if n <= 0 then return false end` sat above the only line that touches the channel. So the speaker's volume overrides were handed back, the speaker went quiet, and every listener stayed joined to a shared call channel. A broadcast channel is MUTUAL, so everybody could hear everybody, `/phoneadmin voice stop` made no difference because stopping was the broken half, and it lasted until each player reconnected. Leaving is now decided before the number is looked at, because a number is only needed to arrive somewhere.
- **A staff member holding a player's phone stole that player's number.** `Core.GetPlayer` is redirected while a phone is held, so the phone's boot ran with the TARGET's player object and the ADMIN's source id, and writing the online map from that pair pointed the player's own number at the staff member. Every message and call for that character was delivered to the admin, the owner stopped receiving their own, and releasing the phone did not undo it because nothing rewrote the map - it survived the session and lasted until one of them reconnected. A viewer no longer binds a number to itself, and releasing a session rebinds the character to their real source, which repairs a binding taken before this fix.
- **A phone at 0% could not be charged.** The plug switch lives in FruitCharge and a flat phone does not open, so the one battery level that has to be recoverable was the only one that could not be: the player stood on the charger holding the thing that would have said yes. A flat phone now plugs in without the app - there is nothing to consent to when the handset is dead - and a paid stop can be accepted with `/chargephone`, which re-reads the charger, the price and the app exactly as the button does. Money still needs consent, which is why it is a command and not an automatic payment.
- **Every salary arrived as "unknown".** qb-core writes `reason or 'unknown'` on every money movement, so a job script paying a wage produced the banner "+250 - unknown". The phone already had a function for blanking placeholders like that, written for exactly this, and it had been wired to one path out of three. It is now applied where the banner is built and again when a statement is read, so lines already stored are repaired without touching the table.
- **Hush drew its messages with a class nobody styles.** Every message in a Hush conversation rendered as flat text against the left edge - no bubble, no colour, no alignment - because that thread was the one place in the phone using `.bubble` instead of `.bub`, and `.bubble` appears nowhere in the stylesheet. **No Hush path gives out a phone number**, which was checked again for this release: nothing in the app sends a message or reads a number. A conversation from before 1.5.0 still holds the texts that were sent then; those rows are in the database and are not deleted by an update.
- **A giant black arrow over every Hush match.** The match row emitted a bare `<svg>` where every other row in the phone wraps it in `.rchev`, and the size and the colour live on that wrapper - so it stretched to the full height of the row and took the row's text colour. Fixed at the source, and a floor added so an unsized icon in a row cannot look like that again.
- **A notification outlived being read.** Opening a message left its banner sitting on the lock screen, and no phone behaves that way. Every notification already carried the app it belongs to - that is how tapping one knows where to go - and nothing was using it. Opening any app now clears the notifications it left, because the complaint is not about Messages: any app that can raise one can leave one behind.

### Correctifs (miroir français)

- **La diffusion vocale du staff laissait tout le serveur en micro ouvert.** L'arrêter ne faisait rien du tout : `vbRelease` quitte en demandant le canal 0 au shim vocal, ce qui est la façon dont pma-voice lui-même écrit « quitter l'appel », et le shim rejetait cela avec une garde prévue pour une mauvaise ENTRÉE - `if n <= 0 then return false end` était au-dessus de la seule ligne qui touche au canal. Les baisses de volume de l'orateur étaient bien rendues, l'orateur se taisait, et chaque auditeur restait connecté à un canal d'appel partagé. Un canal de diffusion est MUTUEL : tout le monde s'entendait, `/phoneadmin voice stop` n'y changeait rien puisque l'arrêt était la moitié cassée, et cela durait jusqu'à la reconnexion de chacun. Quitter est désormais décidé avant de regarder le numéro, parce qu'un numéro ne sert qu'à arriver quelque part.
- **Un membre du staff tenant le téléphone d'un joueur volait son numéro.** `Core.GetPlayer` est redirigé pendant qu'un téléphone est tenu : le démarrage du téléphone s'exécutait avec l'objet joueur de la CIBLE et l'identifiant source de l'ADMIN, et écrire la table des joueurs en ligne à partir de ce couple faisait pointer le numéro du joueur vers le membre du staff. Chaque message et chaque appel destinés à ce personnage étaient délivrés à l'admin, le propriétaire ne recevait plus les siens, et relâcher le téléphone ne le défaisait pas puisque rien ne réécrivait la table - cela survivait à la session et durait jusqu'à ce que l'un des deux se reconnecte. Un observateur ne lie plus un numéro à lui-même, et relâcher une session relie le personnage à sa vraie source, ce qui répare une liaison prise avant ce correctif.
- **Un téléphone à 0 % ne pouvait pas être rechargé.** L'interrupteur de branchement est dans FruitCharge et un téléphone à plat ne s'ouvre pas : le seul niveau de batterie qui doit être récupérable était le seul qui ne l'était pas, le joueur se tenant sur la borne en tenant précisément ce qui aurait pu dire oui. Un téléphone à plat se branche maintenant sans l'application - il n'y a rien à consentir quand le combiné est mort - et un passage payant peut être accepté avec `/chargephone`, qui relit la borne, le prix et l'application exactement comme le bouton. L'argent demande toujours un consentement, d'où une commande et non un paiement automatique.
- **Chaque salaire arrivait en « unknown ».** qb-core écrit `reason or 'unknown'` sur chaque mouvement d'argent : un script de métier versant une paie produisait la bannière « +250 - unknown ». Le téléphone avait déjà une fonction pour effacer ce genre de mot-bouchon, écrite exactement pour cela, et elle n'était branchée que sur un chemin sur trois. Elle est maintenant appliquée là où la bannière est construite et de nouveau à la lecture d'un relevé, ce qui répare les lignes déjà enregistrées sans toucher à la table.
- **Hush dessinait ses messages avec une classe que personne ne style.** Chaque message d'une conversation Hush s'affichait en texte nu contre le bord gauche - pas de bulle, pas de couleur, pas d'alignement - parce que ce fil était le seul endroit du téléphone à utiliser `.bubble` au lieu de `.bub`, et `.bubble` n'apparaît nulle part dans la feuille de style. **Aucun chemin de Hush ne donne de numéro de téléphone**, ce qui a été revérifié pour cette version : rien dans l'application n'envoie de message ni ne lit de numéro. Une conversation antérieure à la 1.5.0 contient encore les SMS envoyés à l'époque ; ces lignes sont en base et ne sont pas supprimées par une mise à jour.
- **Une flèche noire géante sur chaque match Hush.** La ligne de match produisait un `<svg>` nu là où toutes les autres lignes du téléphone l'enveloppent dans `.rchev`, et la taille et la couleur vivent sur cette enveloppe - elle s'étirait donc à toute la hauteur de la ligne et prenait la couleur du texte. Corrigé à la source, avec un plancher ajouté pour qu'une icône non dimensionnée dans une ligne ne puisse plus ressembler à cela.
- **Une notification survivait à sa lecture.** Ouvrir un message laissait sa bannière sur l'écran de verrouillage, ce qu'aucun téléphone ne fait. Chaque notification portait déjà l'application à laquelle elle appartient - c'est ainsi qu'un tap sait où aller - et rien ne s'en servait. Ouvrir une application efface désormais les notifications qu'elle a laissées, car la remarque ne portait pas sur Messages : toute application capable d'en lever une peut en laisser une derrière elle.

---

## [1.5.0] - 2026-07-27

### Added (English first)

- **Group calls: a call with more than two people on it.** Add somebody while a call is running and they join the conversation everybody else is already having. **The audio was always capable of this** - a pma-voice call channel wires every member to every other one in both directions, so it has been a conference from the start and simply never had more than two people put on it. What this release adds is who may be put on one: `Config.Calls.group` sets the ceiling (five by default), whether only the person who placed the call may invite, and one invitation at a time, because a tap-through could otherwise set every phone in a contact list ringing and each of those rings is heard by the room. An invitation IS a call being placed, so it makes every check `startCall` makes. The call screen becomes a member list, with the ones still ringing shown and dimmed rather than left out - an invitation that appears to have done nothing is one somebody sends twice. Everybody's line is degraded on its own bars rather than the call sharing one level, and somebody who leaves gets their voice handed back at once: the call has not ended, so nothing else would ever do it, and they would have stayed quiet for that listener for the rest of the session.
- **A call no longer owns the handset.** Put an active call away with the chevron and it carries on in the Dynamic Island - green handset, name over the timer - while Messages, Maps and everything else are usable again. Tapping the island brings it back. The island expands to 84px and a navigation bar starts its content at 54, so the parked call sat exactly on top of the back button of whatever app you opened: the screen makes room for it while a call is parked, and takes the room back when the call ends.
- **Messages over more than one line.** Enter sends, Shift+Enter breaks the line, and the box grows with the text up to five lines. The composer was an `<input>`, which cannot hold a newline at all - not typed, not pasted - so a long message was one unbroken paragraph however it was written.
- **Notifications, three levels per app.** On, silent, or off. Silent delivers the banner and the card and stops the sound, which is the level most people actually want: "off" loses the message and then loses the one that mattered. Alerts cannot be silenced, and the rule holds on the client where the buzz happens rather than only in the interface - a public alert is unsolicited by definition, so an off switch on it is an off switch on the thing it exists to do.
- **An outbox.** A message written with no signal is held by the handset and sent when the bars come back, one at a time and in order, marked in the thread so nobody believes a text went out that did not.
- **Apps take time to arrive.** Ten seconds at four bars, a minute at one, with the rate re-read every second so walking out of a tunnel speeds it up. The server owns the clock, so a download keeps running with the phone in a pocket, and zero bars holds rather than fails.
- **App updates in the FruitStore**, with a count on the store's own icon the way an unread count is drawn on Messages.
- **`/phonedebug doctor`**: a static check run from inside the game. It reads the resource's own shipped files at runtime and reports the seams that only break when two files disagree - a page route with no client callback, an app with no renderer, a locale key present in one language and not the other, an icon that does not exist, a server callback nothing answers.
- **`Config.Theme`**: the accent and the whole system palette in one place, so a server can retint the phone without editing a stylesheet inside somebody else's resource. Unset colours keep the phone's own.
- **A staff voice broadcast**, `/phoneadmin voice`, and **map points with categories** a player taps to set a waypoint (`Config.Places`).

### Changed

- **The design: glass is chrome, content is opaque.** Every app surface carried a backdrop blur over the wallpaper - the app itself, its navigation bar, and then each list section, field, card, key and bubble inside it. Three things were wrong with that. It could not be read: text sat on whatever the wallpaper happened to be doing underneath, so contrast changed with the picture. It could not be fast: those layers were nested, and a settings screen carried four while a feed carried one per post. And it is not what iOS does - Liquid Glass is a layer ABOVE content, which is why the content beneath it is opaque. The chrome keeps the material and the content now uses the `--app-bg` and `--app-card` tokens that had been declared at the top of the stylesheet all along and that nothing was using. **Blur sites went from 22 to 11**, and the app open, close and view transitions stopped animating a full-screen blur and a corner radius on every frame.
- **App tints in dark mode.** Every tint was tuned for a light background - `#248a3d`, `#168a61`, `#d60f4c` are darkened on purpose, because the bright system colours are unreadable as text on white. On black they were unreadable the other way round, and the translucent glass had been hiding it by sitting pale underneath. Each app now has its dark counterpart. Settings, Camera, Gallery and Calculator stopped using the grey of their icon as the colour of their controls: an app's icon colour and its interface tint are two different things, and a grey control reads as one that is disabled.
- **Readability, measured rather than judged.** A contrast sweep across all twenty-one apps, computing each label against its composited background: **18 failures down to 7**, and the seven left are Apple's own values (white on the Calculator's orange, white on a filled system-blue button). The sentence explaining an empty screen was the faintest thing on it at 2.25:1 - the tertiary label is for placeholder text somebody is about to type over. The FruitStore's buttons became tinted text on a fill, which is what the App Store draws and reads at about 7:1 instead of 3.65.

### Fixed

- **The Zuber basket never opened.** `zuberCheckout` computed the loyalty discount twenty-five lines above the `const chosen` it read. `const` is hoisted but unreachable until its declaration runs, so the screen threw "Cannot access 'chosen' before initialization" every time and drew nothing. It is not a syntax error, so nothing in the build or the test suite could see it - it was found in a client log. A check for the whole class of mistake now runs with the rest, and was verified against the version that had the bug.
- **A withheld number stayed withheld** when a third person joined a call, and a conference member gets their own row in the call log - being invited to a call used to leave no trace that it happened.
- **Hush handed out a phone number at the moment of matching.** The match still looked both numbers up and texted each side from the other's real number. The rule had been applied to the match LIST and this was a different door. Removed; "Say hi" was behind that same number and had therefore silently disappeared, so it now opens Hush's own conversation, which never learns who is on the other end.
- **The Dynamic Island jumped sideways** when anything lit it up. `left: 50%` with `translateX(-50%)` centres the pill and a `margin-left` on top of that shifts it again by half its own width; three states still carried one, two of them for the same state declared in two places. All four states verified by measuring the rendered position.
- **A phone in the island during a call** wore the operator's accent - orange on a default install - so the one thing on screen saying "you are on a call" looked like any other notification. It is green with a white handset, and the name sits over the timer instead of running into it.
- **The arrange-mode Done button** was a white pill pinned to the corner the date widget occupies. It takes the search pill's line at the bottom now and is filled with the accent, and the two fully-overridden rules describing it were deleted.
- **Alerts had a remove badge.** The config comment said the app was not optional; the entry only omitted `optional`, which is not the same thing.
- **Downloading an app redrew the whole FruitStore.** Nothing about the list changes when a download begins, so the row grows a bar in place and the button is re-pointed rather than re-wired.
- **Emergency services with a malformed config entry** took the 911 screen down with "attempt to index a number value", naming a line nowhere near the config that caused it. Entries that are not a table are dropped.
- **Message bodies keep their line breaks and lose everything else**: CRLF becomes LF, runs of blank lines collapse, and every other control character is stripped - a terminal escape inside a message is a message that can reformat a console reading it.

### Performance

- **Eleven fewer blur layers**, and none of them on content. In CEF a backdrop-filter is the most expensive thing a page can ask for, and a list section had one per section.
- **App transitions stopped blurring the screen.** Opening and closing an app animated `filter: blur()` and `border-radius` on the largest element there is - a full-screen re-render plus a corner re-rasterisation, every frame, to be almost invisible.
- **The island animates on the compositor**: the `margin-left` that ran from -54px to -170px alongside the width did what a translate does for free.
- **A download bar no longer rebuilds the store once a second** to move three pixels.

### Ajouts (miroir français)

- **Appels de groupe : un appel à plus de deux personnes.** Ajoutez quelqu'un pendant un appel et il rejoint la conversation que les autres ont déjà. **L'audio en était déjà capable** - un canal d'appel pma-voice relie chaque membre à tous les autres dans les deux sens, c'était donc une conférence depuis le début et on n'y avait simplement jamais mis plus de deux personnes. Ce que cette version ajoute, c'est qui peut y être mis : `Config.Calls.group` fixe le plafond (cinq par défaut), l'option où seul celui qui a lancé l'appel peut inviter, et une invitation à la fois - sinon un enchaînement de taps ferait sonner tout un répertoire, et chacune de ces sonneries est entendue par la pièce. Une invitation EST un appel qu'on passe : elle repasse tous les contrôles de `startCall`. L'écran d'appel devient une liste de participants, ceux qui sonnent encore affichés en grisé plutôt qu'absents - une invitation qui semble n'avoir rien fait est une invitation qu'on envoie deux fois. Chaque ligne est dégradée sur ses propres barres au lieu d'un niveau unique pour l'appel, et celui qui quitte récupère sa voix immédiatement : l'appel n'est pas terminé, donc rien d'autre ne le ferait jamais, et il serait resté muet pour cet auditeur jusqu'à sa reconnexion.
- **Un appel ne confisque plus le combiné.** Rangez un appel actif avec le chevron et il continue dans la Dynamic Island - combiné vert, nom au-dessus du chrono - pendant que Messages, Plans et le reste redeviennent utilisables. Toucher l'île le ramène. L'île déployée fait 84 px et une barre de navigation commence son contenu à 54 : l'appel rangé se posait exactement sur le bouton retour de l'application ouverte. L'écran lui fait de la place tant qu'un appel est garé, et la reprend à la fin.
- **Des messages sur plusieurs lignes.** Entrée envoie, Maj+Entrée saute la ligne, et la zone grandit avec le texte jusqu'à cinq lignes. Le champ était un `<input>`, qui ne peut pas contenir de retour à la ligne - ni tapé, ni collé - donc un long message était un seul paragraphe quelle qu'ait été son écriture.
- **Notifications, trois niveaux par application.** Activées, silencieuses ou coupées. Le mode silencieux délivre la bannière et la carte et supprime le son : c'est le niveau que la plupart des gens veulent réellement, puisque « coupées » perd le message et finit par perdre celui qui comptait. Alertes ne peut pas être réduite au silence, et la règle tient côté client là où la vibration se déclenche, pas seulement dans l'interface - une alerte publique est non sollicitée par définition, donc un interrupteur dessus est un interrupteur sur sa raison d'être.
- **Une boîte d'envoi.** Un message écrit sans réseau est gardé par le combiné et part quand les barres reviennent, un par un et dans l'ordre, marqué dans le fil pour que personne ne croie parti un SMS qui ne l'est pas.
- **Les applications mettent du temps à arriver.** Dix secondes à quatre barres, une minute à une, le débit étant relu chaque seconde pour que sortir d'un tunnel accélère les choses. Le serveur possède l'horloge, donc un téléchargement continue téléphone en poche, et zéro barre met en attente au lieu d'échouer.
- **Les mises à jour d'applications dans le FruitStore**, avec un compteur sur l'icône de la boutique, comme les messages non lus sur Messages.
- **`/phonedebug doctor`** : un contrôle statique lancé depuis le jeu. Il lit à l'exécution les fichiers livrés par la ressource et signale les jointures qui ne cassent que lorsque deux fichiers divergent - une route de page sans callback client, une application sans rendu, une clé de langue présente d'un côté et pas de l'autre, une icône inexistante, un callback serveur auquel rien ne répond.
- **`Config.Theme`** : l'accent et toute la palette système en un seul endroit, pour reteinter le téléphone sans éditer une feuille de style dans la ressource de quelqu'un d'autre. Les couleurs non renseignées gardent celles du téléphone.
- **Une diffusion vocale du staff**, `/phoneadmin voice`, et **des points de carte par catégorie** que le joueur touche pour poser un GPS (`Config.Places`).

### Modifications

- **Le design : le verre est du chrome, le contenu est opaque.** Chaque surface d'application portait un flou d'arrière-plan par-dessus le fond d'écran - l'application elle-même, sa barre de navigation, puis chaque section de liste, champ, carte, touche et bulle à l'intérieur. Trois choses n'allaient pas. Ce n'était pas lisible : le texte reposait sur ce que faisait le fond d'écran en dessous, donc le contraste changeait avec l'image. Ce ne pouvait pas être fluide : ces couches étaient imbriquées, un écran de réglages en portait quatre et un fil une par publication. Et ce n'est pas ce que fait iOS - Liquid Glass est une couche AU-DESSUS du contenu, et c'est pour cela que le contenu dessous est opaque. Le chrome garde la matière et le contenu utilise maintenant les tokens `--app-bg` et `--app-card` déclarés en haut de la feuille de style depuis toujours et que rien n'utilisait. **Les sites de flou passent de 22 à 11**, et les transitions d'ouverture, de fermeture et de vue ont cessé d'animer un flou plein écran et un rayon de coin à chaque image.
- **Les teintes d'application en mode sombre.** Chaque teinte était calibrée pour un fond clair - `#248a3d`, `#168a61`, `#d60f4c` sont assombries exprès, parce que les couleurs système vives sont illisibles en texte sur blanc. Sur noir elles l'étaient dans l'autre sens, et le verre translucide le masquait en restant pâle par-dessous. Chaque application a désormais sa contrepartie sombre. Réglages, Appareil photo, Galerie et Calculatrice ont cessé d'utiliser le gris de leur icône comme couleur de leurs contrôles : la couleur d'une icône et la teinte d'une interface sont deux choses différentes, et un contrôle gris se lit comme désactivé.
- **La lisibilité, mesurée plutôt qu'estimée.** Un balayage de contraste sur les vingt et une applications, chaque libellé calculé contre son fond composité : **18 échecs ramenés à 7**, et les sept restants sont les valeurs d'Apple elles-mêmes (blanc sur l'orange de la Calculatrice, blanc sur un bouton bleu système plein). La phrase expliquant un écran vide était le texte le plus pâle de l'écran à 2,25:1 - le libellé tertiaire est fait pour un texte indicatif qu'on va remplacer en tapant. Les boutons du FruitStore sont devenus du texte teinté sur un fond, ce que dessine l'App Store, et se lisent à environ 7:1 au lieu de 3,65.

### Correctifs

- **Le panier Zuber ne s'ouvrait jamais.** `zuberCheckout` calculait la remise fidélité vingt-cinq lignes au-dessus du `const chosen` qu'elle lit. `const` est hissé mais inaccessible avant l'exécution de sa déclaration : l'écran levait « Cannot access 'chosen' before initialization » à chaque fois et ne dessinait rien. Ce n'est pas une erreur de syntaxe, donc rien dans la compilation ni dans la suite de tests ne pouvait le voir - il a été trouvé dans un log client. Un contrôle pour toute cette classe d'erreurs tourne maintenant avec le reste, vérifié contre la version qui avait le bug.
- **Un numéro masqué le restait** quand une troisième personne rejoignait un appel, et un participant de conférence obtient sa propre ligne dans le journal d'appels - être invité à un appel ne laissait aucune trace.
- **Hush distribuait un numéro au moment du match.** Le match cherchait encore les deux numéros et envoyait à chacun un SMS depuis le vrai numéro de l'autre. La règle avait été appliquée à la LISTE des matchs et ceci passait par une autre porte. Supprimé ; « Dire bonjour » était derrière ce même numéro et avait donc disparu en silence, il ouvre maintenant la conversation propre à Hush, qui n'apprend jamais qui est en face.
- **La Dynamic Island sautait sur le côté** dès que quelque chose l'allumait. `left: 50%` avec `translateX(-50%)` centre la pilule et un `margin-left` par-dessus la décale encore de la moitié de sa largeur ; trois états en portaient un, dont deux pour le même état déclaré à deux endroits. Les quatre états vérifiés en mesurant la position rendue.
- **Le combiné dans l'île pendant un appel** portait l'accent de l'opérateur - orange sur une installation par défaut - donc la seule chose à l'écran disant « vous êtes en appel » ressemblait à n'importe quelle notification. Il est vert avec un combiné blanc, et le nom est au-dessus du chrono au lieu de se coller à lui.
- **Le bouton OK du mode réorganisation** était une pilule blanche épinglée dans le coin qu'occupe le widget date. Il prend maintenant la ligne de la barre de recherche en bas et est rempli de l'accent, et les deux règles entièrement écrasées qui le décrivaient ont été supprimées.
- **Alertes avait un badge de suppression.** Le commentaire de config disait que l'application n'était pas optionnelle ; l'entrée se contentait d'omettre `optional`, ce qui n'est pas la même chose.
- **Télécharger une application redessinait tout le FruitStore.** Rien ne change dans la liste quand un téléchargement commence : la ligne fait pousser une barre sur place et le bouton est repointé plutôt que recâblé.
- **Les services d'urgence avec une entrée de config malformée** faisaient tomber l'écran 911 avec « attempt to index a number value », en nommant une ligne sans rapport avec la config fautive. Les entrées qui ne sont pas une table sont écartées.
- **Le corps des messages garde ses retours à la ligne et perd le reste** : CRLF devient LF, les suites de lignes vides sont réduites, et tous les autres caractères de contrôle sont retirés - une séquence d'échappement de terminal dans un message est un message capable de reformater une console qui le lit.

### Performance

- **Onze couches de flou en moins**, et aucune sur du contenu. Dans CEF, un backdrop-filter est la chose la plus coûteuse qu'une page puisse demander, et une section de liste en avait une par section.
- **Les transitions d'application ne floutent plus l'écran.** Ouvrir et fermer animait `filter: blur()` et `border-radius` sur le plus grand élément qui soit - un rendu plein écran plus une re-rastérisation des coins, à chaque image, pour un effet presque invisible.
- **L'île s'anime sur le compositeur** : le `margin-left` qui allait de -54 px à -170 px en même temps que la largeur faisait ce qu'un translate fait gratuitement.
- **Une barre de téléchargement ne reconstruit plus la boutique une fois par seconde** pour avancer de trois pixels.

---

## [1.4.6] - 2026-07-27

### Added (English first)

- **An Export app: what your haul is worth before you drive across the map.** A paid download at $1,000. Runs on **doc-shops** when that resource is started - its markets, items, fluctuating prices and history - and on `Config.Export.items` otherwise. doc-shops publishes `GetMarketData` as a **server** export, which is the whole reason this app can do what its own one could not: the phone's own server reads the board on a timer, with no player involved, so a **price alert fires while the app is closed and the phone is in a pocket**. Three kinds of alert, and they answer different questions - rises to (a price to sell at), falls to (a price to buy at), and moves by a percentage (for when you do not know what the number should be). An alert that has sounded goes quiet until the price crosses back, because a price sitting just over the line would otherwise buzz on every poll until somebody muted the app and missed the one that mattered. Favourites, item pictures taken from the provider's own URLs, a search across the whole board, a chart with the last reading marked, where a price sits between its floor and its ceiling, and a countdown to the next move - **measured rather than invented** under doc-shops, which publishes no clock, and labelled "estimated" rather than pretending to be exact. It never sells anything: that happens at the shop, in front of the person buying.
- **A staff voice, in every phone.** `/phoneadmin voice [seconds]`, and `/phoneadmin voice stop`. The difficulty is not the channel: a pma-voice call channel is MUTUAL, so a channel with sixty players on it is sixty open microphones. Making it one-way is done on each listener's machine - every listener turns every other listener down to zero and keeps only the speaker. Capped, one at a time server-wide, logged, and restored on a timer that runs whether or not the broadcast ends cleanly, because a restore that only happens on the closing event never happens when the server restarts mid-broadcast. A player already on a call is left alone by default: joining them would drop them out of their conversation. A live strip is drawn outside the handset, so somebody with the phone pocketed knows why a voice is coming out of it.

### Fixed

- **A bad line was only bad for one of the two people on it.** The drop-outs were relayed to the far end; the standing degradation underneath them never was. Somebody at one bar heard the other person at a fifth of the volume while the other person heard them perfectly - so only one of the two experienced the call as a bad line at all. Each end now learns the other's signal, from the SERVER's own measurement rather than a client's claim, and the volume is decided from BOTH ends: **the weaker of the two wins**, because a real line does not care which end of it is in a tunnel. Four places decided that level and all four were reading this phone's bars alone; the last of them - the restore after your own drop-out ends - was found by the test rather than by reading.
- **The screen glitched on the wrong phone.** The far end's break was drawn on both handsets, so somebody standing under a mast watched their phone flicker and hiss. The audio break belongs to the line and stays mutual; the picture belongs to the handset whose signal is actually bad.
- **A mechanic's phone did not beep.** doc-mechanicmdt tells its on-duty staff about a new callout with a framework notification and a sound of its own - a message on the screen and a noise in the game, not a phone doing anything. The two events it already broadcasts to exactly the right people are now listened for, so a callout raises a real notification with the customer's name, and the queue refreshes without a banner for the changes a mechanic caused themselves.
- **A civil alert now rings like a staff one.** `Config.Alerts.ring`: the same klaxon `/phoneadmin alert` uses, at full volume whatever the ring setting says, with the pad shaking and the handset coming out of a pocket. It is deliberately the one thing in that app that steps past a player's own volume, so it is a switch with a per-category override - roadworks, weather and notices stay quiet, because a phone that klaxons for those is one people mute before the flood.
- **`ph.export_c_metal` was printed on screen** as the name of a category. `Config.Export.categories` holds locale keys and they were sent to the page as written; they are resolved on the server now, per player, in their own language.

### Ajouts (miroir francais)

- **Une application Export : ce que vaut votre chargement avant de traverser la carte.** Telechargement payant a 1 000 $. Fonctionne sur **doc-shops** quand cette ressource tourne - ses marches, ses articles, ses cours fluctuants et son historique - et sur `Config.Export.items` sinon. doc-shops publie `GetMarketData` comme export **serveur**, et c est toute la raison pour laquelle cette application fait ce que la sienne ne pouvait pas : le serveur du telephone lit le tableau sur une minuterie, sans aucun joueur, donc une **alerte de prix part application fermee, telephone en poche**. Trois types d alerte repondant a trois questions - monte a (un prix auquel vendre), descend a (un prix auquel acheter), bouge de X% (pour qui ne sait pas quel devrait etre le chiffre). Une alerte qui a sonne se tait jusqu a ce que le cours repasse la ligne, sinon un prix stagnant juste au-dessus ferait vibrer a chaque releve jusqu a ce qu on coupe l application et rate celle qui comptait. Favoris, images des articles reprises des URL du fournisseur, recherche sur tout le tableau, courbe avec le dernier releve marque, position du prix entre son plancher et son plafond, et un compte a rebours avant le prochain mouvement - **mesure et non invente** sous doc-shops, qui ne publie aucune horloge, et affiche « estime » plutot que de se pretendre exact. Elle ne vend jamais rien : cela se passe au magasin, devant la personne qui achete.
- **La voix du staff, dans tous les telephones.** `/phoneadmin voice [secondes]`, et `/phoneadmin voice stop`. La difficulte n est pas le canal : un canal d appel pma-voice est MUTUEL, donc soixante joueurs dessus font soixante micros ouverts. Le sens unique se fait sur la machine de chaque auditeur - chacun coupe tous les autres a zero et ne garde que l orateur. Plafonne, une seule a la fois sur le serveur, journalisee, et restauree par une minuterie qui tourne que la diffusion se termine proprement ou non : une restauration qui n arrive qu a l evenement de fin n arrive jamais quand le serveur redemarre en pleine diffusion. Un joueur deja en appel est laisse tranquille par defaut : le joindre le sortirait de sa conversation. Un bandeau en direct est dessine hors du combine, pour que quelqu un telephone range sache d ou sort cette voix.

### Correctifs

- **Une mauvaise ligne n etait mauvaise que pour l un des deux.** Les coupures etaient relayees a l autre bout ; la degradation permanente en dessous, jamais. Quelqu un a une barre entendait l autre a un cinquieme du volume pendant que l autre l entendait parfaitement - un seul des deux vivait l appel comme une mauvaise ligne. Chaque bout apprend desormais le signal de l autre, depuis la mesure du SERVEUR et non une declaration du client, et le volume est decide par LES DEUX bouts : **le plus faible gagne**, parce qu une vraie ligne se moque de savoir lequel de ses bouts est dans un tunnel. Quatre endroits decidaient ce niveau et les quatre lisaient les seules barres de ce telephone ; le dernier - la restauration apres votre propre coupure - a ete trouve par le test, pas par la lecture.
- **L ecran grésillait sur le mauvais telephone.** La coupure de l autre bout etait dessinee sur les deux combines, donc quelqu un debout sous une antenne regardait son telephone grésiller. La coupure audio appartient a la ligne et reste mutuelle ; l image appartient au combine dont le signal est reellement mauvais.
- **Le telephone d un mecano ne bipait pas.** doc-mechanicmdt previent son personnel en service par une notification de framework et un son a lui - un message a l ecran et un bruit dans le jeu, pas un telephone qui fait quoi que ce soit. Les deux evenements qu il diffuse deja aux bonnes personnes sont maintenant ecoutes : une demande leve une vraie notification avec le nom du client, et la file se rafraichit sans banniere pour les changements que le mecano a lui-meme provoques.
- **Une alerte civile sonne desormais comme une alerte staff.** `Config.Alerts.ring` : le meme klaxon que `/phoneadmin alert`, au volume maximum quelle que soit la sonnerie, avec le pad qui vibre et le combine qui sort de la poche. C est volontairement la seule chose de cette application qui passe outre le volume du joueur, donc c est un interrupteur avec surcharge par categorie - travaux, meteo et avis restent silencieux, parce qu un telephone qui klaxonne pour ceux-la est un telephone qu on coupe avant l inondation.
- **`ph.export_c_metal` s affichait a l ecran** comme nom de categorie. `Config.Export.categories` contient des cles de traduction et elles partaient a la page telles qu ecrites ; elles sont resolues sur le serveur, par joueur, dans sa langue.

---

## [1.4.5] - 2026-07-27

### Added (English first)

- **An Alerts app, on every phone.** What the authorities broadcast, and what everybody receives: standing alerts, an archive, and a composer for whoever may send. Runs on **doc-civilalerte** when that resource is started - its alerts, its table, its permissions and its Discord relay, through the same server callback and the same two net events its own iframe used, with nothing in it edited - and on `Config.Alerts` otherwise, so an ESX, ox or standalone server gets the same app. Installed by default and not for sale: an alert system only works if everybody already has it when the alert goes out. Who may broadcast is decided on the server and re-asked when the alert arrives; a cooldown per character stands between one compromised account and every phone in the city on a loop. Two exports, `GetAlerts` and `RaiseAlert`, so a weather system or a scripted disaster reaches the same phones an officer would.
- **A Repair app: reaching a mechanic from the side of the road.** A free download - somebody who has broken down needs it at that moment, not after paying for it. Runs on **doc-mechanicmdt** when present, through the eight server callbacks its own tablet and iframe used, and on `Config.Repair` otherwise. Garages sorted by distance with their score and whether anybody is in, a callout that carries your real position, a live tracker, reviews and a route. **Both sides of the call**: a mechanic holding the job gets the queue on their phone, takes a job, routes to the customer and can ring them - which the original had a tablet for, no use to somebody out on a job. Ringing a garage rings a mechanic actually on duty there; ringing the customer back is allowed only after the server has PROVEN the pairing from the callout row.
- **Charging on purpose, rather than by accident** (`Config.PlugIn`). The phone used to fill up the moment you sat in any car or walked into your own house. Those places now offer a switch in FruitCharge - "Put on charge" - and the battery only moves once it is thrown. Leaving unplugs it, so getting back in means opening the app again; the player is told when it happens, because it happens with the phone in a pocket. Per source, so a server can require it in cars and leave public chargers automatic.

### Fixed

- **Paid apps in the store were never paid for.** `Config.Apps` could say an app costs $250 and nothing was ever charged. `registerApp` - the registry every shipped app is seeded into - silently dropped `price` and `account`, and everything downstream then worked perfectly on a price of nil: the store drew "Get" because there was no price to draw, `purchased` came out true because a free app is owned by definition, and the debit was skipped because `found.price` was nil. A paid app that was never paid for, with no error anywhere. The price now survives being registered, bounded on the way in because `RegisterApp` is an export. A purchase is also confirmed before the money moves: a price on a button is not consent, and there is no undo.
- **"unknown" on bank statements.** Two causes. `Bridge.RemoveMoney` had no `reason` parameter at all, so every withdrawal the phone made was logged as "v-phone: app store" - a taxi fare, a lottery ticket, a plate of food - and four call sites were already passing a reason it silently dropped. And qb-core writes `reason or 'unknown'`, so anything that moves money without saying why leaves that literal word in the statement. The parameter exists now, reaches qb, ESX and the custom hook, and every call site says what it is charging for; on the reading side a reason that says nothing at all is dropped, and the line names itself "Deposit" or "Withdrawal" from the amount instead. Checked against doc-banking's own source throughout.
- **The keypad still scrolled**, and the earlier fix is why: `min-height: 100%` can be exceeded, and being exceeded was the bug - the body's own 34px bottom padding was enough on its own. The dialler screen now says outright that it does not scroll, and the rows with reserved heights give some of it back on a short handset.
- **The call button was a squashed oval.** A rule setting `height: auto` on `.dialview .dialrow .callbtn` - three classes to the two on the rule that sized it - won on specificity, so the green circle collapsed to the height of the icon inside it. It was doing nothing else.
- **Deleting a conversation, and Bank Pro's payee list.** Both landed in 1.4.4; the Bank Pro nearby filter and the company labels are documented in `Config.BankPro`.
- **Three apps had no "..." menu.** `setNav` installs the standard one only when no action is passed, and Lottery, Repair, Alerts and the Taxi driver tab each passed a lone refresh button that replaced it - trading search, refresh, set-as-action-app, mute and open-in-store for one action the menu already contained.

### Ajouts (miroir francais)

- **Une application Alertes, sur chaque telephone.** Ce que les autorites diffusent et ce que tout le monde recoit : alertes en cours, archives, et un formulaire de diffusion pour ceux qui en ont le droit. Fonctionne sur **doc-civilalerte** quand cette ressource tourne - ses alertes, sa table, ses permissions et son relais Discord, via le callback serveur et les deux evenements que sa propre iframe utilisait, sans rien y modifier - et sur `Config.Alerts` sinon, pour qu un serveur ESX, ox ou autonome ait la meme application. Installee par defaut et non vendue : un systeme d alerte ne sert que si tout le monde l a deja quand l alerte part. Qui peut diffuser est decide sur le serveur et redemande a l arrivee ; un delai par personnage separe un compte compromis de toute la ville qui vibre en boucle. Deux exports, `GetAlerts` et `RaiseAlert`, pour qu un systeme meteo ou une catastrophe scriptee atteigne les memes telephones qu un officier.
- **Une application Depannage : joindre un mecano depuis le bord de la route.** Telechargement gratuit - quelqu un qui tombe en panne en a besoin a cet instant, pas apres avoir paye. Fonctionne sur **doc-mechanicmdt** quand il est present, via les huit callbacks serveur que sa tablette et son iframe utilisaient, et sur `Config.Repair` sinon. Garages tries par distance avec leur note et le nombre de mecanos en service, une demande qui emporte votre position reelle, un suivi en direct, les avis et l itineraire. **Les deux cotes** : un mecano en poste recoit la file sur son telephone, prend une demande, trace la route vers le client et peut l appeler - ce que l original confiait a une tablette, inutile en intervention. Appeler un garage fait sonner un mecano reellement en service ; rappeler le client n est possible qu apres que le serveur a PROUVE l appariement depuis la ligne de la demande.
- **Charger volontairement, plutot que par accident** (`Config.PlugIn`). Le telephone se remplissait des qu on s asseyait dans une voiture ou qu on entrait chez soi. Ces endroits proposent desormais un bouton dans FruitCharge - « Mettre en charge » - et la batterie ne bouge qu une fois appuye. Partir debranche, donc y revenir oblige a rouvrir l application ; le joueur en est averti, parce que cela arrive telephone en poche. Reglable par source : exiger le geste en voiture et laisser les bornes publiques automatiques.

### Correctifs

- **Les applications payantes du store n etaient jamais payees.** `Config.Apps` pouvait annoncer 250 $ et rien n etait preleve. `registerApp` - le registre dans lequel chaque application livree est enregistree - laissait tomber `price` et `account` en silence, et tout le reste fonctionnait parfaitement sur un prix nul : le store affichait « Obtenir » faute de prix a afficher, `purchased` sortait a vrai parce qu une application gratuite est possedee par definition, et le debit etait saute parce que `found.price` valait nil. Une application payante jamais payee, sans la moindre erreur. Le prix survit maintenant a l enregistrement, borne a l entree parce que `RegisterApp` est un export. Un achat est aussi confirme avant que l argent bouge : un prix sur un bouton n est pas un consentement, et il n y a pas de retour en arriere.
- **« unknown » sur les releves bancaires.** Deux causes. `Bridge.RemoveMoney` n avait aucun parametre `reason`, donc chaque retrait du telephone etait journalise « v-phone: app store » - une course de taxi, un ticket de loterie, un plat - et quatre appels passaient deja une raison qu il jetait en silence. Et qb-core ecrit `reason or 'unknown'`, donc tout ce qui bouge de l argent sans dire pourquoi laisse ce mot litteral sur le releve. Le parametre existe, atteint qb, ESX et le hook personnalise, et chaque appel dit ce qu il debite ; a la lecture, une raison qui ne dit rien est effacee et la ligne se nomme « Depot » ou « Retrait » d apres le montant. Verifie de bout en bout contre le code de doc-banking.
- **Le clavier scrollait encore**, et le correctif precedent en est la raison : `min-height: 100%` peut etre depasse, et etre depasse etait le bug - le `padding-bottom` de 34 px du corps suffisait a lui seul. L ecran du clavier declare desormais qu il ne scrolle pas, et les lignes a hauteur reservee en rendent une partie sur un ecran court.
- **Le bouton d appel etait un ovale ecrase.** Une regle posant `height: auto` sur `.dialview .dialrow .callbtn` - trois classes contre les deux de la regle qui le dimensionnait - gagnait sur la specificite, donc le cercle vert s ecrasait a la hauteur de son icone. Elle ne faisait rien d autre.
- **Trois applications n avaient pas le menu « … ».** `setNav` n installe le menu standard que si aucune action n est passee, et Loterie, Depannage, Alertes ainsi que l onglet conduite du Taxi passaient chacune un simple bouton rafraichir qui le remplacait - echangeant recherche, rafraichissement, application du bouton d action, sourdine et ouverture dans le store contre une action que le menu contenait deja.

---

## [1.4.4] - 2026-07-27

### Added (English first)

- **A Lottery app.** The weekly draw, from the phone: pick six numbers or take a quick pick, watch the pot, read the last draw and check what a ticket won. It runs against **doc-lottery** when that resource is started - its draws, its pot, its history, reached through its own server callbacks with nothing in it edited - and against its own tables when it is not, so an ESX, ox or standalone server gets the same app. **A download, and a paid one at $250**, off by default. Paid by CARD only: no cash path exists anywhere in it. The payout is settled in three passes rather than in row order, because paying tickets as they were inserted let whichever winner happened to be first take the whole pot; the top tier now shares the remainder.
- **A boss can pay whoever is standing in front of them.** Bank Pro listed every connected character, which made a business app into a server-wide roster - forty names the boss has never met with the one they wanted buried in it. Only people within `Config.BankPro.payRadius` (15m) are offered now, named the way their phone names them. Employees are never distance-filtered: payday should not be a walk round the map.
- **Commands are grouped.** `phone` for players (`phone refresh`), `phoneadmin` for staff, `phonedebug` for diagnostics. Each group lists its own subcommands, so a server owner discovers what exists rather than reading the source.
- **911 is a contact on every phone**, and ringing it opens the emergency app rather than dialling a number nobody answers. See `Config.RequiredContacts`.
- **A taxi fare can be settled from the app.** doc-billing is gone from doc-taxijob, so the "settle" button had nothing behind it and did nothing. The fare is now taken by the phone, from the bank, with the driver credited - `Config.Taxi.docSettle`.
- **`Config.Compat.apps` covers about thirty apps** instead of five, so a server that replaces one of ours says so in one line.

### Fixed

- **Holding somebody's phone only half worked, and this is why.** Staff opened a player's phone, signed them up to Hush, and the account landed on the STAFF MEMBER. The session had quietly run out: `AdminViewTarget` returned nil on expiry and every call after that fell through to the real caller, so a hold did not end, it silently changed who it was writing to. Expiry is an event now - the phone is told, the banner goes, and the call that discovers it is REFUSED rather than performed as staff. Using the phone keeps the session alive rather than letting it lapse underneath the person using it. Everything that identified the caller by SOURCE rather than by player object - where the phone's owner is standing, their vitals, their balances - now follows the held character too.
- **Deleting a conversation deleted nothing.** The page holds a conversation by the other party's NUMBER - that is what opens the thread - and the server compared it against `from_cid`, a citizen id. Nothing ever matched, and it answered `ok`, so the list refreshed unchanged and the conversation was still there. The number is resolved server-side now, and a delete that matches nothing says so.
- **Long-pressing a message offered nothing at all.** Messages can be deleted, in SMS and in every other thread on the phone - Bleeter, Snapmatic and Hush - with one meaning throughout: a message you SENT is unsent and leaves both phones; a message you RECEIVED comes off YOUR copy only, because deleting somebody else's record of what they said is not yours to do. The sheet says which before it happens.
- **Hush handed over a phone number.** A match is two people who liked a first name and a photograph; the number behind it turned a dating app into a directory, and a number cannot be taken back once somebody has it. No number travels, is shown, or can be dialled. Hush carries **its own conversation** instead of pushing people into the Messages app - so unmatching actually ends it, which it could not do when the thread lived somewhere else. Its two ops were also missing from the client whitelist, which made the thread unreachable.
- **Dragging an app between two pages stuttered.** The move was recomputed against the whole grid on every pointer event; it is measured once per drag now and the page turn is a transform rather than a re-layout.
- **Widgets vanished when the grid size changed.** A widget occupies more than one cell, and the reflow placed it by its origin only - so on a narrower grid it was written off the edge and lost. It is re-fitted rather than re-placed.
- **The keypad page scrolled when it fits.** A flex child in a scrolling column shrinks by default; the keypad is fixed now, so there is nothing to scroll.
- **The store never showed what an app costs.** `appsFor` omitted the price for shipped apps, so every paid one said "Download" and took the money without warning - FruitCharge had been doing this since 1.4.0. The price is on the button.
- **The SDK example app is off by default** (`Config.SdkExample`). It shipped visible on every phone, which is a demo occupying a home screen slot on production servers.

### Changed

- **Eleven audits, applied.** Security, imports and exports, the public API, client and server performance, layout and spacing, every button reachable, typing that cannot fire a game action, navigation that never flashes a reload, code length, documentation, and compatibility with qb-core, ESX, ox and the doc resources. Nothing was rewritten for its own sake: each finding names what was wrong before it names the change.
- **`config.lua` explains itself.** A boxed header, a table of contents, and every option written to say what it does, what it costs and what happens when it is off - because an operator reading a config should not have to read the source to use it. Noise comments were removed from the code in the same pass.

### Ajouts (miroir francais)

- **Une application Lottery.** Le tirage hebdomadaire, depuis le telephone : choisir six numeros ou prendre une grille rapide, suivre la cagnotte, lire le dernier tirage et verifier ce qu un ticket a gagne. Elle fonctionne avec **doc-lottery** quand cette ressource tourne - ses tirages, sa cagnotte, son historique, via ses propres callbacks serveur, sans rien y modifier - et avec ses propres tables sinon, pour qu un serveur ESX, ox ou autonome ait la meme application. **Un telechargement payant a 250 dollars**, desactive par defaut. Paiement par CARTE uniquement : aucun chemin liquide n existe. Le versement se fait en trois passes plutot que dans l ordre des lignes, parce que payer les tickets dans leur ordre d insertion laissait le premier gagnant rafler toute la cagnotte ; le rang le plus haut partage desormais le reste.
- **Un patron peut payer celui qui est devant lui.** Bank Pro listait tous les personnages connectes, ce qui transformait une application d entreprise en annuaire du serveur - quarante noms inconnus avec celui qu on cherche noye dedans. Seules les personnes dans `Config.BankPro.payRadius` (15m) sont proposees, nommees comme leur telephone les nomme. Les employes ne sont jamais filtres par la distance : la paie ne doit pas obliger a traverser la carte.
- **Les commandes sont regroupees.** `phone` pour les joueurs (`phone refresh`), `phoneadmin` pour le staff, `phonedebug` pour le diagnostic. Chaque groupe liste ses sous-commandes, pour qu un proprietaire de serveur decouvre ce qui existe au lieu de lire le code.
- **Le 911 est un contact sur chaque telephone**, et l appeler ouvre l application d urgence plutot que de composer un numero que personne ne decroche. Voir `Config.RequiredContacts`.
- **Une course de taxi se regle depuis l application.** doc-billing a ete retire de doc-taxijob, donc le bouton "regler" n avait plus rien derriere lui et ne faisait rien. La course est desormais prelevee par le telephone, sur la banque, avec le chauffeur credite - `Config.Taxi.docSettle`.
- **`Config.Compat.apps` couvre une trentaine d applications** au lieu de cinq, pour qu un serveur qui remplace l une des notres le declare en une ligne.

### Correctifs

- **Prendre le controle d un telephone ne marchait qu a moitie, et voici pourquoi.** Le staff a ouvert le telephone d un joueur, l a inscrit sur Hush, et le compte a atterri sur L ADMIN. La session avait expire en silence : `AdminViewTarget` renvoyait nil a l expiration et tout appel suivant retombait sur l appelant reel - une prise de controle ne s arretait donc pas, elle changeait silencieusement de destinataire. L expiration est maintenant un evenement : le telephone est prevenu, le bandeau disparait, et l appel qui la decouvre est REFUSE au lieu d etre execute au nom de l admin. Se servir du telephone maintient la session au lieu de la laisser expirer sous les doigts. Tout ce qui identifiait l appelant par SOURCE plutot que par objet joueur - ou se tient le proprietaire du telephone, ses constantes, ses comptes - suit desormais le personnage tenu.
- **Supprimer une conversation ne supprimait rien.** La page designe une conversation par le NUMERO de l autre - c est ce qui ouvre le fil - et le serveur le comparait a `from_cid`, un citizen id. Rien ne correspondait jamais, et il repondait `ok` : la liste se rafraichissait inchangee et la conversation etait toujours la. Le numero est resolu cote serveur, et une suppression qui ne trouve rien le dit.
- **Un appui long sur un message ne proposait rien du tout.** Les messages se suppriment, dans SMS et dans tous les autres fils du telephone - Bleeter, Snapmatic et Hush - avec le meme sens partout : un message que vous avez ENVOYE est annule et quitte les deux telephones ; un message RECU part de VOTRE copie seule, parce qu effacer ce que quelqu un d autre a dit de son propre telephone ne vous appartient pas. La feuille le dit avant de le faire.
- **Hush donnait un numero de telephone.** Un match, ce sont deux personnes qui ont aime un prenom et une photo ; le numero derriere transformait une application de rencontre en annuaire, et un numero ne se reprend pas une fois donne. Aucun numero ne circule, ne s affiche, ni ne se compose. Hush porte **sa propre conversation** au lieu de renvoyer vers l application Messages - ainsi retirer un match y met vraiment fin, ce qu il ne pouvait pas faire quand le fil vivait ailleurs. Ses deux operations manquaient aussi dans la liste blanche du client, ce qui rendait le fil injoignable.
- **Deplacer une application entre deux pages saccadait.** Le mouvement etait recalcule contre toute la grille a chaque evenement de pointeur ; il est mesure une fois par glissement et le changement de page est une transformation, pas une remise en page.
- **Les widgets disparaissaient au changement de taille de grille.** Un widget occupe plusieurs cases, et la reorganisation le placait par son origine seule - sur une grille plus etroite il etait donc ecrit hors bord et perdu. Il est reajuste au lieu d etre replace.
- **La page du clavier scrollait alors qu elle tient.** Un enfant flex dans une colonne scrollable se comprime par defaut ; le clavier est fixe, il n y a plus rien a faire defiler.
- **La boutique n affichait jamais le prix d une application.** `appsFor` omettait le prix des applications livrees : chaque application payante affichait "Telecharger" et prelevait sans prevenir - FruitCharge le faisait depuis la 1.4.0. Le prix est sur le bouton.
- **L application exemple du SDK est desactivee par defaut** (`Config.SdkExample`). Elle etait visible sur chaque telephone : une demonstration occupant une place d ecran d accueil sur des serveurs de production.

### Modifications

- **Onze audits, appliques.** Securite, imports et exports, API publique, performances client et serveur, mise en page et espacements, chaque bouton accessible, saisie qui ne declenche aucune action en jeu, navigation sans effet de rechargement, longueur du code, documentation, et compatibilite avec qb-core, ESX, ox et les ressources doc. Rien n a ete reecrit pour le plaisir : chaque constat nomme ce qui n allait pas avant de nommer le changement.
- **`config.lua` s explique tout seul.** Un en-tete encadre, un sommaire, et chaque option ecrite pour dire ce qu elle fait, ce qu elle coute et ce qui se passe quand elle est desactivee - parce qu un operateur qui lit un config ne devrait pas avoir a lire le code pour s en servir. Les commentaires de bruit ont ete retires du code dans la meme passe.

---

## [1.4.3] - 2026-07-27

### Added (English first)

- **A cryptanalysis bench for the Cipher crack.** Reading an intercepted message is work now, not a wait. Three benches, each a different real technique and each generated per message: frequency analysis against a monoalphabetic cipher, with a histogram and a few mappings recovered; a repeating-key XOR whose header is known, where each key byte is a dial and the decode updates live; and four rotors under a system of modular constraints, each clue turning green on its own. **The roll still stands on top of the skill**, because they answer different questions: the bench is the officer's part and can be learned, `successChance` belongs to the wiretap and a fragment can come back corrupt however well the key was recovered. The failure says WHICH gate closed - "key accepted, fragment corrupt" is not "wrong key", and an officer who cannot tell them apart learns nothing from either. The server keeps the answers, checks a submitted solution rather than believing a verdict, holds a floor under how fast three stages can honestly be cleared, and **charges the attempt when the bench opens**: reading the puzzle and closing the terminal was a free reroll.
- **A driver can ring their passenger.** doc-taxijob hands the driver the client's name and player id on accept, and no number, so there was no way to say "I am outside" without leaving the game. The number is resolved on our server - our own data - and offered on the accepted fare. Gated on the taxi job and on duty, switchable with `Config.Taxi.docCallClient`, and logged. The limit is stated in the config rather than implied: the pairing lives in doc-taxijob's memory, so the server can only prove the ASKER is a driver.

### Fixed

- **Calls did not break up at one bar, and this is why.** Three causes, stacked. The only lever was leaving and rejoining pma-voice's call channel - which goes through pma-voice's own server and rewires every member - for an effect that has to happen inside 300ms. The client was never told who was on the other end, so no per-player volume was possible. And there was no standing degradation at all: a perfectly clear call with an occasional gap does not sound like bad reception, it sounds like the other person pausing. Real one-bar reception is degraded the WHOLE time, and drop-outs land on top of it. The line is now held down through `MumbleSetVolumeOverrideByServerId` - local, instant, no round trip - at `volumeAtBars`, 0.20 at one bar and 0.55 at two. The break is mutual: the failing end says so and the server checks its OWN signal measurement before relaying, so a client claiming a bad line under a mast is refused.
- **A call that ended mid-cut left the other person permanently inaudible.** The release read the peer off `call`, and `call` is cleared first - so there was no id left to restore, and that player stayed silent for this listener, with nothing on screen to explain it, until they reconnected. Every id turned down is remembered the moment it is turned down.
- **The forensic terminal drew an empty line where a photo was.** A picture message keeps nothing in `body` - the file is in `attachment` - and the query never asked for it. A photo somebody sent is often the entire reason there is a warrant. Pictures go through the same helper the phone's own thread uses, so a crop or filter the sender applied is what the officer sees; a shared position is printed as coordinates rather than drawn as an image; and a social post shows the picture instead of the word "image", which on Snapmatic was the whole post.
- **`v-phone:police:crack` filled the console.** It waited twenty seconds on the server while the client gives up at ten, so every crack printed a timeout AND the real answer arrived to a callback already dropped - the officer never saw the result either way. The bench answers immediately; the roll route is capped below the client's timeout.
- **A taxi booked through doc-taxijob reached no driver's phone.** Its `ReceiveCall` event was already being listened for, twice, by handlers whose comment claimed they raised a notification - neither did. One listener now, which notifies.
- **The passenger's tracker sat on "looking for a driver" for the whole ride.** The state was hard-coded `'pending'`: doc-taxijob does not answer "what is my ride doing", it broadcasts, and nothing was listening. Completion comes from `GetRatingState` - its own authority - rather than from the text of its notification, which is written in a locale that cannot be read from another resource. The rail is three steps on doc-taxijob, not four: it has no separate "on board", so that step could never light.
- **Zuber listed dishes nobody can buy.** A dish with no price row was shown labelled "no price set", which is the right thing to tell an owner and noise for a customer - on a doc-restaurant menu it left two orderable dishes lost among a dozen placeholders. They are gone from the menu and from the cross-restaurant search; the withheld count is reported in the footer, so the fact an owner needed survives without the row a customer did not.
- **The Cipher composer sat inside the home indicator.** At 14px of bottom padding the send button was drawn inside the 26px hit box the home gesture claims, so it looked crowded and taps near it went to the system gesture.

### Ajouts (miroir francais)

- **Un banc de cryptanalyse pour le dechiffrement Cipher.** Lire un message intercepte est desormais un travail, plus une attente. Trois bancs, chacun une technique reelle et chacun genere par message : analyse de frequences contre un chiffre monoalphabetique, avec histogramme et quelques correspondances retrouvees ; un XOR a cle repetee dont l en-tete est connu, ou chaque octet de cle est une molette et le decodage se met a jour en direct ; et quatre rotors sous un systeme de contraintes modulaires, chaque indice passant au vert de son cote. **Le tirage reste par-dessus la competence**, parce qu ils repondent a deux questions differentes : le banc appartient a l enqueteur et s apprend, `successChance` appartient a l ecoute et un fragment peut revenir corrompu quelle que soit la qualite de la cle retrouvee. L echec dit LAQUELLE des deux portes s est fermee - "cle acceptee, fragment corrompu" n est pas "cle fausse", et un enqueteur qui ne peut pas les distinguer n apprend rien des deux. Le serveur garde les reponses, verifie une solution soumise au lieu de croire un verdict, impose un plancher de temps sous lequel trois etapes ne peuvent pas etre honnetement resolues, et **debite la tentative a l ouverture du banc** : lire le puzzle et fermer le terminal etait un re-tirage gratuit.
- **Un chauffeur peut appeler son passager.** doc-taxijob donne au chauffeur le nom et l id joueur du client a l acceptation, et aucun numero : impossible de dire "je suis dehors" sans quitter le jeu. Le numero est resolu sur notre serveur - nos propres donnees - et propose sur la course acceptee. Reserve au metier taxi en service, coupable par `Config.Taxi.docCallClient`, et journalise. La limite est ecrite dans le config plutot que sous-entendue : l appariement vit dans la memoire de doc-taxijob, donc le serveur ne peut prouver que du DEMANDEUR qu il est chauffeur.

### Correctifs

- **Les appels ne coupaient pas a une barre, et voici pourquoi.** Trois causes empilees. Le seul levier etait de quitter et rejoindre le canal d appel de pma-voice - ce qui passe par son propre serveur, lequel recable ensuite chaque membre - pour un effet qui doit se produire en moins de 300 ms. Le client n apprenait jamais qui etait en face, donc aucun volume par joueur n etait possible. Et il n y avait aucune degradation continue : un appel parfaitement clair avec un trou de temps en temps ne s entend pas comme du mauvais reseau, il s entend comme quelqu un qui marque une pause. Une vraie reception a une barre est degradee EN PERMANENCE, et les coupures arrivent par-dessus. La ligne est maintenue basse via `MumbleSetVolumeOverrideByServerId` - local, immediat, sans aller-retour - au niveau de `volumeAtBars`, 0.20 a une barre et 0.55 a deux. La coupure est mutuelle : le cote qui lache le signale et le serveur verifie SA PROPRE mesure du signal avant de relayer, donc un client qui pretend etre a une barre sous une antenne est refuse.
- **Un appel termine pendant une coupure laissait l autre personne inaudible pour de bon.** La liberation lisait le correspondant sur `call`, et `call` est vide d abord - plus aucun id a restaurer, et ce joueur restait muet pour cet auditeur, sans rien a l ecran pour l expliquer, jusqu a sa reconnexion. Chaque id dont on baisse le volume est memorise au moment ou on le baisse.
- **Le terminal scientifique dessinait une ligne vide a la place d une photo.** Un message photo ne garde rien dans `body` - le fichier est dans `attachment` - et la requete ne le demandait pas. Une photo envoyee est souvent toute la raison d un mandat. Les images passent par le meme helper que le fil du telephone, donc un recadrage ou un filtre applique par l expediteur est ce que voit l enqueteur ; une position partagee est imprimee en coordonnees plutot que dessinee comme une image ; et un post social affiche la photo au lieu du mot "image", qui sur Snapmatic etait tout le post.
- **`v-phone:police:crack` remplissait la console.** Il attendait vingt secondes cote serveur alors que le client abandonne a dix : chaque dechiffrement ecrivait un timeout ET la vraie reponse arrivait a un callback deja jete - l enqueteur ne voyait le resultat dans aucun des deux cas. Le banc repond immediatement ; la route du tirage est plafonnee sous le timeout du client.
- **Un taxi commande via doc-taxijob n atteignait aucun telephone de chauffeur.** Son event `ReceiveCall` etait deja ecoute, deux fois, par des gestionnaires dont le commentaire pretendait lever une notification - aucun ne le faisait. Un seul ecouteur desormais, qui notifie.
- **Le suivi du passager restait sur "recherche d un chauffeur" toute la course.** L etat etait code en dur a `'pending'` : doc-taxijob ne repond pas a "ou en est ma course", il diffuse, et personne n ecoutait. La fin vient de `GetRatingState` - son autorite - et non du texte de sa notification, ecrit dans une locale illisible depuis une autre ressource. Le rail compte trois etapes sur doc-taxijob et non quatre : il n a pas d etat "a bord" distinct, cette etape ne pouvait jamais s allumer.
- **Zuber affichait des plats que personne ne peut acheter.** Un plat sans ligne de prix etait montre avec la mention "prix non defini", ce qui est juste pour un patron et du bruit pour un client - sur une carte doc-restaurant, deux plats commandables se perdaient parmi une douzaine de remplissages. Ils disparaissent de la carte et de la recherche inter-restaurants ; le nombre masque est indique en pied de carte, donc le fait utile au patron survit sans la ligne inutile au client.
- **Le champ de saisie Cipher etait dans la zone de l indicateur d accueil.** Avec 14 px de marge basse, le bouton d envoi etait dessine dans la boite de 26 px que reclame le geste systeme : l ensemble paraissait serre et les appuis proches partaient au geste.

---

## [1.4.2] - 2026-07-27

### Added (English first)

- **Taxi.** A free download that hails a ride, or drives one. On **doc-taxijob** it uses the six server callbacks and two events its own phone app used - a server callback is registered on the framework rather than the resource, so any client may call one, and doc-taxijob is not modified. Elsewhere it runs on `Config.Taxi` with its own ride queue, so it works on qb-core, ESX, ox and standalone. A passenger books, follows the ride through its four steps, settles up and rates the driver; a driver gets the queue with the nearest fare first and takes, starts and ends a ride. In config mode the fare is **measured** from where the passenger boarded to where the ride ended and priced from the config - a driver cannot name a price and a passenger cannot end their own ride to set one.
- **Zuber takes the loyalty scheme into account.** doc-restaurant was already sending the customer's card and the restaurant's tiers, and the app read neither - and its `submitOrder` reads `fidelityTierApplied`, which was never sent. Points were visible on its own tablet and impossible to spend from the phone. The checkout now shows the card, the points, and every tier the restaurant switched on; a tier that is not yet affordable is shown locked, because knowing the next one is forty points away is the reason to collect them. doc-restaurant re-checks the tier and consumes the points itself, so the app only ever offers what is already true.
- **Zuber shows dish pictures.** doc-restaurant resolves each item's own image and returns a file name; the folder is `Config.Zuber.imageBase`, defaulting to qb-inventory's, with ox, Quasar and lj documented. An absolute URL passes through untouched, and a missing image falls back to the app's own glyph.
- **A Zuber review can be read in full.** The list affords one line each and ellipsised, which is right for a list and useless for the only place an opinion can be read. Tapping one opens it with the stars drawn and the date.

### Fixed

- **Zuber showed a total nobody was charged.** With doc-restaurant running it added a delivery fee and a tip of its own on top of the restaurant's price: $130 of food was presented as $174. Neither was ever charged, because doc-restaurant's total IS the sum of its item prices. **The tip has been removed entirely** - its order callback does not read one, so a tip could not be honest on both providers - and the delivery fee and added tax are now confined to the config provider, which is the only mode where this app does the charging. A wrong total is the worst kind of bug in a shop: it is a number the player believes. Fifty-four combinations of basket, delivery and loyalty were checked against doc-restaurant's own arithmetic.
- **The tax line is doc-restaurant's own.** Its government tax is INSIDE the price - it splits the total into HT plus tax and pays the restaurant and the government separately - so the app shows it as "of which tax" rather than adding it. The formula is its own, HT = TTC / (1 + rate), verified to the cent against it. `Config.Zuber.docTaxRate` states the rate, because its config lives in its own resource.
- **Calls never broke up on a weak signal.** The effect had been built and could not work: `voice()` asked whether a `v-voice` resource was started, and there is no such resource - bridge/shared/compat.lua serves that name from a stub that drives pma-voice or SaltyChat. The check was false on every server and everything behind it was dead code, so the cut-out had no audible half at all. It asks `PhoneVoiceScript()` now. A short controller buzz was added with it, because most of a call is spent with the handset pocketed and a glitch drawn on a screen nobody is looking at is a glitch that did not happen - and `/phonevoice` prints the whole bad-line state, since "calls do not break up at one bar" had four possible causes and no way to tell them apart.
- **Bank Pro was unreachable on ESX.** The bridge answered `boss = false` unconditionally there and on ox, so `requireBoss` locked every ESX player out and read as the app being broken. A boss on ESX is the grade NAMED `boss` - the esx_society convention - and on ox it is the grade named in `Config.Compat.bossGrade`, because ox has no flag and nothing should be guessed.
- **"On duty" had three answers in three files.** `Bridge.OnDuty` is the one authority now: qb answers it, ESX and ox have no duty of their own so everybody holding the job is treated as on it - the safe direction, since the other one is an app that never works there at all - and a server that does track duty answers through `Config.Compat.hooks.onDuty`. The taxi queue, 911's responders and Zuber's kitchen notification all follow it.
- **Zuber promotions were invisible**, and an unpriced dish looked free. Its `promotions` is an ARRAY of `{ item, discount, title }` rows built with `table.insert`, read here as a map keyed by item, so every discounted price was the full one. A dish with no price row now reads as unavailable and says which - "$0" on a menu is a bug somebody will exploit.

### Ajouts (miroir francais)

- **Taxi.** Telechargement gratuit pour commander une course, ou en conduire. Sur **doc-taxijob** il utilise les six callbacks serveur et les deux events que son app telephone utilisait - un callback serveur est enregistre sur le framework et non sur la ressource, donc appelable par n importe quel client, et doc-taxijob n est pas modifie. Ailleurs il tourne sur `Config.Taxi` avec sa propre file, donc sur qb-core, ESX, ox et standalone. Le passager reserve, suit la course a travers ses quatre etapes, regle et note le chauffeur ; le chauffeur voit la file avec la course la plus proche d abord, et prend, demarre et termine une course. En mode config le tarif est **mesure** de la ou le passager est monte a la ou la course s arrete, puis calcule depuis le config - un chauffeur ne peut pas fixer un prix et un passager ne peut pas terminer sa propre course pour en fixer un.
- **Zuber prend en compte le programme de fidelite.** doc-restaurant envoyait deja la carte du client et les paliers du restaurant, et l app ne lisait ni l un ni l autre - et son `submitOrder` lit `fidelityTierApplied`, qui n etait jamais envoye. Les points etaient visibles sur sa tablette et impossibles a depenser depuis le telephone. Le recapitulatif affiche maintenant la carte, les points, et chaque palier active par le restaurant ; un palier pas encore atteint reste affiche et verrouille, parce que savoir que le suivant est a quarante points est toute la raison d en collecter. doc-restaurant revalide le palier et consomme les points lui-meme, donc l app ne propose jamais que ce qui est deja vrai.
- **Zuber affiche les images des plats.** doc-restaurant resout l image de chaque item et renvoie un nom de fichier ; le dossier est `Config.Zuber.imageBase`, par defaut celui de qb-inventory, avec ox, Quasar et lj documentes. Une URL absolue passe telle quelle, et une image absente retombe sur le glyphe de l app.
- **Un avis Zuber se lit en entier.** La liste ne peut offrir qu une ligne par avis et la tronquait, ce qui va pour une liste et ne va pas pour le seul endroit ou on peut lire une opinion. Un appui l ouvre avec les etoiles dessinees et la date.

### Correctifs

- **Zuber affichait un total que personne ne payait.** Avec doc-restaurant actif, il ajoutait ses propres frais de livraison et un pourboire par-dessus le prix du restaurant : 130 $ de repas etaient presentes comme 174 $. Aucun des deux n etait preleve, puisque le total de doc-restaurant EST la somme de ses prix. **Le pourboire a ete retire entierement** - son callback de commande n en lit aucun, donc un pourboire ne pouvait pas etre honnete sur les deux fournisseurs - et les frais de livraison comme la taxe ajoutee sont desormais reserves au fournisseur config, le seul mode ou cette app encaisse. Un total faux est le pire bug d une boutique : c est un chiffre que le joueur croit. Cinquante-quatre combinaisons de panier, livraison et fidelite ont ete verifiees contre l arithmetique de doc-restaurant.
- **La ligne de taxe est celle de doc-restaurant.** Sa taxe gouvernementale est INCLUSE dans le prix - il repartit le total en HT plus taxe et paie le restaurant et le gouvernement separement - donc l app l affiche en "dont taxe" plutot que de l ajouter. La formule est la sienne, HT = TTC / (1 + taux), verifiee au centime contre elle. `Config.Zuber.docTaxRate` indique le taux, puisque son config vit dans sa propre ressource.
- **Les appels ne coupaient jamais sur un reseau faible.** L effet etait ecrit et ne pouvait pas fonctionner : `voice()` demandait si une ressource `v-voice` etait demarree, or elle n existe pas - bridge/shared/compat.lua sert ce nom depuis un stub qui pilote pma-voice ou SaltyChat. Le test etait faux sur tous les serveurs et tout ce qui suivait etait du code mort, donc la coupure n avait aucune moitie audible. Il demande `PhoneVoiceScript()` maintenant. Une courte vibration manette a ete ajoutee avec, parce que le telephone passe le plus clair d un appel dans la poche et qu un scintillement dessine sur un ecran que personne ne regarde n a pas eu lieu - et `/phonevoice` affiche tout l etat de la ligne, puisque "les appels ne coupent pas a une barre" avait quatre causes possibles et aucun moyen de les distinguer.
- **Bank Pro etait inaccessible sur ESX.** Le bridge repondait `boss = false` sans condition la et sur ox, donc `requireBoss` verrouillait tous les joueurs ESX et cela se lisait comme une app cassee. Un patron sur ESX est le grade NOMME `boss` - la convention esx_society - et sur ox c est le grade indique dans `Config.Compat.bossGrade`, parce que ox n a aucun drapeau et que rien ne doit etre devine.
- **"En service" avait trois reponses dans trois fichiers.** `Bridge.OnDuty` est desormais la seule autorite : qb y repond, ESX et ox n ont pas de notion de service donc tout le monde qui tient le metier y est - la direction sure, puisque l autre donne une app qui ne fonctionne jamais la-bas - et un serveur qui suit le service repond via `Config.Compat.hooks.onDuty`. La file du taxi, les secours du 911 et la notification cuisine de Zuber suivent la meme reponse.
- **Les promotions Zuber etaient invisibles**, et un plat sans prix passait pour gratuit. Son `promotions` est un TABLEAU de lignes `{ item, discount, title }` construit par `table.insert`, lu ici comme une map indexee par item, donc chaque prix remise affichait le prix plein. Un plat sans ligne de prix se lit maintenant comme indisponible et dit lequel - "0 $" sur une carte est un bug que quelqu un exploitera.

---

## [1.4.1] - 2026-07-27

### Added (English first)

- **Zuber.** Food ordered from the phone, as a free download. It does what doc-restaurant's own phone app did - restaurants, menus, promotions, loyalty, reviews, a basket - rebuilt on this phone's components, plus the four things that app did not have: a live order tracker, a history you can repeat an order from in one tap, favourites with a search across every restaurant's menu, and a tip. **doc-restaurant is not modified.** Everything its app needed is published as QB *server* callbacks, which are registered on the framework rather than on the resource, so any client may call them - and that is the whole integration. Its order table is READ for the history it never showed back, and read is all. Where doc-restaurant is not running, Zuber runs on `Config.Zuber.restaurants` with its own orders table and its own money path, which is what makes it worth installing on an ESX, ox or standalone server. In config mode a line is priced from the config and never from the page, quantities are clamped, the tip is capped twice, the debit fails closed, and an order that cannot be recorded is refunded.
- **doc-banking is supported.** Its export set is qb-banking's exactly - `AddMoney`, `RemoveMoney`, `GetAccountBalance`, `CreateBankStatement` with the same signatures and the same `bank_accounts` / `bank_statements` tables - so Bank and Bank Pro read and write it on all six paths: a society balance, a debit, a credit, the personal statement, a company statement, and writing a statement line. Nothing in doc-banking is modified.
- **Bank Pro: the companies are a list you write.** `Config.BankPro.payees` is the whitelist and the display order at once - only what is on it can be reached by a transfer and only what is on it is shown, so a server with forty jobs no longer puts forty rows of `mechanic2`, `bobcat`, `farming` in front of a business owner. An entry is either the account (`'ambulance'`) or the account with the name to show (`{ account = 'mechanic', label = 'Los Santos Customs' }`), and the two may be mixed. A name not given falls back to the job's own label from your framework, then to the key tidied. The same list is re-read on the server when a transfer is made, so a destination the page invented is refused.
- **Bank Pro: a separate Transfer, and no cash.** Pay is the payroll and lists only employees; Transfer sends money out of the business to a private individual or another company. Every movement is between BANK accounts - nothing in the app puts a note in or takes one out of a pocket.

### Fixed

- **Statement dates were wrong by decades.** A statement's timestamp arrives in seconds from one script and in milliseconds from another - qb-banking and doc-banking both store `os.time() * 1000`, and oxmysql turns a DATETIME into a millisecond epoch. Read in the wrong unit, a line dated today came out as January 1970, which is why one statement showed "Jan 21", "Nov 15" and "Nov 7" in an order that made no sense. The unit is now decided by magnitude, on the server and again in the page: 1e11 seconds is the year 5138 and 1e11 milliseconds is 1973, and no real statement sits between them.
- **Adding a dish in Zuber redrew the whole screen.** It rebuilt the hero, every category, every row and every listener, so a tap read as the page flashing and the scroll jumped back to the top on the second dish. Only the basket bar is redrawn now, with a brief tint on the row that was tapped - an acknowledgement belongs where the finger landed.
- **Zuber never asked who was allowed to leave a review.** doc-restaurant unlocks a rating after a delivered order and keeps that decision to itself; the app was not asking, so the button appeared for nobody. It asks now, shows what you already said, and offers to change it. Reviews are readable at nought votes too - "nobody has said anything yet" is an answer, and hiding the button made a new restaurant look broken.
- **Zuber sent doc-restaurant the wrong field names.** Its callbacks read `etoiles`, `commentaire` and `orderComment`; the English names were rating every restaurant at nought and dropping every order note. Found by checking each call against its own source rather than assuming, which is also how it was confirmed that it fills in the customer's name, phone and citizen id itself - deliberately, so a client cannot order as somebody else.
- **911 was missing and Bank Pro was green on servers that updated.** Both fixes had been made in `config.lua`, which is the one file an update does not replace - correctly, because it is the operator's. So neither reached a server that already had the phone. What must be true is now stated in code: `ALWAYS_REQUIRED` on the server is the floor for what is installed and unremovable, and the home screen, folder preview, store and staff menu resolve an app's tile by its own id rather than by whatever the config row's icon says.

### Ajouts (miroir francais)

- **Zuber.** Commander a manger depuis le telephone, en telechargement gratuit. Fait ce que faisait l application telephone de doc-restaurant - restaurants, cartes, promotions, fidelite, avis, panier - reconstruit avec les composants de ce telephone, plus les quatre choses qui manquaient : un suivi de commande en direct, un historique d ou refaire une commande en un appui, des favoris avec une recherche dans la carte de tous les restaurants, et un pourboire. **doc-restaurant n est pas modifie.** Tout ce dont son app avait besoin est publie en *callbacks serveur* QB, enregistres sur le framework et non sur la ressource, donc appelables par n importe quel client - c est toute l integration. Sa table de commandes est LUE pour l historique qu il ne montrait jamais, et lue, c est tout. La ou doc-restaurant ne tourne pas, Zuber fonctionne sur `Config.Zuber.restaurants` avec sa propre table et son propre chemin d argent, ce qui le rend utile sur un serveur ESX, ox ou standalone. En mode config le prix d une ligne vient du config et jamais de la page, les quantites sont bornees, le pourboire plafonne deux fois, le debit echoue ferme, et une commande non enregistree est remboursee.
- **doc-banking est pris en charge.** Sa surface d exports est exactement celle de qb-banking - `AddMoney`, `RemoveMoney`, `GetAccountBalance`, `CreateBankStatement`, memes signatures, memes tables `bank_accounts` / `bank_statements` - donc Bank et Bank Pro le lisent et l ecrivent sur les six chemins : solde de societe, debit, credit, releve personnel, releve d entreprise, ecriture de ligne. Rien n est modifie chez lui.
- **Bank Pro : les entreprises sont une liste que vous ecrivez.** `Config.BankPro.payees` est a la fois la liste blanche et l ordre d affichage - seul ce qui y figure peut recevoir un virement et seul ce qui y figure est montre, donc un serveur avec quarante metiers ne met plus quarante lignes de `mechanic2`, `bobcat`, `farming` devant un patron. Une entree est soit le compte (`'ambulance'`), soit le compte et le nom a afficher (`{ account = 'mechanic', label = 'Los Santos Customs' }`), et les deux se melangent. Un nom absent retombe sur le libelle du metier chez votre framework, puis sur la cle nettoyee. La meme liste est relue cote serveur au moment du virement, donc une destination inventee par la page est refusee.
- **Bank Pro : un virement distinct, et plus d especes.** Payer est la paie et ne liste que les employes ; Virement sort de l argent vers un particulier ou une autre entreprise. Tous les mouvements sont entre comptes BANCAIRES - rien dans l app ne prend ni ne met un billet dans une poche.

### Correctifs

- **Les dates des releves etaient fausses de plusieurs decennies.** L horodatage arrive en secondes chez un script et en millisecondes chez un autre - qb-banking et doc-banking stockent tous deux `os.time() * 1000`, et oxmysql transforme un DATETIME en epoch millisecondes. Lu dans la mauvaise unite, une ligne datee d aujourd hui ressortait en janvier 1970, d ou un releve affichant « Jan 21 », « Nov 15 » et « Nov 7 » dans un ordre incomprehensible. L unite est desormais decidee par la magnitude, cote serveur et de nouveau dans la page : 1e11 secondes c est l an 5138 et 1e11 millisecondes c est 1973, aucun releve reel ne se trouve entre les deux.
- **Ajouter un plat dans Zuber redessinait tout l ecran.** Le hero, toutes les categories, toutes les lignes et tous les ecouteurs etaient reconstruits : un appui se lisait comme un clignotement de la page, et le defilement remontait en haut au deuxieme plat. Seule la barre du panier est redessinee maintenant, avec une teinte brieve sur la ligne touchee - un accuse de reception va la ou le doigt s est pose.
- **Zuber ne demandait jamais qui avait le droit de laisser un avis.** doc-restaurant debloque la note apres une commande livree et garde cette decision pour lui ; l app ne la demandait pas, donc le bouton n apparaissait pour personne. Elle la demande, affiche ce que vous avez deja dit, et propose de le modifier. Les avis sont lisibles meme a zero vote - « personne n a encore rien dit » est une reponse, et cacher le bouton faisait passer un nouveau restaurant pour casse.
- **Zuber envoyait a doc-restaurant les mauvais noms de champs.** Ses callbacks lisent `etoiles`, `commentaire` et `orderComment` ; les noms anglais notaient chaque restaurant a zero et perdaient chaque commentaire de commande. Trouve en verifiant chaque appel contre sa source plutot qu en le supposant - c est aussi comme cela qu il a ete confirme qu il remplit lui-meme le nom, le telephone et le citizenid du client, volontairement, pour qu un client ne puisse pas commander a la place d un autre.
- **911 manquait et Bank Pro etait verte sur les serveurs mis a jour.** Les deux correctifs avaient ete faits dans `config.lua`, le seul fichier qu une mise a jour ne remplace pas - a juste titre, il appartient a l operateur. Aucun des deux n atteignait donc un serveur qui avait deja le telephone. Ce qui doit etre vrai est desormais ecrit dans le code : `ALWAYS_REQUIRED` cote serveur est le plancher de ce qui est installe et non supprimable, et l ecran d accueil, l apercu de dossier, le store et le menu staff resolvent la pastille d une app par son propre identifiant plutot que par l icone de sa ligne de config.

---

## [1.4.0] - 2026-07-27

### Added (English first)

- **911.** A new app, installed by default and not removable. Pick a service, pick a reason - or write your own - and everybody working that service receives it on their own phone, with a map pin that appears by itself and flashes until somebody answers it. The responder takes it, is routed to it, can ring the caller back, and closes it. **The caller is told when somebody takes their alert**, because a person who shouted for help and heard nothing back cannot tell "on their way" from "nobody is coming", and will shout again - which is how a queue fills with the same emergency four times. Anonymous reporting is on by default and the anonymity is enforced on the server, so a page that never receives a name cannot draw one. Everything is configurable per service: which jobs, on duty only, minimum grade, the reasons offered, the cooldown, how many alerts one person may have open, the blip (a point or an area to search, what clears it and when), the sound, and what the caller is told. Exports let a shop till under robbery or a downed player raise one - see API.md.
- **FruitCharge.** A paid download, $200 from the bank. It lists every public charger with its price and distance, routes you to one, and is where a paid charger is accepted from - including an **auto-accept** for a regular, with a price ceiling so a habit picked up at a $40 kiosk cannot quietly clear a $5,000 one. The operator's cap always wins over the player's. Standing at a paid charger without the app now sends a notification that opens the FruitStore rather than an offer, because there was nothing to accept an offer with.
- **A call on one bar breaks up.** The voice really cuts out - the phone leaves the call channel and rejoins it, so both ends hear the break rather than one side seeing a decoration - and the screen stutters and hisses while it does. A line that bad can drop the call outright. All of it is `Config.Calls.badSignal`, and the stutter respects `prefers-reduced-motion`.
- **Positions can be written as `vector3(...)`.** Every table in the config that names a place accepts `coords = vector3(1077.19, 4340.16, 226.23)` as well as `x`/`y`/`z`. `vector4` (the heading is kept), `vector2` and a plain `{ x, y, z }` array all work. That is the shape every other script and every coordinate-copying tool hands you, and retyping one into three fields is a step whose only possible outcome is a typo.
- **A house can be found from the phone.** Tapping your own property in the Property app sets the waypoint to its door immediately. The position is now read from **every** supported housing script rather than only qb-houses: the shapes they actually use are recognised - a JSON column, a nested `door_data`, an `entering` field - and for Quasar, whose coordinates live behind an escrowed core, the row is looked up in a table found by checking the database rather than by guessing a name.
- **Bank Pro: a separate Transfer.** Pay is the payroll and lists only employees; Transfer sends money out of the business to a private individual or another company. Same money path, different intent, and worth its own button - paying an employee and wiring a stranger are not the same decision.

### Fixed

- **A long sheet was sliced instead of scrolling.** Every sheet in the phone taller than its cap had its contents COMPRESSED to fit rather than scrolling, and because a card clips what overflows it, the rows inside were cut off at the top and bottom. Nothing overflowed, so nothing scrolled, so what had been cut was unreachable. It showed up on the 911 reason list, which is seven rows and a toggle, but it was every long sheet in the phone.
- **Licence names in the Wallet ignored the config.** `L()` returns a humanised key when a string is missing rather than the key itself, so the test that chose between a translation and the configured label was true for every missing key - and the configured name was unreachable. Every server saw `Lic Weapon` where it had written `Permis de Port d'Arme`. The same mistake, inverted, was hiding the generic label in the Music app. Both now ask the string table directly.
- **The staff phone-view acted on the staff member's own money.** `Core.GetPlayer` is wrapped, so everything reached through a player object followed the held character - but the money bridges take a SOURCE, so the Bank app showed the staff member their own balance, and a transfer would have moved their own money with somebody else's name on the screen. The balance, the statement, transfers, Bank Pro, an app purchase and a mail domain all follow the held character now. Paid charging deliberately does not: that offer is about a charger the staff member is standing at.
- **"No service" and "charging" took up to twenty seconds to appear.** Signal and charging shared the battery's twenty-second tick, so a step change tied to a position was answered on the clock of a value that moves by a percent every few minutes. They are on their own two-second tick now, the charger is measured once and shared, and a call ends when the signal goes rather than up to twenty seconds later. The battery arithmetic is unchanged: the same 72 hours at any tick rate.
- **The map pin for a 911 alert was labelled `ph.911_r_violence`.** A reason travels as a locale key so it reads in each player's own language; the blip name was drawing the key verbatim.
- **An emailed photo reached nobody, including the sender.** Picking a photo from the gallery reopened the attachment screen with an empty URL field, so the obvious next tap - the tinted Use button - read that empty field and overwrote the photo with nothing. Picking now closes the screen, and Use with nothing typed means "keep what I have". Forwarding a mail also keeps its picture.
- **The phone reset itself inside other resources' menus.** With the phone closed, the watchdog ran a full reset to release a stale cursor flag - and a full reset clears the ped's secondary task, which belongs to whatever the player is actually doing. It releases the focus and nothing else now, and says so only when `Config.Watchdog.debug` is on.
- **`vector3` in the config crashed the resource on start.** A CFX vector raises for any key it does not have, so reading `v.w` on a `vector3` took the whole config file down with it. Each shape is now asked only for what it has.
- **Bank Pro was green.** It wears the purple of a company account, so a boss glancing at the two bank apps can never mistake which account is on screen. Cash is gone from it entirely - money moves between bank accounts, never in or out of a pocket - and the history is capped at 50, configurable.
- **Mechanics are no longer a 911 service.** A breakdown is not an emergency, and a queue that mixes a tow with a shooting is a queue nobody reads at the top. The entry is still in the config, commented, for a server that disagrees.

### Ajouts (miroir francais)

- **911.** Nouvelle application, installee par defaut et impossible a supprimer. On choisit un service, un motif - ou on ecrit le sien - et toutes les personnes en poste dans ce service la recoivent sur leur telephone, avec un point qui apparait tout seul sur la carte et clignote tant que personne n'a repondu. Le secouriste la prend, s'y fait guider, peut rappeler l'appelant, puis la cloture. **L'appelant est prevenu quand quelqu'un prend son alerte** : sans cela, impossible de distinguer "on arrive" de "personne ne vient", et le reflexe est de renvoyer l'alerte - c'est ainsi qu'une file se remplit quatre fois de la meme urgence. Le signalement anonyme est actif par defaut et l'anonymat est applique cote serveur : une page qui ne recoit jamais de nom ne peut pas en afficher un. Tout se configure par service : quels metiers, en service seulement, grade minimum, motifs proposes, delai, nombre d'alertes ouvertes par personne, le blip (un point ou une zone a fouiller, ce qui l'efface et quand), le son, et ce qui est dit a l'appelant. Des exports permettent a une caisse braquee ou a un joueur a terre d'en lancer une - voir API.md.
- **FruitCharge.** Telechargement payant, 200 $ en banque. Liste toutes les bornes publiques avec prix et distance, place l'itineraire, et c'est la qu'une borne payante s'accepte - avec une **acceptation automatique** et un plafond de prix, pour qu'une habitude prise sur un kiosque a 40 $ ne vide pas discretement un compte sur une borne a 5 000 $. Le plafond de l'operateur prime toujours sur celui du joueur. Sans l'application, une borne payante envoie desormais une notification qui ouvre le FruitStore au lieu d'une offre, puisqu'il n'y avait rien pour l'accepter.
- **Un appel a une barre coupe.** La voix se coupe vraiment - le telephone quitte le canal d'appel et le rejoint, donc les deux extremites entendent la coupure au lieu d'un simple effet visuel - avec un scintillement et un souffle a l'ecran. Une ligne assez mauvaise peut faire raccrocher. Tout est dans `Config.Calls.badSignal`, et le scintillement respecte `prefers-reduced-motion`.
- **Les positions s'ecrivent en `vector3(...)`.** Toutes les tables du config qui designent un lieu acceptent `coords = vector3(1077.19, 4340.16, 226.23)` autant que `x`/`y`/`z`. `vector4` (le cap est conserve), `vector2` et un tableau `{ x, y, z }` fonctionnent aussi. C'est la forme que tous les autres scripts et tous les outils de copie de coordonnees donnent, et la retaper en trois champs est une etape dont le seul resultat possible est une faute de frappe.
- **On retrouve sa maison depuis le telephone.** Toucher son logement dans l'application place immediatement l'itineraire vers sa porte. La position est maintenant lue depuis **tous** les scripts de logement pris en charge, plus seulement qb-houses : les formes qu'ils utilisent reellement sont reconnues - colonne JSON, `door_data` imbrique, champ `entering` - et pour Quasar, dont les coordonnees vivent derriere un coeur chiffre, la ligne est retrouvee dans une table detectee en interrogeant la base plutot qu'en devinant un nom.
- **Bank Pro : un virement distinct.** "Payer" est la paie et ne liste que les employes ; "Virement" sort de l'argent de l'entreprise vers un particulier ou une autre entreprise. Meme chemin d'argent, intention differente, et cela merite son bouton : payer un employe et virer a un inconnu ne sont pas la meme decision.

### Correctifs

- **Une feuille longue etait tranchee au lieu de defiler.** Toute feuille du telephone plus haute que son plafond voyait son contenu COMPRESSE pour rentrer au lieu de defiler, et comme une carte rogne ce qui deborde, les lignes a l'interieur etaient coupees en haut et en bas. Rien ne debordait, donc rien ne defilait, donc ce qui avait ete coupe etait inatteignable. C'est apparu sur la liste des motifs du 911 - sept lignes et un interrupteur - mais cela touchait toutes les feuilles longues du telephone.
- **Les noms de permis ignoraient le config.** `L()` renvoie une cle embellie quand une chaine manque, pas la cle elle-meme : le test qui choisissait entre une traduction et le libelle configure etait donc vrai pour toute cle absente, et le nom configure inatteignable. Chaque serveur voyait `Lic Weapon` la ou il avait ecrit `Permis de Port d'Arme`. La meme erreur, inversee, masquait le libelle generique dans Musique. Les deux interrogent maintenant la table de traduction directement.
- **Le controle du telephone par le staff agissait sur l'argent du staff.** `Core.GetPlayer` est detourne, donc tout ce qui passe par l'objet joueur suivait le personnage tenu - mais les ponts financiers prennent une SOURCE : l'application Banque montrait au staff son propre solde, et un virement aurait deplace son propre argent avec le nom d'un autre a l'ecran. Le solde, le releve, les virements, Bank Pro, l'achat d'une app et l'achat d'un domaine mail suivent desormais le personnage tenu. Les bornes payantes non, volontairement : cette offre concerne une borne ou le staff se trouve physiquement.
- **"Aucun reseau" et "en charge" mettaient jusqu'a vingt secondes a apparaitre.** Le reseau et la charge partageaient le tick de vingt secondes de la batterie : un changement d'etat lie a une position etait donc traite a l'horloge d'une valeur qui bouge d'un pourcent toutes les quelques minutes. Ils ont leur propre tick de deux secondes, la borne est mesuree une seule fois et partagee, et un appel se coupe quand le reseau tombe plutot que jusqu'a vingt secondes apres. L'arithmetique de la batterie est inchangee : les memes 72 heures quelle que soit la cadence.
- **Le point de carte d'une alerte 911 affichait `ph.911_r_violence`.** Un motif voyage comme cle de locale pour s'afficher dans la langue de chaque joueur ; le nom du blip peignait la cle telle quelle.
- **Une photo envoyee par mail n'arrivait a personne, expediteur inclus.** Choisir une photo dans la galerie reaffichait l'ecran de piece jointe avec le champ URL vide, si bien que le geste suivant evident - le bouton "Utiliser" - lisait ce champ vide et ecrasait la photo par rien. Choisir referme maintenant l'ecran, et "Utiliser" sans rien taper veut dire "garde ce que j'ai". Transferer un mail conserve aussi son image.
- **Le telephone se reinitialisait dans les menus d'autres ressources.** Telephone ferme, le chien de garde lancait une reinitialisation complete pour liberer un simple indicateur de curseur - et une reinitialisation complete efface la tache secondaire du ped, qui appartient a ce que le joueur fait vraiment. Il ne libere plus que le focus, et ne le dit que si `Config.Watchdog.debug` est actif.
- **`vector3` dans le config faisait planter la ressource au demarrage.** Un vecteur CFX leve une erreur pour toute cle qu'il ne possede pas : lire `v.w` sur un `vector3` emportait donc tout le fichier de config. Chaque forme n'est plus interrogee que sur ce qu'elle possede.
- **Bank Pro etait verte.** Elle porte le violet du compte d'entreprise, pour qu'un patron regardant les deux applications bancaires ne puisse jamais se tromper de compte. Les especes en ont disparu - l'argent circule entre comptes bancaires, jamais depuis ou vers une poche - et l'historique est plafonne a 50, configurable.
- **Les mecaniciens ne sont plus un service du 911.** Une panne n'est pas une urgence, et une file qui mele un remorquage et une fusillade est une file que personne ne lit en haut. L'entree reste dans le config, commentee, pour un serveur qui n'est pas d'accord.

---

## [1.3.6] - 2026-07-27

### Added (English first)

- **Bank Pro: the company account, on the phone.** The Bank app is a person's money; this is a business's, for the character who runs it. Deposit takings, withdraw to your own account, pay an employee, pay **anybody else who is connected** - a contractor, a supplier, somebody owed a favour - or move money to another company. **There are no phone numbers in it**: a company is paid by account and a person by who they are, because a business transfer addressed by number is one that can go to a stranger with a SIM. In the store rather than on the home screen, since most characters do not run a business. Behind `Config.BankPro`: which jobs, boss only or a minimum grade, what may be withdrawn, who may be paid, per-movement limits. The account name is always **derived from the job the framework says the character holds** - the page never names one - and every movement fails closed: a credit that fails after a confirmed debit is put back, because the one outcome that is not acceptable is money that stopped existing.
- **The phone's bank history and the bank's own are one history.** The phone now reads qb-banking's `bank_statements` - the same table its UI reads - and **writes into it** for every movement it makes. A transfer made on the phone shows at the ATM, and everything done at the ATM shows on the phone. Amounts there are unsigned with the direction in a separate column, so the sign is put back rather than showing a withdrawal as money arriving.
- **`/phonecharge` and `/phonevoice`.** "The battery charges for ever" and "nobody can hear anybody" are each one report with five possible causes and no way for the person reporting it to tell them apart. Each command prints the one that fired.

### Fixed

- **The battery charged for ever after leaving a house.** `house ~= nil and house ~= false` was the test for "am I home", and in Lua an empty table is truthy - so are `0`, `''` and `'none'`. Whatever Quasar's `getCurrentHouse()` answers with when you are outside, it is not one of the two things that test looked for, so the phone believed the player was at home until they reconnected. The answer has to be **specific** now - a name, an id, a table that names something - and the flag is re-asserted every minute rather than only when it changes, because "write only on change" makes one missed write permanent.
- **A charging claim from another script no longer outlives the script.** `SetCharging(src, true)` had no expiry and is the first thing the battery tick reads, so a script that crashed or forgot its own unplug path charged a phone for the rest of the session. It takes a two-minute lease now, renewed by each call - which is nothing to a script that runs a loop, and everything to one that has gone away.
- **The phone announced "reset" during character selection.** A regression from 1.3.5: `playerSpawned` fires several times while a character loads, and the automatic reset printed a line each time. Automatic resets are silent, and they no longer run at all when there is nothing to reset. `/refreshphone` still answers, because that one was asked for.
- **The watchdog fired on other resources' menus.** Also from 1.3.5, and worse than noise: `IsNuiFocused()` answers for the whole game, so every shop, inventory and menu on the server looked like a stuck phone. It printed a line every two seconds and ran a full reset, which clears the ped's secondary task - somebody else's animation. `SetNuiFocus` is per-resource, so the phone now tracks what it took and ignores everything else.
- **Pausing the music appeared to reload the app, because it did.** The button called a re-render that begins by replacing the whole body with "Loading", then re-reads the library, the playlists and the deck. For one glyph. Pause repaints the two play buttons and the status line; the volume rocker moves the slider and nothing else; ten other repaints no longer blank a screen that is already drawn. A change of screen still shows the loader, because there it is telling the truth.
- **Text in the Music app was unreadable.** Labels at 8px, 8.5px and 9px on a phone that draws at 372 real pixels wide. Nothing carrying information is under 11px now, titles are 14.5px, and no text fades below 62%.
- **The player's lower half.** Three transport controls laid out as `1fr 72px 1fr` across 78% of the screen: the skips were pushed to the edges and the play button floated alone in the middle. They are an evenly spaced row now. The status line is a pill rather than a caption pinned to a rule, the three actions are one surface split by hairlines rather than three cards with three shadows, and stopping is a line of text rather than a fourth slab competing with them.
- **The control centre's toggles were ovals.** `aspect-ratio: auto` with `height: 100%` stretches a pill to fill a cell wider than it is tall, and `border-radius: 50%` on a rectangle is an ellipse. They are circles. The close button was pinned to the corner above the text beside it and is now centred on its row with room around it, the cards are rounder, and the sliders' radius is exactly half their width - a stadium rather than a nearly.
- **Text in the forensics terminal ran outside its panel** - a long URL or an unbroken run has nothing to break on, and a flex child will not shrink below its content unless told. Measured at zero overflow.
- **Two ways a bystander's voice channel could be taken.** Somebody already on their own call was joined to a stranger's channel, which dropped their conversation; and switching a speaker off anywhere nearby reset the voice channel of everybody in earshot, whether or not they had ever joined it - so a stranger across the street could hang up on you. Neither can happen now. **A speaker is two-way** and always was: on pma-voice, joining a call channel wires every member to every other one in both directions, so the far end hears the people around you. The comment claiming otherwise was wrong and is gone.

### Ajouts / Correctifs (miroir francais)

- **Bank Pro : le compte d'entreprise, sur le telephone.** L'application Banque, c'est l'argent d'une personne ; celle-ci, celui d'une entreprise, pour le personnage qui la dirige. Deposer la recette, retirer sur son compte, payer un employe, payer **n'importe qui d'autre en ligne**, ou virer vers une autre entreprise. **Aucun numero de telephone dedans** : une entreprise se paie par compte et une personne par qui elle est. Dans le store, pas sur l'ecran d'accueil. Le nom du compte est toujours **derive du metier que le framework attribue au personnage** - la page n'en nomme jamais un - et chaque mouvement echoue fermé : un credit qui echoue apres un debit confirme est remis.
- **L'historique du telephone et celui de la banque n'en font qu'un.** Le telephone lit desormais `bank_statements` de qb-banking - la table que lit son interface - et **y ecrit** a chaque mouvement.
- **`/phonecharge` et `/phonevoice`** : chacun affiche laquelle des cinq causes possibles s'est declenchee.
- **La batterie chargeait indefiniment apres etre sorti d'un logement.** Le test etait `house ~= nil and house ~= false` - or en Lua une table vide est vraie, `0` aussi, `''` aussi. La reponse doit desormais etre **specifique**, et le drapeau est reecrit chaque minute et pas seulement quand il change.
- **Une charge posee par un autre script n'y survit plus** : elle prend un bail de deux minutes, renouvele a chaque appel.
- **Le telephone annoncait « reinitialise » pendant la selection de personnage** - regression de la 1.3.5. Les reinitialisations automatiques sont muettes.
- **Le chien de garde se declenchait sur les menus des autres ressources** - `IsNuiFocused()` repond pour tout le jeu. Le telephone ne suit plus que ce qu'il a pris lui-meme.
- **Mettre la musique en pause semblait recharger l'application** : c'etait le cas. La pause ne repeint plus que les deux boutons et la ligne d'etat ; le volume ne bouge que le curseur.
- **Le texte de l'application Musique etait illisible** (8 px). Plus rien d'informatif sous 11 px, titres a 14,5 px.
- **Le bas du lecteur** : commandes en rangee reguliere, ligne d'etat en pastille, trois actions sur une seule surface, arret en simple ligne de texte.
- **Les bascules du centre de controle etaient des ovales.** Ce sont des cercles. Bouton fermer centre sur sa rangee, cartes plus rondes.
- **Le texte du terminal scientifique sortait de son cadre** - debordement mesure a zero.
- **Deux facons de confisquer le canal vocal d'un tiers**, toutes deux corrigees. **Le haut-parleur est bidirectionnel** et l'a toujours ete : sur pma-voice, rejoindre un canal d'appel relie chaque membre a tous les autres dans les deux sens.

---

## [1.3.5] - 2026-07-26

### Fixed (English first)

- **The camera's own anti-stuck guard had never once run.** `camActive` was declared at the top of `client/main.lua` deliberately - two guard threads above the camera block read it - and then declared **again** inside that block. Everything below the second declaration wrote one variable while both guards read another that stayed false for ever. So the guard whose comment reads "camera flagged on with nothing running it... that state has no exit keys and no cursor, and it is the phone a player had to reconnect to leave" could not fire, and `camModeOff()` set a flag the camera loop was not looking at - meaning closing the phone could not stop the camera either. Two guards written for exactly the failure players report, both disabled by one shadowing line. There is one `camActive` now, and a check parses every file for a file-level local declared twice.
- **A NUI callback that raised never answered, and the page waited for ever.** That is the loading screen with no end. Every callback is wrapped once now: a raise answers `{ error = 'x' }`, which the page already knows how to draw, and prints the callback's name so the next report arrives with its own diagnosis. The page will not wait for ever either - every request has a ceiling, generous enough that a photo upload or a recording finishes normally.
- **Text in the forensics terminal ran outside its panel.** `word-break: break-word` breaks a long word; it does not stop an unbroken run - a URL, a base64 blob - from pushing its row wider than the box. Every part of a row that holds somebody else's text may now shrink and break, and the exhibit card reserves room for the button that sits over its corner. Measured at zero overflow with a name, a URL and a wall of characters that previously escaped.
- **The Garage was still showing spawn codes.** The label resolved in 1.3.3 was dropped by the row normaliser in `server/apps.lua`, which rebuilds each row field by field - so a field it does not name is a field the app never sees. It is carried through now, and resolved there as well for rows that never went through the bridge at all (Quasar's export, the operator hook).

### Added

- **Nets under the phone**, in one file, because "stuck in the phone" is one report with three causes. A watchdog releases the cursor when it is held and nothing on this phone wants it - two consecutive checks, so the frame between opening and being open is not mistaken for a stuck phone. Dying closes it, rather than leaving a handset over a death screen that cannot be clicked through. Respawning resets it, because the ped it was attached to no longer exists. The forensics terminal now watches for Escape in Lua as well as in the page: closing was the page's job, which works right up until the page is what broke.
- **An unstick key**, unbound by default so it takes nothing from anybody, in Settings › Key Bindings › FiveM. `/refreshphone` still works and is still the thing to tell a player.
- **`Config.Watchdog`**, with each net switchable for a server that finds one fighting its own scripts.

### Correctifs / Ajouts (miroir francais)

- **Le garde anti-blocage de l'appareil photo n'avait jamais fonctionne.** `camActive` etait declare en haut de `client/main.lua` - deliberement, car deux threads de garde au-dessus du bloc camera le lisent - puis declare **une seconde fois** dans ce bloc. Tout ce qui suit la seconde declaration ecrivait une variable pendant que les deux gardes en lisaient une autre, restee fausse pour toujours. Le garde ecrit pour exactement la panne que les joueurs signalent ne pouvait donc pas se declencher, et `camModeOff()` ne pouvait pas arreter la camera. Il n'y a plus qu'un `camActive`, et une verification analyse chaque fichier a la recherche d'un local declare deux fois.
- **Une callback NUI qui levait une erreur ne repondait jamais, et la page attendait indefiniment** - c'est l'ecran de chargement sans fin. Chaque callback est desormais enveloppee : une erreur repond `{ error = 'x' }` et affiche le nom de la callback fautive. La page n'attend plus indefiniment non plus.
- **Le texte du terminal scientifique sortait de son cadre.** Tout element d'une ligne qui contient du texte d'autrui peut desormais retrecir et se couper. Debordement mesure a zero.
- **Le Garage affichait encore les codes de spawn** : le libelle etait perdu par le normaliseur de lignes, qui reconstruit chaque ligne champ par champ.
- **Des filets de securite**, dans un seul fichier : un chien de garde libere le curseur quand il est retenu sans rien a l'ecran, mourir ferme le telephone, reapparaitre le reinitialise, et le terminal scientifique surveille Echap depuis Lua aussi.
- **Une touche de deblocage**, non assignee par defaut, dans Parametres > Raccourcis > FiveM.

---

## [1.3.4] - 2026-07-26

### Fixed (English first)

- **The weather widget showed the game's hour while the status bar above it showed the real one.** 19:59 in the status bar and 09:10 in the tile six centimetres under it - a phone showing two different times at once is a phone that is wrong about one of them. The widget was reading the game clock deliberately, on the grounds that a Los Santos weather tile wants Los Santos time, and that reasoning did not survive `Config.Clock.timezone` arriving in 1.3.2. There is one formatter now and every surface that shows a time of day uses it. The game hour is still read - it drives automatic dark mode, which is where a game fact belongs, because the sun in the sky is one.

### Correctifs (miroir francais)

- **Le widget meteo affichait l'heure du jeu alors que la barre d'etat au-dessus affichait l'heure reelle.** 19:59 en haut et 09:10 dans la tuile juste en dessous : un telephone qui affiche deux heures differentes se trompe forcement sur l'une des deux. Il y a desormais un seul formateur et toutes les surfaces qui affichent une heure passent par lui. L'heure du jeu reste lue - elle pilote le mode sombre automatique, ou un fait de jeu a sa place.

---

## [1.3.3] - 2026-07-26

### Added (English first)

- **Staff can hold another character's phone on their own screen, as them.** Their messages, their contacts, their bank, their apps - and anything done while holding it is done in that character's name. It is the support tool the read-only forensics terminal deliberately is not. **How it works is one sentence:** every callback in this resource asks `Core.GetPlayer(src)` who is calling, so a session makes that one function answer with the target for the staff member's source, and the whole phone follows without a single app knowing. Sixty call sites patched by hand would have left the ones nobody thought of - a bank transfer, an AirDrop - still acting as the admin, which is worse than not having the feature.
- **It is bounded on purpose.** Behind its own `Config.Admin.actions.view`; the target must be online; every session is logged with both names; it expires on its own after `Config.Admin.viewSeconds`; it ends the moment either player drops - a target who leaves hands the staff member back their OWN phone rather than silently leaving them acting on an account they think is somebody else's. A red banner sits above the handset naming whose phone it is, outside the screen where the phone's own UI cannot cover it. Position is deliberately not followed: coordinates still come from the staff member's ped.
- **The verified badge is in the menu.** Grant or revoke it on Bleeter or Snapmatic, by @handle - which is what a badge belongs to and what a staff member reading a report has in front of them.
- **The staff menu now covers everything the command does**: hold a phone, read it, read its contacts, list its apps, open it on their screen, battery, number, message, notification, give or take an app, out of service, wipe, the badge, plus the server-wide rows - who has a phone open, charge everybody, message everybody, an emergency alert, outages and who is out of service.
- **The Garage shows what a vehicle is called.** It showed the spawn code - `daemon`, `bodhi2`, `cruiser` - because that is what the vehicles table stores, and a spawn code is an identifier rather than a name. It now reads the framework's own list, the same one its dealership uses, and shows the brand with it: `Western Daemon`, `Canis Bodhi`. A name that already carries its brand is not given it twice, a model the list does not know falls back to itself with its first letter raised, and `Config.Compat.hooks.vehicleLabel` covers a server whose names live somewhere else.

### Ajouts (miroir francais)

- **Le staff peut prendre le telephone d'un autre personnage sur son propre ecran, en tant que lui.** Ses messages, ses contacts, sa banque, ses applications - et tout ce qui est fait en le tenant est fait en son nom. **Le fonctionnement tient en une phrase :** chaque callback de cette ressource demande a `Core.GetPlayer(src)` qui appelle, donc une session fait repondre cette unique fonction avec la cible, et tout le telephone suit sans qu'aucune application ne le sache.
- **C'est volontairement borne.** Derriere `Config.Admin.actions.view`, la cible doit etre connectee, chaque session est journalisee avec les deux noms, elle expire seule apres `Config.Admin.viewSeconds`, et elle s'arrete des que l'un des deux se deconnecte. Une banniere rouge au-dessus du telephone nomme le proprietaire, en dehors de l'ecran pour que l'interface ne puisse pas la masquer. La position n'est pas suivie : les coordonnees restent celles du staff.
- **Le badge certifie est dans le menu**, a donner ou a retirer sur Bleeter ou Snapmatic, par @pseudo.
- **Le menu staff couvre desormais tout ce que fait la commande**, y compris les actions serveur : qui a son telephone ouvert, recharger tout le monde, message a tous, alerte d'urgence, pannes en cours et telephones hors service.
- **Le Garage affiche le nom du vehicule.** Il montrait le code de spawn - `daemon`, `bodhi2` - parce que c'est ce que stocke la table des vehicules. Il lit maintenant la liste du framework, celle-la meme qu'utilise sa concession, et affiche la marque avec : `Western Daemon`, `Canis Bodhi`.

---

## [1.3.2] - 2026-07-26

### Fixed (English first)

- **A clock value was printed beside the author of every social post.** `84090000` next to a name is eight digits sliced out of a millisecond epoch, because **oxmysql hands every DATETIME and TIMESTAMP column back as a number**, not as the `2026-07-26 14:21:33` string the SQL suggests - its type cast says so outright: `case "DATETIME": ... return new Date(value).getTime()`. Anything treating one as a string prints the raw value.
- **It was the same bug in seven other places.** This had already been found once, in the mail list, and fixed there and only there - so the same digits were sitting in the calls list, on notes, on voicemail, in Cipher, on a bank statement line and in the forensics terminal. There is one helper now and every screen that shows a time goes through it. It accepts a millisecond epoch, a ten-digit second epoch and a SQL datetime string, because which one arrives depends on the driver and on the column - and a banking script's own wording is passed through untouched rather than mangled.

- **The camera's upload could hang for ten seconds and then complain in the console.** `v-phone:media:photo` waited on screencapture's callback with a fifteen-second guard against a request that gives up at ten - so the guard could only ever fire *after* the caller had already printed "no answer from the server", the one line it exists to prevent. The guard is under the caller's patience now, the export call is guarded so a build whose signature moved answers instead of vanishing, and a server without screencapture is told so at once rather than waited on.

### Added

- **`Config.Clock.timezone`.** The clock read the player's own machine, so somebody connecting from another country saw their time rather than the city's - two characters standing next to each other disagreed about what time it was. Naming an IANA zone gives everybody the same clock; empty keeps the old behaviour, and a name the browser does not recognise falls back to the machine rather than stopping the clock. Ships as `Europe/Paris`.

### Correctifs / Ajouts (miroir francais)

- **Une valeur d'horloge s'affichait a cote de l'auteur de chaque publication.** `84090000` a cote d'un nom, ce sont huit chiffres decoupes dans un epoch en millisecondes : **oxmysql renvoie toute colonne DATETIME et TIMESTAMP sous forme de nombre**, pas sous la forme `2026-07-26 14:21:33` que le SQL laisse supposer.
- **L'envoi de l'appareil photo pouvait attendre dix secondes puis se plaindre dans la console.** Le garde-fou du serveur etait a quinze secondes contre une requete qui abandonne a dix : il ne pouvait se declencher qu'apres le message qu'il est cense eviter. Il est desormais sous la patience de l'appelant, l'appel a l'export est protege, et un serveur sans screencapture recoit une reponse immediate.
- **`Config.Clock.timezone`** : l'horloge lisait la machine du joueur, donc quelqu'un qui se connecte d'un autre pays voyait son heure et non celle de la ville. Un fuseau IANA donne la meme heure a tout le monde. Livre avec `Europe/Paris`.
- **C'etait le meme bug a sept autres endroits.** Il avait deja ete trouve une fois, dans la liste des mails, et corrige la et seulement la - les memes chiffres etaient donc dans le journal d'appels, sur les notes, sur le repondeur, dans Cipher, sur une ligne de releve bancaire et dans le terminal scientifique. Il y a desormais un seul helper et tous les ecrans qui affichent une heure passent par lui.

---

## [1.3.1] - 2026-07-26

### Fixed (English first)

- **Direct messages in the social apps had no layout.** `.bubs` - the list the bubbles sit in - had no rule anywhere in the stylesheet, so it was a plain block: `align-self` on a bubble does nothing outside a flex container, which left every message left-aligned whoever sent it, and with no padding the first one was jammed into the top-left corner. It now shares the Messages app's own thread rule rather than getting a copy, so the two cannot drift apart. A picture in a DM was unbounded for the same reason and is now sized like every other bubble image.

### Correctifs (miroir francais)

- **Les messages prives des applications sociales n'avaient aucune mise en page.** `.bubs` - la liste qui contient les bulles - n'avait aucune regle dans la feuille de style : `align-self` sur une bulle ne fait rien hors d'un conteneur flex, donc tous les messages etaient alignes a gauche quel qu'en soit l'expediteur, et sans marge le premier etait colle dans le coin superieur gauche. La regle est desormais partagee avec le fil de l'application Messages plutot que dupliquee, pour que les deux ne divergent pas. Une image en message prive n'etait pas bornee pour la meme raison.

---

## [1.3.0] - 2026-07-26

### Changed (English first)

- **An emergency alert is a notification, not a screen takeover.** `/phoneadmin alert` drew a card over the entire screen, and a screen-filling warning triangle is a lot of screen for something a phone announces. What makes an alert impossible to miss is the hard buzz and the tone that ignores the player's own ring volume - and both of those still happen. They remain the two things nothing else on this phone does: the buzz goes straight to the pad rather than through the helper that stands down for Do Not Disturb, and the sound plays at full volume without consulting the preference.
- **It lands in the notification centre now**, so an alert can be read again after the moment has passed, and tapped like any other notification. The handset still rises out of a pocket when the phone is away - by sending the peek message directly rather than through the helper, which files its own copy and would otherwise leave two identical cards for one alert.

### Added

- **`Config.Admin.emergencyFullScreen`** puts the takeover back for a server that wants it. Off by default.

### Modifications / Ajouts (miroir francais)

- **Une alerte d'urgence est une notification, pas une prise d'ecran.** `/phoneadmin alert` dessinait une carte sur tout l'ecran ; un triangle d'avertissement plein ecran, c'est beaucoup d'ecran pour quelque chose qu'un telephone annonce. Ce qui rend une alerte impossible a manquer, c'est la vibration forte et le son qui ignore le volume de sonnerie choisi par le joueur - et les deux ont toujours lieu. Ils restent les deux seuls comportements de ce type sur ce telephone : la vibration passe directement par la manette au lieu du helper qui se desactive en mode Ne pas deranger, et le son joue a plein volume sans consulter la preference.
- **Elle arrive desormais dans le centre de notifications**, donc une alerte peut etre relue apres coup et touchee comme n'importe quelle autre. Le combine se releve toujours quand le telephone est range - en envoyant le message directement plutot que via le helper, qui depose sa propre copie et aurait laisse deux cartes identiques pour une seule alerte.
- **`Config.Admin.emergencyFullScreen`** remet la prise d'ecran pour qui la veut. Desactivee par defaut.

---

## [1.2.16] - 2026-07-26

### Fixed (English first)

- **Every call, answer and hangup was failing on the server.** `coordsOf` was declared 1584 lines below `ringOut`, its first caller, so the name resolved to a nil global and the whole call path threw from the moment ring-out shipped in 1.2.12. Being in the same file is not scope. It is declared above its first caller now, and a check sweeps all 314 local functions in the resource for the same shape - this had already cost one near miss before release.
- **xsound printed a stack trace on every movement of the volume slider.** Its `Pause`, `Resume`, `setVolume` and `Destroy` all index their own table without checking, so calling any of them for a sound that was never created throws inside xsound - and a `pcall` on this side cannot catch it, because the error is raised and reported in xsound's runtime. `soundExists` is asked first now. The comments claiming these calls were "a no-op in xsound" were simply wrong.
- **Closing an app turned its text and controls blue for the length of the animation.** Every app's colour comes from `.app[data-app="mail"]`, and that attribute was deleted before the closing animation started - so for 300ms the rule stopped matching and the accent fell back to its default. It now outlives the frames that are still drawing it, and is not cleared at all if another app has opened in the meantime.
- **The Music playlist screen drew a screen-filling icon and a back button labelled with its own source code.** `setNav(title, backLabel, action, onBack)` was being called with the closure in the label position, so the nav bar printed `() => { musicPlaylistOpen = null; RENDER.music(); }` across two lines - and, with no fourth argument, back left the app instead of returning to the playlist list. The header also used two class names that appear nowhere in the stylesheet: an unstyled div around an unstyled svg is a picture at its intrinsic size.
- **The emergency alert had no styling at all.** It shipped in 1.2.9 asking for two locale keys that were never written and drawing five class names the stylesheet has never defined. A check now compares every literal locale key and every class name in markup against what exists - the previous one audited the bank section only, which is exactly how this got through.
- **Bleeter's profile sheet set the banner when you asked for a profile picture.** Two picture fields, one button between them labelled "choose a photo", and it filled the cover. There are two buttons now, each named for the field it fills. Every other picture field in the phone was audited against its picker.
- **The lock opened by itself after a fast series of taps.** Each tap called `unlock()`, each call bumped the ticket that guards the Face ID scan, every scan but the last aborted at its own guard, and the survivor finished having drawn no animation. A second call while the auth screen is already up is ignored - and it keeps the action it was carrying, so a tap that meant "open the camera" is not lost.
- **The verified badge could never appear, on any server.** oxmysql hands a `TINYINT(1)` column back as a Lua **boolean**, not as 0 or 1 - its own type cast reads `case "TINY": return field.length === 1 ? field.string() === "1" : next()` - and `tonumber(true)` is nil. So every one of the twenty-one `num(column, 0) == 1` reads in the social code was false: an account could be verified in the database and in the staff command's own listing, and no badge would show anywhere. The same shape was silently zeroing the Cipher unread count, which could not rise above zero for a message nobody had read. There is one `truthy()` now, accepting all three shapes a driver can produce, and a check that no boolean column is read as a number again.
- **Seven icon names in the page were not icons.** `svg()` falls back to a dot for a name it does not know, which is silent everywhere: the engine controls, the Hush rows and the Health hero were all drawing a grey dot.
- **A message thread's title printed straight through the back button.** The collapsed title is centred across the whole bar, which is right, but nothing kept it clear of "< Messages". The back label now gives up its width first and truncates, and the title is inset far enough that it can never reach either side - measured at zero overlap for a long name over a long back label.
- **Clearing the notifications now clears the numbers on the icons.** The notification centre is a list the page holds; a badge is a count the server keeps. Two different things that look like one thing to somebody holding the phone, so clearing the stack left "1" sitting on Messages with nothing left to open. Clearing it is the player saying they have seen it, and it marks messages, voicemail and Cipher read.
- **A folder that would not open at all.** `byId('foldername').textContent` was unguarded, so a player whose page was a build behind - the markup is served from disk, and a client that loaded it earlier keeps what it loaded - threw on the first line and took the whole handler with it. Every element the folder view reads is checked for now: a missing label is cosmetic, a folder that cannot be opened is not.

### Changed

- **Verified accounts are visible.** The badge is bigger, lit rather than flat, and now appears in the direct-message list as well as on posts, comments, search results and profiles. A profile also says it in words - a blue tick is a convention the reader has to already know.

### Added

- **Public chargers can take money.** Give a charger a `price` and the phone asks before it charges: the player accepts or refuses, and one payment buys the whole stop - they charge as long as they like and pay again only if they leave the zone and come back. Nothing is metered, on purpose. Everything is decided from the ped's real position on the server; the page sends yes or no and nothing else. Where the money goes is set per charger and per server through a new `Bridge.AddSociety` covering qb-banking, Renewed-Banking, okokBanking and esx_addonaccount - signatures read from each script rather than assumed - plus a hook for anything else. An account that cannot be credited still charges the player and says so once in the console, because a kiosk that stops working when an operator changes banking script is worse than a missing statement line.
- **`Config.Compat.chargeInVehicle`**, the other half of `chargeAtProperty`: off makes a long drive cost battery.
- **A staff menu.** `/phoneadmin` with no arguments opens it, drawn through ox_lib or qb-menu. Read a phone, open it on somebody's screen, set the battery or the number, send a message or a notification, give or take an app, take a handset out of service, wipe it, or cut the network - each row asking for what it needs. **qb-adminmenu cannot be extended by a third party**: it builds its menu from locals in its own client file and hands them to MenuV, so nothing outside that file can reach them. `Config.Admin.qbAdminMenu` used to promise entries there and print advice instead, which with boot logging off printed nothing at all. Any admin menu can now point a button at `TriggerServerEvent('v-phone:admin:menu')`. The menu is a front end, not a second set of permissions: it sends the same argument lists to the same handler the typed command reaches, and the ace is checked on that handler's first line.
- **The forensics terminal opens with a key press, always.** It only bound one when no target script was running, so a server with ox_target or qb-target had a single route in - and when that zone did not register, the terminal was unreachable with nothing on screen to say why. The prompt also used two natives that draw nothing on current builds. `Config.Police.key`, `marker`, `helpText` and `useTarget` govern the rest.
- **The forensics terminal, rebuilt on a forensic theme.** Graph-paper grid, a case reference stamped on the header, a fingerprint behind the acquisition screen, evidence tape on the exhibit card, tagged evidence rows, monospace metadata. Every string of it is localised - it was hardcoded English, which on a French server made the one tool an officer reads under pressure the only screen in the resource not in their language.
- **A security section in Settings.** The passcode and Face ID were set once in the first-run assistant and then had no route back for the life of the character. Change the passcode, enrol Face ID again, or turn security off - the first and the last asking for the current code, and a new code typed twice. Turning Face ID on runs the same scan the assistant runs; turning security off clears Face ID with it, because Face ID on a phone with no passcode is a lock with no fallback.
- **Rename a folder.** A button inside the folder view, the folder title tappable, and a row in the manage sheet. Clearing the name puts back the default.
- **Choose a contact when transferring money.** The number field stays for somebody who is not in the book; picking a contact fills it in and gives back the amount already typed, with its fee line recalculated.

### Ajouts / Correctifs (miroir francais)

- **Chaque appel, decroche et raccroche echouait sur le serveur.** `coordsOf` etait declaree 1584 lignes sous `ringOut`, son premier appelant : le nom se resolvait en variable globale nulle et tout le chemin d'appel plantait depuis la sortie de la sonnerie audible en 1.2.12. Etre dans le meme fichier n'est pas une portee. Elle est declaree au-dessus de son premier appelant, et une verification balaie les 314 fonctions locales de la ressource a la recherche de la meme forme.
- **xsound affichait une trace d'erreur a chaque mouvement du curseur de volume.** Ses fonctions `Pause`, `Resume`, `setVolume` et `Destroy` indexent leur propre table sans verifier : les appeler pour un son jamais cree plante **dans** xsound, et un `pcall` de ce cote-ci ne peut rien attraper puisque l'erreur est levee dans le runtime de xsound. `soundExists` est desormais demande avant.
- **Fermer une application rendait bleus son texte et ses controles pendant l'animation.** La couleur de chaque application vient de `.app[data-app="mail"]`, et cet attribut etait supprime avant le debut de l'animation : pendant 300 ms la regle ne correspondait plus et l'accent retombait sur sa valeur par defaut.
- **L'ecran des playlists affichait une icone plein ecran et un bouton retour portant son propre code source.** `setNav(titre, libelle, action, retour)` recevait la fonction a la place du libelle, et sans quatrieme argument le retour quittait l'application au lieu de revenir a la liste. L'en-tete utilisait aussi deux noms de classes qui n'existent nulle part dans la feuille de style.
- **L'alerte d'urgence n'avait aucun style.** Livree en 1.2.9, elle demandait deux cles de traduction jamais ecrites et cinq classes jamais definies. Une verification compare desormais chaque cle litterale et chaque nom de classe a ce qui existe reellement.
- **La fiche de profil Bleeter changeait la banniere quand on demandait une photo de profil.** Deux champs d'image, un seul bouton entre les deux, et il remplissait la couverture. Il y a maintenant deux boutons, chacun nomme d'apres le champ qu'il remplit.
- **Le verrouillage s'ouvrait tout seul apres une serie de taps rapides.** Chaque tap relancait le scan Face ID, tous s'annulaient sauf le dernier, et le survivant se terminait sans qu'aucune animation ait ete dessinee.
- **Le badge verifie ne pouvait jamais apparaitre, sur aucun serveur.** oxmysql renvoie une colonne `TINYINT(1)` sous forme de **booleen Lua**, pas de 0 ou 1 - c'est ecrit dans sa propre conversion de types - et `tonumber(true)` vaut nil. Les vingt-et-une lectures `num(colonne, 0) == 1` du code social etaient donc fausses : un compte pouvait etre verifie en base et dans la liste de la commande staff sans qu'aucun badge ne s'affiche. La meme forme mettait silencieusement a zero le compteur de messages Cipher non lus. Il y a desormais un seul `truthy()`, et une verification qu'aucune colonne booleenne n'est relue comme un nombre.
- **Sept noms d'icones de la page n'etaient pas des icones** et dessinaient un point gris, silencieusement.
- **Le titre d'une conversation s'imprimait par-dessus le bouton retour.** Le libelle du retour cede desormais sa largeur en premier et se tronque, et le titre est suffisamment retreci pour ne jamais atteindre les bords - chevauchement mesure a zero.
- **Effacer les notifications efface aussi les chiffres sur les icones.** Le centre de notifications est une liste que la page detient ; un badge est un compteur que le serveur tient. Deux choses differentes qui n'en font qu'une pour qui tient le telephone. Vider la pile marque desormais messages, repondeur et Cipher comme lus.
- **Un dossier qui ne s'ouvrait plus du tout.** `byId('foldername').textContent` n'etait pas protege : un joueur dont la page avait un build de retard plantait des la premiere ligne et emportait tout le gestionnaire.
- **La photo de profil Bleeter a son propre bouton**, distinct de celui de la couverture.
- **Les comptes certifies sont visibles** : badge plus grand et lumineux, present aussi dans la liste des messages prives, et une mention en toutes lettres sur le profil.
- **Les bornes de recharge publiques peuvent etre payantes.** Le telephone propose, le joueur accepte ou refuse, **un seul paiement couvre tout le passage** : il recharge autant qu'il veut et ne repaie que s'il quitte la zone et revient. Rien n'est au compteur, volontairement. Tout est decide depuis la position reelle du ped sur le serveur. La destination de l'argent se regle par borne et par serveur via `Bridge.AddSociety` (qb-banking, Renewed-Banking, okokBanking, esx_addonaccount, plus un hook).
- **`Config.Compat.chargeInVehicle`** : desactive, un long trajet coute de la batterie.
- **Un menu staff.** `/phoneadmin` sans argument l'ouvre, dessine via ox_lib ou qb-menu. **qb-adminmenu ne peut pas etre etendu de l'exterieur** : son menu est construit a partir de variables locales dans son propre fichier client. N'importe quel menu admin peut pointer un bouton sur `TriggerServerEvent('v-phone:admin:menu')`.
- **Le terminal scientifique s'ouvre toujours avec une touche**, et il est refait sur un theme de police scientifique - entierement traduit.
- **Une section Securite dans les reglages** : changer le code, refaire Face ID, desactiver la securite.
- **Renommer un dossier**, et **choisir un contact pour un virement**.

---

## [1.2.15] - 2026-07-26

### Fixed (English first)

- **Taking an app out of a folder is a button in the folder, and it works.** Three attempts hung this off a gesture - a tap during a drag in 1.2.9, then a long press in 1.2.12 - and all three failed in players' hands for reasons that did not reproduce here. Opening a folder is the one part of this that has never been in question, so the control is now a **visible button inside the folder view**: open the folder, press "Take apps out", get a list with one row per app. No arrange mode, no gesture, no mode to be in. The gesture routes are kept, because they are nicer when they work, but nothing depends on them any more.
- **The long press was being cancelled by its own click.** A `pointerup` after a long press still fires `click` on the tile it was pressed on, and that handler opens the folder view - directly over the sheet the press had just raised. The player saw a folder with no badges in it and reasonably concluded the press had done nothing. A press now marks the click that follows to be swallowed, and the click clears the mark as it consumes it.
- **Three separate places indexed the item list with a tile count.** `data-idx` counts real tiles; the layout also holds page breaks, so the two spaces differ by however many breaks come first - and getting it wrong opens the wrong folder or moves the wrong app. It is one function now, and it answers `-1` rather than `0` when there is no match, because a silent zero is what turns this class of mistake into "it opened something else".
- **Nothing in this path ends in a silent return any more.** A folder that is no longer there says so. Four reports of "nothing happens" is the argument: where a player is watching, a refusal has to be audible.

### Correctifs (miroir francais)

- **Sortir une application d'un dossier est un bouton dans le dossier, et il fonctionne.** Trois tentatives ont accroche cela a un geste - un tap pendant un deplacement en 1.2.9, puis un appui long en 1.2.12 - et les trois ont echoue entre les mains des joueurs pour des raisons qui ne se reproduisaient pas ici. Ouvrir un dossier est la seule partie qui n'a jamais ete en question : le controle est donc desormais un **bouton visible dans la vue dossier**. Ouvrez le dossier, appuyez sur "Sortir des applications", obtenez une liste avec une ligne par application. Pas de mode reorganisation, pas de geste, aucun mode dans lequel il faut etre. Les chemins gestuels sont conserves, parce qu'ils sont plus agreables quand ils marchent, mais plus rien n'en depend.
- **L'appui long etait annule par son propre clic.** Un `pointerup` apres un appui long declenche tout de meme `click` sur la tuile pressee, et ce gestionnaire ouvre la vue dossier - directement par-dessus la feuille que l'appui venait de faire apparaitre. Le joueur voyait un dossier sans badges et concluait raisonnablement que l'appui n'avait rien fait. Un appui marque desormais le clic suivant pour qu'il soit avale, et le clic efface la marque en la consommant.
- **Trois endroits distincts indexaient la liste d'elements avec un compte de tuiles.** `data-idx` compte les tuiles reelles ; la disposition contient aussi les sauts de page, donc les deux espaces different du nombre de sauts qui precedent - et se tromper ouvre le mauvais dossier ou deplace la mauvaise application. C'est une seule fonction maintenant, et elle repond `-1` plutot que `0` en cas d'echec, parce qu'un zero silencieux est ce qui transforme cette classe d'erreur en "ca a ouvert autre chose".
- **Plus rien dans ce chemin ne se termine par un retour silencieux.** Un dossier qui n'existe plus le dit. Quatre signalements de "rien ne se passe" sont l'argument : la ou un joueur regarde, un refus doit etre audible.

---

## [1.2.14] - 2026-07-26

### Fixed (English first)

- **Music played nothing on a server that had xsound AND another deck installed.** Two functions answered "which deck", with different rules: `musicProvider` names the best deck **installed**, `musicDeckFor` names the one a track is actually **handed to**. The second asked for the car radio in a vehicle, then xdiskjockey, and only fell back to the first deck in the list after both - an order written before xsound was supported, and exactly backwards once it was. So a server running xsound and xdiskjockey sent every track to xdiskjockey, whose branch cannot play anything: it opens that resource's own mixer and puts the link on the clipboard. From the player's side that is silence with no error, because opening somebody else's interface is a perfectly successful thing to have done. **xsound is chosen first now**, always, because it is the only one of the three the phone can drive - the other two can only be opened. `Config.Music.provider` still overrides by name for an operator who wants their own deck's interface instead.
- **`/phonemusic` printed the deck that was not being used.** It reported `musicProvider`, so on the server above it said `xsound` while every track went to xdiskjockey - a diagnostic written to explain a silence, confidently naming the wrong cause. It prints both now, labelled *best deck installed* and *deck actually used*, and says outright when they disagree.

### Correctifs (miroir français)

- **La musique ne jouait rien sur un serveur ayant xsound ET une autre platine installée.** Deux fonctions répondaient à « quelle platine », avec des règles différentes : `musicProvider` nomme la meilleure platine **installée**, `musicDeckFor` nomme celle à qui un titre est réellement **confié**. La seconde demandait l'autoradio en véhicule, puis xdiskjockey, et ne retombait sur la première de la liste qu'après les deux — un ordre écrit avant la prise en charge de xsound, et devenu exactement à l'envers dès qu'elle a existé. Un serveur faisant tourner xsound et xdiskjockey envoyait donc chaque titre à xdiskjockey, dont la branche ne peut rien jouer : elle ouvre le mixeur de cette ressource et met le lien dans le presse-papiers. Du point de vue du joueur, c'est du silence sans erreur — parce qu'ouvrir l'interface de quelqu'un d'autre est une action parfaitement réussie. **xsound est désormais choisie en premier**, toujours, parce que c'est la seule des trois que le téléphone peut piloter : les deux autres ne peuvent qu'être ouvertes. `Config.Music.provider` continue de l'emporter par son nom, pour un opérateur qui préfère l'interface de sa propre platine.
- **`/phonemusic` imprimait la platine qui n'était pas utilisée.** Elle rapportait `musicProvider` : sur le serveur ci-dessus elle affichait donc `xsound` alors que chaque titre partait vers xdiskjockey — un diagnostic écrit pour expliquer un silence, nommant avec assurance la mauvaise cause. Elle imprime les deux désormais, étiquetées *best deck installed* et *deck actually used*, et signale explicitement quand elles divergent.

---

## [1.2.13] - 2026-07-26

### Added (English first)

- **`Config.PowerbankItem`.** The item that recharges a phone was hardcoded as `powerbank`, so a server that already calls it `battery_pack` had an item that did nothing and nothing to say why - while the handset next to it has been configurable since 1.0. It is named now, and `powerbank` is registered as well whatever you set, so an existing item is never orphaned. The item that was **used** is the one consumed, not whichever the config happens to name first: a player carrying both would otherwise lose the wrong one.
- **The power bank is documented.** There was nothing about it anywhere - a player could not discover the item existed, and an operator could not discover it had to be declared. The README now carries it beside the handset, with the entry for qb-core, ox_inventory and ESX, the `useable = true` trap that only bites on qb-core, and a pointer to `SetCharging` for a wall socket or an electric car that needs no item at all. The section is called **Creating the items** rather than naming only the phone.

### Ajouts (miroir français)

- **`Config.PowerbankItem`.** L'item qui recharge un téléphone était codé en dur sous le nom `powerbank` : un serveur qui l'appelle déjà `battery_pack` avait donc un item qui ne faisait rien et rien pour l'expliquer — alors que le combiné juste à côté est configurable depuis la 1.0. Il est nommé désormais, et `powerbank` reste enregistré quoi que vous mettiez, pour qu'un item existant ne soit jamais orphelin. L'item **utilisé** est celui qui est consommé, et non celui que la configuration nomme en premier : un joueur portant les deux perdrait sinon le mauvais.
- **La batterie externe est documentée.** Il n'y avait rien à son sujet nulle part : un joueur ne pouvait pas découvrir que l'item existait, et un opérateur ne pouvait pas découvrir qu'il fallait le déclarer. Le README la porte maintenant à côté du combiné, avec l'entrée pour qb-core, ox_inventory et ESX, le piège du `useable = true` qui ne mord que sur qb-core, et un renvoi vers `SetCharging` pour une prise murale ou une voiture électrique qui n'ont besoin d'aucun item. La section s'appelle **Créer les items** plutôt que de ne nommer que le téléphone.

---

## [1.2.12] - 2026-07-26

### Added (English first)

- **A ringing phone is heard by the people around it.** The ring its owner hears is a 2D frontend sound, private to that client - so a phone going off gave nothing away, which is the opposite of what a ringing phone is for. The server now tells whoever is within `Config.RingOut.range` and their client places GTA's own phone ring **on the ringing player's ped**, so it arrives from the right direction and fades with distance. A phone on Do Not Disturb, or with its ring volume at zero, stays silent to the room as well: silencing a phone that then rings out loud would be worse than not having the feature. Sent only to players in earshot rather than broadcast, because a call on a full server should not be an event to two hundred clients.
- **An app can be taken out of a folder by pressing and holding the folder.** A plain list, a button per app, no arrange mode and no drag. The badge inside the folder view stays - it draws correctly - but reaching it means opening a folder mid-drag, and that path has now failed three times in players' hands for reasons that do not reproduce off the game. Two routes to one thing is usually a smell; here it is the honest answer, because somebody whose apps are stuck in a folder needs a way out that does not depend on a gesture behaving.

### Fixed

- **A mail showed a row of digits where its date belongs.** `1765078898000` under the sender's address: the column is a MySQL TIMESTAMP and oxmysql hands one back as a millisecond epoch NUMBER, so trimming it to sixteen characters printed the clock value. Both shapes are handled now - a number is an epoch, seconds or milliseconds told apart by magnitude, and a string is already a date and only needs trimming.
- **AirDrop listed every device as "iFruit".** `deviceName` defaults to that bare string when a player never set one, which is no help at all when the point of the list is picking the right person. A phone with no name of its own is now named after its owner, using the same pattern the setup screen uses and localised for whoever is reading the list. The offer says the same name, so picking "Jimmy's iFruit" and then being told the offer is from "Jim Halpert" cannot happen.
- **Picking up a tile could lift the wrong one**, once page breaks existed: `beginDrag` read `items[data-idx]`, and `data-idx` counts tiles while the list also holds breaks. Correct until 1.2.10 introduced them, wrong the moment one exists. It walks the list now, as the drop already did.

### Ajouts (miroir français)

- **Un téléphone qui sonne est entendu par les gens autour.** La sonnerie que son propriétaire entend est un son 2D « frontend », privé à son client : un téléphone qui sonnait ne trahissait donc personne, ce qui est l'inverse de ce à quoi sert une sonnerie. Le serveur prévient désormais qui se trouve dans `Config.RingOut.range` et leur client place la sonnerie de téléphone de GTA **sur le ped du joueur qui sonne** : elle vient donc de la bonne direction et s'atténue avec la distance. Un téléphone en Ne pas déranger, ou avec le volume de sonnerie à zéro, reste silencieux pour la pièce aussi : réduire au silence un téléphone qui sonnerait ensuite tout haut serait pire que de ne pas avoir la fonctionnalité. Envoyé aux seuls joueurs à portée d'oreille plutôt qu'en diffusion générale, parce qu'un appel sur un serveur plein ne doit pas être un événement pour deux cents clients.
- **On peut sortir une application d'un dossier en appuyant longuement sur le dossier.** Une liste simple, un bouton par application, sans mode réorganisation ni glissement. Le badge dans la vue dossier reste — il s'affiche correctement — mais l'atteindre suppose d'ouvrir un dossier pendant un déplacement, et ce chemin a échoué trois fois entre les mains des joueurs pour des raisons qui ne se reproduisent pas hors du jeu. Deux chemins pour une seule chose est généralement un défaut ; ici c'est la réponse honnête, parce que quelqu'un dont les applications sont bloquées dans un dossier a besoin d'une sortie qui ne dépende pas du bon comportement d'un geste.

### Correctifs

- **Un mail affichait une suite de chiffres à la place de sa date.** `1765078898000` sous l'adresse de l'expéditeur : la colonne est un TIMESTAMP MySQL et oxmysql le renvoie sous forme de NOMBRE epoch en millisecondes, si bien que le tronquer à seize caractères imprimait la valeur d'horloge. Les deux formes sont désormais traitées — un nombre est un epoch, secondes ou millisecondes distinguées par l'ordre de grandeur, et une chaîne est déjà une date qu'il suffit de tronquer.
- **AirDrop listait chaque appareil comme « iFruit ».** `deviceName` retombe sur cette chaîne nue quand un joueur n'en a jamais défini, ce qui n'aide en rien alors que l'intérêt de la liste est de choisir la bonne personne. Un téléphone sans nom propre porte maintenant celui de son propriétaire, avec le même motif que l'écran de configuration et localisé pour qui lit la liste. L'offre annonce le même nom : choisir « iFruit de Jimmy » puis s'entendre dire que l'offre vient de « Jim Halpert » ne peut plus arriver.
- **Attraper une tuile pouvait en soulever une autre**, dès que les sauts de page existaient : `beginDrag` lisait `items[data-idx]`, et `data-idx` compte les tuiles alors que la liste contient aussi les sauts. Correct jusqu'à ce que la 1.2.10 les introduise, faux dès qu'il en existe un. La liste est maintenant parcourue, comme le dépôt le faisait déjà.

---

## [1.2.11] - 2026-07-26

### Fixed (English first)

- **"Message" on a contact did nothing.** `openThread` opens with a guard that returns unless the Messages app is the open one - correct, since it draws into that app's own body and has nowhere else to put a conversation. But it made every caller from outside Messages a silent no-op: a contact card, a notification, a deep link from another resource. Two callers happened to enter the app first by hand and worked; the six that did not, did nothing, and nothing in the code said they had to. There is one way in now, `messageTo`, which enters the app and then opens the thread - and it says so when Messages is not installed rather than failing quietly. This is the same shape as the mail bug fixed in 1.2.9, and finding it twice is the argument for the wrapper.
- **A new message could only be sent to a typed number.** The people somebody writes to are almost always already in their contacts, and reading a number off one screen to type it into another is exactly the annoyance a phone exists to remove. The sheet lists the contact book, keeps the number field for anybody not in it, and masks the numbers so a contact picker does not undo streamer mode.
- **Tapping a notification did nothing.** A banner's action was whatever the caller passed and `null` otherwise, and almost no caller passed one - so most notifications announced that something had happened and then refused to take you to it. The default is now to open the app the notification came from, which the code had already worked out a line earlier. A caller with something more specific in mind still wins. All three places a notification can be tapped - the island, Notification Centre, and the lock screen - read the same field, so one default covers them.

### Correctifs (miroir français)

- **« Message » sur un contact ne faisait rien.** `openThread` commence par une garde qui retourne si l'application Messages n'est pas celle ouverte — ce qui est correct, puisqu'elle dessine dans le corps de cette application et n'a nulle part ailleurs où mettre une conversation. Mais cela rendait silencieusement inopérant tout appel venu d'ailleurs : une fiche de contact, une notification, un lien profond depuis une autre ressource. Deux appels entraient dans l'application à la main et fonctionnaient ; les six autres ne faisaient rien, et rien dans le code ne disait qu'il fallait le faire. Il y a désormais une seule entrée, `messageTo`, qui ouvre l'application puis la conversation — et qui le dit si Messages n'est pas installé au lieu d'échouer en silence. C'est la même forme que le bug du mail corrigé en 1.2.9, et le trouver deux fois est l'argument en faveur du wrapper.
- **Un nouveau message ne pouvait aller qu'à un numéro saisi.** Les personnes à qui on écrit sont presque toujours déjà dans les contacts, et relever un numéro sur un écran pour le taper sur un autre est précisément la corvée qu'un téléphone existe pour supprimer. La feuille liste le répertoire, garde le champ numéro pour qui n'y est pas, et masque les numéros afin qu'un sélecteur de contacts n'annule pas le mode streameur.
- **Toucher une notification ne faisait rien.** L'action d'une bannière était ce que l'appelant fournissait, et `null` sinon — et presque aucun appelant n'en fournissait : la plupart des notifications annonçaient donc qu'il s'était passé quelque chose puis refusaient d'y conduire. Le comportement par défaut est maintenant d'ouvrir l'application dont vient la notification, que le code avait déjà déterminée une ligne plus haut. Un appelant ayant une action plus précise en tête l'emporte toujours. Les trois endroits où une notification peut être touchée — l'îlot, le centre de notifications et l'écran de verrouillage — lisent le même champ : un seul défaut les couvre tous.

---

## [1.2.10] - 2026-07-26

### Added (English first)

- **Drag an app to the right edge to make a new home screen page.** A second page used to require the first one to be FULL, because pages were a flat list sliced by capacity: nothing in the model could mean "start a page here", so a player who wanted two tidy pages of six had no way to ask. A `break` item is that something. Hold at the right edge of the last page mid-drag and the page appears with the app in hand as its first icon. A break that would leave an unreachable empty page - first in the list, or two in a row - is dropped, on the page AND on the server, so nothing can accumulate.

### Fixed

- **Uninstalling an app from the store silently did nothing.** `local keep = found.optional and want or (not want)` - and `a and b or c` returns `c` whenever `b` is false, however true `a` is. Removing a download gives `optional = true, want = false`, so `true and false` is false and `false or (not false)` is **true**: the app was written straight back into the installed list every single time. Written as a branch now, because the idiom cannot express this and pretending it could is how it went unnoticed. Found by executing the callback rather than reading it.
- **An app still could not be taken out of a folder**, because 1.2.9's fix was unreachable code. `paintPages` returns early on any tap while arrange mode is on, so a folder could not be OPENED in the one mode where its contents can be changed - the badges were there and nobody could ever see them. A tap on a folder (as opposed to a drag) now opens it while arranging, and the drag it interrupted is put back rather than committed, since nothing moved.
- **A page break was dropped on the next reload.** `cleanLayout` validated every item as an app or a folder and threw away anything else, so a page made by dragging to the edge survived until the layout was read back and then vanished. Both halves normalise breaks the same way now.
- **`/phonemusic` refused the person trying to use it.** It reused the `v-phone:diag` gate, which insists on debug tracing being on - right for a tool that prints the whole boot picture, wrong for one somebody typed on purpose to explain a silence. It asks the staff ace alone now.
- **Photos did not survive a restart.** `SetMetadata` fires its query and returns, which is right for anything the cache can answer for until the next tick and wrong for something a player would notice losing: an un-awaited write dies in the queue if the process tears down first. The player saw the photo - the cache had it - and the row never landed. Every photo write is waited on now: a new shot, an edit, and one accepted over FruitDrop. The same failure mode is already documented in `kv.lua` for battery levels; photos should have been on the same footing from the start.
- **A dropped app could land several positions from where the finger let go**, once breaks existed: the drop index was `page * arrPerPage`, which assumes pages are sliced by capacity alone. Both indices are walked now rather than computed.

### Ajouts (miroir français)

- **Faites glisser une application vers le bord droit pour créer une nouvelle page d'accueil.** Une deuxième page exigeait auparavant que la première soit PLEINE, parce que les pages étaient une liste plate découpée par capacité : rien dans le modèle ne pouvait signifier « nouvelle page ici », donc un joueur voulant deux pages nettes de six n'avait aucun moyen de le demander. Un élément `break` est ce quelque chose. Maintenez au bord droit de la dernière page pendant un déplacement et la page apparaît avec l'application en main comme première icône. Un saut qui laisserait une page vide inaccessible — en tête de liste, ou deux d'affilée — est écarté, dans la page ET sur le serveur, pour que rien ne s'accumule.

### Correctifs

- **Désinstaller une application depuis le store ne faisait rien, en silence.** `local keep = found.optional and want or (not want)` — et `a and b or c` renvoie `c` dès que `b` est faux, aussi vrai que soit `a`. Retirer un téléchargement donne `optional = true, want = false` : `true and false` vaut faux, et `false or (not false)` vaut **vrai**. L'application était donc réécrite dans la liste des installées à chaque fois. Écrit en branche désormais, parce que l'idiome ne peut pas exprimer cela et que prétendre le contraire est la raison pour laquelle c'est passé inaperçu. Trouvé en exécutant le callback, pas en le relisant.
- **Une application ne pouvait toujours pas sortir d'un dossier**, parce que le correctif de la 1.2.9 était du code inatteignable. `paintPages` retourne immédiatement sur tout tap en mode réorganisation : un dossier ne pouvait donc pas être OUVERT dans le seul mode où son contenu peut changer — les badges existaient et personne ne pouvait les voir. Un tap sur un dossier (par opposition à un glissement) l'ouvre maintenant pendant la réorganisation, et le déplacement interrompu est remis en place plutôt que validé, puisque rien n'a bougé.
- **Un saut de page était supprimé au rechargement suivant.** `cleanLayout` validait chaque élément comme application ou dossier et jetait le reste : une page créée en glissant vers le bord survivait jusqu'à la relecture de la disposition, puis disparaissait. Les deux moitiés normalisent maintenant les sauts de la même façon.
- **`/phonemusic` refusait la personne qui essayait de s'en servir.** Elle réutilisait la porte de `v-phone:diag`, qui exige que le traçage debug soit actif — correct pour un outil qui imprime tout le tableau de démarrage, faux pour une commande tapée exprès afin d'expliquer un silence. Elle ne demande plus que l'ace staff.
- **Les photos ne survivaient pas à un redémarrage.** `SetMetadata` lance sa requête et rend la main, ce qui est correct pour tout ce que le cache peut assumer jusqu'au tick suivant et faux pour ce dont un joueur remarquerait la perte : une écriture non attendue meurt dans la file si le processus s'arrête avant. Le joueur voyait la photo — le cache l'avait — et la ligne n'a jamais atterri. Toute écriture de photo est désormais attendue : une nouvelle prise, une modification, et une photo acceptée par FruitDrop. Le même mode de défaillance est déjà documenté dans `kv.lua` pour les niveaux de batterie ; les photos auraient dû être traitées pareil dès le début.
- **Une application déposée pouvait atterrir à plusieurs positions de là où le doigt l'avait lâchée**, dès que les sauts existaient : l'index de dépôt valait `page * arrPerPage`, ce qui suppose des pages découpées par la seule capacité. Les deux index sont maintenant parcourus au lieu d'être calculés.

---

## [1.2.9] - 2026-07-26

### Added (English first)

- **A reserved mail domain can ask for a grade, not just a job.** `Config.Mail.reserved` now takes two shapes and mixes them freely: a list means any grade of that job, `job = n` means grade n or higher. So `{ police = 4, 'chief' }` is a domain command staff and chiefs may use and nobody else. One matcher answers both "what do I offer" and "what do I allow", because an answer that differs between those two is a domain that appears in the picker and is then refused - or worse, one refused in the picker and accepted on the wire.
- **A contact's email address opens a mail to them.** Tap it on a service card, or use the button on an editable one - offered only when there is an address to write to, since a button that opens an empty composer is a worse answer than no button. A player with no address of their own is taken to the sign-up rather than to a composer that could not send anything. The email field and the new button both wanted the id `cmail`, which is how one of two elements silently stops existing; the field was renamed.
- **The health record can be shared, and read.** FruitDrop hands your own record to somebody standing next to you - read from the SERVER's copy, because a client that could write its own record could write anybody's - and accepting one shows it without writing anything, since a record belongs to the person it describes. `Config.HealthRecord.readers` gives a job a fourth tab listing everybody within `readRange`, and the record of any of them. Job, grade, distance and the patient's presence are all re-checked at the moment of reading: the list was a snapshot, and a medic who walked away has walked away. The patient is told who read it, by default, because a record that can be read in silence is one whose owner cannot know. **It ships EMPTY** - who may read a medical history is not a default to make on somebody else's behalf. Step count is not handed over; it is not medical history.
- **Your mail address can be AirDropped**, named by the server exactly as your number is, and filed onto the matching contact rather than making a second half-empty entry beside them.
- **`/phoneadmin alert [kind] [message]`** - a full-screen, loud broadcast to every phone. The sound is the **WEA attention signal**, 853 Hz and 960 Hz sounded together: the two beat against each other instead of blending, and that roughness is the design, because a pleasant interval is one people learn to ignore. It draws with the handset shut and ignores the player's own volume, which is exactly why it sits behind the staff ace and `Config.Admin.actions.emergency`. `exports['v-phone']:EmergencyAlert(kind, body)` for a weather or event script.
- **`/phonemusic`** - staff only, and the answer to "xsound is installed, no error, no music". It prints the config, the resolved deck, the state of all three supported decks, whether the exports are reachable, and what the last track URL became after normalising.
- **Twelve more sounds**, for actions that happened in silence: a photo attached and detached, something copied, an app installed and removed, a mail sent, a card thrown out of the switcher, a folder opening, a waypoint set, a payment, a delete. All short, low and clearly subordinate to the ones that were already there - a phone that chimes at every touch is a phone people mute.

### Fixed

- **A YouTube link could silently produce no sound at all.** xsound reads one with `url.split("?v=")[1].substring(0, 11)`, so any URL containing "youtube" but no `?v=` - a `music.youtube.com` link, `/shorts/`, `/embed/`, a playlist - throws inside **their** page: nothing in the server console, nothing in F8, just silence. Not ours to fix in their resource, but ours not to hand them a URL we know they cannot read. Every YouTube form is now reduced to the one shape their matcher handles, and a link with no video in it is refused with a message instead of played into nothing. Worth knowing separately: xsound has a `/streamermode` command that mutes all of its sound silently, and `/phonemusic` now says so.
- **Apps could be downloaded with no signal, and FruitDrop refused to work without it.** Both backwards. A download fetches an app over the network and never checked for bars, while FruitDrop - Bluetooth between two phones a few metres apart - went through `phoneReachable`, which requires signal. So the one thing that should work in a tunnel was the one thing that did not. Installing now needs signal, removing does not (that is a change to this handset alone), and FruitDrop needs a phone in your hand with charge in it and nothing more.
- **An app put into a folder could not be taken out.** The folder view wired a tap to open an app and nothing else, so a folder was a one-way door. Arrange mode now puts a badge on each tile inside; tapping it lifts that app back onto the home screen, and a folder left holding one app becomes that app again.
- **Swipe up to close an app in the multitasking view did nothing.** The card never captured the pointer, so flicking up - which by definition moves the pointer off the card - delivered `pointerup` to whatever was underneath, and the card's own handler never ran. It worked only if you released while still inside the card, which for a sixty-pixel throw almost never happens. Any sideways drift of six pixels also made the gesture count as panning the strip, and the flick was then discarded. The card now follows the finger as well, so the gesture confirms itself while it is happening.
- **The phone rose too far out of the pocket for a notification**, by about 10%. The peek ends 10% lower.
- **`mailPick` and `mailAccountsOf` were locals used from earlier in the file**, which reads as a nil global and fails at runtime with nothing to explain it - the same trap that once bound a nil `cover` into an UPDATE. Caught by checking declaration order before shipping, not by a player finding it.

### Ajouts (miroir français)

- **Un domaine mail réservé peut exiger un grade, pas seulement un métier.** `Config.Mail.reserved` accepte désormais deux formes et les mélange librement : une liste signifie n'importe quel grade de ce métier, `metier = n` signifie grade n ou plus. Ainsi `{ police = 4, 'chief' }` est un domaine réservé à l'état-major et aux chefs. Un seul comparateur répond à la fois à « qu'est-ce que je propose » et « qu'est-ce que j'autorise », parce qu'une réponse qui diffère entre les deux est un domaine proposé puis refusé — ou pire, refusé dans le sélecteur et accepté sur le réseau.
- **L'adresse email d'un contact ouvre un mail vers lui.** Cliquez-la sur une fiche de service, ou utilisez le bouton sur une fiche modifiable — proposé seulement s'il y a une adresse, car un bouton qui ouvre un compositeur vide est une pire réponse que pas de bouton. Un joueur sans adresse est envoyé à la création plutôt que vers un compositeur incapable d'envoyer. Le champ email et le nouveau bouton voulaient tous deux l'id `cmail`, ce qui fait qu'un des deux cesse silencieusement d'exister ; le champ a été renommé.
- **La fiche santé peut être partagée, et lue.** FruitDrop transmet votre propre fiche à quelqu'un à côté de vous — lue depuis la copie du SERVEUR, parce qu'un client capable d'écrire sa propre fiche pourrait écrire celle de n'importe qui — et l'accepter l'affiche sans rien écrire, une fiche appartenant à la personne qu'elle décrit. `Config.HealthRecord.readers` donne à un métier un quatrième onglet listant tout le monde à moins de `readRange`, et la fiche de chacun. Métier, grade, distance et présence du patient sont tous revérifiés au moment de la lecture : la liste était un instantané, et un secouriste qui s'est éloigné s'est éloigné. Le patient est informé de qui l'a lue, par défaut, car une fiche lisible en silence est une fiche dont le propriétaire ne peut pas savoir. **Livré VIDE** — qui peut lire un dossier médical n'est pas une valeur par défaut à décider pour autrui. Le compteur de pas n'est pas transmis : ce n'est pas un antécédent médical.
- **Votre adresse mail peut être partagée par AirDrop**, nommée par le serveur exactement comme votre numéro, et rattachée au contact correspondant plutôt que de créer une seconde fiche à moitié vide à côté.
- **`/phoneadmin alert [type] [message]`** — une alerte plein écran et sonore sur tous les téléphones. Le son est le **signal d'attention WEA**, 853 Hz et 960 Hz ensemble : les deux battent l'un contre l'autre au lieu de se fondre, et cette rugosité est le principe même, parce qu'un intervalle agréable est un intervalle qu'on apprend à ignorer. Il s'affiche téléphone fermé et ignore le volume choisi par le joueur — c'est précisément pour cela qu'il est derrière l'ace staff et `Config.Admin.actions.emergency`. `exports['v-phone']:EmergencyAlert(type, message)` pour un script météo ou d'événement.
- **`/phonemusic`** — staff uniquement, et la réponse à « xsound est installé, aucune erreur, pas de musique ». Il imprime la configuration, la platine retenue, l'état des trois platines supportées, si les exports sont joignables, et ce que la dernière URL est devenue après normalisation.
- **Douze sons de plus**, pour des actions qui se faisaient en silence : une photo jointe et retirée, une copie, une application installée et retirée, un mail envoyé, une carte jetée du multitâche, un dossier qui s'ouvre, un point GPS, un paiement, une suppression. Tous courts, graves et clairement subordonnés à ceux qui existaient déjà — un téléphone qui carillonne à chaque contact est un téléphone qu'on coupe.

### Correctifs

- **Un lien YouTube pouvait ne produire aucun son, en silence.** xsound le lit avec `url.split("?v=")[1].substring(0, 11)` : toute URL contenant « youtube » sans `?v=` — un lien `music.youtube.com`, `/shorts/`, `/embed/`, une playlist — lève une exception dans **leur** page : rien dans la console serveur, rien dans F8, juste du silence. Ce n'est pas à nous de corriger leur ressource, mais c'est à nous de ne pas leur passer une URL qu'ils ne savent pas lire. Toutes les formes YouTube sont désormais ramenées à celle que leur comparateur gère, et un lien sans vidéo est refusé avec un message au lieu d'être joué dans le vide. À savoir aussi : xsound a une commande `/streamermode` qui coupe tout son en silence, et `/phonemusic` le signale.
- **On pouvait télécharger des applications sans réseau, et FruitDrop refusait de fonctionner sans.** Les deux à l'envers. Un téléchargement récupère une application par le réseau et ne vérifiait jamais les barres, tandis que FruitDrop — du Bluetooth entre deux téléphones à quelques mètres — passait par `phoneReachable`, qui exige du signal. La seule chose qui devrait marcher dans un tunnel était donc la seule qui ne marchait pas. Installer exige maintenant du signal, retirer non (c'est une modification de ce combiné seul), et FruitDrop ne demande qu'un téléphone en main avec de la charge.
- **Une application mise dans un dossier ne pouvait plus en sortir.** La vue dossier ne câblait qu'un clic pour ouvrir une application : un dossier était une porte à sens unique. Le mode réorganisation place maintenant un badge sur chaque tuile à l'intérieur ; le toucher remet l'application sur l'écran d'accueil, et un dossier ne contenant plus qu'une application redevient cette application.
- **Glisser vers le haut pour fermer une application dans le multitâche ne faisait rien.** La carte ne capturait jamais le pointeur : glisser vers le haut — ce qui par définition sort le pointeur de la carte — livrait le `pointerup` à ce qui se trouvait dessous, et le gestionnaire de la carte ne tournait jamais. Cela ne marchait qu'en relâchant à l'intérieur de la carte, ce qui pour un jet de soixante pixels n'arrive presque jamais. Toute dérive latérale de six pixels faisait par ailleurs passer le geste pour un défilement de la bande, et le jet était alors abandonné. La carte suit maintenant le doigt, pour que le geste se confirme pendant qu'il a lieu.
- **Le téléphone sortait trop haut de la poche** pour une notification, d'environ 10 %. Le mouvement s'arrête 10 % plus bas.
- **`mailPick` et `mailAccountsOf` étaient des locales utilisées depuis plus haut dans le fichier**, ce qui se lit comme une globale nil et échoue à l'exécution sans rien pour l'expliquer — le même piège qui avait un jour lié un `cover` nil dans un UPDATE. Attrapé en vérifiant l'ordre de déclaration avant de livrer, pas par un joueur.

---

## [1.2.8] - 2026-07-26

### Fixed (English first)

- **1.2.7 broke the Mail app on every server that took it.** `vphone_mail_accounts` was `PRIMARY KEY (citizenid)` with no `id` column, which was correct for exactly as long as a character had one address. The multiple-addresses work read `ORDER BY id ASC` and inserted a second row per person, and the table was never changed to match - so the query asked for a column that did not exist and a second address was a duplicate-key error. A fresh install had the same fault, because the `CREATE TABLE` itself was wrong. The table now keys on an `id`, keeps `address` UNIQUE so two people can never hold the same one, and indexes `citizenid` so a person can hold several. An existing table is altered in **one statement**, because MySQL requires an AUTO_INCREMENT column to be indexed at every moment and dropping the old key separately is rejected - and if the ALTER fails for any reason it prints the exact SQL to run by hand, since a migration that fails silently leaves a broken app and no clue.
- **A retouched photo came back untouched everywhere except the Gallery.** Edit a photo, post it to Bleeter, and the original appeared. The edit is a **recipe** - a filter name, a crop shape, where the crop sits - and not a re-encoded image, which is a good decision: re-encoding a screenshot in a browser and re-uploading it would be a great deal of machinery for a colour wash. But the recipe lived only on the gallery row, and posting a photo carried the URL and nothing else. The recipe now rides in the URL's **fragment**, which a browser strips before requesting the image - so the picture still loads from exactly the same place, and every column, payload and table that already stores a URL carries the edit too, with no schema change anywhere. Posts and message bubbles draw through one helper that applies it; backgrounds already went through `photoStyle`, which now understands both shapes. The decoder is deliberately tolerant, because this string travels through other people's databases and comes back later: an unknown token is ignored, a crop that is not one of the three is dropped, a filter is stripped of anything that could reach a style attribute, and a focus outside 0-100 is clamped. The server's host checks and its ownership check strip the fragment first - without that, a player would have stopped owning their own photograph the moment they retouched it.

### Correctifs (miroir français)

- **La 1.2.7 cassait l'application Mail sur tout serveur qui l'avait prise.** `vphone_mail_accounts` avait `PRIMARY KEY (citizenid)` et aucune colonne `id`, ce qui était juste tant qu'un personnage n'avait qu'une adresse. Le travail sur les adresses multiples lisait `ORDER BY id ASC` et insérait une seconde ligne par personne, sans que la table soit modifiée en conséquence : la requête demandait donc une colonne inexistante et une seconde adresse était une erreur de clé dupliquée. Une installation neuve avait le même défaut, puisque le `CREATE TABLE` lui-même était faux. La table est maintenant indexée sur un `id`, garde `address` en UNIQUE pour que deux personnes ne puissent jamais avoir la même, et indexe `citizenid` pour qu'une personne puisse en avoir plusieurs. Une table existante est modifiée en **une seule instruction**, parce que MySQL exige qu'une colonne AUTO_INCREMENT soit indexée à tout instant et que supprimer l'ancienne clé séparément est refusé — et si l'ALTER échoue pour une raison quelconque, le SQL exact à lancer à la main est imprimé, car une migration qui échoue en silence laisse une application cassée et aucun indice.
- **Une photo retouchée revenait à l'original partout sauf dans la Galerie.** On modifie une photo, on la publie sur Bleeter, et l'originale apparaît. La modification est une **recette** — un nom de filtre, une forme de recadrage, la position du recadrage — et non une image ré-encodée, ce qui est un bon choix : ré-encoder une capture dans un navigateur puis la re-téléverser représenterait beaucoup de machinerie pour un virage de couleur. Mais la recette ne vivait que sur la ligne de la galerie, et publier une photo n'emportait que l'URL. La recette voyage désormais dans le **fragment** de l'URL, que le navigateur retire avant de demander l'image : la photo se charge donc exactement au même endroit, et chaque colonne, charge utile et table qui stocke déjà une URL emporte aussi la modification, sans aucun changement de schéma. Les publications et les bulles de message passent par un helper unique qui l'applique ; les arrière-plans passaient déjà par `photoStyle`, qui comprend maintenant les deux formes. Le décodeur est volontairement tolérant, parce que cette chaîne traverse les bases de données d'autres gens et revient plus tard : un jeton inconnu est ignoré, un recadrage qui n'est pas l'un des trois est écarté, un filtre est débarrassé de tout ce qui pourrait atteindre un attribut de style, et une position hors de 0-100 est bornée. Les contrôles d'hébergeur du serveur et son contrôle de propriété retirent le fragment d'abord — sans cela, un joueur aurait cessé de posséder sa propre photo dès qu'il l'aurait retouchée.

---

## [1.2.7] - 2026-07-26

### Added (English first)

- **Domains reserved for a job.** `@lspd.gov` is worth nothing if any player can take `chief@lspd.gov` before the actual chief does. `Config.Mail.reserved` maps a domain to the jobs allowed on it; a qualifying player is offered it alongside the public ones, marked, and nobody else is offered it at all. **Enforced on the server, not by being left out of the list the page was handed** - a client can ask for any string, and a domain that is only reserved because nobody was shown it is not reserved. An address already created **survives the player losing the job**: a dismissed officer keeping their address is a matter to settle in character, and revoking it would silently break every thread they are part of. Take the job away and they simply cannot make a new one.
- **A domain a player buys.** `Config.Mail.custom` - off by default, because a server should decide to sell something - lets a player register a domain of their own for a company or a paper. The money is taken **before** the domain is registered and `Bridge.RemoveMoney` fails closed, with a refund if the insert then fails: a domain handed over on a failed payment is the one mistake here that cannot be undone quietly. A `blocked` list refuses anything that reads like a public service, matched **per dot-separated label and as a substring**, so `police.ls` and `ls-police.com` are both refused rather than only the first. A domain the operator already uses in either list is refused regardless. Owning one lets that player create addresses on it - not hand them to other people, which is a company directory and a bigger feature than pretending to offer it would be honest about.
- **More than one address, switched between in the app.** `Config.Mail.maxAccounts`, three by default. The address line above the mailbox - already on screen - is now the control, opening the list with the one being read marked and a way to add another while under the limit. There is **no stored "active address"**: the page names which of its addresses each request acts as and the server checks it belongs to the caller, which is simpler than a pointer that can fall out of step and stricter, because there is no state to get wrong. An address the caller does not own falls back to their first rather than failing, so an older page keeps working exactly as it did.
- **An image on a mail**, picked from the phone's gallery or given as a link, shown under the text and opening the photo viewer when tapped. The URL is fetched by every recipient's client, so it goes through the same host allowlist as a wallpaper - and a disallowed one **refuses the send** rather than quietly dropping the attachment, because a mail that silently loses its image is worse than one that will not go.

### Fixed

- **The domain picker hid every option past the third.** It was a `.seg.scroll`, which hides its scrollbar, so a fourth domain simply vanished off the right edge with nothing to say it was there - and this list only gets longer, with a reserved domain per public service plus whatever a player has bought. Chips that wrap now: taller, and every option visible.

### Ajouts (miroir français)

- **Des domaines réservés à un métier.** `@lspd.gov` ne vaut rien si n'importe quel joueur peut prendre `chief@lspd.gov` avant le vrai chef. `Config.Mail.reserved` associe un domaine aux métiers autorisés ; un joueur qui y a droit se le voit proposer à côté des domaines publics, signalé, et personne d'autre ne se le voit proposer du tout. **Appliqué sur le serveur, pas en étant absent de la liste remise à la page** — un client peut demander n'importe quelle chaîne, et un domaine réservé seulement parce que personne ne l'a vu n'est pas réservé. Une adresse déjà créée **survit à la perte du métier** : un officier renvoyé qui garde son adresse est une affaire à régler en jeu, et la révoquer casserait en silence tous les fils dont il fait partie. Retirez-lui le métier et il ne peut simplement plus en créer de nouvelle.
- **Un domaine qu'un joueur achète.** `Config.Mail.custom` — désactivé par défaut, parce qu'un serveur doit décider de vendre quelque chose — permet à un joueur d'enregistrer son propre domaine pour une entreprise ou un journal. L'argent est prélevé **avant** l'enregistrement et `Bridge.RemoveMoney` échoue en refusant, avec remboursement si l'insertion échoue ensuite : un domaine remis sur un paiement échoué est la seule erreur ici qu'on ne peut pas défaire discrètement. Une liste `blocked` refuse tout ce qui ressemble à un service public, testée **par étiquette séparée par des points et en sous-chaîne**, donc `police.ls` et `ls-police.com` sont tous deux refusés et non le premier seulement. Un domaine que l'opérateur utilise déjà dans l'une des deux listes est refusé quoi qu'il arrive. En posséder un permet à ce joueur d'y créer des adresses — pas d'en distribuer à d'autres, ce qui serait un annuaire d'entreprise, une fonctionnalité plus grosse que ce qu'il serait honnête de prétendre offrir.
- **Plus d'une adresse, avec bascule dans l'application.** `Config.Mail.maxAccounts`, trois par défaut. La ligne d'adresse au-dessus de la boîte — déjà à l'écran — devient le contrôle : elle ouvre la liste avec celle en cours de lecture signalée et un moyen d'en ajouter une tant que la limite n'est pas atteinte. Il n'y a **aucune « adresse active » stockée** : la page indique laquelle de ses adresses chaque requête utilise et le serveur vérifie qu'elle appartient à l'appelant — plus simple qu'un pointeur qui peut se désynchroniser, et plus strict, puisqu'il n'y a aucun état à se tromper. Une adresse que l'appelant ne possède pas retombe sur la première au lieu d'échouer, donc une page plus ancienne continue de fonctionner exactement comme avant.
- **Une image sur un mail**, choisie dans la galerie du téléphone ou donnée par lien, affichée sous le texte et ouvrant la visionneuse au clic. L'URL est chargée par le client de chaque destinataire : elle passe donc par la même liste d'hébergeurs autorisés qu'un fond d'écran — et un hébergeur refusé **refuse l'envoi** au lieu d'abandonner discrètement la pièce jointe, parce qu'un mail qui perd son image en silence est pire qu'un mail qui ne part pas.

### Correctifs

- **Le sélecteur de domaine cachait toutes les options après la troisième.** C'était un `.seg.scroll`, qui masque sa barre de défilement : un quatrième domaine disparaissait simplement au-delà du bord droit sans que rien ne signale sa présence — et cette liste ne fait que s'allonger, avec un domaine réservé par service public plus ce qu'un joueur a acheté. Ce sont maintenant des pastilles qui passent à la ligne : plus haut, et toutes les options visibles.

---

## [1.2.6] - 2026-07-26

### Fixed (English first)

- **The phone showed translation keys until the resource was restarted.** The string table was sent with every `open` and pushed with the payphone panel, and that is not sufficient: NUI **drops a message delivered to a page that has not finished loading**, silently, with nothing logged anywhere. A restart reloads the page and re-sends, which is exactly why restarting appeared to fix it. So the page now **asks** on load - a page that asks cannot be too early, because it only asks once it exists - and the client answers through a `strings` callback. The client also re-pushes the table when the language lands on the state bag, which the server sets as the character loads: a page that asked before that arrived was holding the fallback language rather than the configured one, and it now gets the right table the moment it can be known, instead of at the next open.
- **A missing string is humanised rather than printed raw.** `L` returned the key itself, which is how a screen ends up reading `PH.BOOTH_TITLE` - worse than useless, because it looks like a broken script rather than a missing translation. A key with no entry now shows its last segment tidied: `ph.booth_title` reads `Booth Title`. Wrong language, plainly, but a player can still tell what a button does. The first miss also prints one line to F8 naming the likely cause and asks the client again.
- **Two ringtones had no names at all.** The ringtone list offered `signal` and the alert list offered `note`, and neither had a locale entry, so the Sounds screen listed `ph.tone_signal` and `ph.tone_note`. Thirty server error codes were in the same state - `nomoney`, `locked`, `range`, `nokey`, `cooldown` among them - and all thirty now have a sentence in both languages. `check_keys.py` could never have caught these: it finds literal `L('ph.x')` calls and these are built as `L('ph.tone_' + name)`. A second checker now enumerates the sets those prefixes are built from - the ringtone and alert tables, the app categories, the tenancy words, and every `error = '...'` in the server files - and fails when one has no string.
- **Opening the Music playlists tab threw `noDeck is not defined`** and left the view half drawn. A regression from 1.2.2: the "no radio script installed" hint was a `const` declared in `RENDER.music` and used in `musicRenderPlaylists`, which is a different function. It is a function of the model now, so it cannot be out of scope anywhere.
- **`noindercept` was a typo** for `nointercept`, so the police interception refusal had no string either.

### Changed

- **French is the default language and the fallback.** A server that sets `phone_locale` gets what it asked for exactly as before; this is only what happens when nobody has said. It is also the language a key missing from another locale file falls back to, so a partial translation reads as French rather than as nothing, and `locales/fr.lua` loads first as the base table. **On upgrade, a server that never set `phone_locale` changes from English to French** - add `set phone_locale "en"` to keep English.

### Correctifs (miroir français)

- **Le téléphone affichait des clés de traduction jusqu'au redémarrage de la ressource.** La table de chaînes était envoyée avec chaque `open` et poussée avec le panneau de cabine, et cela ne suffit pas : NUI **abandonne un message livré à une page qui n'a pas fini de charger**, en silence, sans rien journaliser. Un redémarrage recharge la page et renvoie le message — c'est précisément pourquoi redémarrer semblait corriger le problème. La page **demande** donc maintenant au chargement — une page qui demande ne peut pas être trop tôt, puisqu'elle ne demande qu'une fois qu'elle existe — et le client répond via un callback `strings`. Le client repousse aussi la table quand la langue arrive sur le state bag, que le serveur renseigne au chargement du personnage : une page qui avait demandé avant cela détenait la langue de repli et non celle configurée, et elle reçoit désormais la bonne table dès que celle-ci peut être connue, au lieu d'attendre la prochaine ouverture.
- **Une chaîne manquante est humanisée au lieu d'être affichée brute.** `L` renvoyait la clé elle-même : c'est ainsi qu'un écran finit par afficher `PH.BOOTH_TITLE` — pire qu'inutile, parce que cela ressemble à un script cassé plutôt qu'à une traduction manquante. Une clé sans entrée affiche maintenant son dernier segment nettoyé : `ph.booth_title` se lit `Booth Title`. La mauvaise langue, évidemment, mais un joueur peut toujours comprendre à quoi sert un bouton. Le premier manque imprime aussi une ligne dans F8 nommant la cause probable et redemande la table au client.
- **Deux sonneries n'avaient aucun nom.** La liste des sonneries proposait `signal` et celle des alertes `note`, sans entrée de langue ni pour l'une ni pour l'autre : l'écran des sons listait donc `ph.tone_signal` et `ph.tone_note`. Trente codes d'erreur du serveur étaient dans le même état — dont `nomoney`, `locked`, `range`, `nokey`, `cooldown` — et les trente ont maintenant une phrase dans les deux langues. `check_keys.py` ne pouvait pas les attraper : il trouve les appels littéraux `L('ph.x')` et ceux-ci sont construits en `L('ph.tone_' .. nom)`. Un second vérificateur énumère désormais les ensembles dont ces préfixes sont construits — les tables de sonneries et d'alertes, les catégories d'applications, les mots de bail, et chaque `error = '...'` des fichiers serveur — et échoue quand l'un n'a pas de chaîne.
- **Ouvrir l'onglet des playlists de Musique levait `noDeck is not defined`** et laissait la vue à moitié dessinée. Une régression de la 1.2.2 : l'indication « aucun script radio installé » était un `const` déclaré dans `RENDER.music` et utilisé dans `musicRenderPlaylists`, qui est une autre fonction. C'est maintenant une fonction du modèle, donc elle ne peut plus être hors de portée nulle part.
- **`noindercept` était une faute de frappe** pour `nointercept` : le refus d'interception policière n'avait donc pas de chaîne non plus.

### Modifications

- **Le français est la langue par défaut et la langue de repli.** Un serveur qui renseigne `phone_locale` obtient exactement ce qu'il a demandé, comme avant ; ceci ne concerne que le cas où personne n'a rien dit. C'est aussi la langue vers laquelle retombe une clé manquante d'un autre fichier de langue, pour qu'une traduction partielle se lise en français plutôt que pas du tout, et `locales/fr.lua` est chargé en premier comme table de base. **À la mise à jour, un serveur qui n'a jamais renseigné `phone_locale` passe de l'anglais au français** — ajoutez `set phone_locale "en"` pour conserver l'anglais.

---

## [1.2.5] - 2026-07-26

### Added (English first)

- **`Config.Licences` — what the Wallet calls each licence.** A licence arrives from your framework as an identifier, because that is what the script issuing it stores: `driver`, `cdl`, `fish`. Almost none of them carry a label, and no per-licence locale key shipped, so the Wallet had nothing to show but the column value - a wallet listing `cdl` and `fish` is not a wallet. The value is either a **plain label**, used exactly as written, or a **locale key** (anything starting `ph.`), looked up in the reader's own language - one field, so a single-language server and a bilingual one are both served rather than each getting half of two. The resolution order is the operator's config, then a locale key, then whatever label the issuing script gave, then the identifier with its separators tidied: `weapon_license` reads as `Weapon License` even when nobody has configured anything. It ships with the fourteen identifiers qb-core, Qbox and ESX hand out between them, so most servers see real names on the first restart. A value that is not a non-empty string is ignored rather than drawn.

### Changed

- **The two licence status words left the per-licence namespace.** `ph.lic_held` and `ph.lic_none` sat in `ph.lic_*`, which is now where per-licence names live - so a framework issuing a licence literally called `held` or `none` would have had its name silently replaced by a status word. They are `ph.lic_status_held` and `ph.lic_status_none`. Nothing outside the phone read them.

### Ajouts (miroir français)

- **`Config.Licences` — comment le Portefeuille nomme chaque permis.** Un permis arrive du framework sous forme d'identifiant, parce que c'est ce que stocke le script qui le délivre : `driver`, `cdl`, `fish`. Presque aucun ne porte de libellé, et aucune clé de langue par permis n'était livrée : le Portefeuille n'avait donc que la valeur de colonne à afficher — et un portefeuille qui liste `cdl` et `fish` n'est pas un portefeuille. La valeur est soit un **libellé simple**, utilisé tel quel, soit une **clé de langue** (tout ce qui commence par `ph.`), cherchée dans la langue du lecteur — un seul champ, pour qu'un serveur monolingue et un serveur bilingue soient tous deux servis au lieu de recevoir chacun la moitié de deux champs. L'ordre de résolution est : la configuration de l'opérateur, puis une clé de langue, puis le libellé fourni par le script, puis l'identifiant avec ses séparateurs nettoyés — `weapon_license` se lit `Weapon License` même sans rien configurer. Livré avec les quatorze identifiants que qb-core, Qbox et ESX délivrent entre eux : la plupart des serveurs voient donc de vrais noms au premier redémarrage. Une valeur qui n'est pas une chaîne non vide est ignorée plutôt qu'affichée.

### Modifications

- **Les deux mots d'état des permis ont quitté l'espace de noms par permis.** `ph.lic_held` et `ph.lic_none` se trouvaient dans `ph.lic_*`, qui est désormais l'endroit où vivent les noms de permis — un framework délivrant un permis littéralement appelé `held` ou `none` aurait donc vu son nom remplacé en silence par un mot d'état. Ils s'appellent `ph.lic_status_held` et `ph.lic_status_none`. Rien en dehors du téléphone ne les lisait.

---

## [1.2.4] - 2026-07-26

### Fixed (English first)

- **AirDropping your own number saved it under the number instead of your name.** The receiver's new contact read `555-0142`, so a phone book filled up with rows that had nothing to tell them apart. The page sent an empty name and the accept path falls back to the number - which is the right fallback for a contact card with no label, and was simply wrong here. The name a player typed during setup is exactly the right label and the server already holds it, so **the server derives it** rather than reading it from the payload: this is a row that lands in somebody ELSE's contact book, and a client that could choose the name it is saved under could introduce itself as anybody. A name sent by the page for your own number is now ignored. With no setup name it falls back to the character's name, and to an empty label rather than a crash if there is neither. Sharing somebody else's contact card is untouched - there the name IS the sender's own label for a third party, and nobody else's to know.

### Correctifs (miroir français)

- **Partager son propre numéro par AirDrop l'enregistrait sous le numéro au lieu du nom.** Le nouveau contact du destinataire affichait `555-0142`, donc un répertoire se remplissait de lignes que rien ne distinguait. La page envoyait un nom vide et le chemin d'acceptation retombe sur le numéro — ce qui est le bon repli pour une fiche de contact sans libellé, et était simplement faux ici. Le nom qu'un joueur a saisi lors de la configuration est exactement le bon libellé et le serveur le détient déjà : **c'est donc le serveur qui le déduit** au lieu de le lire dans la charge utile. Cette ligne atterrit dans le répertoire de quelqu'un d'AUTRE, et un client capable de choisir le nom sous lequel il est enregistré pourrait se présenter comme n'importe qui. Un nom envoyé par la page pour votre propre numéro est désormais ignoré. Sans nom de configuration, cela retombe sur le nom du personnage, puis sur un libellé vide plutôt qu'une erreur s'il n'y a ni l'un ni l'autre. Partager la fiche de contact de quelqu'un d'autre n'est pas touché : là, le nom EST le libellé propre de l'expéditeur pour un tiers, et personne d'autre n'a à le connaître.

---

## [1.2.3] - 2026-07-26

### Fixed (English first)

- **A housing or garage script's own key no longer reaches the screen raw.** The Property app showed `2_grappeseed_main_street` as both the title and the address, because `Bridge.Properties.Owned` falls back to the key when the script gives no label - and Quasar gives nothing but a key, its labels living behind an escrowed core. Underscores and dashes become spaces and each word gets a capital, so that reads `2 Grappeseed Main Street`. The Garage app had the same defect for the same reason and gets the same treatment. **Only ever applied to something that looks like a key** - separators and no spaces - because a label a person actually wrote is theirs: title-casing real prose is how `Rue de la Paix` becomes `Rue De La Paix`. The rest of each word is left exactly as written, so `MAIN` stays `MAIN`. And the address line is dropped when it would only repeat the title, which is what an unnamed house was doing.

### Correctifs (miroir français)

- **La clé interne d'un script de logement ou de garage n'atteint plus l'écran telle quelle.** L'application Logement affichait `2_grappeseed_main_street` en titre et en adresse, parce que `Bridge.Properties.Owned` retombe sur la clé quand le script ne donne pas de libellé — et Quasar ne donne rien d'autre qu'une clé, ses libellés vivant derrière un cœur escrow. Les tirets bas et les tirets deviennent des espaces et chaque mot prend une majuscule : cela se lit `2 Grappeseed Main Street`. L'application Garage avait le même défaut pour la même raison et reçoit le même traitement. **Appliqué uniquement à ce qui ressemble à une clé** — des séparateurs et aucune espace — parce qu'un libellé écrit par une personne lui appartient : mettre de la vraie prose en capitales, c'est ainsi que `Rue de la Paix` devient `Rue De La Paix`. Le reste de chaque mot est laissé tel quel, donc `MAIN` reste `MAIN`. Et la ligne d'adresse est retirée quand elle ne ferait que répéter le titre, ce que faisait un logement sans nom.

---

## [1.2.2] - 2026-07-26

### Added (English first)

- **A number can be grouped for reading without changing what it is.** `Config.NumberDisplay` puts a separator in every N characters **visually**, so a number minted as `##########` and stored as `4155550142` reads as `415-555-0142` on the lock screen, in Settings, in Contacts and wherever an app asks you to confirm it. Nothing about the stored value moves: the database, the dialler, the clipboard, an outgoing call and every export still carry the real number, and the Settings row's copy action deliberately copies the ungrouped one - pasting `415-555-0142` where `4155550142` was expected would be a bug this feature created. A **trailing group of one is absorbed** into the group before it, so ten digits at three give `415-555-0142` and never `415-555-014-2`; a single orphaned digit reads as a mistake rather than as a convention, which is what somebody means by "every three" as opposed to what they would want literally applied to the last character. A number that already carries its own punctuation - `555-0142`, because `Config.NumberFormat` said so - is **left exactly as it is**, since regrouping it would produce `555--01-42`; `onlyWhenPlain = false` regroups regardless, stripping the old punctuation first. `scope` is `own` by default and `all` extends it to every number the phone draws, because a contact's number is text somebody typed and silently disagreeing with what they entered is worse than leaving it. Grouping happens **before** masking, so a number hidden by streamer mode still reads as one: `•••-•••-••••`.

### Ajouts (miroir français)

- **Un numéro peut être groupé pour la lecture sans que ce qu'il est ne change.** `Config.NumberDisplay` insère un séparateur tous les N caractères **visuellement** : un numéro généré en `##########` et stocké `4155550142` se lit `415-555-0142` sur l'écran de verrouillage, dans les Réglages, dans les Contacts et partout où une application demande de le confirmer. Rien de la valeur stockée ne bouge : la base, le clavier d'appel, le presse-papiers, un appel sortant et chaque export portent toujours le vrai numéro, et l'action de copie de la ligne des Réglages copie volontairement la version non groupée — coller `415-555-0142` là où `4155550142` était attendu serait un bug créé par cette fonctionnalité. Un **groupe final d'un seul caractère est absorbé** par le groupe précédent : dix chiffres par trois donnent `415-555-0142` et jamais `415-555-014-2` ; un chiffre orphelin se lit comme une erreur et non comme une convention, ce qui correspond à ce qu'on veut dire par « tous les trois » plutôt qu'à son application littérale au dernier caractère. Un numéro qui porte déjà sa propre ponctuation — `555-0142`, parce que `Config.NumberFormat` l'a dit — est **laissé exactement tel quel**, puisque le regrouper produirait `555--01-42` ; `onlyWhenPlain = false` regroupe quand même, en retirant d'abord l'ancienne ponctuation. `scope` vaut `own` par défaut et `all` l'étend à tous les numéros affichés, parce que le numéro d'un contact est un texte saisi par quelqu'un et qu'être silencieusement en désaccord avec ce qu'il a entré est pire que de le laisser. Le groupement intervient **avant** le masquage : un numéro caché par le mode streameur se lit donc toujours comme un numéro — `•••-•••-••••`.

---

## [1.2.1] - 2026-07-26

### Added (English first)

- **`/phoneadmin renumber` — give characters a number in YOUR format.** `Config.Compat.numbers = 'phone'` has always told the phone to ignore the framework's numbers and mint its own, but it could only ever govern characters from that point on: a number already stored cannot be changed retroactively, so on the one kind of server that wanted the setting - a qb-core server that already has players, whose `charinfo` numbers the phone adopted on an earlier boot - the switch appeared to do nothing at all. `renumber [id|cid] confirm` mints one character a fresh number in the current `Config.NumberFormat`; `renumber all confirm` does the lot, paced so a few thousand rows do not stutter the server. It mints through the **same** path a new character uses, so the payphone-shape refusal and the uniqueness check are the same ones - a second implementation would have drifted. The per-session cache is invalidated, so a connected player is not left answering with their old number, and the write-back honours `Config.Compat.numbers`. **Anybody who saved the old number in their contacts keeps the old number**, and that is deliberate: a contact is a row on somebody else's phone, and rewriting other people's address books to follow a staff action would be worse than the problem. `exports['v-phone']:Renumber(citizenid)` and `:RenumberAll()` for a server that would rather drive it itself.
- **The number format is checked at boot, and each mistake is named.** A format that cannot work used to be discovered forty draws into a player's first connection, as one line about "too few digits" that arrived long after the config was written and named nothing specific. Now: an empty format, a format with no `#` in it (every character would be minted the *same* number), fewer than four `#` (a busy server runs out), longer than the 20-character column (MySQL truncates, so two different numbers can end up stored as one string), and an overlap with `Config.Booth.numberFormat` (a payphone is recognised by the shape of its number alone, so those draws are refused and minting quietly slows to a crawl). Each is its own line with the specific answer.

### Changed

- **`Config.Compat.numbers` and `Config.NumberFormat` are documented where somebody looking for them would look.** The switch was a single hundred-character comment listing three values, which is a listing and not documentation - the setting existed, worked, and was undiscoverable. Both now explain the three cases, what changing them does and does not affect, and the format section carries worked examples (`5555-####-####`, `(###) ###-####`, `+33 # ## ## ## ##`, `##########`) with the three constraints stated. The README gained a **Phone numbers** section in both languages.

### Ajouts (miroir français)

- **`/phoneadmin renumber` — donner aux personnages un numéro dans VOTRE format.** `Config.Compat.numbers = 'phone'` a toujours indiqué au téléphone d'ignorer les numéros du framework et de générer les siens, mais cela ne pouvait valoir que pour les personnages à partir de ce moment : un numéro déjà enregistré ne peut pas être changé rétroactivement, donc sur le seul type de serveur qui voulait ce réglage — un serveur qb-core qui a déjà des joueurs, dont le téléphone a adopté les numéros de `charinfo` à un démarrage précédent — l'interrupteur semblait ne rien faire du tout. `renumber [id|cid] confirm` génère pour un personnage un nouveau numéro dans le `Config.NumberFormat` courant ; `renumber all confirm` fait tout le monde, cadencé pour que quelques milliers de lignes ne fassent pas saccader le serveur. La génération passe par le **même** chemin qu'un nouveau personnage : le refus des formes de cabine et la vérification d'unicité sont donc les mêmes — une seconde implémentation aurait dérivé. Le cache de session est invalidé, pour qu'un joueur connecté ne réponde pas avec son ancien numéro, et la réécriture respecte `Config.Compat.numbers`. **Quiconque avait enregistré l'ancien numéro dans ses contacts garde l'ancien numéro**, et c'est volontaire : un contact est une ligne sur le téléphone de quelqu'un d'autre, et réécrire les répertoires des autres pour suivre une action staff serait pire que le problème. `exports['v-phone']:Renumber(citizenid)` et `:RenumberAll()` pour un serveur qui préfère le piloter lui-même.
- **Le format de numéro est vérifié au démarrage, et chaque erreur est nommée.** Un format inutilisable se découvrait auparavant quarante tirages après la première connexion d'un joueur, sous la forme d'une ligne sur « trop peu de chiffres » qui arrivait longtemps après l'écriture de la configuration et ne nommait rien de précis. Désormais : un format vide, un format sans `#` (tous les personnages recevraient le *même* numéro), moins de quatre `#` (un serveur chargé épuise le stock), plus long que la colonne de 20 caractères (MySQL tronque, donc deux numéros différents peuvent finir stockés comme une seule chaîne), et un chevauchement avec `Config.Booth.numberFormat` (une cabine est reconnue à la seule forme de son numéro, donc ces tirages sont refusés et la génération ralentit silencieusement). Chacune a sa ligne, avec la réponse précise.

### Modifications

- **`Config.Compat.numbers` et `Config.NumberFormat` sont documentés là où on irait les chercher.** L'interrupteur était un unique commentaire de cent caractères listant trois valeurs, ce qui est une liste et pas une documentation : le réglage existait, fonctionnait, et était introuvable. Les deux expliquent maintenant les trois cas, ce que changer l'un affecte et n'affecte pas, et la section format porte des exemples concrets (`5555-####-####`, `(###) ###-####`, `+33 # ## ## ## ##`, `##########`) avec les trois contraintes énoncées. Le README a gagné une section **Numéros de téléphone** dans les deux langues.

---

## [1.2.0] - 2026-07-26

### Added (English first)

- **A track can be AirDropped.** Share from any track's sheet and the person next to you gets it in their own library, ready to play. A track on this phone is a link and two labels, so that is what travels - not a copy of a file. Deliberately **not** ownership-checked the way a photo is: a photo URL identifies a file a character took, and passing somebody else's off as yours is the thing that check exists to stop, while a music link is public by nature and passing one on is the entire point. It does go through `Config.Music.hosts`, because that governs what may be streamed on the server at all and an AirDrop must not be a way around it.
- **The admin commands are in the README, and in the chat box.** Type `/phoneadmin` and the autocomplete lists all twenty-four subcommands with their arguments named. Registered per player on join and **only for staff**: suggesting `/phoneadmin wipe` to somebody who cannot run it is an invitation to try, and listing the staff tools to everybody is telling everybody what to look for. `/phoneadminhelp` re-sends the list, for an ace granted after somebody joined. The README documents every one of them, grouped by what they touch - reading a phone, acting on one phone, the whole server - in both languages.
- **Music actually plays.** The phone has no audio engine and cannot have one - playing a URL out loud in GTA means an NUI page that streams it, and that page belongs to a resource - so the app has always kept the library and handed the sound elsewhere. It now hands it to [xsound](https://github.com/Xogy/xsound), which is MIT and free, and all three outputs work for real: **headphones** stay on your client and nobody else hears them, the **phone speaker** is broadcast so everybody near you does, and the **car radio** is positioned on the vehicle. The two decks that were supported before are both paid, which is how a finished Music app came to be one nobody could use. A positioned sound also **follows its owner** - pushed on a ticker while it plays - because a sound that stays where it started leaves your music standing in the street as you walk away, and leaves a car radio behind at the traffic lights. `Config.Music.speakerRange` caps how far the speaker carries, 12 m by default, because a phone speaker is a phone speaker and the obvious abuse is broadcasting across a district.
- **Apps can be uninstalled from the store, and only the ones that should be.** A Remove button on a downloaded app's page, with a confirmation that says reinstalling is free - what was paid for is remembered against the character, so it is the app you bought and not the download. Apps that came WITH the phone have no button and the server refuses the request outright: a player who deletes the Bank has not freed up a slot, they have broken a feature their server expects them to have and will report the missing icon as a bug.
- **More for staff, and the console is quiet by default.** `/phoneadmin` gained the reads support work actually needs - `who` lists everybody with a phone open, `contacts` and `apps` and a bare `number [id]` read a character's phone without touching it - plus `announce` to every phone online and `batteryall`. Twenty-four subcommands, each behind its own switch in `Config.Admin.actions`, and every one of them is exercised by a test that runs the real command under a real Lua: it checks that each subcommand reaches the export it should, that none runs without the ace, that each switch is honoured, and that no branch is unreachable. That last check earned its place immediately - `number [id]` as a read was dead code, because the write branch claimed the subcommand unconditionally and an elseif chain is ordered.
- **Staff can cut the network, and take one phone out of service.** `/phoneadmin outage [bars] (minutes)` drops the whole server to a ceiling; `outage here [radius] [bars]` cuts a circle around you, for a jammer during a heist or one district in a storm. Bars rather than on/off is the point - *one bar* is a far more interesting outage than *no phone*, because calls drop and players have to move to be heard. It goes through the same ceiling the map's dead zones use, and the worst wins, so a global outage cannot be escaped by standing somewhere with perfect reception. `brick` takes a single handset out of service instead: the network is fine, that phone is not, for one that was smashed or confiscated. It is keyed by citizen id so it survives reconnecting, and a bricked phone refuses to OPEN rather than opening onto features that quietly fail - a phone that answers nothing reads as a broken script and gets reported as a bug instead of played as a scene. Nothing is persisted, deliberately: a restart clears every outage, so one nobody remembers setting can never survive a crash. `AddOutage`, `ClearOutage`, `GetOutages`, `BrickPhone` and `UnbrickPhone` are exports too, for a heist script that wants to jam a block itself.
- **More of a player's phone reachable from staff.** `/phoneadmin notify` puts a banner on their screen - which is not a text message: it does not persist and it comes from no number - and `/phoneadmin app [id] give|take [appid]` installs or removes an app on a character. Each sits behind its own switch in `Config.Admin.actions`, so an action you do not want staff to have is removed rather than trusted not to be typed.
- **Hush is a dating app now, not a demo.** Three photographs per profile tapped through with the progress bars every swipe app uses, a self-declared gender and who you want to be shown, an age range, distance in metres, super likes, an undo, and unmatching. The rule the deck follows: **a card that cannot become a match should not be dealt** - so it filters on what you are looking for AND on whether the other profile is looking for you, with "no opinion" passing rather than excluding, because most profiles will never fill it in. Distance is rounded to ten metres before it leaves the server and is absent entirely for somebody not connected: a dating app has no business handing one player another's exact position. A super like is a like that says so, capped at `Config.Social.hush.dailySuper` per day - the cap **is** the feature, since a signal everybody can send at will says nothing - and it is shown on the card **before** you swipe, which is the whole point of one. Undo takes back your last **pass only**: undoing a like would let somebody retract a match after seeing who it was, and a match is the one thing on this app both sides agreed to. Unmatching deletes **both** rows, because half a match puts the person straight back in the deck as somebody who already liked you and the next swipe re-matches you with somebody you just walked away from. The match itself now arrives as a sheet with a "say hello" button into the conversation rather than a banner that slides away while you are still reading it.
- **Saved posts.** A bookmark on every card, and a Saved grid reached from your own profile. The one thing on a social app that is nobody else's business: a like is public and a repost is public, but a save has **no count anywhere and notifies nobody** - telling the author would make it public. Ordered by when it was kept rather than when it was posted, because somebody looking through their saves remembers keeping the thing.
- **Explore, on Snapmatic.** A grid of photographs from accounts you do NOT already follow, ordered by likes over a recent window. Both halves are deliberate: excluding the people you follow is what makes it different from the feed, and a window rather than all time is what stops it being a permanent hall of fame. Tapping a tile opens the post with its caption, likes and comments.
- **Double-tap a photograph to like it.** The gesture everybody arrives already knowing, with a heart thrown over the picture. It only ever LIKES, never unlikes - the second tap of a slightly slow double tap would otherwise undo the first, so the gesture would work or not depending on how fast somebody's fingers are.
- **Who watched your story.** "Seen by" along the bottom of your own story, opening the list of handles. The seen table has existed since stories shipped and only ever drove the unseen ring; this reads it the other way. **Your own story only** - asking for a story id that is not yours answers nothing rather than a list of names, and that is checked on the server against the story's author, not decided by the page.
- **Your server ID on the lock screen.** The temporary id staff ask for constantly, and the one thing a player cannot look up on their own phone - so it sits on the lock screen beside the number, readable without unlocking. Asked once per connection, since it cannot change without reconnecting. There is a switch for it in Settings, on by default because a player who has never opened Settings should still be able to answer the question. Deliberately NOT masked by streamer mode: a server id is already public in the player list, and it is something a viewer would be told in order to help rather than something to hide from them.
- **Streamer mode.** A switch in Settings, under calls and privacy, that masks every phone number on screen: your own, a caller's, a contact's, the one on the bank card. The digits go and the shape stays, so a masked number still reads as one. Display only and deliberately so - nothing is hidden from the server, calls and messages are unaffected, and copying still yields the real number, because the problem being solved is what sits on camera. A contact's name is never masked: hiding "Bob" would make the phone unusable on stream rather than safer.
- **Cover images on Bleeter and Snapmatic profiles.** A banner above the avatar, set from a URL or picked straight out of the gallery, through the same host allowlist as an avatar - it faces every visitor, so it is exactly as public as a post's image. Only drawn when there is one, and the column is added to an existing table on its own, since `CREATE TABLE IF NOT EXISTS` would never have added it.
- **Bleeter has notifications.** The thing whose absence was most felt: a like, a reply, a repost, a follow and a mention now reach the person they happened to, in their own tab with a dot on it until read. Each one carries who did it, an excerpt of the post it happened to, and opens that post - or the profile, for a follow, which has no post behind it. Nobody is ever told about their own action, and a like toggled off and on again is one event rather than three, because the notification belongs to the act and not to the state.
- **Hashtags, a timeline per tag, and trending.** A #tag in a post becomes a button that opens every post carrying it, and the search tab shows what is being talked about over a configurable window (`Config.Social.trendingHours`, 48 by default) with the post count behind each. Tags are extracted once when the post is written into their own indexed table - the alternative is a `LIKE '%#tag%'` scan of every post ever made each time somebody taps one, which is fine on a test server and hopeless on a real one. **Accents survive**: the obvious `[%w_]` pattern cut #soirée into a fragment plus a stray byte, and `string.lower` is byte-wise and locale-dependent - on a Latin-1 locale it maps 0xC3, the lead byte of every accented Latin character, to 0xE3 - so lowercasing is restricted to A-Z and truncation walks back to a character boundary.
- **Mentions.** An @handle in a post becomes a link to that profile and notifies them, if an account of that name exists on that app. Bleeter and Snapmatic are separate: a handle on one is not reachable from the other.
- **Staff can hand out the verified badge.** The `verified` column and the badge itself have existed since the app shipped - the badge is drawn wherever a name appears, on a card, a comment and a profile - and nothing ever set the column, so no account could be verified by anybody. `/phoneadmin verify @handle` grants it, `off` takes it away, `snap` targets Snapmatic instead of Bleeter, and `/phoneadmin verified` lists who has one. By handle rather than by character, because a badge belongs to an account and staff reading a report have the @handle in front of them. It is an **export, never a callback**: a client cannot ask to be verified, and the command sits behind the same ace as every other staff action with its own `Config.Admin.actions.verify` switch. An account whose badge changes while its owner is looking at the app is told to redraw, because the badge is on every card they have ever posted.
- **A Hospitals tab in the Health app.** A list the operator writes in `Config.Hospitals` - a name, an address, a position - and tapping one sets a map waypoint. The phone cannot work out where a server put its hospitals, because an MLO moves the door, so it shows what it was told and nothing more. The five medical centres GTA ships are there as a starting point. An entry with no coordinates is still listed with its address, which is how to name a clinic that has no door on the map; half a coordinate is refused rather than putting a marker in the sea. Set the list to `{}` and the tab is not drawn at all - the list is read before the tabs, so it is never offered on a server that has none. Answered on the client, since the list IS the config and a round trip to be told what this client already holds would be waste.
- **The Wallet shows who you are, and your bank card.** An identity card built from the facts your framework already keeps - name, date of birth, sex, nationality, height, citizen id - read per ecosystem and normalised once: qb and qbx from `charinfo`, ox from `characters`, ESX from `users`. Gender arrives as a number on qb and a letter on ESX; the phone hands back one shape and the page names it in the reader's language. The bank card was asked of `v-banking:card`, a callback only the author's own suite answers, so no server outside it ever had one. The phone mints the number itself and keeps it - stable for the life of the character, and meaningless to anything outside the phone - with the holder from the identity and the balance from the framework.
- **The call history can be forgotten, one call or all of it.** A visible button clears the log; press and hold one call to forget just that one, the same gesture the conversation list uses. The citizen id is part of the delete, so an id from a forged message can only ever reach the caller's own rows - tested.
- **Deleting a conversation is no longer a secret.** The long press has been there all along and was reported as missing, which is a fair verdict on a gesture nobody is told about. The list says so now.
- **Houses can be located, and a Buy tab says where to get one.** Each house opens onto its address, tier and price with a button that sets a map waypoint. The second tab names your estate agent, explains that a deed is signed in person rather than on a phone, and sets a waypoint to their door - `Config.Property.agent` decides who and where, defaulting to Dynasty 8 on Portola Drive. `Config.Property.houses` places a house whose position the script will not give up, which is Quasar's escrowed core in practice.
- **The Garage app names the garage, and points at the car.** A row used to show a database key - `motelgarage` - because the label lives in the garage script's own config, inside its own resource. That config is now read off disk and executed in a sandbox with nothing in it but the vector constructors, which is enough to lift out the name and the position: qb-garages and its many forks all keep `Config.Garages.<key> = { label = ..., takeVehicle = vector3(...) }`. A **Locate** row in the vehicle sheet sets a map waypoint - to the garage when the car is stored, and to where the car actually stands when it is out, found by plate across the whole server rather than only what is streamed nearby. `Config.Garages` overrides any of it, for an escrowed script that keeps nothing readable, and the row only appears when the server genuinely knows where the car is.
- **The phone tells you when money arrives.** A salary, a society payout, a shop refund or a transfer raises a notification with the bank's icon on it. It listens to the framework's own money events rather than polling, so it is instant and it knows the REASON - which is how a paycheck is labelled as a salary rather than as a bare deposit. Wired for qb-core and qbx_core (`QBCore:Server:OnMoneyChange`, plus qbx's own `onPaycheck`) and ESX (`esx:addAccountMoney` / `esx:removeAccountMoney`); ox_core has no equivalent event, so `Config.Bank.notify.pollSeconds` samples the balance instead when you turn it on. `Config.Bank.notify` also sets a minimum amount so a one dollar tip is not an alert, and whether money LEAVING is announced too - off by default, because a phone that buzzes at every purchase gets muted. `exports['v-phone']:NotifyMoney(src, amount, label)` lets any resource raise one.
- **One notification per payment.** A received transfer used to raise a framework toast and send a text as well: two alerts for one payment. It is now a single notification on the bank when the recipient is connected, and a text - which persists - only when they are not, since a banner would be long gone before they logged in.
- **A statement, transfers and saved beneficiaries in the Bank app.** The balance is still the framework's - the number on the phone is the number at the ATM - but the phone now keeps what no framework has: its own statement lines merged with your banking script's, transfers to another character by phone number, and a beneficiary list. `Config.Bank` sets the per-transfer bounds, an optional percentage fee shown live as the amount is typed, a daily ceiling counted from the ledger so a restart does not reset it, and whether paying somebody offline is allowed.
- **Money that cannot go missing.** A transfer debits through `Bridge.RemoveMoney`, which fails closed, and credits through the new `Bridge.AddMoney` (qb-core, qbx, ESX, ox, plus a `Config.Compat.hooks.addMoney` escape hatch). A credit that fails is refunded; a refund that also fails is escrowed back to the sender. Paying an offline character holds the money in its own table and pays it out **exactly once** on their next read - claimed by deleting the row and only then credited, so a retry cannot pay twice. The recipient is resolved from a phone number to a citizen id on the server: the client never names an account. Fifty-one assertions run the real module under a real Lua, including that the statement lines sum to the movement on both sides.
- **Reshape a photograph to portrait.** The Gallery can now recrop a photo: **Portrait**, **Square** or **Tall** — the last one being the shape of the phone screen, so a photograph makes a wallpaper. A screenshot is the game window, so every photograph arrives 16:9 however it was framed; a slider says which band of it survives the crop, because a wide shot squeezed into portrait and centred usually loses the head with the sides. Like the filters, this stores a shape rather than re-encoding an image: the file is untouched, nothing is re-uploaded, and the choice follows the photo into the grid.
- **Your own apps in FruitStore, free or paid.** `Config.StoreApps` lists an app and it appears in the store beside the built-in ones — no resource to write. Give it a `page` and the phone frames that URL as the app; give it a `price` and it is charged for once. **What a character buys is remembered**, so removing a paid app and installing it again later is free: you pay for the app, not for the download. A `job` gate restricts it to one job or a list of them.
- **`Bridge.RemoveMoney`.** New, because charging for something needs it: qb-core and qbx through `Player.Functions.RemoveMoney`, ESX through `removeAccountMoney` / `removeMoney`, ox through its money item, and `Config.Compat.hooks.removeMoney` for anything else. Like `Bridge.RemoveItem` it **fails closed** — a debit that cannot be confirmed grants nothing, so a paid app is never handed out for free.
- **Default playlists with real links.** Two royalty-free lists built on [NoCopyrightSounds](https://ncs.io), which is free to stream as long as the artist, track and NCS are credited, and one of the in-game stations. All five URLs were checked and resolve. The licence-free ones are first on purpose: a rip of a commercial station is taken down sooner or later and the entry quietly stops working.
- **A qb-phone drop-in, so v-phone is ready to use on a stock qb-core server.** A stock qb-core install has eighteen resources that talk to `qb-phone` — job mail, police dispatch, invoices, race results. Removing the stock phone left every one of them talking to nobody. v-phone now answers them itself, and `compat/qb-phone` carries the one call that cannot be answered from inside v-phone: `exports['qb-phone']:sendNewMailToOffline`, a hard call in qb-cityhall, qb-vehiclesales and qb-weapons that raises rather than passing quietly. An export belongs to a resource **name**, which is the whole reason that file exists. `Config.Compat.qbPhone` stands down automatically when the real qb-phone is running, so the two never double up. See COMPATIBILITY.md.
- **Verification codes copy in one tap, and fill in one more.** A code arrives to be typed somewhere else, which is the small daily annoyance iOS solved years ago. A message carrying one now shows a **Copy code** button under the bubble, and the code fields in sign-up and password reset offer the newest code the phone has been sent, ready to drop in. The detector wants 4–8 digits *and* a word saying what they are, so a house number or a price never sprouts a button — checked against both, and against both shipped languages.
- **The Camera is a viewfinder now.** Opening it puts the player in first person and holds them there, hides the HUD and the minimap every frame, and makes the phone's screen see-through so the game is visible *through* the handset — which is the preview of the shot, produced with no capture loop at all. The corner marks and grid that were already drawn now frame something. The view mode is remembered per surface, on foot and in a vehicle, and restored on the way out — including if the phone is simply closed mid-shot.
- **Photos zoom.** The wheel zooms about the cursor, so the detail under the pointer stays under it; a drag pans once there is anything to pan to, and a double-click resets. The maths is checked rather than eyeballed: the anchored point holds to within a pixel and a half over six steps, no gap can open at any zoom, and panning clamps to the picture's edge.

### Fixed

- **Pause, the volume slider, the side volume buttons and the control centre's media tile were all broken, by two mistakes.** The first: `musicNow.id = result.id`, where `result.id` is something no server has ever sent. Pause was guarded on `current.id`, so it took the "nothing is playing yet" branch and **replayed the track from the start**; the volume slider was guarded on it too and posted nothing at all. A phone plays one track, so the current track needs no identifier - requiring one was the whole bug. The second: `pause` and `resume` were never implemented. The page has had a pause button since the app shipped and it fell through to the `else` that answers `x`, so the button reported an error the page then swallowed. Both are now real, and a pause is a **pause** rather than a stop - a stream restarted from zero is not the same thing on a twenty-minute mix. The side volume rocker and the control centre tile both read `sources` from the Music payload, a list the phone has always answered as empty, so the rocker said "nothing playing" over audible music and the tile never showed a thing. Nothing else could have filled it: a deck that plays a URL has no notion of what a *phone* considers to be now playing. The phone knows, because it started it.
- **The music player's bottom row of buttons could not be pressed.** Favourite, Output and Queue sat half under the home indicator. The Music app's player removes the `appbody`'s bottom padding - which every other screen relies on to clear that bar - and never replaced it, then clipped the overflow so there was no way to scroll to them either. The player carries its own 48px now, and scrolls when a short screen still cannot fit it. The volume track was also 4px tall, which is a 4px target: the line still looks thin, but the input is 22px so a finger can actually land on it.
- **F8 is quiet by default, on one switch.** The page's tracing - every layer and its computed style, the camera's inputs, each keypress, free look going on and off - is perhaps forty lines every time an app opens, and F8 is also where a player's own errors appear, so filling it hides those. Three places asked the same question with three spellings of it; it is now `Config.Log.debug`, off, with `setr phone_debug true` for a server that would rather not edit the config.
- **The payphone was in English, and half of it was raw translation keys.** Two separate causes, and both are worth naming. The panel drew `ph.booth_title` and `ph.booth_call` verbatim because the page's string table is filled by the phone's own `open` message - and a payphone is the one screen reachable **without ever opening your phone**, which is the entire point of a payphone. The strings now travel with the panel. And the `[E] Use payphone` prompt was English on a server configured for French because `set phone_locale "fr"` is not replicated: the client's read of that convar comes back empty and fell back to English, while the page had its own separate fallback of French - two code paths reading one convar and disagreeing about the default. The server now writes the language onto each player as they load, so a plain `set` works, and there is one fallback in one place instead of two.
- **Nineteen warnings on every restart are gone.** `apps/*/app.lua` and fifteen sibling globs warned `could not find` at every start, for two permanent reasons: most of the per-extension patterns matched nothing, because an app folder that ships no stylesheet and no images is the ordinary case, and a glob does not resolve at all when the resource is installed as a junction to a git checkout - which is how anybody developing against it runs it. The app files are named instead. It costs an app author two lines in the manifest and buys back a console an operator will still read.
- **A photo posted on Bleeter STILL landed on Snapmatic.** The first fix - making the composer name its app - was necessary and nowhere near sufficient, and saying otherwise was wrong. A post had no `app` column at all: which app it belonged to was inferred from its content type, text meaning Bleeter and a photograph meaning Snapmatic, in the feed, the profile, Explore, the saved list and the tag timeline alike. That held exactly as long as the two apps carried different kinds of thing, and Bleeter learning to post pictures ended it. The app is a fact about a post, so it is now stored on the row, indexed, and filtered on everywhere. Existing rows are backfilled from the old rule, which is a faithful record of where those posts already are rather than a guess, since it was the only behaviour there had ever been.
- **A photo posted on Bleeter landed on Snapmatic.** The Bleeter composer never told the server which app it was posting to, and the server's fallback answers *snap* for every photograph - so a picture composed in Bleeter was filed under the other app entirely. Correct from Snapmatic, wrong from Bleeter, which is exactly the shape the report described. Every composer now names its app explicitly.
- **A photo could not be captioned before it was posted.** Choosing a picture *published* it, immediately, using whatever text happened to be in the field at that moment - so there was no way to write about a photograph you had already chosen, no way to look at what you were about to post, and no way to change your mind. Attaching and publishing are two different decisions and they now have two buttons: pick, see it above the field, write, then post. The attachment can be removed again, and Snapmatic's Post button stays dead until there is a photograph on it, since a photo app has nothing to post without one.
- **The Music app was missing from every server without a radio script.** Its owner was a `v-music` module that reported itself started only when a deck - rcore_radiocar, xdiskjockey or a `Config.Music.hooks.play` - was installed, and the whole app vanished from the home screen otherwise. That conflated two questions. The library, the playlists, the queue and the favourites are the phone's own and work with nothing installed at all; what a missing deck costs is *playback*. The app now ships by default and says so on screen instead of hiding, and a track can still be copied to paste into a car radio.
- **Picking a gallery photo for a profile no longer wipes the app.** Setting up a Bleeter or Snapmatic profile answered `Something went wrong` and the server logged `Column 'cover' cannot be null`. The cover was read into a local that was never declared, so the statement bound a **nil global** - the value was silently nothing rather than the URL. This is the same shape of mistake twice over: a declaration missing in Lua does not fail, it reads as a global that happens to be nil, and the SQL is what complains. The reported symptom - "I choose a photo and nothing appears" - was this and nothing else.
- **The camera's video mode is gone for now.** It was not smooth and it did not reliably produce a clip, so shipping it as a button that mostly disappoints is worse than not shipping it. `Config.Media.video` is left in the config, commented, with what it needs in order to come back. Photographs are untouched.
- **A photo from the gallery was refused everywhere as "that image host is not allowed here".** The host allowlist exists to stop a player pasting a link to somewhere the operator did not choose, and it was refusing photographs the phone had taken and uploaded itself - because the CDN it uploads to is an implementation detail nobody lists. The wallpaper gate already had an exception for a file recorded in the phone's own media table; the social one did not, so a gallery photo could be a wallpaper and a message attachment but not an avatar, a cover or a post. Both now ask one shared function, so the rule cannot drift apart again.
- **Video recording answered "not available on this server" while offering the Video tab.** The client gated it on `Config.Media.enabled` from the config FILE, but media hosting is switched on with `set phone_media true` - a server convar, not replicated, so a client cannot see it and the file still says false. The page showed the tab because the server told it to, and the button then disagreed with the server that told it. The gate is gone rather than corrected: the server callback already checks the convar, so a second opinion here could only ever be the wrong one.
- **The camera would not move again after the first photograph.** The capture is not the phone's: `screencapture` grabs the screen in its OWN NUI, and a second browser taking the screen can leave focus and the game camera where it found them. The camera state is re-asserted once the capture finishes, which is idempotent and cheaper than working out which browser won.
- **The Bleeter search field drew the browser's own grey rectangle.** Its background was cleared and its border was not, so the default inset box sat inside the rounded pill. Every other input in the phone goes through `.field`, which resets border, outline and padding together.
- **The bank statement stayed empty on qb-banking, okokBanking and esx_banking.** "Record a line unless a banking script keeps the history" was implemented as "unless a banking script is RUNNING", and only two of them - Renewed-Banking and qs-banking - actually have a readable history in the bridge. So on the others the phone recorded nothing and could read nothing, and the app showed "no activity" to a player who had been paid all evening. The question asked is now whether that script's statement can be READ, and the boot line says which side is keeping it.
- **AltGr no longer takes the camera over.** On Windows AltGr arrives as Ctrl+Alt, so the plain `key === 'Alt'` test matched it - and AltGr is how a French keyboard types @ and #, so reaching for the @ of a handle put the phone into free look. Alt is also ignored entirely while a text field has focus: Alt there is somebody reaching for a character, not for the camera.
- **Three lists collapsed into a single line of text.** The Bleeter search results, the direct-message list and the Hush matches all built their rows with `rowtext`/`rowtitle`/`rowsub` - three class names that appear nowhere in the stylesheet - so the two lines had no layout and ran together: a search result read "ss@sss · 0 followers" on one line instead of a name above a handle. They use the row classes that exist.
- **A call that cannot connect now sounds like one.** Dialling a number that does not exist did nothing at all on the handset: the failure was a framework notification outside the phone frame, no sound, nothing on screen. It answers with the **reorder tone** now - 480 Hz and 620 Hz together, three short bursts, ending abruptly - which is what a telephone network has answered a dead number with for sixty years. The dissonance is deliberate: it is not one of the pleasant chimes, and a player knows the call is over without reading anything. Measured rather than assumed: rendered through the phone's own oscillator, both frequencies come back at equal strength in the same window against near-silence at control frequencies. The reason is shown on the handset at the same time, and the duplicate framework notification is gone - one failure, one message, one sound. Every route to a call goes through one helper now: the keypad, a recent, a contact, a conversation header, a notification and the SDK. There were nine call sites and not one of them looked at the answer.
- **Every wage in the Jobs app was zero on qb-core.** The bridge emitted each grade's pay under the key `pay` while the app read `salary` or `payment`, so nothing matched and the app confidently showed $0 for a job whose list was otherwise perfect. The bridge now emits `salary` and the app accepts all three spellings, since an operator's own `hooks.jobs` may use any of them.
- **ESX had no grades at all.** The provider read `SELECT name, label FROM jobs` and stopped, so on ESX every job was a bare title: no ladder, no wage, no rank count. It now joins `job_grades` per ESX's own schema, which is where the ranks and salaries live.
- **ox had no job list.** There was no ox branch, so the Openings tab was empty on every ox server. ox has groups rather than jobs, so `ox_groups` and `ox_group_grades` are read - with no wage, deliberately, because `ox_group_grades` has no salary column and ox does not pay through groups. An invented figure would be worse than an honest zero. The group's proper label is used for the employment card too, instead of the raw group name the framework hands over.
- **The wage a character is actually paid now wins over the table.** qb keeps it as `job.payment` and ESX hands it over as `grade_salary`, and a script that granted a rise changed only that copy. It also means the employment card still shows a wage on a server whose job table cannot be read at all.
- **The Health app reported hunger, thirst and stress as zero on every qb server.** Health worked, because the client reads it off the ped; the rest did not, because the provider read a `phone_status` key nothing has ever written and the client looked for the numbers on a state bag qb does not fill. qb keeps them in the character's metadata, clamped 0..100 by qb-core itself, so that is where they are read from now - along with the blood type and whether the character is down. ox is read from the player's state bag, ESX is left to the client because `esx_status` keeps its vitals there and nowhere else, and a field a fork does not carry stays absent instead of becoming a confident zero. Armour is always the ped's, whatever a metadata copy claims.
- **The citizen id is no longer shown in the Wallet, or sent to it.** It is an internal database key and the handle every other script uses to identify a character; putting it on a screen a player can be asked to show is a privacy problem rather than a feature. The identity card keeps the name, date of birth, sex, nationality and height.
- **The Property app could not read qb-houses, which is what a qb-core server runs.** The bridge had a branch for Quasar, ps-housing and ESX, and for everything else fell through to a generic `properties` table - a table qb-houses does not have, so the app reported no readable housing script on every qb server. It now joins `player_houses` to `houselocations` on the house name and decodes the JSON in the `coords` column, taken from qb-houses' own SQL file, which also gives each house a position, a price and a tier.
- **An unreadable housing script is no longer a dead end.** The app used to answer an error and become one line of grey text with nothing to do. It now always opens: the list is empty, it says whether that means you own nothing or that the phone cannot read your housing script, and the second tab still works.
- **Reshaping a photo did nothing on screen.** The preview kept its original shape whichever format was picked, which made the whole thing look broken - and since the choice was saved silently, it also looked as though there was no way to save it. A sheet is `display: flex; flex-direction: column` with a max-height, so every child is a flex item the browser may SHRINK to fit; a box whose height comes from an aspect ratio shrinks to nothing. Worse, the rule that centred it used auto margins, and auto margins on a flex item's cross axis switch off `align-items: stretch` - so the frame had no width either. The cropped preview now takes a fixed height and derives its width from the ratio, and cannot be shrunk. A sheet whose content is taller than its ceiling scrolls instead of hiding its own buttons.
- **Every edit says it saved.** Picking a filter, a shape or moving the framing slider confirms it on screen. It was already stored on each tap; nothing said so, which is indistinguishable from nothing happening.
- **Setting a cropped photo as wallpaper keeps its framing.** A 16:9 photograph on a portrait screen loses most of its width, and centred it usually loses the subject with it - which made a portrait crop pointless for the one thing players want it for. The band chosen in the gallery now travels with the photo onto the wallpaper.
- **Bank, Garage, Property, Wallet and Jobs disappeared from the home screen.** Each app names an `owner` resource and the screen hides an app whose owner is not running; those five still named modules of the author's own suite, and the previous fix stopped exactly those names reporting as running. Their owner is now `v-phone`, which is the truth - they read the bridge from server files shipped in this resource. The operator's switch is shared between the home screen and the server callbacks by one function, so an icon can never open onto "not available here", and a test now loads the real config and asserts every shipped app is reachable on a bare server.
- **The root cause: the phone believed five resources were running that have never existed.** The compatibility layer overrides `GetResourceState`, and for a `v-*` name it answered 'started' whenever the config's `modules` list enabled that module - which it did by default for v-banking, v-vehicles, v-licenses, v-cityhall and v-housing. Those are modules of the author's own private suite. Each app then asked THAT module's callback, which nothing in this resource registers, and told the player the app was not installed while the bridge behind it was reading their data perfectly. Bank, Garage, Wallet and Property all failed for this one reason. The phantoms are gone: every app names a callback in this resource and there is nothing left to predict. `Config.Compat.modules` is replaced by `Config.Compat.apps`, which switches an app off instead of pretending a resource exists - the old spelling is still honoured. The Jobs callback that read its ladder out of `exports['v-world']` is gone too, replaced by the bridge-backed one.
- **The apps stopped guessing which backend exists.** Each app decided whether to ask a companion resource or the bridge by checking `GetResourceState`, which is a PREDICTION - and a wrong one produced an app reporting that nothing was loaded while the callback it needed was registered and answering. The phone now uses whichever backend actually replies: the companion resource is still asked first and still wins when it is really there, but an answer of 'nobody is listening' falls through to the bridge instead of becoming an error on screen. A genuine error from a backend is shown as itself and never retried.
- **`/phonediag` is now staff-only, and only with debug on.** It names the framework, the loaded server files and what each provider returns, which is operator information rather than a player feature: it needs `set phone_debug true` and the `vphone.admin` ace (or qb-core staff), and says which of the two is missing when refused. Its balance probe also stopped reporting a perfectly good answer as '0 rows' - counting an array's length on a map gives zero.
- **"Something went wrong" now says what went wrong.** A request that failed answered `nil`, and every app turned that into the same four words - for a callback that was never registered, a query that threw, and a server that never replied. Three different problems, one useless message, and the real reason printed only on the server console while the console anybody pastes is F8. Each of the three now names itself, travels back to the phone, and is logged client-side with its Lua error attached. **`/phonediag`** prints the two facts that decide it: whether each server file loaded and registered its callback, and whether the bridge provider behind it returns anything on this server.
- **Garage, Property, Wallet and Jobs did not work on any server either.** The same fault as the Bank app, three more times: each was a view over a companion resource (`v-vehicles`, `v-housing`, `v-licenses`, `v-cityhall`) that exists only in the author's own suite, while the providers they needed sat finished in the bridge, covering qb-core, qbx, ESX, ox, Quasar's garage and housing, and the rest - called by nothing. All four now read the bridge. **Garage** normalises the four different meanings of "stored": qb's `state` (0 out, 1 garaged, 2 impounded), ox's `stored` garage name, ESX's boolean, and Quasar's own export keys, which are read defensively rather than assumed. A car the phone cannot place is shown as parked, because claiming it is out sends a player looking for it. **Jobs** builds the employment card from the framework and takes the pay from the grade actually held rather than from the first rung, with the ladder sorted and openings advertised at their entry wage. **Wallet** and **Property** accept the several spellings the scripts use for the same field.
- **These apps now say what is actually wrong.** "No garage script here the phone can read" and "you own no cars" are different sentences and used to be the same one. An empty list is a success, an unreadable provider is its own message, a character the framework has not loaded yet is another, and any provider that throws names its reason on the server console instead of leaving four words on the phone.
- **The Bank app said 'something went wrong' on a server that had already run it once.** `CREATE TABLE IF NOT EXISTS` does nothing to a table that already exists, so the `counterparty` column added to the escrow table one commit after the table itself never appeared - and every read of it failed with 'Unknown column', which took the whole app down. The column is now added idempotently at boot, the same way the messages table has always done it. Beyond the fix, the app no longer fails as one piece: the escrow settlement, the statement, the daily total and the beneficiary list each survive their own failure and leave a usable screen, and each names its reason in the server console instead of leaving four words on the phone. A framework that cannot say who you are has its own message too, rather than sharing the catch-all.
- **The Bank app worked on no server at all.** It required a companion `v-banking` resource that exists only in the author's own suite, so on qb-core, qbx, ESX and ox alike it answered "not available on this server" - while the bridge underneath already had `Bridge.Banking.Balances` and `.Transactions` written, tested and called by nothing. The app now reads the bridge, and `v-banking` is preferred only when it is genuinely running. Any app can now name a bridge fallback the same way, which is what shipping a bridge was for.
- **The key hints are no longer in the photograph.** The viewfinder draws its instructions every frame, and a capture lands several frames after the shutter — so clearing the help box on the shutter frame alone did nothing: the loop had already drawn it again by the time the frame was grabbed. The hints are now suppressed for the whole capture and restored when the photograph is actually finished, which is a signal the page already sent.
- **The key hints no longer stay on screen after the photograph.** They were drawn with the game's `loop` flag set, which keeps a help box up on its own after whatever drew it has stopped. Drawn every frame anyway, so letting each one expire costs nothing and the box cannot outlive the camera.
- **A photograph can no longer kill camera mode while it is being taken.** The shutter waited a fixed 1200ms; the watchdog that rescues a stuck camera fires after 1500ms without a tick. Two hundred milliseconds of margin was enough for a slow capture to be mistaken for a hang. The shutter now waits for the capture itself, feeding the watchdog while it does, and gives up after fifteen seconds rather than stranding the player in the viewfinder.
- **The black band under a previewed photograph.** The 12px gap below the picture was the image's own margin, so it sat inside the frame's black background instead of below it. It belongs to the frame.
- **The vehicle remote's ownership check, confirmed end to end.** `requireOwnership` is on by default and enforced on the server, and `Bridge.Vehicles.Owned` covers every supported stack: the operator's own hook, Quasar's `GetPlayerVehicles`, ox's `vehicles` table, ESX's `owned_vehicles` and qb's `player_vehicles`. The plate is read from the **entity that is actually there** rather than from the client's message, and the check **fails closed** — if the vehicle list cannot be read, every command is refused rather than allowed.
- **Your car, from your pocket.** A remote in the Garage app: lock and unlock, flash the lights, change the underglow, pop a door, sound the horn, start the engine. **It needs no dependency at all** — neons, lights, doors and locks are engine natives, so it behaves identically on qb-core, qbx_core, ox_core, ESX and standalone, with any garage or inventory script. The framework only decides which vehicles are yours, read through the same bridge the Garage app already uses.
- **Every command is decided on the server.** The distance is measured from the vehicle entity's own coordinates to the player's ped, so a modified client cannot open its car from across the city; the plate is read from the **entity that is actually there**, not from the message, so ownership is checked against the real car; a control an operator disabled is refused as well as hidden, because hiding a button is not a permission check; and the command is applied through the vehicle's state bag, so every player nearby sees the same lights rather than only the one who pressed.
- **`Config.VehicleRemote`.** `distance` (the reach, in metres — the whole point), `requireOwnership`, `refuseWhileDriven`, `cooldownSeconds`, a per-control `controls` table, a `neonColours` palette, and `persist`. Engine start and the alarm are **off by default**: they are the two strongest of these. Plus a `VehicleRemote` export so a key-fob item or an admin tool can drive the same thing.
- **jim-mechanic.** It publishes no exports — its Neon Controller is an inventory item, not an API — so there is nothing to call into, and nothing to fight over either: both write the same engine state and the last write wins, exactly as it would if two players used the item. Leave `persist` off and the phone stays a remote while jim-mechanic remains the thing that saves a build.
- **The Music app works.** It was hidden on every server: `stubIsLive('v-music')` returned a hardcoded `false`, and the two NUI relays behind it asked for `v-music:play` and `v-music:list` — server callbacks that do not exist in this resource. A complete app, a library, a player, a queue and a search, all unreachable. It is now wired to real music resources and appears whenever there is one to talk to.
- **rcore integration.** [rcore_radiocar](https://store.rcore.cz/package/4342933) in a vehicle and [xDiskJockey](https://store.rcore.cz/package/4357520) on foot, chosen automatically by where the player is standing, or forced with `Config.Music.provider`. **Be clear about what this can do:** both scripts publish UI-only APIs — `OpenPlayerUI` for the car radio, `OpenDiskjockeyUI` / `HideDiskjockeyUI` for the deck — and neither documents an export that takes a URL and plays it. So the phone opens the right deck and puts the track's link on the clipboard, ready to paste. That is the whole of what those scripts expose, and inventing an export they do not have would only fail at runtime.
- **`Config.Music.hooks` for a script that CAN be driven.** Fill `hooks.play` and the phone drives your music resource directly — no deck, no paste, the track just plays. The hook wins over any deck, and its presence alone is enough to make the app appear.
- **Playlists.** A new tab in the app. A player builds their own from their library; they live in the same per-character phone storage as the library, so there is no new table and nothing to migrate. `Config.Music.maxPlaylists` and `maxTracksPerPlaylist` bound them.
- **Playlists shipped by the server.** `Config.Music.defaultPlaylists` gives every character a set of station playlists — three empty ones to fill are included as a starting point. They are **read-only**: a player can play them and copy a track out, but not edit or delete them, so a server's own selections survive contact with its players.
- **New music configuration.** `provider`, `copyUrl`, `hooks`, `maxLibrary`, `maxPlaylists`, `maxTracksPerPlaylist`, `allowCustomUrl` and a `hosts` allowlist for track URLs — the same idea as the wallpaper hosts, an operator decision rather than a player one.
- **`requireItem` was a landmine, not a setting.** Turning it on called `inv.GetItemCount`, a key no inventory provider registers — neither `bridge/server/integrations.lua` nor the compat stub has it. Every check raised instead of answering, the open callback never resolved, and the phone died silently until the client's ten-second guard gave up. It now uses `HasItem`, which both providers register and which fails open on a server with no inventory v-phone recognises.
- **`Config.PhoneItem` was dead code.** The item check hardcoded `phone` and `iphone` and never read the setting, so a server that renamed the handset was silently ignored.
- **Escape opened the GTA menu with the phone in your hand.** The page already treated Escape as “go back” — close a sheet, then the app, then the phone — but the game acted on the same keypress, so one press did both. Controls 199 and 200 are blocked while the phone is out and restored the moment it goes away.
- **The phone went blurry at any size but 100%.** The size setting scales the handset with a transform, and `.device` also carried a `drop-shadow` filter. A filter gives an element its own render surface, rasterised **before** the transform — so the phone was drawn at 372px and then stretched, and every glyph softened. The filter is gone; `.bezel`’s existing box-shadow is the same silhouette and rasterises at the final scale, so it stays sharp.
- **The camera refused on a server that had it switched on.** `set phone_media true` is resolved by the server, but the CLIENT decided whether to use server-side capture by reading `Config.Media.enabled` out of the file itself — so the operator's switch applied to the server and not to the phone taking the photograph. It fell through to screenshot-basic, found no upload target, and refused. The server reports the state with the open payload now, because it is the only side that knows it.
- **The Camera app has never opened for anybody.** The page decides from `state.camera`, and the server never put `camera` in the open payload at all — so it read undefined, and reported “the camera is disabled on this server” however the operator had configured it. Sent now. The same table also carried `media` twice, one of them redundant.
- **The app switcher can be scrolled.** `overflow-x: auto` is enough on a touchscreen and useless with a mouse — no horizontal wheel, no drag — so every card past the second one was unreachable. A vertical wheel now pans sideways and the strip can be dragged, with a moved strip no longer counting as a tap on the card the drag started from. Checked both ways in a browser: eight cards across 1618px in a 300px window, wheel and drag both move it, a drag leaves the switcher up and a clean tap still opens the app.
- **Photographs never reached the gallery.** A shot taken through media hosting was added by sending its URL back through the same path a player's pasted link takes — which runs it past the WALLPAPER host allowlist. That list exists to stop somebody pasting an arbitrary link and naturally does not name whichever CDN the operator uploads to, so every photo the phone took was refused as `badhost` and the gallery stayed empty. The server stores it directly now: it made the URL, from this player's own capture, seconds earlier. Nothing is taken on trust. A file the phone uploaded is also accepted as a wallpaper for the same reason.

### Changed

- **The boot log is silent unless asked.** The resource printed about twenty lines at every start - the framework, each app group, the bank, the payphones, the admin command, every app folder. That is exactly the output an operator learns to scroll past, and then the one line that mattered scrolls past too. Those lines now go through `V.Info` and appear only with `Config.Log.boot = true` or `set phone_verbose true` in server.cfg. **Problems still print unconditionally** and always will: a framework named in the config but not running, a table that could not be read, a callback with no handler.
- **Calls are no longer capped at 24 at once.** A call id IS its pma-voice channel, and the span was hardcoded at 24 - so the twenty-fifth simultaneous call on a busy night was refused with `capacity`, for a ceiling that a pma-voice channel being an ordinary integer meant nothing was buying. `Config.Compat.voiceChannels` sets it, 256 by default. The rule it has to keep is unchanged and is the reason the cap existed at all: no two live calls may share a channel, because pma-voice puts everybody on one channel into a single group and lets them hear each other, so a collision is one call listening to another rather than a glitch.
- **pma-voice with calls disabled now says so.** `setCallChannel` opens with `if GetConvarInt('voice_enableCalls', 1) ~= 1 then return end` and returns silently, on both sides. The phone therefore worked perfectly except that nobody could hear anybody - a support ticket rather than a symptom. Said once per session, when a call is placed.
- **Dead code removed, and rather less of it than the first sweep claimed.** 34 locale strings and 24 CSS rules that nothing can reach are gone. The sweep first reported 71 keys and 66 classes; most were two specific false-positive shapes, and separating them out was the actual work. A key reached by concatenation - `'ph.desc_' + a.id`, which never mentions the locale function at all - has no literal anywhere and is entirely live. And `theme.css` is a shipped design system whose `.v-*` classes exist for other resources: unused by this phone is its normal state, not a defect. No Lua function is unreachable and no source file is missing from the manifest.
- **The bare `command` ace no longer grants staff phone actions.** `IsPlayerAceAllowed(src, 'command')` was accepted as proof of being staff, and it is true for anybody the server has granted *any* command at all - on a lot of configurations that includes moderators, trusted players and donors, none of whom were meant to be able to wipe a character's phone or cut the network. `Config.Admin.ace` and qb-core's `qbadmin.menu` remain, both of which mean "this person is staff" rather than "this person may run some command somewhere". `Config.Admin.aceCommandFallback = true` puts the old behaviour back for a server that genuinely relied on it. Every refusal is now printed to the console with who tried it, because a staff command that silently says no tells an operator nothing about somebody probing for one.
- **The phone item is now required by default, and there is no key.** `Config.Settings.requireItem` is on and `Config.Key` is `false`: the phone opens by using the item, the way any other object does. A phone every character owns for free is not an item, it is a menu. Put a key name back in `Config.Key` to also offer a binding, or `set phone_requireItem false` to give everybody one again. Mark the item `useable` in your framework's own catalogue — on qb-core that is `qb-core/shared/items.lua`. It cuts both ways: a character with no handset cannot be called either, and messages sent to them wait until they hold one.
- **A phone lasts a real day now.** The battery emptied in eight hours idle and under three with the screen on, which reads as a broken phone rather than as a mechanic. It is 48 hours in a pocket and 24 with the screen on — a long session ends with charge left, and somebody who never puts it away still has to find a charger.
- **The phone is locked at 100% and the size slider is gone.** It was the honest fix rather than the clever one: the handset is laid out in pixels at 372x784, so every size but 100% was a `transform: scale()` over an already-drawn image and each glyph went soft. A stored 80% is ignored rather than clamped, so nobody is left with a permanently fuzzy phone and no control to fix it. `Config.DeviceSize` remains for an operator who wants a different fixed size and accepts the softness.
- **The battery lasts about two days of use.** 48 hours idle at 2x for the screen worked out to exactly 24 hours of use, which is the number to clear rather than land on. It is 72 hours idle at 1.5x — 1.39% an hour closed, 2.08% with the screen on, so 72 and 48 hours to empty. The arithmetic is written next to the setting so it can be checked instead of trusted.
- **F2 opens the phone, and every player can change that.** The keybind is registered with `RegisterKeyMapping`, so it appears in the game's own Settings → Key Bindings → FiveM list as “iFruit” and whatever a player binds there wins over the config and survives a restart — there is nothing for the phone to store or sync. F2 rather than F1, which more resources claim than any other key. Holding the item is still required, so the key opens a phone you own and says so plainly when you do not; `Config.Key = false` removes the binding entirely and leaves only the item.


---

## [1.2.0] - 2026-07-26

### Ajouts (miroir français)

- **Un titre peut être partagé par AirDrop.** Partagez depuis la fiche d'un titre et la personne à côté de vous le reçoit dans sa propre bibliothèque, prêt à jouer. Un titre sur ce téléphone est un lien et deux libellés : c'est donc cela qui voyage, pas une copie de fichier. Volontairement **pas** vérifié en propriété comme l'est une photo : une URL de photo identifie un fichier qu'un personnage a pris, et faire passer celle d'un autre pour la sienne est précisément ce que cette vérification empêche, alors qu'un lien de musique est public par nature et que le transmettre est tout l'intérêt. Il passe en revanche par `Config.Music.hosts`, parce que c'est ce qui régit ce qui peut être diffusé sur le serveur et qu'un AirDrop ne doit pas être un contournement.
- **Les commandes admin sont dans le README, et dans le chat.** Tapez `/phoneadmin` et l'autocomplétion liste les vingt-quatre sous-commandes avec leurs arguments nommés. Enregistrées par joueur à la connexion et **seulement pour le staff** : proposer `/phoneadmin wipe` à quelqu'un qui ne peut pas la lancer est une invitation à essayer, et lister les outils du staff à tout le monde revient à dire à tout le monde quoi chercher. `/phoneadminhelp` renvoie la liste, pour un ace accordé après la connexion. Le README documente chacune d'elles, regroupées par ce qu'elles touchent — lire un téléphone, agir sur un téléphone, tout le serveur — dans les deux langues.
- **La musique se joue vraiment.** Le téléphone n'a pas de moteur audio et ne peut pas en avoir — jouer une URL à voix haute dans GTA suppose une page NUI qui la diffuse, et cette page appartient à une ressource — l'application a donc toujours gardé la bibliothèque et confié le son ailleurs. Elle le confie maintenant à [xsound](https://github.com/Xogy/xsound), MIT et gratuit, et les trois sorties fonctionnent réellement : les **écouteurs** restent sur votre client et personne d'autre n'entend, le **haut-parleur** est diffusé pour que tout le monde autour entende, et l'**autoradio** est positionné sur le véhicule. Les deux platines prises en charge auparavant sont toutes deux payantes — voilà comment une application Musique terminée est devenue une application que personne ne pouvait utiliser. Un son positionné **suit son propriétaire**, poussé sur un minuteur pendant la lecture, parce qu'un son qui reste où il a commencé laisse votre musique plantée dans la rue quand vous vous éloignez, et laisse l'autoradio au feu rouge. `Config.Music.speakerRange` plafonne la portée du haut-parleur, 12 m par défaut, parce qu'un haut-parleur de téléphone reste un haut-parleur de téléphone et que l'abus évident est de diffuser sur tout un quartier.
- **Les applications peuvent être désinstallées depuis la boutique, et seulement celles qui doivent l'être.** Un bouton Retirer sur la page d'une application téléchargée, avec une confirmation qui précise que la réinstaller est gratuite : ce qui a été payé reste associé au personnage, c'est donc l'application achetée et non le téléchargement. Les applications fournies AVEC le téléphone n'ont pas de bouton et le serveur refuse la demande d'emblée : un joueur qui supprime la Banque n'a pas libéré une place, il a cassé une fonctionnalité que son serveur attend de lui et signalera l'icône manquante comme un bug.
- **Plus d'outils pour le staff, et une console silencieuse par défaut.** `/phoneadmin` a gagné les lectures dont le support a réellement besoin — `who` liste tout le monde dont le téléphone est ouvert, `contacts`, `apps` et un simple `number [id]` lisent le téléphone d'un personnage sans y toucher — plus `announce` vers tous les téléphones connectés et `batteryall`. Vingt-quatre sous-commandes, chacune derrière son interrupteur dans `Config.Admin.actions`, et chacune est éprouvée par un test qui exécute la vraie commande sous un vrai Lua : il vérifie que chaque sous-commande atteint l'export attendu, qu'aucune ne s'exécute sans l'ace, que chaque interrupteur est respecté, et qu'aucune branche n'est inatteignable. Cette dernière vérification a servi immédiatement : `number [id]` en lecture était du code mort, parce que la branche d'écriture réclamait la sous-commande sans condition et qu'une chaîne elseif est ordonnée.
- **Le staff peut couper le réseau, et mettre un téléphone hors service.** `/phoneadmin outage [barres] (minutes)` fait tomber tout le serveur sous un plafond ; `outage here [rayon] [barres]` coupe un cercle autour de vous, pour un brouilleur pendant un braquage ou un quartier dans une tempête. Des barres plutôt qu'un interrupteur, et c'est tout l'intérêt : *une barre* est une panne bien plus intéressante que *pas de téléphone*, parce que les appels coupent et que les joueurs doivent se déplacer pour être entendus. Cela passe par le même plafond que les zones mortes de la carte, et le pire l'emporte : une panne globale ne peut donc pas être contournée en se plaçant là où la réception est parfaite. `brick` met au contraire un seul combiné hors service : le réseau va bien, ce téléphone non — pour un appareil cassé ou confisqué. C'est indexé par citizen id, donc cela survit à une reconnexion, et un téléphone hors service refuse de S'OUVRIR au lieu de s'ouvrir sur des fonctions qui échouent en silence : un téléphone qui ne répond à rien se lit comme un script cassé et se signale comme un bug au lieu de se jouer comme une scène. Rien n'est persisté, volontairement : un redémarrage efface toutes les pannes, donc une panne que personne ne se rappelle avoir posée ne peut jamais survivre à un crash. `AddOutage`, `ClearOutage`, `GetOutages`, `BrickPhone` et `UnbrickPhone` sont aussi des exports, pour un script de braquage qui veut brouiller un pâté de maisons lui-même.
- **Plus de contrôle sur le téléphone d'un joueur.** `/phoneadmin notify` affiche une bannière sur son écran — ce qui n'est pas un SMS : elle ne persiste pas et ne vient d'aucun numéro — et `/phoneadmin app [id] give|take [appid]` installe ou retire une application sur un personnage. Chacune est derrière son propre interrupteur dans `Config.Admin.actions` : une action que vous ne voulez pas donner au staff est retirée, pas simplement supposée jamais tapée.
- **Hush est maintenant une vraie application de rencontre, plus une démo.** Trois photos par profil que l'on fait défiler au doigt avec les barres de progression que toutes les applications de swipe utilisent, un genre déclaré et qui vous voulez voir, une tranche d'âge, la distance en mètres, les super likes, une annulation et la suppression d'un match. La règle du paquet : **une carte qui ne peut pas devenir un match ne doit pas être distribuée** - le filtrage se fait donc sur ce que vous cherchez ET sur le fait que l'autre profil vous cherche, « sans avis » laissant passer au lieu d'exclure, parce que la plupart des profils ne le rempliront jamais. La distance est arrondie à dix mètres avant de quitter le serveur et est absente pour quelqu'un qui n'est pas connecté : une application de rencontre n'a pas à donner à un joueur la position exacte d'un autre. Un super like est un like qui le dit, plafonné à `Config.Social.hush.dailySuper` par jour - le plafond **est** la fonctionnalité, puisqu'un signal que tout le monde peut envoyer à volonté ne dit rien - et il est affiché sur la carte **avant** que vous ne swipiez, ce qui en est tout l'intérêt. L'annulation ne reprend que votre dernier **passage** : annuler un like permettrait de retirer un match après avoir vu de qui il s'agissait, et un match est la seule chose sur cette application dont les deux côtés sont convenus. Supprimer un match efface **les deux** lignes, parce qu'une moitié de match remet la personne dans le paquet comme quelqu'un qui vous a déjà liké et que le swipe suivant vous rematche avec quelqu'un que vous venez de quitter. Le match lui-même arrive désormais dans une feuille avec un bouton « dire bonjour » vers la conversation, au lieu d'une bannière qui glisse hors de l'écran pendant qu'on la lit encore.
- **Publications enregistrées.** Un signet sur chaque publication, et une grille Enregistrés accessible depuis votre profil. La seule chose sur un réseau social qui ne regarde personne d'autre : un like est public, une republication est publique, mais un enregistrement n'a **aucun compteur nulle part et ne notifie personne** — prévenir l'auteur le rendrait public. Trié selon le moment où vous l'avez gardé et non celui de la publication, car on se souvient de l'avoir gardé.
- **Explorer, sur Snapmatic.** Une grille de photographies venant de comptes que vous ne suivez PAS, classée par likes sur une fenêtre récente. Les deux moitiés sont voulues : exclure les comptes suivis est ce qui la distingue du fil, et une fenêtre plutôt que tout l'historique est ce qui l'empêche d'être un palmarès figé. Toucher une vignette ouvre la publication avec sa légende, ses likes et ses commentaires.
- **Double-toucher une photo pour l'aimer.** Le geste que tout le monde connaît déjà en arrivant, avec un cœur lancé par-dessus l'image. Il ne fait qu'AIMER, jamais le contraire : le second appui d'un double-appui un peu lent annulerait sinon le premier, et le geste marcherait ou non selon la vitesse des doigts.
- **Qui a vu votre story.** « Vu par » en bas de votre propre story, ouvrant la liste des pseudos. La table des vues existe depuis la sortie des stories et ne servait qu'à l'anneau des non-vues ; ceci la lit dans l'autre sens. **Votre story uniquement** — demander l'identifiant d'une story qui n'est pas la vôtre ne renvoie rien plutôt qu'une liste de noms, et c'est vérifié sur le serveur contre l'auteur de la story, pas décidé par la page.
- **Votre ID serveur sur l'écran de verrouillage.** L'identifiant temporaire que le staff demande sans arrêt, et la seule chose qu'un joueur ne peut pas retrouver sur son propre téléphone — il figure donc sur l'écran de verrouillage à côté du numéro, lisible sans déverrouiller. Demandé une seule fois par connexion, puisqu'il ne peut changer qu'en se reconnectant. Un interrupteur existe dans les Réglages, actif par défaut : un joueur qui n'a jamais ouvert les Réglages doit tout de même pouvoir répondre à la question. Volontairement NON masqué par le mode streameur : un ID serveur est déjà public dans la liste des joueurs, et c'est une information qu'un spectateur reçoit pour aider, pas une information à lui cacher.
- **Mode streameur.** Un interrupteur dans les Réglages, sous appels et confidentialité, qui masque tout numéro de téléphone à l'écran : le vôtre, celui d'un appelant, d'un contact, celui de la carte bancaire. Les chiffres partent, la forme reste, pour qu'un numéro masqué se lise encore comme un numéro. Affichage uniquement, et c'est volontaire : rien n'est caché au serveur, les appels et messages sont inchangés, et la copie donne toujours le vrai numéro — le problème résolu est ce qui se trouve à l'écran. Le nom d'un contact n'est jamais masqué : cacher « Bob » rendrait le téléphone inutilisable en direct plutôt que plus sûr.
- **Images de couverture sur les profils Bleeter et Snapmatic.** Une bannière au-dessus de l'avatar, renseignée par URL ou choisie directement dans la galerie, à travers la même liste blanche d'hôtes qu'un avatar — elle fait face à chaque visiteur, elle est donc aussi publique que l'image d'une publication. Dessinée seulement s'il y en a une, et la colonne est ajoutée séparément sur une table existante, puisque `CREATE TABLE IF NOT EXISTS` ne l'aurait jamais ajoutée.
- **Bleeter a des notifications.** Ce dont l'absence se faisait le plus sentir : un like, une réponse, une republication, un abonnement et une mention parviennent maintenant à la personne concernée, dans leur propre onglet marqué d'un point jusqu'à lecture. Chacune porte qui l'a fait, un extrait de la publication concernée, et ouvre cette publication — ou le profil pour un abonnement, qui n'a pas de publication derrière lui. Personne n'est jamais averti de sa propre action, et un like retiré puis remis est un seul événement et non trois : la notification appartient à l'acte, pas à l'état.
- **Hashtags, un fil par tag, et les tendances.** Un #tag dans une publication devient un bouton qui ouvre toutes les publications le portant, et l'onglet recherche affiche ce dont on parle sur une fenêtre configurable (`Config.Social.trendingHours`, 48 h par défaut) avec le nombre de publications derrière chacun. Les tags sont extraits une fois à l'écriture dans leur propre table indexée — l'alternative étant un balayage `LIKE '%#tag%'` de toutes les publications jamais écrites à chaque appui, acceptable sur un serveur de test et intenable sur un vrai. **Les accents survivent** : le motif évident `[%w_]` coupait #soirée en un fragment plus un octet orphelin, et `string.lower` travaille octet par octet selon la locale — en Latin-1 il transforme 0xC3, l'octet de tête de tout caractère latin accentué, en 0xE3 — donc la mise en minuscule est restreinte à A-Z et la troncature recule jusqu'à une frontière de caractère.
- **Les mentions.** Un @pseudo dans une publication devient un lien vers ce profil et le notifie, si un compte de ce nom existe sur cette application. Bleeter et Snapmatic restent séparés : un pseudo de l'un n'est pas atteignable depuis l'autre.
- **Le staff peut attribuer le badge de certification.** La colonne `verified` et le badge lui-même existent depuis la sortie de l'application — le badge est dessiné partout où un nom apparaît : sur une publication, un commentaire, un profil — et rien n'a jamais renseigné la colonne, donc aucun compte ne pouvait être certifié par qui que ce soit. `/phoneadmin verify @pseudo` l'attribue, `off` le retire, `snap` cible Snapmatic au lieu de Bleeter, et `/phoneadmin verified` liste les certifiés. Par pseudo plutôt que par personnage, car un badge appartient à un compte et le staff qui lit un signalement a le @pseudo sous les yeux. C'est un **export, jamais un callback** : un client ne peut pas demander sa propre certification, et la commande est derrière le même ace que toute action staff, avec son propre interrupteur `Config.Admin.actions.verify`. Un compte dont le badge change pendant que son propriétaire regarde l'application est invité à se redessiner, le badge figurant sur chacune de ses publications.
- **Un onglet Hôpitaux dans l'application Santé.** Une liste que l'opérateur écrit dans `Config.Hospitals` — un nom, une adresse, une position — et toucher une entrée place un point de passage sur la carte. Le téléphone ne peut pas deviner où un serveur a mis ses hôpitaux, car un MLO déplace la porte : il affiche ce qu'on lui a dit, rien de plus. Les cinq centres médicaux livrés avec GTA y figurent comme point de départ. Une entrée sans coordonnées reste listée avec son adresse — de quoi nommer une clinique sans porte sur la carte ; une demi-coordonnée est refusée plutôt que de placer un marqueur en mer. Mettez la liste à `{}` et l'onglet n'est pas dessiné du tout : la liste est lue avant les onglets, il n'est donc jamais proposé sur un serveur qui n'en a pas. Répondu côté client, puisque la liste EST la config et qu'un aller-retour pour apprendre ce que ce client détient déjà serait du gaspillage.
- **Le Portefeuille affiche votre identité et votre carte bancaire.** Une carte d'identité construite depuis ce que votre framework conserve déjà — nom, date de naissance, sexe, nationalité, taille, numéro de citoyen — lu par écosystème et normalisé une seule fois : qb et qbx depuis `charinfo`, ox depuis `characters`, ESX depuis `users`. Le genre arrive sous forme de nombre sur qb et de lettre sur ESX ; le téléphone renvoie une seule forme et la page la nomme dans la langue du lecteur. La carte bancaire était demandée à `v-banking:card`, un callback que seule la suite de l'auteur répond : aucun serveur extérieur n'en a donc jamais eu. Le téléphone génère lui-même le numéro et le conserve — stable pour la vie du personnage, et sans signification hors du téléphone — avec le titulaire venant de l'identité et le solde du framework.
- **L'historique d'appels peut être oublié, un appel ou tous.** Un bouton visible efface le journal ; un appui long sur un appel n'oublie que celui-là, le même geste que la liste des conversations. Le numéro de citoyen fait partie de la suppression : un identifiant venu d'un message falsifié ne peut atteindre que les lignes de l'appelant — testé.
- **Supprimer une conversation n'est plus un secret.** L'appui long existait depuis toujours et a été signalé comme manquant, ce qui est un verdict juste sur un geste dont personne n'est informé. La liste le dit désormais.
- **Les maisons se localisent, et un onglet Acheter indique où en trouver une.** Chaque maison ouvre sur son adresse, son standing et son prix, avec un bouton qui place un point de passage sur la carte. Le second onglet nomme votre agent immobilier, explique qu'un acte se signe en personne et non depuis un téléphone, et place un point de passage devant sa porte — `Config.Property.agent` décide qui et où, avec Dynasty 8 sur Portola Drive par défaut. `Config.Property.houses` positionne une maison dont le script refuse de livrer les coordonnées, ce qui est le cas du cœur chiffré de Quasar.
- **L'application Garage nomme le garage et pointe la voiture.** Une ligne affichait une clé de base de données — `motelgarage` — car le libellé vit dans la config du script de garage, à l'intérieur de sa propre ressource. Cette config est maintenant lue sur le disque et exécutée dans un bac à sable ne contenant que les constructeurs de vecteurs, ce qui suffit à en extraire le nom et la position : qb-garages et ses nombreux forks conservent tous `Config.Garages.<clé> = { label = ..., takeVehicle = vector3(...) }`. Une ligne **Localiser** dans la fiche du véhicule place un point de passage — sur le garage quand la voiture est rangée, et là où elle se trouve réellement quand elle est dehors, retrouvée par sa plaque sur tout le serveur et non seulement dans ce qui est streamé autour. `Config.Garages` remplace tout cela, pour un script chiffré qui ne laisse rien lire, et la ligne n'apparaît que si le serveur sait vraiment où est la voiture.
- **Le téléphone prévient quand de l'argent arrive.** Un salaire, un versement de société, un remboursement de boutique ou un virement déclenche une notification portant l'icône de la banque. Elle écoute les événements monétaires du framework plutôt que de sonder : c'est immédiat et elle connaît le MOTIF — c'est ainsi qu'une paie est étiquetée comme salaire et non comme un simple dépôt. Câblée pour qb-core et qbx_core (`QBCore:Server:OnMoneyChange`, plus le `onPaycheck` propre à qbx) et ESX (`esx:addAccountMoney` / `esx:removeAccountMoney`) ; ox_core n'a pas d'événement équivalent, donc `Config.Bank.notify.pollSeconds` échantillonne le solde à la place si vous l'activez. `Config.Bank.notify` règle aussi un montant plancher pour qu'un pourboire d'un dollar ne soit pas une alerte, et l'annonce de l'argent qui SORT — désactivée par défaut, car un téléphone qui vibre à chaque achat finit en silencieux. `exports['v-phone']:NotifyMoney(src, amount, label)` permet à n'importe quelle ressource d'en déclencher une.
- **Une seule notification par paiement.** Un virement reçu déclenchait un toast du framework *et* un SMS : deux alertes pour un paiement. C'est désormais une notification unique sur la banque quand le destinataire est connecté, et un SMS — qui persiste — seulement quand il ne l'est pas, un bandeau ayant disparu bien avant sa connexion.
- **Un relevé, des virements et des bénéficiaires enregistrés dans la Banque.** Le solde reste celui du framework — le montant sur le téléphone est celui au distributeur — mais le téléphone tient maintenant ce qu'aucun framework n'a : ses propres lignes de relevé fusionnées avec celles de votre script bancaire, des virements vers un autre personnage par numéro de téléphone, et une liste de bénéficiaires. `Config.Bank` règle les bornes par virement, des frais en pourcentage optionnels affichés en direct pendant la saisie, un plafond quotidien compté sur le registre pour qu'un redémarrage ne le remette pas à zéro, et l'autorisation de payer quelqu'un hors ligne.
- **De l'argent qui ne peut pas disparaître.** Un virement débite via `Bridge.RemoveMoney`, qui échoue en refusant, et crédite via le nouveau `Bridge.AddMoney` (qb-core, qbx, ESX, ox, plus une échappatoire `Config.Compat.hooks.addMoney`). Un crédit qui échoue est remboursé ; un remboursement qui échoue aussi est mis en séquestre au profit de l'expéditeur. Payer un personnage hors ligne conserve la somme dans sa propre table et la verse **exactement une fois** à sa prochaine consultation — la ligne est réclamée par sa suppression avant tout crédit, donc une reprise ne peut pas payer deux fois. Le destinataire est résolu d'un numéro vers un citizen id sur le serveur : le client ne nomme jamais un compte. Cinquante et une assertions exécutent le vrai module sous un vrai Lua, dont le fait que les lignes du relevé somment au mouvement des deux côtés.
- **Redimensionner une photo en portrait.** La Galerie peut désormais recadrer une photo : **Portrait**, **Carré** ou **Plein écran** — ce dernier étant le format de l'écran du téléphone, de quoi faire un fond d'écran d'une photo. Une capture est la fenêtre du jeu : toute photo arrive donc en 16:9 quel que fût le cadrage souhaité ; un curseur indique quelle bande survit au recadrage, car une photo large comprimée en portrait et centrée y laisse généralement la tête en même temps que les côtés. Comme les filtres, cela mémorise un format sans réencoder l'image : le fichier est intact, rien n'est réenvoyé, et le choix suit la photo jusque dans la grille.
- **Vos propres applications dans le FruitStore, gratuites ou payantes.** `Config.StoreApps` déclare une application et elle apparaît dans le store à côté des intégrées — aucune ressource à écrire. Donnez-lui une `page` et le téléphone affiche cette URL comme l'application ; donnez-lui un `price` et elle est facturée une fois. **Ce qu'un personnage achète est mémorisé** : retirer une application payante puis la réinstaller plus tard est gratuit — on paie l'application, pas le téléchargement. Un filtre `job` la réserve à un métier ou à une liste.
- **`Bridge.RemoveMoney`.** Nouveau, car facturer l'exige : qb-core et qbx via `Player.Functions.RemoveMoney`, ESX via `removeAccountMoney` / `removeMoney`, ox via son item monnaie, et `Config.Compat.hooks.removeMoney` pour tout le reste. Comme `Bridge.RemoveItem`, il **échoue en refusant** — un débit non confirmé n'accorde rien, donc une application payante n'est jamais offerte.
- **Playlists par défaut avec de vrais liens.** Deux listes libres de droits basées sur [NoCopyrightSounds](https://ncs.io), libre en streaming à condition de créditer l'artiste, le titre et NCS, et une des stations du jeu. Les cinq URL ont été vérifiées et répondent. Les libres de droits sont en premier volontairement : un rip de station commerciale finit toujours par être retiré et l'entrée cesse silencieusement de fonctionner.
- **Un remplacement de qb-phone, pour que v-phone soit prêt à l'emploi sur un serveur qb-core standard.** Une installation qb-core standard compte dix-huit ressources qui parlent à `qb-phone` — courriers de métier, alertes police, factures, résultats de course. Retirer le téléphone d'origine les laissait toutes parler dans le vide. v-phone y répond désormais lui-même, et `compat/qb-phone` porte le seul appel impossible à traiter depuis v-phone : `exports['qb-phone']:sendNewMailToOffline`, appel dur dans qb-cityhall, qb-vehiclesales et qb-weapons, qui lève une erreur au lieu de passer en silence. Un export appartient à un **nom** de ressource, et c'est toute la raison d'être de ce fichier. `Config.Compat.qbPhone` se retire automatiquement si le vrai qb-phone tourne. Voir COMPATIBILITY.md.
- **Les codes de vérification se copient d'un geste, et se remplissent d'un autre.** Un code arrive pour être tapé ailleurs, c'est la petite corvée quotidienne que iOS a résolue depuis longtemps. Un message qui en porte un affiche désormais un bouton **Copier le code** sous la bulle, et les champs de code — inscription et réinitialisation — proposent le dernier code reçu, prêt à être posé. Le détecteur exige 4 à 8 chiffres *et* un mot qui dit ce qu'ils sont : un numéro de rue ou un prix ne déclenche jamais de bouton — vérifié sur les deux, et dans les deux langues livrées.
- **L'appareil photo est un viseur.** L'ouvrir passe le joueur en vue subjective et l'y maintient, masque l'ATH et la minicarte à chaque frame, et rend l'écran du téléphone transparent pour qu'on voie le jeu *à travers* le combiné — c'est là l'aperçu du cliché, obtenu sans aucune boucle de capture. Les repères d'angle et la grille déjà dessinés encadrent enfin quelque chose. Le mode de vue est mémorisé séparément à pied et en véhicule, et restauré en sortant — y compris si on ferme simplement le téléphone en pleine prise.
- **Les photos se zooment.** La molette zoome autour du curseur, donc le détail sous le pointeur y reste ; un glissement déplace dès qu'il y a de quoi, un double-clic remet à zéro. Les calculs sont vérifiés et pas estimés : le point ancré tient à un pixel et demi près sur six crans, aucun vide ne peut s'ouvrir, et le panoramique se borne au bord de l'image.

### Correctifs

- **La pause, le curseur de volume, les boutons de volume latéraux et la tuile média du centre de contrôle étaient tous cassés, par deux erreurs.** La première : `musicNow.id = result.id`, où `result.id` est une chose qu'aucun serveur n'a jamais envoyée. La pause était gardée par `current.id`, elle prenait donc la branche « rien ne joue encore » et **rejouait le titre depuis le début** ; le curseur de volume était gardé par la même chose et n'envoyait rien du tout. Un téléphone joue un titre : le titre courant n'a donc besoin d'aucun identifiant — en exiger un était tout le bug. La seconde : `pause` et `resume` n'avaient jamais été implémentés. La page a un bouton pause depuis la sortie de l'application et il tombait dans le `else` qui répond `x`, donc le bouton signalait une erreur que la page avalait ensuite. Les deux existent réellement maintenant, et une pause est une **pause** et non un arrêt — un flux relancé depuis zéro n'est pas la même chose sur un mix de vingt minutes. Le bouton de volume latéral et la tuile du centre de contrôle lisaient tous deux `sources` dans la charge utile de Musique, une liste que le téléphone a toujours renvoyée vide : le bouton disait donc « rien ne joue » par-dessus de la musique audible et la tuile n'affichait jamais rien. Rien d'autre n'aurait pu la remplir : une platine qui joue une URL n'a aucune notion de ce qu'un *téléphone* considère comme en cours de lecture. Le téléphone le sait, puisque c'est lui qui l'a lancé.
- **La rangée de boutons du bas du lecteur était impossible à cliquer.** Favori, Sortie audio et File se trouvaient à moitié sous la barre d'accueil. Le lecteur de l'app Musique retire la marge basse de l'`appbody` — celle sur laquelle tous les autres écrans comptent pour dégager cette barre — sans la remplacer, puis coupait le débordement, si bien qu'il n'y avait pas non plus moyen de défiler jusqu'à eux. Le lecteur porte maintenant ses propres 48 px, et défile quand un écran court ne suffit toujours pas. Le rail du volume faisait par ailleurs 4 px de haut, donc une cible de 4 px : la ligne reste fine, mais le champ fait 22 px pour qu'un doigt puisse réellement l'atteindre.
- **F8 est silencieux par défaut, sur un seul interrupteur.** Le traçage de la page — chaque couche et son style calculé, les entrées de l'appareil photo, chaque touche, la caméra libre qui s'active et se désactive — représente une quarantaine de lignes à chaque ouverture d'application, et F8 est aussi l'endroit où apparaissent les erreurs du joueur : le remplir revient à masquer celles-ci. Trois endroits posaient la même question avec trois orthographes ; c'est désormais `Config.Log.debug`, désactivé, avec `setr phone_debug true` pour un serveur qui préfère ne pas éditer la configuration.
- **La cabine téléphonique était en anglais, et à moitié en clés de traduction brutes.** Deux causes distinctes, et les deux méritent d'être nommées. Le panneau affichait `ph.booth_title` et `ph.booth_call` tels quels parce que la table de chaînes de la page est remplie par le message `open` du téléphone — et une cabine est le seul écran atteignable **sans jamais ouvrir son téléphone**, ce qui est tout l'intérêt d'une cabine. Les chaînes voyagent maintenant avec le panneau. Et l'invite `[E] Use payphone` était en anglais sur un serveur configuré en français parce que `set phone_locale "fr"` n'est pas répliqué : la lecture côté client de ce convar revient vide et retombait sur l'anglais, tandis que la page avait son propre repli, en français — deux chemins de code lisant un même convar et divergeant sur la valeur par défaut. Le serveur écrit désormais la langue sur chaque joueur au chargement, donc un simple `set` fonctionne, et il y a un seul repli en un seul endroit au lieu de deux.
- **Dix-neuf avertissements à chaque redémarrage ont disparu.** `apps/*/app.lua` et quinze motifs voisins avertissaient `could not find` à chaque démarrage, pour deux raisons permanentes : la plupart des motifs par extension ne correspondaient à rien, parce qu'un dossier d'application qui ne livre ni feuille de style ni images est le cas ordinaire, et un motif ne se résout pas du tout quand la ressource est installée en jonction vers un dépôt git — c'est-à-dire la façon dont travaille quiconque développe dessus. Les fichiers d'application sont nommés à la place. Cela coûte deux lignes de manifeste à l'auteur d'une application et rend une console qu'un opérateur lira encore.
- **Une photo publiée sur Bleeter arrivait TOUJOURS sur Snapmatic.** Le premier correctif — faire nommer l'application par le compositeur — était nécessaire et très loin d'être suffisant ; affirmer le contraire était faux. Un post n'avait aucune colonne `app` : son application était déduite de son type de contenu, texte pour Bleeter et photo pour Snapmatic, dans le flux, le profil, Explorer, les enregistrements et le fil d'un hashtag. Cela tenait tant que les deux applications portaient des choses différentes, et Bleeter apprenant à publier des images y a mis fin. L'application est un fait au sujet du post : elle est donc stockée sur la ligne, indexée, et filtrée partout. Les lignes existantes sont remplies d'après l'ancienne règle — un relevé fidèle de là où ces posts se trouvent déjà, et non une supposition, puisque c'était le seul comportement qui ait jamais existé.
- **Une photo publiée sur Bleeter arrivait sur Snapmatic.** Le compositeur Bleeter n'indiquait jamais au serveur sur quelle application il publiait, et le repli du serveur répond *snap* pour toute photo — une image composée dans Bleeter était donc classée dans l'autre application. Correct depuis Snapmatic, faux depuis Bleeter : exactement la forme décrite dans le signalement. Chaque compositeur nomme désormais son application explicitement.
- **On ne pouvait pas légender une photo avant de la publier.** Choisir une image la *publiait*, immédiatement, avec le texte qui se trouvait par hasard dans le champ à cet instant — impossible donc d'écrire sur une photo déjà choisie, impossible de regarder ce qu'on allait publier, impossible de changer d'avis. Joindre et publier sont deux décisions distinctes et elles ont maintenant deux boutons : choisir, la voir au-dessus du champ, écrire, puis publier. La pièce jointe peut être retirée, et le bouton de publication de Snapmatic reste inactif tant qu'il n'y a pas de photo, puisqu'une application photo n'a rien à publier sans elle.
- **L'application Musique manquait sur tout serveur sans script radio.** Son propriétaire était un module `v-music` qui ne se déclarait démarré que si une platine — rcore_radiocar, xdiskjockey ou un `Config.Music.hooks.play` — était installée, et l'application disparaissait entièrement de l'écran d'accueil sinon. Cela confondait deux questions. La bibliothèque, les playlists, la file d'attente et les favoris appartiennent au téléphone et fonctionnent sans rien d'installé ; ce que coûte une platine absente, c'est la *lecture*. L'application est désormais présente par défaut et le dit à l'écran au lieu de se cacher, et un titre peut toujours être copié pour être collé dans un autoradio.
- **Choisir une photo de la galerie pour un profil ne casse plus l'application.** Configurer un profil Bleeter ou Snapmatic répondait « Quelque chose s'est mal passé » et le serveur journalisait `Column 'cover' cannot be null`. La couverture était lue dans une variable locale jamais déclarée : la requête liait donc une **globale nil** - la valeur était silencieusement rien au lieu de l'URL. C'est deux fois la même forme d'erreur : en Lua une déclaration manquante n'échoue pas, elle se lit comme une globale qui se trouve être nil, et c'est le SQL qui se plaint. Le symptôme signalé - « je choisis une photo et rien ne se met » - était exactement cela.
- **Le mode vidéo de l'appareil photo est retiré pour l'instant.** Il n'était pas fluide et ne produisait pas un clip de façon fiable : livrer un bouton qui déçoit la plupart du temps est pire que de ne pas le livrer. `Config.Media.video` reste dans la configuration, commenté, avec ce qu'il lui faut pour revenir. Les photos ne sont pas touchées.
- **Une photo de la galerie était refusée partout par « cet hébergeur d'images n'est pas autorisé ici ».** La liste blanche d'hôtes existe pour empêcher un joueur de coller un lien vers un endroit que l'opérateur n'a pas choisi, et elle refusait les photographies que le téléphone avait lui-même prises et envoyées — car le CDN vers lequel il envoie est un détail d'implémentation que personne ne déclare. Le contrôle du fond d'écran avait déjà une exception pour un fichier enregistré dans la table média du téléphone ; celui du social non, donc une photo de la galerie pouvait devenir un fond d'écran et une pièce jointe, mais pas un avatar, une couverture ou une publication. Les deux interrogent désormais une seule fonction partagée, pour que la règle ne puisse plus diverger à nouveau.
- **L'enregistrement vidéo répondait « indisponible sur ce serveur » tout en proposant l'onglet Vidéo.** Le client le conditionnait à `Config.Media.enabled` lu dans le FICHIER de config, alors que l'hébergement média s'active par `set phone_media true` — un convar serveur, non répliqué : un client ne peut pas le voir et le fichier dit encore false. La page affichait l'onglet parce que le serveur le lui avait dit, et le bouton contredisait ensuite ce même serveur. Le verrou est supprimé plutôt que corrigé : le callback serveur vérifie déjà le convar, donc un second avis ici ne pouvait qu'être le mauvais.
- **La caméra ne bougeait plus après la première photographie.** La capture n'appartient pas au téléphone : `screencapture` saisit l'écran dans SA propre NUI, et un second navigateur qui prend l'écran peut laisser le focus et la caméra du jeu là où il les a trouvés. L'état de la caméra est réaffirmé à la fin de la capture — idempotent, et moins coûteux que de déterminer lequel des deux navigateurs a gagné.
- **Le champ de recherche Bleeter dessinait le rectangle gris du navigateur.** Son fond était effacé, sa bordure non : la boîte creuse par défaut s'affichait donc à l'intérieur de la pilule arrondie. Tous les autres champs du téléphone passent par `.field`, qui réinitialise bordure, contour et marge intérieure ensemble.
- **Le relevé bancaire restait vide sur qb-banking, okokBanking et esx_banking.** « Enregistrer une ligne sauf si un script bancaire tient l'historique » était implémenté comme « sauf si un script bancaire TOURNE », alors que seuls deux d'entre eux — Renewed-Banking et qs-banking — ont un historique réellement lisible dans le pont. Sur les autres, le téléphone n'enregistrait rien et ne pouvait rien lire : l'application affichait « aucune activité » à un joueur payé toute la soirée. La question posée est désormais de savoir si le relevé de ce script peut être LU, et la ligne de démarrage indique qui le tient.
- **AltGr ne déclenche plus la caméra libre.** Sous Windows, AltGr arrive comme Ctrl+Alt : le simple test `key === 'Alt'` l'attrapait — et AltGr est la façon dont un clavier français tape @ et #, donc chercher le @ d'un pseudo basculait le téléphone en caméra libre. Alt est également ignoré tant qu'un champ de texte a le focus : là, Alt sert à taper un caractère, pas à bouger la caméra.
- **Trois listes se repliaient sur une seule ligne de texte.** Les résultats de recherche Bleeter, la liste des messages privés et les matchs Hush construisaient tous leurs lignes avec `rowtext`/`rowtitle`/`rowsub` — trois noms de classe absents de la feuille de style — donc les deux lignes n'avaient aucune mise en page et se chevauchaient : un résultat affichait « ss@sss · 0 abonnés » sur une ligne au lieu d'un nom au-dessus d'un pseudo. Elles utilisent maintenant les classes qui existent.
- **Un appel qui n'aboutit pas s'entend enfin.** Composer un numéro inexistant ne produisait rien sur le combiné : l'échec était une notification du framework hors du cadre du téléphone, sans son, sans rien à l'écran. Il répond désormais par la **tonalité d'encombrement** — 480 Hz et 620 Hz ensemble, trois brèves salves, coupées net — celle par laquelle un réseau téléphonique répond à un numéro mort depuis soixante ans. La dissonance est volontaire : ce n'est pas un des carillons agréables, et le joueur sait que l'appel est terminé sans rien lire. Mesurée plutôt que supposée : rendue par l'oscillateur du téléphone lui-même, les deux fréquences ressortent à égale puissance dans la même fenêtre, contre un quasi-silence aux fréquences témoins. La raison s'affiche sur le combiné en même temps, et la notification framework en double a disparu — un échec, un message, un son. Toutes les voies vers un appel passent maintenant par un seul point : le clavier, un appel récent, un contact, l'en-tête d'une conversation, une notification et le SDK. Il y avait neuf endroits et aucun ne regardait la réponse.
- **Tous les salaires de l'application Emplois étaient à zéro sur qb-core.** Le pont émettait la paie de chaque grade sous la clé `pay` alors que l'application lisait `salary` ou `payment` : rien ne correspondait et l'application affichait 0 $ avec assurance pour un métier dont la liste était par ailleurs parfaite. Le pont émet désormais `salary` et l'application accepte les trois orthographes, un `hooks.jobs` d'opérateur pouvant utiliser n'importe laquelle.
- **ESX n'avait aucun grade.** Le fournisseur lisait `SELECT name, label FROM jobs` et s'arrêtait là : sur ESX chaque métier n'était qu'un titre nu, sans échelle, sans salaire, sans nombre de rangs. Il joint maintenant `job_grades` selon le schéma d'ESX lui-même, où vivent les rangs et les salaires.
- **ox n'avait aucune liste de métiers.** Il n'existait pas de branche ox : l'onglet Postes ouverts était vide sur tout serveur ox. ox a des groupes plutôt que des métiers, donc `ox_groups` et `ox_group_grades` sont lus — sans salaire, volontairement, car `ox_group_grades` n'a pas de colonne salaire et ox ne paie pas via ses groupes. Un montant inventé serait pire qu'un zéro honnête. Le libellé propre du groupe sert aussi à la fiche d'emploi, au lieu du nom brut que le framework transmet.
- **Le salaire réellement versé au personnage prime désormais sur la table.** qb le conserve dans `job.payment` et ESX le transmet via `grade_salary`, et un script accordant une augmentation ne modifiait que cette copie. Cela signifie aussi que la fiche d'emploi affiche encore un salaire sur un serveur dont la table des métiers est illisible.
- **L'application Santé affichait faim, soif et stress à zéro sur tous les serveurs qb.** La vitalité fonctionnait, car le client la lit sur le ped ; le reste non, car le fournisseur lisait une clé `phone_status` que rien n'a jamais écrite et le client cherchait les valeurs sur un state bag que qb ne remplit pas. qb les conserve dans les métadonnées du personnage, bornées 0-100 par qb-core lui-même : c'est donc là qu'elles sont lues désormais — avec le groupe sanguin et l'état d'inconscience. ox est lu sur le state bag du joueur, ESX est laissé au client car `esx_status` garde ses constantes là et nulle part ailleurs, et un champ qu'un fork ne porte pas reste absent au lieu de devenir un zéro rassurant. L'armure vient toujours du ped, quoi qu'en dise une copie dans les métadonnées.
- **Le numéro de citoyen n'est plus affiché dans le Portefeuille, ni même envoyé.** C'est une clé technique de base de données et l'identifiant que tout autre script utilise pour désigner un personnage ; le mettre sur un écran qu'un joueur peut être invité à montrer est un problème de confidentialité, pas une fonctionnalité. La carte d'identité conserve le nom, la date de naissance, le sexe, la nationalité et la taille.
- **L'application Logement ne savait pas lire qb-houses, c'est-à-dire ce que fait tourner un serveur qb-core.** Le pont avait une branche pour Quasar, ps-housing et ESX, et pour tout le reste se rabattait sur une table `properties` générique — une table que qb-houses n'a pas, d'où « aucun script de logement lisible » sur tous les serveurs qb. Il joint désormais `player_houses` à `houselocations` sur le nom de la maison et décode le JSON de la colonne `coords`, d'après le fichier SQL de qb-houses lui-même, ce qui donne aussi à chaque maison sa position, son prix et son standing.
- **Un script de logement illisible n'est plus une impasse.** L'application répondait par une erreur et se réduisait à une ligne de texte gris sans rien à faire. Elle s'ouvre maintenant toujours : la liste est vide, elle précise si cela signifie que vous ne possédez rien ou que le téléphone ne sait pas lire votre script, et le second onglet fonctionne quand même.
- **Redimensionner une photo ne faisait rien à l'écran.** L'aperçu gardait sa forme d'origine quel que fût le format choisi, ce qui donnait l'impression que tout était cassé — et comme le choix était enregistré en silence, cela donnait aussi l'impression qu'il n'y avait aucun moyen de l'enregistrer. Une feuille est un `display: flex; flex-direction: column` plafonné en hauteur : chaque enfant est donc un élément flex que le navigateur peut RÉTRÉCIR pour tout faire tenir, et une boîte dont la hauteur vient d'un rapport d'aspect se réduit à néant. Pire, la règle qui la centrait utilisait des marges automatiques, et des marges automatiques sur l'axe transverse d'un élément flex désactivent `align-items: stretch` — le cadre n'avait donc pas de largeur non plus. L'aperçu recadré prend désormais une hauteur fixe et déduit sa largeur du rapport, sans pouvoir être rétréci. Une feuille dont le contenu dépasse son plafond défile au lieu de masquer ses propres boutons.
- **Chaque modification confirme son enregistrement.** Choisir un filtre, un format ou déplacer le curseur de cadrage l'affiche à l'écran. C'était déjà enregistré à chaque appui ; rien ne le disait, ce qui est indiscernable de « rien ne se passe ».
- **Définir une photo recadrée en fond d'écran conserve son cadrage.** Une photo en 16:9 sur un écran portrait perd l'essentiel de sa largeur, et centrée elle y perd généralement le sujet — ce qui rendait un recadrage portrait inutile pour la seule chose que les joueurs en attendent. La bande choisie dans la galerie suit désormais la photo jusqu'au fond d'écran.
- **Banque, Garage, Logement, Portefeuille et Emplois avaient disparu de l'écran d'accueil.** Chaque application nomme une ressource `owner` et l'écran masque une application dont l'owner ne tourne pas ; ces cinq nommaient encore des modules de la suite de l'auteur, et le correctif précédent avait justement fait cesser ces noms de se déclarer démarrés. Leur owner est désormais `v-phone`, ce qui est la vérité — elles lisent le pont depuis des fichiers serveur livrés dans cette ressource. L'interrupteur de l'opérateur est partagé entre l'écran d'accueil et les callbacks serveur par une seule fonction, donc une icône ne peut plus ouvrir sur « indisponible », et un test charge la vraie config et vérifie que chaque application livrée est atteignable sur un serveur nu.
- **La cause racine : le téléphone croyait que cinq ressources tournaient alors qu'elles n'ont jamais existé.** La couche de compatibilité remplace `GetResourceState`, et pour un nom en `v-*` elle répondait « started » dès que la liste `modules` de la config activait ce module — ce qu'elle faisait par défaut pour v-banking, v-vehicles, v-licenses, v-cityhall et v-housing. Ce sont des modules de la suite privée de l'auteur. Chaque application interrogeait alors le callback de CE module, qu'aucun fichier de cette ressource n'enregistre, et annonçait au joueur qu'elle n'était pas installée alors que le pont derrière elle lisait parfaitement ses données. Banque, Garage, Portefeuille et Logement échouaient tous pour cette seule raison. Les fantômes ont disparu : chaque application nomme un callback de cette ressource et il n'y a plus rien à prédire. `Config.Compat.modules` est remplacé par `Config.Compat.apps`, qui désactive une application au lieu de simuler une ressource — l'ancienne orthographe reste honorée. Le callback Emplois qui lisait son échelle dans `exports['v-world']` disparaît aussi, remplacé par celui du pont.
- **Les applications ne devinent plus quel backend existe.** Chacune décidait d'interroger une ressource compagnon ou le bridge en consultant `GetResourceState`, qui est une PRÉDICTION — et une prédiction fausse produisait une application annonçant que rien n'était chargé alors que le callback nécessaire était enregistré et répondait. Le téléphone utilise désormais celui qui répond réellement : la ressource compagnon est toujours interrogée d'abord et gagne toujours quand elle est vraiment là, mais une réponse « personne n'écoute » se rabat sur le bridge au lieu de devenir une erreur à l'écran. Une vraie erreur d'un backend est affichée telle quelle et jamais réessayée.
- **`/phonediag` est désormais réservé au staff, et uniquement avec le debug actif.** Il nomme le framework, les fichiers serveur chargés et ce que renvoie chaque fournisseur : c'est une information d'opérateur, pas une fonctionnalité joueur. Il exige `set phone_debug true` et l'ace `vphone.admin` (ou le staff qb-core), et indique lequel des deux manque en cas de refus. Sa sonde de solde ne rapporte plus « 0 ligne » pour une réponse parfaitement valide — compter la longueur d'un tableau sur une table indexée par clés donne zéro.
- **« Quelque chose s est mal passé » dit maintenant ce qui s est mal passé.** Une requête en échec répondait `nil`, et chaque application en faisait les mêmes quatre mots — pour un callback jamais enregistré, une requête qui échoue, et un serveur qui ne répond jamais. Trois problèmes différents, un message inutile, et la vraie raison imprimée uniquement dans la console serveur alors que la console que tout le monde copie est F8. Chacun des trois se nomme désormais, remonte jusqu au téléphone, et est journalisé côté client avec son erreur Lua. **`/phonediag`** affiche les deux faits qui tranchent : si chaque fichier serveur a chargé et enregistré son callback, et si le fournisseur du bridge derrière lui renvoie quelque chose sur ce serveur.
- **Garage, Logement, Portefeuille et Emplois ne fonctionnaient sur aucun serveur non plus.** Le même défaut que la Banque, trois fois de plus : chacune était une vue sur une ressource compagnon (`v-vehicles`, `v-housing`, `v-licenses`, `v-cityhall`) qui n'existe que dans la suite de l'auteur, alors que les fournisseurs nécessaires attendaient, terminés, dans le bridge — couvrant qb-core, qbx, ESX, ox, le garage et le logement de Quasar, et le reste — appelés par personne. Les quatre lisent désormais le bridge. Le **Garage** normalise les quatre sens différents de « rangé » : le `state` de qb (0 dehors, 1 au garage, 2 en fourrière), le nom de garage dans `stored` d'ox, le booléen d'ESX, et les clés propres à l'export Quasar, lues avec prudence plutôt que supposées. Une voiture que le téléphone ne sait pas situer est affichée comme garée, car la déclarer dehors envoie le joueur la chercher. **Emplois** construit la fiche d'emploi depuis le framework et prend la paie du grade réellement détenu plutôt que du premier échelon, avec l'échelle triée et les postes annoncés à leur salaire d'entrée. **Portefeuille** et **Logement** acceptent les différentes orthographes que les scripts donnent au même champ.
- **Ces applications disent maintenant ce qui ne va pas.** « Aucun script de garage lisible sur ce serveur » et « vous ne possédez aucune voiture » sont deux phrases différentes et n'en faisaient qu'une. Une liste vide est un succès, un fournisseur illisible a son propre message, un personnage que le framework n'a pas encore chargé en a un autre, et tout fournisseur qui échoue nomme sa raison dans la console serveur au lieu de laisser quatre mots sur le téléphone.
- **L'application Banque affichait « quelque chose s'est mal passé » sur un serveur l'ayant déjà lancée une fois.** `CREATE TABLE IF NOT EXISTS` ne fait rien sur une table existante : la colonne `counterparty` ajoutée à la table de séquestre un commit après la table elle-même n'apparaissait donc jamais — et chaque lecture échouait sur « Unknown column », emportant toute l'application. La colonne est désormais ajoutée de façon idempotente au démarrage, comme la table des messages le fait depuis toujours. Au-delà du correctif, l'application ne tombe plus d'un bloc : le règlement du séquestre, le relevé, le total quotidien et la liste des bénéficiaires survivent chacun à sa propre panne en laissant un écran utilisable, et chacun nomme sa raison dans la console serveur au lieu de laisser quatre mots sur le téléphone. Un framework incapable de dire qui vous êtes a aussi son propre message, au lieu de partager le fourre-tout.
- **L'application Banque ne fonctionnait sur aucun serveur.** Elle exigeait une ressource compagnon `v-banking` qui n'existe que dans la suite de l'auteur : sur qb-core, qbx, ESX comme ox, elle répondait « indisponible sur ce serveur » — alors que le bridge en dessous contenait déjà `Bridge.Banking.Balances` et `.Transactions`, écrites, testées et appelées par personne. L'application lit maintenant le bridge, et `v-banking` n'est privilégié que s'il tourne réellement. N'importe quelle application peut désormais déclarer un repli sur le bridge de la même façon — c'est à cela que sert un bridge.
- **Les aides aux touches ne sont plus dans la photo.** Le viseur dessine ses instructions à chaque frame, et une capture arrive plusieurs frames après le déclencheur — effacer l'aide sur la seule frame du déclencheur ne servait donc à rien : la boucle l'avait déjà redessinée quand la frame était saisie. Les aides sont maintenant supprimées pendant toute la capture et rétablies quand la photo est réellement terminée, un signal que la page envoyait déjà.
- **Les aides aux touches ne restent plus affichées après la photo.** Elles étaient dessinées avec le drapeau `loop` du jeu, qui maintient une aide à l'écran de lui-même après que ce qui la dessinait s'est arrêté. Redessinée à chaque frame de toute façon : laisser chacune expirer ne coûte rien et la boîte ne peut plus survivre à la caméra.
- **Une photo ne peut plus tuer le mode caméra pendant sa prise.** Le déclencheur attendait 1200 ms fixes ; le watchdog qui rattrape une caméra bloquée se déclenche après 1500 ms sans signe de vie. Deux cents millisecondes de marge suffisaient pour qu'une capture lente passe pour un blocage. Le déclencheur attend désormais la capture elle-même en nourrissant le watchdog, et abandonne au bout de quinze secondes plutôt que de laisser le joueur coincé dans le viseur.
- **La bande noire sous une photo en aperçu.** Les 12 px d'écart sous l'image étaient la marge de l'image elle-même : ils tombaient donc dans le fond noir du cadre au lieu d'être dessous. Ils appartiennent au cadre.
- **La vérification de propriété de la télécommande, confirmée de bout en bout.** `requireOwnership` est actif par défaut et appliqué côté serveur, et `Bridge.Vehicles.Owned` couvre toutes les stacks supportées : le hook de l'opérateur, `GetPlayerVehicles` de Quasar, la table `vehicles` d'ox, `owned_vehicles` d'ESX et `player_vehicles` de qb. La plaque est lue sur **l'entité réellement présente** et non dans le message du client, et la vérification **échoue en refusant** — si la liste des véhicules ne peut être lue, toute commande est refusée plutôt qu'autorisée.
- **Votre voiture, depuis votre poche.** Une télécommande dans l'application Garage : verrouiller et déverrouiller, faire un appel de phares, changer les néons, ouvrir une porte, klaxonner, démarrer le moteur. **Aucune dépendance n'est nécessaire** — néons, feux, portes et verrous sont des natives du moteur : le comportement est donc identique sur qb-core, qbx_core, ox_core, ESX et standalone, avec n'importe quel script de garage ou d'inventaire. Le framework ne décide que de la liste de vos véhicules, lue via le même bridge que l'application Garage utilise déjà.
- **Chaque commande est décidée côté serveur.** La distance est mesurée depuis les coordonnées réelles du véhicule jusqu'au ped du joueur : un client modifié ne peut pas ouvrir sa voiture à l'autre bout de la ville. La plaque est lue sur **l'entité réellement présente**, pas dans le message, donc la propriété est vérifiée contre la vraie voiture. Une commande désactivée par l'opérateur est refusée en plus d'être masquée, car masquer un bouton n'est pas un contrôle d'accès. Et la commande est appliquée via le state bag du véhicule : tous les joueurs proches voient les mêmes feux, pas seulement celui qui a appuyé.
- **`Config.VehicleRemote`.** `distance` (la portée en mètres — l'essentiel), `requireOwnership`, `refuseWhileDriven`, `cooldownSeconds`, une table `controls` par commande, une palette `neonColours`, et `persist`. Le démarrage moteur et l'alarme sont **désactivés par défaut** : ce sont les deux plus puissantes. Plus un export `VehicleRemote` pour qu'un item porte-clés ou un outil admin pilote la même chose.
- **jim-mechanic.** Il ne publie aucun export — son Neon Controller est un item d'inventaire, pas une API — il n'y a donc rien à appeler, et rien à se disputer non plus : les deux écrivent le même état moteur et la dernière écriture gagne, exactement comme si deux joueurs utilisaient l'item. Laissez `persist` désactivé et le téléphone reste une télécommande, jim-mechanic restant ce qui sauvegarde une configuration.
- **L'application Musique fonctionne.** Elle était masquée sur tous les serveurs : `stubIsLive('v-music')` renvoyait `false` en dur, et les deux relais NUI derrière elle demandaient `v-music:play` et `v-music:list` — des callbacks serveur qui n'existent pas dans cette ressource. Une application complète, une bibliothèque, un lecteur, une file d'attente et une recherche, le tout injoignable. Elle est désormais câblée à de vraies ressources musicales et apparaît dès qu'il y en a une.
- **Intégration rcore.** [rcore_radiocar](https://store.rcore.cz/package/4342933) en véhicule et [xDiskJockey](https://store.rcore.cz/package/4357520) à pied, choisis automatiquement selon l'endroit où se trouve le joueur, ou forcés via `Config.Music.provider`. **Soyons clairs sur ce que cela permet :** les deux scripts ne publient qu'une API d'interface — `OpenPlayerUI` pour l'autoradio, `OpenDiskjockeyUI` / `HideDiskjockeyUI` pour le deck — et aucun ne documente d'export prenant une URL pour la jouer. Le téléphone ouvre donc le bon deck et place le lien du titre dans le presse-papier, prêt à coller. C'est tout ce que ces scripts exposent, et inventer un export qu'ils n'ont pas ne ferait qu'échouer à l'exécution.
- **`Config.Music.hooks` pour un script pilotable.** Remplissez `hooks.play` et le téléphone pilote directement votre ressource musicale — pas de deck, pas de collage, le titre se lance. Le hook prime sur tout deck, et sa seule présence suffit à faire apparaître l'application.
- **Playlists.** Un nouvel onglet dans l'application. Le joueur compose les siennes depuis sa bibliothèque ; elles vivent dans le même stockage par personnage que la bibliothèque, donc aucune nouvelle table ni migration. `Config.Music.maxPlaylists` et `maxTracksPerPlaylist` les bornent.
- **Playlists fournies par le serveur.** `Config.Music.defaultPlaylists` donne à chaque personnage un jeu de playlists de la station — trois vides à remplir sont incluses comme point de départ. Elles sont **en lecture seule** : un joueur peut les écouter et en copier un titre, mais ni les modifier ni les supprimer, afin que les sélections du serveur survivent au contact de ses joueurs.
- **Nouvelle configuration musique.** `provider`, `copyUrl`, `hooks`, `maxLibrary`, `maxPlaylists`, `maxTracksPerPlaylist`, `allowCustomUrl` et une liste blanche `hosts` pour les URL de titres — la même idée que les hôtes de fonds d'écran : une décision d'opérateur, pas de joueur.
- **`requireItem` était une mine, pas un réglage.** L'activer appelait `inv.GetItemCount`, une clé qu'aucun fournisseur d'inventaire n'enregistre — ni `bridge/server/integrations.lua`, ni le stub de compatibilité. Chaque vérification levait au lieu de répondre, le callback d'ouverture ne se résolvait jamais, et le téléphone mourait en silence jusqu'à ce que le garde de dix secondes du client abandonne. Il utilise maintenant `HasItem`, présent dans les deux fournisseurs, qui échoue en mode ouvert sur un serveur dont l'inventaire n'est pas reconnu.
- **`Config.PhoneItem` était du code mort.** La vérification codait en dur `phone` et `iphone` sans jamais lire le réglage : un serveur ayant renommé le combiné était ignoré en silence.
- **Échap ouvrait le menu GTA avec le téléphone en main.** La page traitait déjà Échap comme un retour — fermer une feuille, puis l’app, puis le téléphone — mais le jeu agissait sur la même touche, donc une pression faisait les deux. Les contrôles 199 et 200 sont bloqués tant que le téléphone est sorti, et rendus dès qu’il disparaît.
- **Le téléphone devenait flou à toute taille autre que 100 %.** Le réglage de taille met le combiné à l’échelle par un `transform`, et `.device` portait en plus un filtre `drop-shadow`. Un filtre donne à l’élément sa propre surface de rendu, rastérisée **avant** le transform : le téléphone était dessiné à 372px puis étiré, et chaque glyphe s’adoucissait. Le filtre est retiré ; le box-shadow déjà présent sur `.bezel` donne la même silhouette et se rastérise à l’échelle finale, donc il reste net.
- **L'appareil photo refusait sur un serveur où il était activé.** `set phone_media true` est résolu par le serveur, mais le CLIENT décidait d'utiliser la capture côté serveur en lisant `Config.Media.enabled` dans le fichier — donc l'interrupteur de l'opérateur s'appliquait au serveur et pas au téléphone qui prend la photo. Il retombait sur screenshot-basic, ne trouvait aucune destination d'envoi, et refusait. Le serveur transmet désormais l'état avec la charge d'ouverture, puisqu'il est le seul à le connaître.
- **L'application Appareil photo ne s'est jamais ouverte pour personne.** La page décide d'après `state.camera`, et le serveur ne mettait jamais `camera` dans la charge d'ouverture — elle lisait donc `undefined` et annonçait « l'appareil photo est désactivé sur ce serveur » quelle que soit la configuration. C'est envoyé. La même table portait aussi `media` en double, dont un redondant.
- **Le multitâche défile.** `overflow-x: auto` suffit sur un écran tactile et ne sert à rien à la souris — pas de molette horizontale, pas de glissement — donc toute carte au-delà de la deuxième était inaccessible. Une molette verticale déplace latéralement, la bande se glisse, et un glissement ne compte plus comme un tap sur la carte d'où il part. Vérifié dans un navigateur : huit cartes sur 1618px dans une fenêtre de 300px, molette et glissement déplacent bien, un glissement laisse le multitâche ouvert et un tap propre ouvre toujours l'app.
- **Les photographies n'arrivaient jamais dans la galerie.** Un cliché pris via l'hébergement média était ajouté en renvoyant son URL par le même chemin qu'un lien collé par un joueur — lequel la confronte à la liste blanche des hôtes de FOND D'ÉCRAN. Cette liste existe pour empêchîr qu'on colle n'importe quel lien et ne nomme évidemment pas le CDN de l'opérateur : chaque photo prise par le téléphone était donc refusée en `badhost` et la galerie restait vide. Le serveur la stocke directement désormais : c'est lui qui a fabriqué cette URL, depuis la capture de ce joueur, quelques secondes plus tôt. Rien n'est pris pour acquis. Un fichier envoyé par le téléphone est aussi accepté comme fond d'écran, pour la même raison.

### Modifications

- **Le journal de démarrage est silencieux sauf demande.** La ressource imprimait une vingtaine de lignes à chaque démarrage — le framework, chaque groupe d'applications, la banque, les cabines, la commande admin, chaque dossier d'application. C'est exactement le genre de sortie qu'un opérateur apprend à faire défiler sans lire, et alors la seule ligne qui comptait défile aussi. Ces lignes passent maintenant par `V.Info` et n'apparaissent qu'avec `Config.Log.boot = true` ou `set phone_verbose true` dans server.cfg. **Les problèmes s'impriment toujours** et le feront toujours : un framework nommé dans la configuration mais absent, une table illisible, un callback sans gestionnaire.
- **Les appels ne sont plus limités à 24 simultanés.** Un identifiant d'appel EST son canal pma-voice, et l'étendue était fixée à 24 en dur — le vingt-cinquième appel simultané était donc refusé avec `capacity`, pour un plafond qu'un canal pma-voice, simple entier, ne payait en rien. `Config.Compat.voiceChannels` le règle, 256 par défaut. La règle qu'il doit tenir est inchangée et c'est la raison même du plafond : deux appels vivants ne peuvent pas partager un canal, parce que pma-voice réunit tout le monde sur un canal dans un seul groupe et les laisse s'entendre — une collision est donc un appel qui écoute l'autre, pas un défaut d'affichage.
- **pma-voice avec les appels désactivés le dit maintenant.** `setCallChannel` commence par `if GetConvarInt('voice_enableCalls', 1) ~= 1 then return end` et retourne en silence, des deux côtés. Le téléphone fonctionnait donc parfaitement, à ceci près que personne n'entendait personne — un ticket de support plutôt qu'un symptôme. Dit une fois par session, au moment d'un appel.
- **Code mort retiré, et bien moins que ce que le premier balayage annonçait.** 34 chaînes de traduction et 24 règles CSS que rien ne peut atteindre ont disparu. Le balayage annonçait d'abord 71 clés et 66 classes ; la plupart relevaient de deux formes de faux positif précises, et les distinguer était le vrai travail. Une clé atteinte par concaténation — `'ph.desc_' + a.id`, qui ne mentionne jamais la fonction de traduction — n'a aucun littéral nulle part et est parfaitement vivante. Et `theme.css` est un système de design livré dont les classes `.v-*` existent pour d'autres ressources : inutilisées par ce téléphone est leur état normal, pas un défaut. Aucune fonction Lua n'est inatteignable et aucun fichier source ne manque au manifeste.
- **L'ace `command` seul ne donne plus les actions staff du téléphone.** `IsPlayerAceAllowed(src, 'command')` était accepté comme preuve d'appartenance au staff, et il est vrai pour quiconque s'est vu accorder *n'importe quelle* commande — sur beaucoup de configurations cela inclut les modérateurs, les joueurs de confiance et les donateurs, dont aucun n'était censé pouvoir effacer le téléphone d'un personnage ou couper le réseau. `Config.Admin.ace` et le `qbadmin.menu` de qb-core restent : tous deux signifient « cette personne est staff » et non « cette personne peut lancer une commande quelque part ». `Config.Admin.aceCommandFallback = true` rétablit l'ancien comportement pour un serveur qui en dépendait réellement. Chaque refus est désormais imprimé dans la console avec l'identité de qui a essayé, parce qu'une commande staff qui dit non en silence n'apprend rien à un opérateur sur quelqu'un qui la cherche.
- **L'objet téléphone est désormais requis par défaut, et il n'y a plus de touche.** `Config.Settings.requireItem` est activé et `Config.Key` vaut `false` : le téléphone s'ouvre en utilisant l'objet, comme n'importe quel autre. Un téléphone que chaque personnage possède gratuitement n'est pas un objet, c'est un menu. Remettez un nom de touche dans `Config.Key` pour proposer aussi un raccourci, ou `set phone_requireItem false` pour en redonner un à tout le monde. Marquez l'objet `useable` dans le catalogue de votre framework — sur qb-core, c'est `qb-core/shared/items.lua`. Cela vaut dans les deux sens : un personnage sans combiné ne peut pas non plus être appelé, et les messages qu'on lui envoie attendent qu'il en tienne un.
- **Le téléphone tient une vraie journée.** La batterie se vidait en huit heures au repos et en moins de trois écran allumé, ce qui se lit comme un téléphone cassé plutôt que comme une mécanique. C'est 48 heures en poche et 24 écran allumé — une longue session se termine avec de la charge, et qui ne le range jamais doit quand même trouver un chargeur.
- **Le téléphone est verrouillé à 100 % et le curseur de taille disparaît.** C'est le correctif honnête plutôt que l'astucieux : le combiné est mis en page en pixels à 372x784, donc toute taille autre que 100 % était un `transform: scale()` sur une image déjà dessinée, et chaque glyphe s'adoucissait. Une valeur stockée à 80 % est ignorée plutôt que bornée, pour que personne ne reste avec un téléphone flou sans moyen d'y revenir. `Config.DeviceSize` reste pour un opérateur qui veut une autre taille fixe et accepte le flou.
- **La batterie tient environ deux jours d'utilisation.** 48 heures au repos avec un facteur 2 pour l'écran donnait exactement 24 heures d'usage, or 24 est le seuil à dépasser et non à atteindre. C'est 72 heures au repos avec un facteur 1,5 — 1,39 % par heure fermé, 2,08 % écran allumé, soit 72 et 48 heures pour se vider. Le calcul est écrit à côté du réglage pour être vérifié plutôt que cru.
- **F2 ouvre le téléphone, et chaque joueur peut la changer.** Le raccourci passe par `RegisterKeyMapping`, donc il apparaît dans les Paramètres → Touches → FiveM du jeu sous « iFruit », et ce qu'un joueur y assigne l'emporte sur la config et survit à un redémarrage — le téléphone n'a rien à stocker ni à synchroniser. F2 plutôt que F1, revendiquée par plus de ressources que n'importe quelle autre touche. L'objet reste requis : la touche ouvre un téléphone qu'on possède et le dit clairement sinon. `Config.Key = false` retire le raccourci et ne laisse que l'objet.


---

## [1.1.4] - 2026-07-25

### Added (English first)

- **Payphones, on the boxes already standing in Los Santos.** Every phone box prop in the game now works. There is **no coordinate list to maintain**: the client looks for the booth props themselves (`prop_phonebox_01` through `04` and `prop_ld_phonebox`, plus anything you add to `Config.Booth.models`), so a booth in a new MLO works the moment the MLO loads, and one a map edit moved moves with it. With `ox_target`, `qb-target` or `qtarget` running the interaction is registered **once per model** and covers every box on the map at once; without one, the nearest box gets a marker and an `E` prompt.
- **A booth places calls and can never receive them.** This is enforced three independent ways rather than assumed: a booth number is never entered in the online table, never written to `vphone_characters`, and both the call path and the SMS path refuse a booth-shaped number outright with a message that says why. Dialling a box you read off the street tells you it cannot be called back instead of lying that the number does not exist.
- **A booth's number is derived from where it stands.** `bridge/shared/booth.lua` turns the prop's coordinates into a stable number through a pure function both the client and the server compute independently, so the box outside the Vanilla Unicorn always shows the same digits and no database row is needed. It also means a modified client that forges its position buys a *different* payphone number, not a chosen one.
- **Prepaid calling cards.** A `prepaid_card` inventory item, worth `Config.Booth.card.seconds` of talk time. Feed it into the box with the on-screen slot, or use it straight from the inventory anywhere - both go through the same server path. Talk time is held per character in `vphone_kv`, so it survives a reconnect, and it is billed by a **server-side ticker one second at a time**: a client that stops reporting is a client that stops talking.
- **Emergency numbers are free.** Anything in `Config.Booth.freeNumbers` (911, 112, 999 by default) connects with no card and no credit, because a payphone that will not call an ambulance is a prop rather than a phone.
- **Walk away and it hangs up.** The handset is on a cord: past `Config.Booth.leashDistance` the call drops, watched on the client and re-checked by the server's own ticker.
- **New exports.** `GetBoothCredit`, `AddBoothCredit`, `BoothNumberAt` and `IsBoothNumber`, for a shop that sells talk time or a dispatch that wants to name the box a call came from. See `API.md`.
- **Twelve new payphone options for server owners.** The box was the least configurable thing in the resource; now nothing in it is hardcoded. `interact.target` forces or disables the target script (`off` uses the marker even when ox_target is running), and the key, icon, label, marker type, colour, scale, height, bob and scan cadence all move to config. `blip` puts the boxes on the map, off by default because Los Santos has around a hundred of them. `allowInVehicle`, `maxDialLength` (enforced on the **server**, so a modified page cannot bypass it), `cooldownSeconds` against redial spam, `anonymous` to withhold the box's number, and `reachTolerance` to tighten or loosen the server's own proximity check.
- **Player settings for calls, privacy and notifications.** Four new switches in Settings, in the phone's own idiom. **Hide my number** withholds your caller ID — the server has always supported anonymous calls and nothing in the interface ever reached it, so the feature existed and was unusable; the row appears only when `Config.Settings.anonymous` allows it. **Silence unknown callers** takes calls from numbers not in your contacts without ringing or opening the handset; they still land in your missed calls, which is the point. **Show previews** off means a notification says who it is from and not what it says — the body is stripped on the client before it is ever sent to the page, so it is not merely hidden. **Raise to show** turns off the handset rising out of your pocket while keeping the buzz.
- **Payphone blips can be culled by distance.** `Config.Booth.blip.distance` removes a box's blip once the player is more than that many metres from it, and brings it back on the next approach. `0` keeps every box ever walked past. This is a real cull and not the same thing as `shortRange`, which is a GTA flag that only hides a blip from the paused map.
- **The panel is a real call box faceplate.** Built from the anatomy of an actual payphone rather than styled as a dark card: brushed stainless with screw heads at the corners, the operator's **orange identification plate** carrying the number of the box, a chrome coin slot, a recessed amber readout behind glass, milled chrome keys, a card reader with a milled mouth, an engraved instruction placard, and the coin return cup at the bottom. The handset hangs in a cradle on a short armored cord. The keypad carries the **old letter groups** — PRS and WXY, no Q and no Z, and 0 is OPER — which is what dates a box of this age. `Config.Booth.brand` names the operator on the plate; Los Santos has two, Badger and Whiz.
- **The payphone keypad sounds like chrome on steel.** A sine wave cannot sound metallic however you tune it, so the keys are synthesised properly: a few milliseconds of broadband noise for the mechanical impact, then **inharmonic** partials at the free-bar ratios 1 : 2.76 : 5.40, each mode decaying faster than the one below it. That inharmonicity is the whole thing — a harmonic stack is a chord, an off-grid one is struck metal. Rendered to `sounds/ui_boothkey.wav` and `ui_boothkeyback.wav` by `tools/make-sounds.py`, from a fixed seed so a rebuild is byte-identical, with an inharmonic oscillator fallback for servers running with sound files off. The delete key is lower and duller than a digit.
- **And the keys put real DTMF on the line.** Every digit plays its actual tone pair from the standard table — rows 697/770/852/941 against columns 1209/1336/1477 — sitting under the clack the way it does on a real box. The delete key stays silent on the wire, because it was never on it.
- **`Bridge.RemoveItem` and `Bridge.ItemCount`.** Item consumption across `ox_inventory`, `qs-inventory`, `ps-inventory`, `qb-inventory`, `origen_inventory`, `codem-inventory`, and the qb and ESX player objects directly. Unlike `Bridge.HasItem`, these **fail closed**: a remove that cannot be confirmed grants nothing, so credit is never paid out for an item that never left the inventory.

### Fixed

- **Usable items were never registered on qb-core.** `CreateUseableItem` is **not** an export of qb-core — its entire export list is `SetMethod`, `SetField`, the job/gang/item-registry helpers, `GetCoreVersion` and `ExploitBan`. The call raised inside a pcall, the pcall swallowed it, and the item was never registered, so the **power bank and the prepaid calling card did nothing when used**. qbx_core *does* export it, which is why this went unnoticed. The shared object is now tried first and the export second, covering both forks.
- **Item reads crashed on modern qb-core.** `Bridge.HasItem` and `Bridge.RemoveItem` fell back to `Player.Functions.GetItemByName` and `Player.Functions.RemoveItem`. Item handling moved out to qb-inventory — `GetItemByName` does not appear anywhere in the qb-core repository any more — so both raised `attempt to call a nil value`. Reads now sum `PlayerData.items`, the one thing every qb build still has, and a removal with no inventory to ask fails closed.
- **The phone number reverted on logout on qb-core.** `Bridge.Numbers.Set` wrote `players.charinfo` with a direct `UPDATE`, but qb-core keeps charinfo on the player object and writes it back over the row on every save (`charinfo = json.encode(PlayerData.charinfo)` in `Player:Save`). The number the phone minted was undone the moment the character logged out. The live copy is now updated through `SetPlayerData` as well as the row, so qb-core persists it itself.
- **Phone calls went through pma-voice's RADIO, not its call channel.** The single worst bug in the resource, and it broke four things at once. pma-voice only adds radio targets to your voice while the radio key is **held** — `(radioPressed and isRadioEnabled()) and radioData or {}` — so a phone call needed push-to-talk to be heard, while call targets are always live. Taking a call also **kicked the player off the job radio** they were on, and hanging up (`setRadioChannel(0)`) left them off it. A server with `voice_enableRadios 0` got silent calls, and `voice_enableCalls` was ignored. Worst of all, calls occupied *radio* channels 700–724, so a server using a radio channel in that range could have a phone call and a radio merge and let strangers hear each other. Calls now use `setCallChannel`, exactly as pma-voice documents, and radio is left untouched.
- **The Jobs app was broken on every server.** `V.Use('v-cityhall').OpenPositions()` had no stub behind it, yet `stubIsLive` reported v-cityhall as started, so the lookup fell through to the real exports of a resource nobody runs. The call errored, took the whole `v-phone:jobs` callback down with it, and the app never answered. There is now a `v-cityhall` stub that lists every job the framework knows, at its entry rank and starting pay.
- **`Core.Notify` did not exist.** `server/main.lua` calls it, and the bridge never defined it, so using a power bank raised `attempt to call a nil value (field 'Notify')` instead of telling the player their phone had charged. It now forwards to the same notifier as `V.Notify`.
- **`v-inventory` had no `RemoveItem`.** The power bank tried to consume itself through the compatibility shim, which only published `RegisterUsableItem` and `HasItem`. The shim now offers `RemoveItem` and `ItemCount`, wired to the bridge.
- **A character could in principle be minted a booth-shaped number.** Only reachable by configuring `Config.NumberFormat` and `Config.Booth.numberFormat` to overlap, but the holder would have been unreachable by call or text. The minter now skips any candidate that reads as a payphone.

### Changed

- **Booth calls reuse the call machinery whole.** The same `v-voice` channels, the same ring and length limits, the same call-log row on the recipient's phone. What is deliberately *not* checked on the caller's side is the phone item, the battery and the signal - the point of a payphone is that it works when your own phone does not.
- **A call flagged as coming from a booth no longer touches the player's handset.** No phone opens, no prop is attached, and no voicemail is offered on no-answer, since there is no phone open to record into. State survives a resource restart: a resynced booth call is handed back to the box rather than drawn on the handset.

---

## [1.1.4] - 2026-07-25

### Ajouts (miroir français)

- **Des cabines téléphoniques, sur les bornes déjà présentes à Los Santos.** Toutes les cabines du jeu fonctionnent désormais. Il n'y a **aucune liste de coordonnées à maintenir** : le client cherche les props de cabine eux-mêmes (`prop_phonebox_01` à `04` et `prop_ld_phonebox`, plus tout ce que vous ajoutez à `Config.Booth.models`), donc une cabine dans un nouvel MLO fonctionne dès que l'MLO charge, et une cabine déplacée par une édition de map se déplace avec elle. Avec `ox_target`, `qb-target` ou `qtarget`, l'interaction est enregistrée **une fois par modèle** et couvre toutes les cabines de la map d'un coup ; sans eux, la cabine la plus proche reçoit un marqueur et une invite `E`.
- **Une cabine passe des appels et ne peut jamais en recevoir.** C'est garanti de trois façons indépendantes plutôt que supposé : un numéro de cabine n'entre jamais dans la table des joueurs en ligne, n'est jamais écrit dans `vphone_characters`, et le chemin d'appel comme le chemin SMS refusent explicitement un numéro en forme de cabine avec un message qui l'explique. Composer le numéro lu sur une borne dans la rue vous dit qu'on ne peut pas la rappeler, au lieu de prétendre que le numéro n'existe pas.
- **Le numéro d'une cabine est dérivé de sa position.** `bridge/shared/booth.lua` transforme les coordonnées du prop en un numéro stable via une fonction pure que le client et le serveur calculent indépendamment : la borne devant le Vanilla Unicorn affiche toujours les mêmes chiffres, et aucune ligne en base n'est nécessaire. Cela signifie aussi qu'un client modifié qui falsifie sa position obtient un *autre* numéro de cabine, pas un numéro choisi.
- **Cartes prépayées.** Un item d'inventaire `prepaid_card`, valant `Config.Booth.card.seconds` de temps de communication. Insérez-la dans la fente à l'écran, ou utilisez-la directement depuis l'inventaire n'importe où : les deux passent par le même chemin serveur. Le crédit est conservé par personnage dans `vphone_kv`, il survit donc à une reconnexion, et il est décompté par un **compteur serveur seconde par seconde** : un client qui cesse de répondre est un client qui cesse de parler.
- **Les numéros d'urgence sont gratuits.** Tout ce qui figure dans `Config.Booth.freeNumbers` (911, 112, 999 par défaut) est joignable sans carte et sans crédit, car une cabine qui n'appelle pas une ambulance est un décor, pas un téléphone.
- **Éloignez-vous et ça raccroche.** Le combiné est au bout d'un fil : au-delà de `Config.Booth.leashDistance`, l'appel tombe, surveillé côté client et revérifié par le compteur du serveur.
- **Nouveaux exports.** `GetBoothCredit`, `AddBoothCredit`, `BoothNumberAt` et `IsBoothNumber`, pour une boutique qui vend du temps de communication ou un dispatch qui veut nommer la borne d'où vient un appel. Voir `API.md`.
- **Douze nouvelles options de cabine pour les administrateurs.** La borne était l'élément le moins configurable de la ressource ; plus rien n'y est en dur. `interact.target` force ou désactive le script de target (`off` utilise le marqueur même si ox_target tourne), et la touche, l'icône, le libellé, le type de marqueur, sa couleur, son échelle, sa hauteur, son flottement et la cadence de scan passent en config. `blip` place les bornes sur la carte, désactivé par défaut car Los Santos en compte une centaine. `allowInVehicle`, `maxDialLength` (contrôlé côté **serveur**, donc une page modifiée ne peut pas le contourner), `cooldownSeconds` contre le spam de rappel, `anonymous` pour masquer le numéro de la borne, et `reachTolerance` pour resserrer ou relâcher la vérification de proximité du serveur.
- **Réglages joueur pour les appels, la confidentialité et les notifications.** Quatre nouveaux interrupteurs dans les Réglages, dans l'idiome du téléphone. **Masquer mon numéro** cache votre identifiant d'appelant — le serveur a toujours su gérer les appels anonymes et rien dans l'interface n'y accédait : la fonctionnalité existait et était inutilisable ; la ligne n'apparaît que si `Config.Settings.anonymous` l'autorise. **Silence pour les inconnus** reçoit les appels des numéros absents de vos contacts sans sonnerie et sans ouvrir le combiné ; ils arrivent quand même dans vos appels manqués, ce qui est tout l'intérêt. **Afficher les aperçus** désactivé fait qu'une notification indique de qui elle vient et non ce qu'elle dit — le corps est retiré côté client avant même d'être envoyé à la page, il n'est donc pas simplement masqué. **Sortir le téléphone** désactive la remontée du combiné hors de la poche tout en conservant la vibration.
- **Les blips de cabine peuvent être limités par distance.** `Config.Booth.blip.distance` retire le blip d'une borne dès que le joueur s'en éloigne de plus de tant de mètres, et le rétablit à la prochaine approche. `0` conserve toutes les bornes déjà croisées. C'est un vrai retrait, à ne pas confondre avec `shortRange`, un drapeau GTA qui masque seulement le blip de la carte en pause.
- **Le panneau est une vraie façade de cabine.** Construit à partir de l'anatomie d'une cabine réelle plutôt que stylisé en carte sombre : inox brossé avec têtes de vis aux angles, **plaque d'identification orange** de l'opérateur portant le numéro de la borne, fente à pièces chromée, afficheur ambre encastré derrière verre, touches en chrome fraisé, lecteur de carte à bouche fraisée, plaque d'instructions gravée, et le godet de retour de pièces en bas. Le combiné pend dans son support au bout d'un court cordon blindé. Le clavier porte les **anciens groupes de lettres** — PRS et WXY, ni Q ni Z, et 0 = OPER — ce qui date une borne de cette époque. `Config.Booth.brand` nomme l'opérateur sur la plaque ; Los Santos en compte deux, Badger et Whiz.
- **Le clavier de la cabine sonne comme du chrome sur de l'acier.** Un sinus ne peut pas sonner métallique, quel que soit l'accord : les touches sont donc synthétisées correctement — quelques millisecondes de bruit large bande pour l'impact mécanique, puis des partiels **inharmoniques** aux rapports de barre libre 1 : 2,76 : 5,40, chaque mode s'éteignant plus vite que celui du dessous. C'est cette inharmonicité qui fait tout : une pile harmonique est un accord, une pile hors grille est du métal frappé. Rendus dans `sounds/ui_boothkey.wav` et `ui_boothkeyback.wav` par `tools/make-sounds.py`, depuis un seed fixe pour qu'une reconstruction soit bit-à-bit identique, avec un repli par oscillateurs inharmoniques pour les serveurs sans fichiers son. La touche d'effacement est plus basse et plus sourde qu'un chiffre.
- **Et les touches émettent du vrai DTMF.** Chaque chiffre joue sa paire de tonalités de la table standard — lignes 697/770/852/941 contre colonnes 1209/1336/1477 — placée sous le clac comme sur une vraie borne. La touche d'effacement reste muette sur la ligne, puisqu'elle n'y a jamais été.
- **`Bridge.RemoveItem` et `Bridge.ItemCount`.** Consommation d'items sur `ox_inventory`, `qs-inventory`, `ps-inventory`, `qb-inventory`, `origen_inventory`, `codem-inventory`, et directement sur les objets joueur qb et ESX. Contrairement à `Bridge.HasItem`, ces fonctions **échouent en refusant** : un retrait qui ne peut être confirmé n'accorde rien, donc aucun crédit n'est payé pour un item qui n'a jamais quitté l'inventaire.

### Correctifs

- **Les items utilisables n'étaient jamais enregistrés sur qb-core.** `CreateUseableItem` n'est **pas** un export de qb-core — sa liste complète d'exports est `SetMethod`, `SetField`, les utilitaires métiers/gangs/registre d'items, `GetCoreVersion` et `ExploitBan`. L'appel levait une erreur à l'intérieur d'un pcall, le pcall l'avalait, et l'item n'était jamais enregistré : **la batterie externe et la carte prépayée ne faisaient rien quand on les utilisait**. qbx_core, lui, l'exporte — d'où le fait que ça soit passé inaperçu. L'objet partagé est désormais essayé en premier et l'export en second, ce qui couvre les deux forks.
- **Les lectures d'inventaire plantaient sur qb-core moderne.** `Bridge.HasItem` et `Bridge.RemoveItem` retombaient sur `Player.Functions.GetItemByName` et `Player.Functions.RemoveItem`. La gestion d'items a migré vers qb-inventory — `GetItemByName` n'apparaît plus nulle part dans le dépôt qb-core — donc les deux levaient `attempt to call a nil value`. Les lectures somment maintenant `PlayerData.items`, la seule chose que tous les builds qb possèdent encore, et une suppression sans inventaire disponible échoue en refusant.
- **Le numéro de téléphone revenait en arrière à la déconnexion sur qb-core.** `Bridge.Numbers.Set` écrivait `players.charinfo` par un `UPDATE` direct, mais qb-core garde charinfo sur l'objet joueur et le réécrit par-dessus la ligne à chaque sauvegarde (`charinfo = json.encode(PlayerData.charinfo)` dans `Player:Save`). Le numéro généré par le téléphone était annulé dès la déconnexion du personnage. La copie vivante est maintenant mise à jour via `SetPlayerData` en plus de la ligne, et qb-core la persiste lui-même.
- **Les appels passaient par la RADIO de pma-voice, pas par son canal d'appel.** Le pire bug de la ressource, et il cassait quatre choses à la fois. pma-voice n'ajoute les cibles radio à votre voix que tant que la touche radio est **maintenue** — `(radioPressed and isRadioEnabled()) and radioData or {}` — un appel téléphonique exigeait donc le push-to-talk pour être entendu, alors que les cibles d'appel sont toujours actives. Prendre un appel **éjectait aussi le joueur de la radio de service** sur laquelle il était, et raccrocher (`setRadioChannel(0)`) l'y laissait déconnecté. Un serveur avec `voice_enableRadios 0` avait des appels muets, et `voice_enableCalls` était ignoré. Pire encore, les appels occupaient les canaux *radio* 700 à 724 : un serveur utilisant un canal radio dans cette plage pouvait voir un appel et une radio fusionner et laisser des inconnus s'entendre. Les appels utilisent maintenant `setCallChannel`, exactement comme pma-voice le documente, et la radio n'est plus touchée.
- **L'app Emplois était cassée sur tous les serveurs.** `V.Use('v-cityhall').OpenPositions()` n'avait aucun stub derrière lui, alors que `stubIsLive` déclarait v-cityhall démarré : la résolution tombait sur les exports réels d'une ressource que personne ne fait tourner. L'appel levait une erreur, emportait tout le callback `v-phone:jobs` avec lui, et l'app ne répondait jamais. Un stub `v-cityhall` liste désormais chaque métier connu du framework, à son rang d'entrée et son salaire de départ.
- **`Core.Notify` n'existait pas.** `server/main.lua` l'appelle et le bridge ne l'a jamais défini : utiliser une batterie externe levait `attempt to call a nil value (field 'Notify')` au lieu d'annoncer au joueur que son téléphone était rechargé. Elle est désormais redirigée vers le même notificateur que `V.Notify`.
- **`v-inventory` n'avait pas de `RemoveItem`.** La batterie externe tentait de se consommer via le shim de compatibilité, qui ne publiait que `RegisterUsableItem` et `HasItem`. Le shim expose maintenant `RemoveItem` et `ItemCount`, câblés sur le bridge.
- **Un personnage pouvait en principe recevoir un numéro en forme de cabine.** Atteignable seulement en configurant `Config.NumberFormat` et `Config.Booth.numberFormat` de façon à se recouvrir, mais le porteur aurait été injoignable par appel comme par SMS. Le générateur écarte désormais tout candidat qui se lit comme une cabine.

### Modifications

- **Les appels de cabine réutilisent la machinerie d'appel entière.** Les mêmes canaux `v-voice`, les mêmes limites de sonnerie et de durée, la même ligne de journal d'appel sur le téléphone du destinataire. Ce qui n'est délibérément *pas* vérifié côté appelant : l'item téléphone, la batterie et le signal — l'intérêt d'une cabine est justement de fonctionner quand votre propre téléphone ne le fait pas.
- **Un appel marqué comme venant d'une cabine ne touche plus au combiné du joueur.** Aucun téléphone ne s'ouvre, aucun prop n'est attaché, et aucune messagerie vocale n'est proposée en cas de non-réponse, puisqu'aucun téléphone n'est ouvert pour enregistrer. L'état survit à un redémarrage de ressource : un appel de cabine resynchronisé est rendu à la borne plutôt que dessiné sur le combiné.

---

## [1.1.3] - 2026-07-23

### Added (English first)

- **A live FaceTime picture.** Opt in with `Config.FaceTime.videoFeed = true` and a video call carries a real moving picture of the other player, not just the layout. The front camera is raised for the duration of the call, [screenshot-basic](https://github.com/citizenfx/screenshot-basic) grabs a frame a few times a second, and the **page shrinks and crops it to a thumbnail before anything is sent** - only that few-kilobyte frame is relayed, to the one other participant. Off by default, and honestly experimental: `fps`, `width`, `height`, `quality` and `maxFrameKb` are all yours to tune.
- **A guarded relay.** `v-phone:server:faceFrame` accepts a frame only from a player who is in an *active* call flagged as video, rate-limits per source against the configured fps, drops anything over `maxFrameKb`, and forwards it to the other participant alone. Frame state is cleared on disconnect.

### Changed

- **The selfie camera is shared.** The camera app's flip and a video call now go through one code path, so a FaceTime call raises the front camera and lowers it on hang-up without fighting the camera app.
- **The 1.1.2 note that FiveM "cannot stream a live face" is retired.** It cannot stream video the way a browser can - but relayed thumbnails do the job, and that is what this release ships.

---

## [1.1.3] - 2026-07-23

### Ajouts (miroir français)

- **Une image FaceTime en direct.** Activez `Config.FaceTime.videoFeed = true` et un appel vidéo transporte une vraie image animée de l'autre joueur, pas seulement la mise en page. La caméra frontale est levée pendant tout l'appel, [screenshot-basic](https://github.com/citizenfx/screenshot-basic) capture une image plusieurs fois par seconde, et **la page la réduit et la recadre en vignette avant tout envoi** : seule cette image de quelques kilo-octets est relayée, au seul autre participant. Désactivé par défaut, et honnêtement expérimental : `fps`, `width`, `height`, `quality` et `maxFrameKb` sont à régler.
- **Un relais protégé.** `v-phone:server:faceFrame` n'accepte une image que d'un joueur en appel *actif* marqué vidéo, limite le débit par source selon les fps configurés, rejette tout ce qui dépasse `maxFrameKb`, et transmet au seul autre participant. L'état est nettoyé à la déconnexion.

### Modifications

- **La caméra selfie est mutualisée.** Le retournement de l'appareil photo et un appel vidéo passent par le même chemin : un appel FaceTime lève la caméra frontale et la baisse au raccrochage sans entrer en conflit avec l'appareil photo.
- **La note de la 1.1.2 disant que FiveM « ne peut pas diffuser un visage en direct » est retirée.** Il ne peut pas diffuser de la vidéo comme un navigateur - mais des vignettes relayées font le travail, et c'est ce que livre cette version.

---

## [1.1.2] - 2026-07-23

### Added (English first)

- **Media hosting on a CDN.** With `Config.Media` on and [screencapture](https://github.com/itschip/screencapture) installed, the camera's photos and the social apps' video clips are captured in game and uploaded to Fivemanage (or any host, via `provider = 'custom'`). The upload runs on the server, so the API key never reaches a client - set it with `set phone_media_key`. Every file is tracked in `vphone_media` and **auto-deleted after `autoDeleteDays`**, dropped from the host too when `deleteEndpoint` is set.
- **Video clips.** A Video mode in the camera records a real WebM clip, capped at `Config.Media.video.maxSeconds` (1..30), and posts it to Bleeter or Snapmatic. Video posts play inline in the feed.
- **Front camera (selfie).** A flip control puts a game camera in front of the ped, so a photo or a clip is of the player. It is torn down when the camera or the phone closes.
- **FaceTime.** A FaceTime button on a contact starts a real voice call presented as a video call on both phones. FiveM cannot stream a live face, so there is no video feed - the layout is the difference, and it is documented as such.
- **A fivemanage/screencapture dependency row** in the README, with the git link.

### Changed

- **The home indicator is fixed.** It answered to a bare click on a thin pill, which missed when a swipe started a little off it or moved as it landed. It now tracks a pointer across a tall, wide hit area and fires on a quick upward flick or a clean tap, without double-firing.

---

## [1.1.2] - 2026-07-23

### Ajouts (miroir français)

- **Hébergement média sur un CDN.** Avec `Config.Media` activé et [screencapture](https://github.com/itschip/screencapture) installé, les photos de l'appareil photo et les clips vidéo des réseaux sociaux sont capturés en jeu et envoyés vers Fivemanage (ou n'importe quel hôte, via `provider = 'custom'`). L'upload tourne sur le serveur, la clé d'API n'atteint jamais un client - définissez-la avec `set phone_media_key`. Chaque fichier est suivi dans `vphone_media` et **supprimé automatiquement après `autoDeleteDays`**, retiré de l'hôte aussi quand `deleteEndpoint` est défini.
- **Clips vidéo.** Un mode Vidéo dans l'appareil photo enregistre un vrai clip WebM, plafonné à `Config.Media.video.maxSeconds` (1..30), et le publie sur Bleeter ou Snapmatic. Les posts vidéo se lisent dans le fil.
- **Caméra frontale (selfie).** Un bouton place une caméra de jeu devant le ped, pour se photographier ou se filmer. Elle est démontée quand l'appareil photo ou le téléphone se ferme.
- **FaceTime.** Un bouton FaceTime sur un contact démarre un vrai appel vocal présenté comme un appel vidéo sur les deux téléphones. FiveM ne peut pas diffuser un visage en direct : il n'y a pas de flux vidéo, la mise en page fait la différence, et c'est documenté ainsi.
- **Une ligne de dépendance fivemanage/screencapture** dans le README, avec le lien git.

### Modifications

- **La barre d'accueil est corrigée.** Elle ne répondait qu'à un clic sur une pastille fine, qui ratait quand un swipe démarrait un peu à côté ou bougeait à l'arrivée. Elle suit maintenant un pointeur sur une grande zone de détection et se déclenche sur un coup vers le haut ou un tap net, sans double déclenchement.

---

## [1.1.1] - 2026-07-23

### Added (English first)

- **Police forensics.** A warrant terminal at the points in `Config.Police.points`. An officer in a police job, at a terminal, reads a suspect's phone from the number: texts, contacts, calls, social posts and DMs, all in the clear. Every read is re-checked on the server and logged. The terminal uses ox_target / qb-target when present, otherwise a marker and the E key.
- **Cipher, honestly.** Cipher is end-to-end encrypted and the server holds no key, so its content cannot be read by anyone - including the police. The terminal shows the recoverable metadata (who, when, key fingerprints). `Config.Police.cipher.intercept`, off by default, opts into lawful intercept: the phone keeps a server-wrapped copy so the terminal can crack the content, slowly and not always. Left off, Cipher stays a true secret.
- **`/refreshphone`** (and `/refresh-phone`) - a get-out-of-jail command that tears down a stuck phone: the prop, the animation, the NUI focus, the control guard. For when the phone sticks to the hand. The server can trigger the same on a player with `TriggerClientEvent('v-phone:client:forceReset', src)`.
- **A Dependencies section in the README** with the git link of every optional resource: screenshot-basic for the camera, pma-voice for calls, ox_lib, ox_target, and each framework.

### Changed

- Documentation covers the police terminal and the forensic Cipher model in [COMPATIBILITY.md](COMPATIBILITY.md), and the new commands in [API.md](API.md).

---

## [1.1.1] - 2026-07-23

### Ajouts (miroir français)

- **Enquête police.** Un terminal d'analyse aux points de `Config.Police.points`. Un agent d'un métier de police, à un terminal, lit le téléphone d'un suspect à partir du numéro : SMS, contacts, appels, publications et messages privés, tout en clair. Chaque lecture est revérifiée sur le serveur et journalisée. Le terminal utilise ox_target / qb-target si présents, sinon un marqueur et la touche E.
- **Cipher, honnêtement.** Cipher est chiffré de bout en bout et le serveur ne détient aucune clé : son contenu ne peut être lu par personne, police comprise. Le terminal montre les métadonnées récupérables (qui, quand, empreintes de clés). `Config.Police.cipher.intercept`, désactivé par défaut, active l'interception légale : le téléphone garde une copie enveloppée côté serveur pour que le terminal casse le contenu, lentement et pas toujours. Laissé désactivé, Cipher reste un vrai secret.
- **`/refreshphone`** (et `/refresh-phone`) - une commande de secours qui démonte un téléphone bloqué : le prop, l'animation, le focus NUI, le garde des contrôles. Pour quand le téléphone reste collé à la main. Le serveur peut déclencher la même chose sur un joueur avec `TriggerClientEvent('v-phone:client:forceReset', src)`.
- **Une section Dépendances dans le README** avec le lien git de chaque ressource optionnelle : screenshot-basic pour l'appareil photo, pma-voice pour les appels, ox_lib, ox_target, et chaque framework.

### Modifications

- La documentation couvre le terminal police et le modèle Cipher forensique dans [COMPATIBILITY.md](COMPATIBILITY.md), et les nouvelles commandes dans [API.md](API.md).

---

## [1.1.0] - 2026-07-23

### Added (English first)

- **Import / export a character's whole phone** - `ExportPhone(citizenid)` returns a plain table of contacts, notes, app data, preferences and the mailbox; `ImportPhone(citizenid, data, replace)` writes it back. For a character transfer, a backup, or a support restore. The number is not carried: it belongs to the server that minted it.
- **An admin toolkit** - `/phoneadmin info | open | battery | number | message | wipe`, gated by `Config.Admin.ace`, plus a matching set of exports (`AdminReadPhone`, `OpenPhoneFor`, `WipePhone`) so an admin menu of any framework can drive them. `WipePhone` deletes every trace of a character across all twenty seven tables. The qb-core admin menu is detected and pointed at the command.
- **External charging** - `SetCharging(src, on, rate)` lets an electric car, a solar pack or a socket prop charge the phone. It wins over the built-in charger detection while it is on, capped by `Config.ExternalCharging.maxRate`.
- **A lot more config** - `Config.Admin` (permission, which actions staff may take, wipe confirmation, the qb-core menu), `Config.ExternalCharging`, and `Config.MigrateLegacyTables`.

### Changed

- **Table migration is off by default and verifies the schema before it touches anything.** A fresh install never rewrites its database on first boot. When turned on (config or `set phone_migrate auto`), a legacy table is renamed only if its columns match this resource's own - so another script's table that merely shares a name is left completely alone. Verified live: a foreign `social_posts` with different columns survived untouched while a genuine `phone_contacts` migrated.

### Fixed

- **`WipePhone` ran a `citizenid` delete against `vphone_messages`**, which is keyed by from_cid / to_cid and has no such column, so it threw. The conversation tables are cleared by their own keys now. Found by calling the export on a live server.

---

## [1.1.0] - 2026-07-23

### Ajouts (miroir français)

- **Import / export du téléphone entier d'un personnage** - `ExportPhone(citizenid)` renvoie une table simple des contacts, notes, données d'app, préférences et boîte mail ; `ImportPhone(citizenid, data, replace)` la réécrit. Pour un transfert de personnage, une sauvegarde, une restauration. Le numéro n'est pas emporté : il appartient au serveur qui l'a créé.
- **Une boîte à outils admin** - `/phoneadmin info | open | battery | number | message | wipe`, protégée par `Config.Admin.ace`, plus les exports correspondants (`AdminReadPhone`, `OpenPhoneFor`, `WipePhone`) pour qu'un menu admin de n'importe quel framework les pilote. `WipePhone` supprime toute trace d'un personnage sur les vingt-sept tables. Le menu admin qb-core est détecté et pointé sur la commande.
- **Recharge externe** - `SetCharging(src, on, rate)` permet à une voiture électrique, un sac solaire ou une prise de recharger le téléphone. Elle l'emporte sur la détection de borne intégrée tant qu'elle est active, plafonnée par `Config.ExternalCharging.maxRate`.
- **Beaucoup plus de config** - `Config.Admin` (permission, actions permises, confirmation du wipe, menu qb-core), `Config.ExternalCharging`, et `Config.MigrateLegacyTables`.

### Modifications

- **La migration des tables est désactivée par défaut et vérifie le schéma avant de toucher quoi que ce soit.** Une installation neuve ne réécrit jamais sa base au premier démarrage. Une fois activée (config ou `set phone_migrate auto`), une table héritée n'est renommée que si ses colonnes correspondent à celles de cette ressource - la table d'un autre script qui partage simplement un nom est laissée totalement intacte. Vérifié en réel : une `social_posts` étrangère aux colonnes différentes a survécu sans être touchée pendant qu'une vraie `phone_contacts` migrait.

### Correctifs

- **`WipePhone` lançait une suppression par `citizenid` sur `vphone_messages`**, qui est clé par from_cid / to_cid et n'a pas cette colonne : il levait une erreur. Les tables de conversation sont maintenant nettoyées par leurs propres clés. Trouvé en appelant l'export sur un serveur vivant.

---

## [1.0.4] - 2026-07-23

### Added (English first)

- **The phone charges inside a property you have a key to** - detected per housing script and reported up a replicated state bag the server reads. qs-housing (Quasar) via `getCurrentHouse()`, ps-housing, qb-houses, ox_property and loaf_housing each read their own way, and `Config.Compat.hooks.atHome` handles anything else. `Config.Compat.chargeAtProperty = false` turns it off.
- **Chargers and dead zones read straight from the config** - `Config.Chargers` and `Config.DeadZones` are the content now, so charging at a public charger and losing signal in a dead zone work without the map editor this build does not ship.

### Changed

- **qbx_core is reached the way qbx wants.** It ships no shared object, so `GetCoreObject` returns nothing on it - the player, the usable item and the job list came back empty. The bridge now uses qbx's direct exports (`GetPlayer`, `CreateUseableItem`, `GetJobs`) and classic qb-core's shared object, decided in one place so nothing else has to know the difference.
- **Every qb access goes through two helpers** - `Bridge.QBGetPlayer` and `Bridge.QBUsable` - so a future qb variant is one edit, not a dozen.
- **The repository is `v-phone-fivem`** - keeps the `v-phone` name people look for, findable by the framework.

### Fixed

- **A leftover seed call against v-world's editor tables** at boot. There is no editor and no v-world here; the config lists are the content, read straight from `Config`.

---

## [1.0.4] - 2026-07-23

### Ajouts (miroir français)

- **Le téléphone se charge à l'intérieur d'un logement dont vous avez la clé** - détecté par script de logement et remonté via un state bag répliqué que le serveur lit. qs-housing (Quasar) via `getCurrentHouse()`, ps-housing, qb-houses, ox_property et loaf_housing lisent chacun à leur façon, et `Config.Compat.hooks.atHome` gère le reste. `Config.Compat.chargeAtProperty = false` le désactive.
- **Bornes et zones blanches lues directement depuis la config** - `Config.Chargers` et `Config.DeadZones` sont désormais le contenu : recharger à une borne publique et perdre le réseau dans une zone blanche fonctionnent sans l'éditeur de carte que cette version ne livre pas.

### Modifications

- **qbx_core est atteint comme qbx le veut.** Il ne livre aucun objet partagé, donc `GetCoreObject` ne renvoie rien dessus : le joueur, l'objet utilisable et la liste des métiers revenaient vides. Le pont utilise maintenant les exports directs de qbx (`GetPlayer`, `CreateUseableItem`, `GetJobs`) et l'objet partagé du qb-core classique, décidé en un seul endroit pour que rien d'autre n'ait à connaître la différence.
- **Tout accès qb passe par deux helpers** - `Bridge.QBGetPlayer` et `Bridge.QBUsable` - pour qu'une future variante qb soit une modification, pas une douzaine.
- **Le dépôt est `v-phone-fivem`** - il garde le nom `v-phone` que les gens cherchent, trouvable par le framework.

### Correctifs

- **Un appel de seed résiduel vers les tables d'éditeur de v-world** au démarrage. Il n'y a ni éditeur ni v-world ici ; les listes de config sont le contenu, lues directement depuis `Config`.

---

## [1.0.3] - 2026-07-23

### Changed (English first)

- **Every table this resource creates now starts with `vphone_`.** The twenty seven tables were named `phone_`, `social_` and `hush_`, any of which could in principle collide with a table another script on the server owns. They cannot now: the prefix is this resource's and nobody else's.
- **An automatic migration** moves an earlier build's data to the new names at boot, once. It renames a table only when the old name exists, the new name does not, and the old name is one this resource is known to have created, so it can never touch a table that is not ours. A fresh server does nothing; a server with data keeps every message and contact. Verified on a live server: a legacy `phone_contacts` row survived the rename intact.

### Fixed

- **A leftover query against `world_apps`** - the phone tried to seed an app catalogue into a table that belonged to the framework this build no longer runs. It threw once per app at boot. That whole mechanism is gone: `Config.Apps` and `Config.Home` are the catalogue, read fresh every boot, and the one table this resource did not own is no longer touched.

---

## [1.0.3] - 2026-07-23

### Modifications (miroir français)

- **Toute table créée par cette ressource commence désormais par `vphone_`.** Les vingt-sept tables s'appelaient `phone_`, `social_` et `hush_`, dont chacune pouvait en principe entrer en collision avec la table d'un autre script du serveur. Ce n'est plus possible : le préfixe appartient à cette ressource et à personne d'autre.
- **Une migration automatique** déplace au démarrage, une seule fois, les données d'une version antérieure vers les nouveaux noms. Elle ne renomme une table que si l'ancien nom existe, que le nouveau n'existe pas, et que l'ancien nom est bien l'un de ceux que cette ressource crée : elle ne peut donc jamais toucher une table qui n'est pas la sienne. Un serveur neuf ne fait rien ; un serveur avec des données conserve chaque message et chaque contact. Vérifié sur un serveur vivant : une ligne héritée de `phone_contacts` a survécu intacte au renommage.

### Correctifs

- **Une requête résiduelle contre `world_apps`** - le téléphone tentait d'écrire un catalogue d'applications dans une table qui appartenait au framework que cette version ne fait plus tourner. Elle levait une erreur par application au démarrage. Tout ce mécanisme est supprimé : `Config.Apps` et `Config.Home` sont le catalogue, relu à chaque démarrage, et la seule table que cette ressource ne possédait pas n'est plus touchée.

---

## [1.0.2] - 2026-07-23

### Added (English first)

- **A documented integration API** - `server/api.lua` gathers everything another resource is meant to call into one file, and [API.md](API.md) documents all of it in both languages. Fifteen new server exports on top of the seventeen that existed: `IsPhoneOpen`, `GetOnlineNumbers`, `CitizenOfNumber`, `SetNumber`, `SendServiceMessage`, `UnreadCount`, `AddContact`, `RemoveContact`, `GetContacts`, `SetBattery`, `InstallApp`, `UninstallApp`, `NotifyCitizen`, `NotifyAll`, `SendMail`, `GetPhoneInfo`.
- **Three server events** - `v-phone:messageSent`, `v-phone:phoneOpened` and `v-phone:phoneClosed`, all carrying citizen ids so a listener survives a reconnect. There are deliberately not more: an event nobody fires is worse than no event at all.
- **A replicated state bag** - `Player(src).state.phoneOpen`, so another resource can ask whether the phone is up without a round trip.
- **`GetPhoneInfo`** - What the phone decided at boot: version, framework, inventory, number format, the app list. The first question when an integration misbehaves.

### Changed

- **Every screenshot is the same size.** They were ten different shapes between 407x809 and 437x825, so the README tables stepped. All ten are now 420x816 on one canvas, scaled and never stretched.
- **Documentation split by job** - README to decide, [COMPATIBILITY.md](COMPATIBILITY.md) to install, [API.md](API.md) to integrate, [DEVELOPERS.md](DEVELOPERS.md) to write an app.

### Fixed

- **`SendMail` wrote to columns that do not exist** and threw instead of returning. Mail is addressed to an address and needs two rows, the letter and the recipient's box line, which is what it does now. Caught by calling all thirty two exports on a live server rather than by reading them.
- **Two owners for one state bag key** - The client and the server both wrote `phoneOpen` with different replication. The server owns it now.

---

## [1.0.2] - 2026-07-23

### Ajouts (miroir français)

- **Une API d'intégration documentée** - `server/api.lua` rassemble en un fichier tout ce qu'une autre ressource peut appeler, et [API.md](API.md) documente l'ensemble dans les deux langues. Quinze nouveaux exports serveur en plus des dix-sept existants : `IsPhoneOpen`, `GetOnlineNumbers`, `CitizenOfNumber`, `SetNumber`, `SendServiceMessage`, `UnreadCount`, `AddContact`, `RemoveContact`, `GetContacts`, `SetBattery`, `InstallApp`, `UninstallApp`, `NotifyCitizen`, `NotifyAll`, `SendMail`, `GetPhoneInfo`.
- **Trois événements serveur** - `v-phone:messageSent`, `v-phone:phoneOpened` et `v-phone:phoneClosed`, tous porteurs d'identifiants de personnage : une écoute survit à une reconnexion. Il n'y en a volontairement pas plus, un événement que personne n'émet est pire que pas d'événement.
- **Un state bag répliqué** - `Player(src).state.phoneOpen`, pour qu'une autre ressource sache si le téléphone est ouvert sans aller-retour.
- **`GetPhoneInfo`** - Ce que le téléphone a décidé au démarrage : version, framework, inventaire, format de numéro, liste des applications. La première question quand une intégration se comporte mal.

### Modifications

- **Toutes les captures font la même taille.** Elles avaient dix formats différents, de 407x809 à 437x825, et les tableaux du README marchaient en escalier. Les dix sont désormais en 420x816 sur un canevas commun, mises à l'échelle sans jamais être déformées.
- **Documentation séparée par usage** - README pour choisir, [COMPATIBILITY.md](COMPATIBILITY.md) pour installer, [API.md](API.md) pour intégrer, [DEVELOPERS.md](DEVELOPERS.md) pour écrire une application.

### Correctifs

- **`SendMail` écrivait dans des colonnes inexistantes** et levait une erreur au lieu de renvoyer un résultat. Un mail s'adresse à une adresse et demande deux lignes, la lettre et la ligne de boîte du destinataire : c'est ce qu'il fait maintenant. Trouvé en appelant les trente-deux exports sur un serveur vivant, pas en les relisant.
- **Deux propriétaires pour une clé de state bag** - Le client et le serveur écrivaient tous deux `phoneOpen` avec des réplications différentes. Le serveur en est désormais le seul propriétaire.

---

## [1.0.1] - 2026-07-23

### Added (English first)

- **Audio files ship with the phone** - Fourteen WAV files: five ringtones, four alerts and five interface sounds. They are **generated, not sampled**, by `tools/make-sounds.py`, which renders the same melodies with harmonics and a real envelope. Nothing is taken from anywhere, so they are safe to redistribute.
- **Two new tones** - `signal`, a low two note ringtone for a phone that should not sound like a phone, and `note` as an alert.
- **Quasar throughout** - qs-banking (`GetAccountBalance`, statements), qs-housing (`GetPlayerHouses`), qs-advancedgarages (`GetPlayerVehicles`) and the corrected qs-inventory export (`GetItemTotalAmount`, which is not the name the other inventories use).
- **Garage and housing become their own integrations** - `Config.Compat.garage` and `Config.Compat.housing`, each `auto`, a resource name, or `off`.
- **Table names resolve per framework** - `auto` reads `player_vehicles` on qb, `vehicles` on ox and `owned_vehicles` on ESX, rather than shipping one name that is wrong on two servers out of three.
- **COMPATIBILITY.md** - What every app needs, what it reads on each ecosystem, and how to wire your own script in one function. Bilingual.

### Fixed

- **ESX vehicle models** - ESX stores the model inside a JSON blob rather than a column, so the garage app showed nothing readable. It is decoded now.
- **ox licences** - Read from `character_licenses` joined to `ox_licenses` for the label, instead of a qb shaped metadata key that ox does not have.
- **qb licences** - Both spellings, `licences` and `licenses`, are accepted, and the map is turned into the list the app draws.

---

## [1.0.1] - 2026-07-23

### Ajouts (miroir français)

- **Les fichiers audio sont livrés avec le téléphone** - Quatorze fichiers WAV : cinq sonneries, quatre alertes et cinq sons d'interface. Ils sont **générés, pas échantillonnés**, par `tools/make-sounds.py`, qui rend les mêmes mélodies avec des harmoniques et une vraie enveloppe. Rien n'est repris de nulle part, ils sont donc sûrs à redistribuer.
- **Deux nouvelles tonalités** - `signal`, une sonnerie grave à deux notes pour un téléphone qui ne doit pas sonner comme un téléphone, et `note` comme alerte.
- **Quasar partout** - qs-banking (`GetAccountBalance`, relevés), qs-housing (`GetPlayerHouses`), qs-advancedgarages (`GetPlayerVehicles`) et l'export qs-inventory corrigé (`GetItemTotalAmount`, qui n'est pas le nom qu'utilisent les autres inventaires).
- **Garage et logement deviennent leurs propres intégrations** - `Config.Compat.garage` et `Config.Compat.housing`, chacune `auto`, un nom de ressource, ou `off`.
- **Les noms de tables se résolvent par framework** - `auto` lit `player_vehicles` sur qb, `vehicles` sur ox et `owned_vehicles` sur ESX, au lieu de livrer un nom faux sur deux serveurs sur trois.
- **COMPATIBILITY.md** - Ce dont chaque application a besoin, ce qu'elle lit sur chaque écosystème, et comment brancher votre propre script en une fonction. Bilingue.

### Correctifs

- **Modèles de véhicules ESX** - ESX range le modèle dans un blob JSON plutôt que dans une colonne, l'application Garage n'affichait donc rien de lisible. Il est décodé maintenant.
- **Licences ox** - Lues depuis `character_licenses` jointe à `ox_licenses` pour le libellé, au lieu d'une clé de metadata au format qb qu'ox n'a pas.
- **Licences qb** - Les deux orthographes, `licences` et `licenses`, sont acceptées, et la table est transformée en la liste que l'application dessine.

---

## [1.0.0] - 2026-07-23

### Added (English first)

- **Framework agnostic** - The phone detects qb-core, qbx_core, ox_core or es_extended at boot and adapts. With none of them it runs standalone on the licence identifier. `Config.Framework` names one explicitly when the detection is not what you want.
- **One player object** - A bridge turns every framework's idea of a character into the same four things the phone reads: a stable id, a name, a job and a place to keep preferences.
- **Storage the phone owns** - Preferences, layouts, health records and photo lists live in `vphone_kv`, keyed by character. Nothing is written into a framework's metadata column, so a framework update cannot break the phone.
- **Character projection** - The phone keeps `vphone_characters`, refreshed from whichever framework is running, so a dozen queries that need a name or a date of birth do not have to be written in four dialects.
- **Integrations, detected and overridable** - Inventory (ox_inventory, qs-inventory, ps-inventory, qb-inventory, origen_inventory, codem-inventory), banking (Renewed-Banking, qb-banking, okokBanking, qs-banking, esx_banking), voice (pma-voice, saltychat, mumble-voip) and notifications (ox_lib, qb, ESX, chat, custom). Each is `auto` by default, takes an explicit resource name, or `off`.
- **Integration hooks** - `Config.Compat.hooks` points any app at your own script in one function, rather than forking the resource.
- **Numbers meet the framework halfway** - A character who already has a number from qb or ox keeps it, so every script that knows how to reach them still can. A number the phone mints is written back the same way.
- **Settings from server.cfg** - Every key in `Config.Settings` can be overridden with a convar: `set phone_battery false`.
- **The design system ships inside** - The theme is part of the resource, so the phone has no UI dependency.

### Changed

- **oxmysql is the only hard dependency.** Everything else is optional and detected.
- **Apps hide rather than break.** An app whose script is not installed is not offered: not on the home screen, not in the store, not in search.

---

## [1.0.0] - 2026-07-23

### Ajouts (miroir français)

- **Indépendant du framework** - Le téléphone détecte qb-core, qbx_core, ox_core ou es_extended au démarrage et s'y adapte. Sans aucun d'eux il tourne en autonome sur l'identifiant de licence. `Config.Framework` en nomme un explicitement quand la détection ne convient pas.
- **Un seul objet joueur** - Un pont transforme l'idée qu'a chaque framework d'un personnage en les quatre mêmes choses que lit le téléphone : un identifiant stable, un nom, un métier et un endroit où garder les préférences.
- **Un stockage qui appartient au téléphone** - Préférences, dispositions, dossiers de santé et listes de photos vivent dans `vphone_kv`, par personnage. Rien n'est écrit dans la colonne metadata d'un framework, donc une mise à jour de celui-ci ne peut pas casser le téléphone.
- **Projection des personnages** - Le téléphone tient `vphone_characters`, rafraîchie depuis le framework qui tourne, pour qu'une douzaine de requêtes ayant besoin d'un nom ou d'une date de naissance n'aient pas à être écrites en quatre dialectes.
- **Intégrations, détectées et surchargeables** - Inventaire (ox_inventory, qs-inventory, ps-inventory, qb-inventory, origen_inventory, codem-inventory), banque (Renewed-Banking, qb-banking, okokBanking, qs-banking, esx_banking), voix (pma-voice, saltychat, mumble-voip) et notifications (ox_lib, qb, ESX, chat, personnalisé). Chacune est `auto` par défaut, accepte un nom de ressource explicite, ou `off`.
- **Points d'accroche** - `Config.Compat.hooks` branche n'importe quelle application sur votre propre script en une fonction, plutôt qu'en forkant la ressource.
- **Les numéros rejoignent le framework** - Un personnage qui a déjà un numéro venu de qb ou d'ox le conserve, pour que tout script sachant le joindre le puisse encore. Un numéro créé par le téléphone est réécrit de la même façon.
- **Réglages depuis server.cfg** - Chaque clé de `Config.Settings` peut être surchargée par un convar : `set phone_battery false`.
- **Le système de design est embarqué** - Le thème fait partie de la ressource, le téléphone n'a donc aucune dépendance d'interface.

### Modifications

- **oxmysql est la seule dépendance obligatoire.** Tout le reste est optionnel et détecté.
- **Les applications se masquent plutôt que de casser.** Une application dont le script n'est pas installé n'est pas proposée : ni sur l'écran d'accueil, ni dans le magasin, ni dans la recherche.

---
