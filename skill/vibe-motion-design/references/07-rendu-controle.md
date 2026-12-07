# Rendu, contrôle et corrections

## Préparer le projet

`bash scripts/new_project.sh /chemin/du/projet` crée `scene/`, `medias/`, `sons/`, `sortie/`, `planches/`, copie le template, les polices et les sons, installe GSAP, Playwright et les bibliothèques d'icônes, vérifie ffmpeg et Chrome.

Si Chrome manque : `npx playwright install chromium` puis indiquer son chemin avec la variable `CHROME_PATH`.

## Aperçus rapides

- Images clés : `node scripts/render.mjs --page scene/index.html --stills 1,2.5,4 --dir planches`
- Vidéo d'aperçu basse définition, sans flou : `--scale 0.5 --sub 1 --out sortie/apercu.mp4`

## Rendu final

```
node scripts/render.mjs --page scene/index.html --out sortie/video.mp4 --w 1080 --h 1920 --sub 6 --jobs 4
```

- Rendu image par image, plusieurs sous-images mélangées par image (flou de mouvement réel).
- Découpé en morceaux rendus en parallèle (`--jobs`, un par cœur de processeur disponible), puis assemblés sans réencodage.
- Chaque morceau est écrit sous un nom temporaire et renommé seulement si ffmpeg termine sans erreur. Un `seek` bloqué plus de 15 s arrête le rendu avec un message clair.
- Compter environ 5 à 10 s de calcul par seconde de vidéo sur une machine à 2 cœurs avec `--sub 6`.

## Contrôles

1. Avant le rendu complet : images aux moments les plus chargés (raccords, plusieurs éléments en mouvement).
2. Après : `python3 scripts/sheet.py --video sortie/final.mp4 --n 20 --out planches/final.jpg`, regarder chaque vignette.
3. Pour un raccord rapide : `sheet.py --times 5.40,5.47,5.53,5.60` (images successives) pour vérifier le flou et l'absence de saut.
4. Son : `python3 scripts/audio_check.py sortie/mix.m4a`.
5. Liste finale : 4 règles d'or, garde-fous anti « vidéo IA », zones sûres, sous-titres jamais en avance, mentions légales.

## Corriger un passage

1. Modifier `scenes.js`.
2. `node scripts/render.mjs --page scene/index.html --out sortie/extrait.mp4 --from 8 --to 16`
3. `python3 scripts/splice.py sortie/video.mp4 sortie/extrait.mp4 8 sortie/video_v2.mp4`
4. Remixer : `python3 scripts/mix.py reperes.json --video sortie/video_v2.mp4`

Si la voix change, recaler (`align.py`) puis tout re-rendre : tous les instants dépendent du calage.
