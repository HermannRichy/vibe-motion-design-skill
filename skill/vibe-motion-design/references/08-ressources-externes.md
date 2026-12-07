# Ressources externes : quand Claude ne peut pas y accéder

Depuis l'environnement cloud de Claude, beaucoup de sites sont bloqués (Google Fonts, Fontshare, la plupart des CDN, les sites des clients, les modèles de transcription). Les gestionnaires de paquets (npm, pip) et l'API Openverse fonctionnent en général. Règle : tester une fois ; si c'est bloqué, ne pas chercher de contournement, donner à l'utilisateur le lien, le chemin ou les étapes exactes ci-dessous.

Sur un forfait payant individuel, l'utilisateur peut autoriser des domaines dans claude.ai (navigateur), Paramètres, rubrique « Capabilities ». Sur un forfait Team ou Enterprise, c'est l'administrateur.

## Captures d'écran (à demander dès qu'elles peuvent servir)

Dire précisément lesquelles : écran d'accueil, écran principal du produit, un écran avec des chiffres, le bouton principal, l'écran de paiement ou d'inscription.

- **iPhone** : bouton latéral + volume haut en même temps. Envoyer les images depuis Photos (taille réelle).
- **Android** : bouton marche + volume bas.
- **Site sur ordinateur, format mobile (Chrome)** : clic droit, « Inspecter », icône téléphone/tablette en haut à gauche du panneau, choisir « iPhone 14 Pro Max » (ou équivalent), puis menu à trois points du panneau, « Capture screenshot ». Taille idéale : 430 × 932 avec zoom 3x.
- **Site sur ordinateur, format bureau** : même panneau, menu à trois points, « Capture full size screenshot » pour la page entière.
- **Mac** : Cmd + Maj + 4 pour une zone. **Windows** : Windows + Maj + S.
- Une capture par écran, sans notifications ni barre de batterie faible si possible.

## Polices

- **Google Fonts** : sur https://fonts.google.com, chercher la police, bouton « Get font » puis « Download all », dézipper, envoyer les fichiers `.ttf` (dossier `static`) ou la version variable. Beaucoup sont déjà dans le kit (`assets/fonts/CATALOGUE.md`) ; si elle existe sur npm (`@fontsource/nom`), Claude l'installe lui-même.
- **Fontshare** (Satoshi, Switzer, etc.) : https://www.fontshare.com/fonts/satoshi, « Download family », envoyer `Fonts/WEB/fonts/Satoshi-Variable.woff2` ou `Fonts/TTF/Satoshi-Variable.ttf`.
- **Police de la charte du client** : demander les fichiers au client (ttf, otf, woff2) et confirmer qu'il a le droit de les utiliser en vidéo.

## Transcription (mode B, face caméra)

Les modèles de transcription se téléchargent depuis des sites bloqués. Utiliser ElevenLabs Speech to Text : menu « Speech to Text », importer la vidéo montée, choisir la langue, corriger les noms propres, exporter en SRT (ou JSON), envoyer le fichier.

## Fichiers lourds (rushs)

- Préférer des fichiers de moins de 500 Mo chacun.
- Pour alléger sans perte visible : exporter en 1080p, H.264 (sur iPhone : Réglages, Appareil photo, Formats, « Le plus compatible » avant de filmer ; ou partager la vidéo depuis Photos en choisissant une taille plus petite).
- Si l'application Claude sur ordinateur est reliée à la conversation avec un dossier connecté, mettre les rushs dans ce dossier : Claude les récupère directement.
- Sinon, envoyer les rushs un par un dans la conversation.

## Sons, musique, photos

- Openverse peut bloquer pendant plusieurs heures. Marche à suivre manuelle :
  - Sons : https://freesound.org, compte gratuit, filtre de licence « Creative Commons 0 », bouton « Download ».
  - Musique : Freesound (même filtre) ou la bibliothèque musicale de Pixabay ; vérifier la licence sur la page du morceau.
  - Photos : https://stocksnap.io (CC0) ou https://www.pexels.com ; télécharger en taille originale.
- Toujours renvoyer les fichiers à Claude, qui vérifie la qualité (`audio_check.py`) avant de les utiliser.

## Logo et charte

Demander le logo en SVG (idéal) ou PNG transparent haute définition, et la charte en PDF. Sans logo propre, proposer une vidéo sans logo plutôt qu'un logo flou ou redessiné.
