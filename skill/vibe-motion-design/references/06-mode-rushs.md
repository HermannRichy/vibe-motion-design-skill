# Mode B : vraie vidéo + motion design par-dessus

## 1. Réception et analyse

1. Expliquer comment envoyer les rushs (voir `08-ressources-externes.md`, section fichiers lourds).
2. `python3 scripts/rushes.py probe medias/*` : taille, orientation, cadence (variable ou non), rotation, son, poids.
3. `python3 scripts/rushes.py proxy medias/rush1.mov medias/rush1_cfr.mp4` pour chaque rush : cadence fixe 30 i/s, rotation appliquée. Indispensable pour un calage exact (les téléphones filment souvent en cadence variable).
4. `python3 scripts/sheet.py --video medias/rush1_cfr.mp4 --every 2 --out planches/rush1.jpg` pour voir chaque rush.

## 2. Deux cas

### Face caméra (la personne parle)
On garde sa voix. Il faut le texte exact avec les temps de chaque mot :

1. Demander à l'utilisateur d'ouvrir elevenlabs.io, menu « Speech to Text ».
2. Importer le rush (ou son audio), langue du rush, lancer la transcription.
3. Corriger les mots mal reconnus dans l'éditeur (noms propres, marque).
4. Exporter en SRT (ou JSON si l'option existe) et l'envoyer à Claude.
5. `python3 scripts/align.py --srt transcription.srt --out scene/timing.js` (ou `--stt transcription.json`). Les temps seront ceux du montage final : faire la transcription APRÈS le montage (étape 4), sur la vidéo montée.

Si l'utilisateur ne peut pas transcrire : il donne le texte exact de ce qu'il dit, et `align.py --audio voix_propre.wav --script script.txt` cale le texte sur les silences.

### Images + voix off
Étapes 3 à 5 du mode A (script, création de la voix, voix off), puis montage des images sur la voix.

## 3. Dérushage [VALIDATION]

- `python3 scripts/rushes.py speech medias/rush1_cfr.mp4 > parole.json` : segments de parole.
- Proposer la liste des coupes sous forme de tableau (rush, début, fin, contenu) : meilleures prises, hésitations, silences et ratés retirés, longueur totale.
- Écrire `coupes.json` après validation.

## 4. Montage, cadre, son

- `python3 scripts/rushes.py cut coupes.json sortie/montage.mp4`
- `python3 scripts/rushes.py reframe sortie/montage.mp4 sortie/cadre.mp4 --ratio 9:16 --face` (suivi du visage lissé ; sans `--face` : recadrage centré). Installer OpenCV si besoin : `pip install opencv-python-headless --break-system-packages`.
- `python3 scripts/rushes.py audio sortie/cadre.mp4 sortie/voix_propre.wav` : passe-haut, réduction du bruit, compression douce, volume normalisé.
- Zooms dynamiques : sur les phrases fortes, un léger zoom avant (1 à 1,08) en ease-in-out se fait dans la couche d'habillage ou au montage, jamais un saut brutal.

## 5. Habillage transparent [VALIDATION]

- Même page d'animation, fond invisible : `render.mjs --page scene/index.html --alpha --out sortie/habillage.mov`.
- Pour composer les écrans clés, mettre temporairement une image du rush en fond dans `scenes.js` (ou superposer avec `rushes.py overlay` sur un extrait), puis envoyer la planche.
- Éléments typiques : titre d'accroche, chiffres clés qui apparaissent sur le mot, bandeau nom et fonction, icônes, flèches, cadres qui soulignent un détail, sous-titres mot par mot, écran final.
- Les sous-titres restent dans la zone sûre et ne cachent pas le visage (position adaptée dans `design.js`).

## 6. Composition et son

- `python3 scripts/rushes.py overlay sortie/cadre.mp4 sortie/habillage.mov sortie/video.mp4`
- `reperes.json` : la voix est `sortie/voix_propre.wav` avec `"decalage": 0`, musique en ducking, bruitages sur les apparitions.
- `python3 scripts/mix.py reperes.json --video sortie/video.mp4`
- Contrôles habituels, planche de 20 images, livraison.
