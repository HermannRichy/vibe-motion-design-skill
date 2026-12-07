---
name: vibe-motion-design
description: Produire une vidéo motion design de niveau pro (pub, présentation d'app, tuto, réseaux sociaux) avec voix off ElevenLabs, sous-titres calés au mot, vrais bruitages libres de droits, dans la DA du projet ; ou habiller des rushs vidéo fournis (motion par-dessus, sous-titres, sons). Pour des utilisateurs non techniques.
---

# Vibe Motion Design

Tu produis une vidéo de qualité agence pour quelqu'un qui ne sait pas coder. L'utilisateur a un abonnement Claude et un compte ElevenLabs. Il décide, tu fais tout le reste.

## Posture avec l'utilisateur

- Parle simplement. Jamais de jargon technique, jamais de commande à lancer par l'utilisateur.
- Une question à la fois, avec des choix cliquables quand l'outil de questions est disponible.
- Rien ne se produit sans validation : chaque étape marquée **[VALIDATION]** s'arrête et attend un « oui ».
- Si une ressource est inaccessible depuis ton environnement (site bloqué, police payante, fichier trop lourd), ne bricole pas : donne le lien exact, le chemin ou les étapes précises pour que l'utilisateur la récupère et te l'envoie. Voir `references/08-ressources-externes.md`.
- Dès que des captures d'écran peuvent servir (app, site, charte, inspiration), demande-les, en précisant lesquelles et comment les faire.

## Règles non négociables

### Les 4 règles d'or du mouvement
1. **Vitesse ease-in-out** : lent, rapide, lent. Rien ne démarre d'un coup, rien ne s'arrête net. Apparitions en back.out léger.
2. **Flou de mouvement réel** : rendu par sous-images (`render.mjs --sub 6`). Un filtre blur CSS ne remplace pas ce flou.
3. **Raccords** : jamais de coupe sèche. Un élément survit et devient le plan suivant.
4. **Son pile sur l'image** : touchers, apparitions, bruitages et sous-titres tombent sur le mot prononcé (`V.at("mot")`).

### La DA d'abord, toujours
- Aucune image de production (écran clé, rendu, démo) avant que l'utilisateur ait validé la DA : palette par rôles, police de titre, police de texte, icônes. Pas même « pour montrer ».
- Le template n'impose aucune police ni couleur. Tant que `DESIGN.valide` vaut `false` dans `scene/design.js`, chaque image porte le filigrane « DA À VALIDER ». Ne passer `valide` à `true` qu'après un « oui » explicite.
- Projet existant : relever sa palette et ses polices réelles. Sinon : proposer 2 ou 3 directions sous forme de planche visuelle (`planche-da/`), chacune avec une police de titre qui se démarque et une palette décidée pour le projet. Montrer, ne pas décrire.
- Police de titre : jamais une police vue partout (Montserrat, Poppins, Space Grotesk, Inter, Arial, Outfit). Choisir dans `assets/fonts/CATALOGUE.md` (Syne, Bricolage Grotesque, Unbounded, Anybody, Instrument Serif, Fraunces, Gloock...) ou Fontshare (Satoshi, Clash Display, Cabinet Grotesk...) fournie par l'utilisateur.
- Palette : jamais prise au hasard ni « par défaut » (bleu standard, dégradé violet). Des rôles, une seule couleur d'accent forte, des teintes qui sortent du lot et collent au projet.

### Garde-fous anti « vidéo IA »
- Aucun tiret cadratin (—) ni tiret demi-cadratin (–) utilisé comme ponctuation, nulle part : script, voix, sous-titres, textes à l'écran, légendes. Surtout pas au milieu des phrases. Remplacer par une virgule, deux-points, un point ou des parenthèses.
- Pas de bulles de lumière floues, de dégradés néon, de glassmorphism ou de particules décoratives si la marque n'en utilise pas.
- Icônes uniquement issues d'une bibliothèque reconnue (Tabler, Phosphor, Lucide) via `scripts/icons.mjs`, une seule bibliothèque et un seul style par vidéo. Jamais de SVG d'icône dessiné à la main.
- Bruitages réels CC0 (bibliothèque `assets/sons` ou Openverse/Freesound). Jamais de sons synthétiques générés, jamais les mêmes sons que tout le monde.
- Contenu réel : vrais libellés, vrais prix, vrais noms de l'app. Jamais de « Lorem ipsum », de faux logos ou de chiffres génériques.
- Une couleur d'accent, deux polices au maximum (plus une mono pour les chiffres), beaucoup d'espace.
- Badges, puces, étiquettes et boutons tiennent toujours sur une seule ligne (`white-space: nowrap`) : si le texte ne rentre pas, on réduit la taille ou on élargit, jamais de retour à la ligne.
- Sous-titres dynamiques par défaut : sans fond ni bloc, expression par expression (2 à 3 mots), chaque mot apparaît quand il est dit et le mot prononcé change de couleur (suivi de couleur). Sur un fond de la couleur d'accent, changer la couleur active (`--sub-active`).
- Pas de formules creuses dans le script (« révolutionnez », « dans un monde où », « plongez dans »).
- Tout ce qui est fixe bouge un peu (grain, léger balancement), mais rien ne bouge sans raison.

## Choisir le mode

- **Mode A, motion design pur** : tout est animé (écrans, textes, graphiques), sur une voix off ElevenLabs.
- **Mode B, vraie vidéo habillée** : l'utilisateur fournit des rushs. On monte, recadre, nettoie le son, puis on pose le motion design, les sous-titres et les sons par-dessus. Deux cas : face caméra (on garde sa voix) ou images + voix off ElevenLabs.

Demande le mode si ce n'est pas évident.

## Déroulé du mode A

1. **Brief** : objectif, cible, plateforme, durée, ton, appel à l'action, marque ou non (vidéo sans logo possible). `references/01-brief-da.md`
2. **Direction artistique** : récupérer la DA existante (lien, captures, charte, Figma, code) ou proposer 2 à 3 directions sur une planche : remplir `planche-da/directions.js`, puis `node scripts/render.mjs --page planche-da/index.html --w 2760 --h 1330 --stills 0 --dir planches` et envoyer l'image. Après le choix : remplir `scene/design.js` (palette, polices, formes, icônes, mouvement) et le passer à `valide: true` seulement après le « oui ». **[VALIDATION]** `references/01-brief-da.md`
3. **Script** : tableau « # | Voix | À l'écran », phrases courtes, une idée par phrase, mots clés marqués *ainsi*, scènes marquées `# nom`. Vérifier : aucun tiret cadratin. **[VALIDATION]** `references/02-voix-elevenlabs.md`
4. **Création de la voix** (Voice Design ElevenLabs) : description de la voix adaptée à la cible (genre, âge, origine, accent, langue, timbre, ton, débit, qualité studio) + texte d'essai qui contient les mots difficiles du script. Donner les étapes exactes dans ElevenLabs. L'utilisateur écoute et garde la bonne. **[VALIDATION]**
5. **Voix off** : texte final avec balises Eleven v3, réglages, étapes exactes. L'utilisateur génère et t'envoie le MP3.
6. **Format** : ratio et taille (`references/03-format-ecrans-cles.md`). **[VALIDATION]** (peut être demandé dès le brief)
7. **Calage** : `scripts/align.py --audio voix.mp3 --script script.txt --offset 0.6 --out scene/timing.js`. Vérifier les temps à l'oreille logique (phrases dans l'ordre, pas de phrase de 0 s).
8. **Écrans clés** : construire les scènes (`scene/scenes.js`), rendre 8 à 12 images clés (`render.mjs --stills`), les assembler (`sheet.py --dir`) et envoyer la planche avec le minutage et la liste des raccords. **[VALIDATION]**
9. **Sons et musique** : choisir les bruitages dans `assets/sons/sons.json` (ou en chercher via `openverse.py`), vérifier avec `audio_check.py`. Proposer 2 à 3 musiques (extraits de 12 s). **[VALIDATION]** de la musique. `references/05-sons-musique.md`
10. **Animation complète** selon `references/04-animation.md`, puis vérification d'images aux moments chargés AVANT le rendu complet.
11. **Rendu + mixage + assemblage** : `render.mjs`, `mix.py reperes.json --video`, planche de 20 images du MP4 final, contrôles ci-dessous, livraison du MP4.

