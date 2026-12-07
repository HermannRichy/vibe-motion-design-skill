# Format et écrans clés

## Formats

| Ratio | Taille (px) | Usage | Paramètres |
|---|---|---|---|
| 9:16 | 1080 × 1920 | TikTok, Reels, Shorts, Stories | `--w 1080 --h 1920` |
| 4:5 | 1080 × 1350 | Fil Instagram et Facebook | `--w 1080 --h 1350` |
| 1:1 | 1080 × 1080 | Fil, carrousels, LinkedIn | `--w 1080 --h 1080` |
| 16:9 | 1920 × 1080 | YouTube, site, présentation | `--w 1920 --h 1080` |
| 4:3 | 1440 × 1080 | Écrans, présentations, tablettes | `--w 1440 --h 1080` |
| 21:9 | 2520 × 1080 | Bandeau de site, cinéma | `--w 2520 --h 1080` |

La page s'adapte : l'unité `V.px(x)` vaut x pixels sur le côté court de 1080. La classe `portrait`, `paysage` ou `carre` est posée sur la page pour adapter la mise en page (`V.orient`). Si plusieurs formats sont demandés, faire valider le principal, puis adapter la mise en page de chaque format (pas un simple recadrage).

Cadence : 30 images par seconde par défaut (`--fps 30`). 60 pour des interfaces très fluides si demandé, 25 pour la télévision européenne.

## Zones sûres (formats verticaux)

L'interface des réseaux couvre le haut (environ 12 %), le bas (environ 20 %) et la droite (environ 13 %). Aucun texte important ni sous-titre dans ces zones. Vérifier avec `?guides=1` dans l'URL de la page (zones en rose sur les images clés).

## Écrans clés [VALIDATION]

1. Construire les scènes dans `scene/scenes.js` avec le vrai calage (`timing.js`).
2. Choisir 8 à 12 instants : chaque début de scène, le milieu de chaque raccord, chaque mot clé fort, l'écran final.
3. `node scripts/render.mjs --page scene/index.html --stills 0.8,2.9,4.2,... --dir planches`
4. `python3 scripts/sheet.py --dir planches --out planches/ecrans-cles.jpg`
5. Envoyer la planche avec, sous forme de liste : instant, ce que dit la voix, ce qu'on voit, le raccord vers le plan suivant.
6. Attendre le feu vert. Les retours se corrigent sur les images clés (bien plus rapide qu'une vidéo).
