# Sons et musique

La différence avec les vidéos IA ordinaires se joue ici : de vrais sons enregistrés, choisis et calés, jamais les mêmes bruitages que tout le monde, jamais de sons synthétiques.

## Bibliothèque du kit

`assets/sons/` contient des bruitages CC0 (domaine public) déjà triés, décrits dans `sons.json` (catégorie, durée, début audible, instant du pic, auteur, lien). Catégories : clic, pop, whoosh, swipe, montee, impact, notif, piece, declencheur, clavier, papier.

## Placer les sons

- Un son par événement important : apparition d'un élément clé, toucher, raccord, chiffre qui s'arrête, écran final. Pas un son sur chaque mot.
- Le début audible du son tombe sur l'instant de l'événement (`mix.py` lit `debut_son_s`). Pour une montée ou un impact, aligner le pic sur l'événement (`"aligner": "pic"`).
- Couper un son long avec `"duree_max"`.
- Gains de départ : clic 0,3 à 0,4 ; pop 0,25 à 0,35 ; whoosh 0,2 à 0,3 ; montée 0,2 à 0,3 ; notif 0,2 à 0,25 ; impact 0,3. Jamais au-dessus de 1 (le script refuse d'amplifier).
- Varier : ne pas réutiliser le même fichier plus de 3 fois dans une vidéo, alterner les variantes (clic-01, clic-02).

## Chercher d'autres sons

- `python3 scripts/openverse.py sons "mot" --n 8 --dir sons_projet` (CC0 uniquement, crédits dans `credits.json`).
- Puis `python3 scripts/audio_check.py sons_projet/*` : écarter les fichiers « A EVITER » (écrêtage, bruit de fond, trop faibles).
- L'API Openverse se bloque vite (plusieurs heures) : ne pas insister. Donner à l'utilisateur la marche à suivre manuelle (ci-dessous) ou passer par le navigateur si disponible.

## Musique [VALIDATION]

Le kit ne contient pas de musiques : chaque vidéo a la sienne, choisie selon le ton.


1. Proposer 2 ou 3 musiques adaptées au ton, chacune sous forme d'extrait de 12 s (couper avec ffmpeg) envoyé à l'utilisateur.
2. Sources :
   - Openverse / Freesound, catégorie musique, licence CC0 : `openverse.py musique "lofi" --min 30`.
   - Si l'utilisateur cherche lui-même : Freesound filtré sur « Creative Commons 0 », ou la bibliothèque musicale de Pixabay (licence Pixabay, usage commercial sans attribution). Toujours vérifier la licence affichée sur la page du morceau.
3. Dans `reperes.json` : gain 0,15 à 0,25, ducking activé (la musique baisse sous la voix), fondus d'entrée et de sortie. Si le morceau est plus court que la vidéo, `mix.py` le boucle avec un fondu enchaîné.

## Marche à suivre manuelle pour l'utilisateur

1. Aller sur https://freesound.org et créer un compte gratuit.
2. Chercher le son (« whoosh », « soft click », « pop »), puis dans les filtres, licence « Creative Commons 0 ».
3. Écouter, cliquer sur « Download », envoyer les fichiers à Claude (plusieurs à la fois).

## Mixage final

`python3 scripts/mix.py reperes.json --video sortie/video.mp4` : traitement en flottant, fondu de 4 ms sur chaque son, voix décalée (0,6 s par défaut), musique sous la voix, volume final normalisé à -14 LUFS (la norme des réseaux sociaux), limiteur à 0,9, AAC 192k, assemblage sans réencoder l'image.

Contrôle : `audio_check.py sortie/mix.m4a` ne doit signaler aucun écrêtage.