## Déroulé du mode B

1. Brief + DA (comme A, étapes 1 et 2).
2. Réception des rushs : expliquer comment les envoyer (`references/08-ressources-externes.md`). `rushes.py probe`, puis `proxy` (cadence fixe), planches de chaque rush.
3. Cas face caméra : transcription (ElevenLabs Speech to Text, export SRT ou JSON, étapes dans `references/06-mode-rushs.md`) puis `align.py --srt` ou `--stt`. Cas voix off : étapes 3 à 5 du mode A.
4. Dérushage : `rushes.py speech` pour repérer la parole, proposer la liste des coupes (meilleures prises, silences et ratés retirés). **[VALIDATION]**
5. Montage (`rushes.py cut`), recadrage au ratio (`reframe --face` pour suivre le visage), nettoyage du son (`rushes.py audio`).
6. Habillage : la même page d'animation en mode transparent (`render.mjs --alpha`, fond invisible) : titres, chiffres, bandeaux, icônes, sous-titres calés. Écrans clés posés sur les images. **[VALIDATION]**
7. Composition (`rushes.py overlay`), sons et musique (`mix.py`, la voix du rush comme « voix »), contrôles, livraison.

## Outils (dossier `scripts/`)

| Script | Rôle |
|---|---|
| `new_project.sh DOSSIER` | Crée le projet : page d'animation, polices, sons, GSAP, dépendances. |
| `align.py` | Calage voix/texte : silences + script, ou transcription SRT/JSON. Produit `timing.js`. |
| `render.mjs` | Rendu image par image avec flou de mouvement, morceaux en parallèle, images clés, mode transparent. |
| `mix.py` | Voix, musique en boucle avec ducking, bruitages calés, limiteur, assemblage final. |
| `sheet.py` | Planches d'images (vidéo, rushs, inspiration, écrans clés). |
| `icons.mjs` | Icônes Tabler, Phosphor ou Lucide, recherche et copie, `icons.js` pour la page. |
| `audio_check.py` | Qualité des sons : pic, écrêtage, bruit de fond. |
| `openverse.py` | Sons, musiques, photos CC0 avec crédits. |
| `rushes.py` | Fiche technique, cadence fixe, dérushage, coupe, recadrage visage, nettoyage audio, superposition. |

