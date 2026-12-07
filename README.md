# Vibe Motion Design

Kit pour produire avec Claude des vidéos motion design de niveau pro, sans savoir coder : skill Claude, page d'animation, scripts de calage, rendu et mixage, polices et bruitages libres de droits, guide PDF.

## Contenu

```
skill/vibe-motion-design/        le skill (à ajouter à Claude)
  SKILL.md                       déroulé complet, règles, validations
  references/                    brief et DA, voix ElevenLabs, formats, animation, sons, mode rushs,
                                 rendu, ressources externes, conformité
  scripts/                       align.py, render.mjs, mix.py, sheet.py, icons.mjs, audio_check.py,
                                 openverse.py, rushes.py, splice.py, new_project.sh
  templates/scene/               page d'animation (moteur, style, calage, scènes d'exemple)
  templates/reperes.json         modèle de repères son
  assets/fonts/                  16 familles libres (SIL OFL) + CATALOGUE.md
  assets/sons/                   35 bruitages CC0 triés + sons.json
guide/
  GUIDE.md                       guide de la formation (méthode, prompts, erreurs fréquentes)
  Vibe-Motion-Design-Guide.pdf   version PDF
dist/vibe-motion-design.skill    le skill empaqueté, prêt à importer
```

## Installer le skill

Dans Claude, ouvrir les paramètres des compétences (skills) et importer `dist/vibe-motion-design.skill`. Puis démarrer une conversation : « Utilise le skill Vibe Motion Design, je veux une vidéo... ».

Reconstruire le paquet après une modification : `bash build_skill.sh`.
Reconstruire le PDF : `python3 guide/build_pdf.py` (Chrome et `playwright-core` requis).

## Environnement nécessaire (géré par Claude)

ffmpeg, Node 18 ou plus, Python 3 (numpy, Pillow), Chrome ou Chromium. `scripts/new_project.sh` installe le reste (GSAP, Playwright, bibliothèques d'icônes).

## Licences des ressources tierces

- Polices : SIL Open Font License 1.1 (texte de licence dans chaque dossier).
- Bruitages : CC0 1.0 (Freesound via Openverse), auteurs et liens dans `assets/sons/sons.json`.
- Icônes de l'exemple (`templates/scene/icons.js`) : Tabler Icons, licence MIT.
- GSAP, Playwright et les bibliothèques d'icônes sont installés depuis npm au moment de l'usage, sous leurs propres licences.