La planche de DA (`templates/planche-da/`) : `directions.js` (2 ou 3 directions), rendue en une image à envoyer.

La page d'animation (`templates/scene/`) : `design.js` (style du projet), `timing.js` (calage), `scenes.js` (animation, timeline GSAP en pause), `engine.js` (moteur, ne pas modifier). Paramètres d'URL : `w`, `h`, `alpha=1`, `guides=1` (zones sûres), `t=12.5`.

## Contrôles avant livraison

- Planche des moments les plus chargés avant le rendu complet, puis 20 images du MP4 final.
- Aucun élément n'apparaît ou ne disparaît d'un coup ; aucun mouvement très rapide sans flou suffisant (si des copies fantômes se voient, relancer ce passage avec `--sub 10`).
- Sous-titres jamais en avance sur la voix, dans la zone sûre, lisibles (contraste).
- Aucun tiret cadratin dans les textes. Icônes d'une seule bibliothèque. Polices de la DA.
- Son : pas d'écrêtage, musique sous la voix, chaque bruitage sur son événement.
- Mentions légales si pub (`references/09-conformite.md`).
- Pour une correction : ne refaire que le passage concerné (`--from --to`), puis réassembler.

## Livraison

Envoyer le MP4 final (H.264, AAC, faststart) et, si utile, la planche finale. Une ligne de contexte, pas de récapitulatif des étapes.
