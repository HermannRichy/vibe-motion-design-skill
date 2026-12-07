# Animation, transitions et raccords

## Principe technique

- Une seule page HTML (`scene/index.html`), toutes les animations dans `scene/scenes.js`.
- Tout passe par la timeline GSAP en pause `V.tl` (ou `V.loop(fn)` pour un mouvement continu calculé depuis t). Aucune animation CSS (`transition`, `@keyframes`), aucun `setTimeout`, aucun hasard non fixé : le rendu doit être identique image par image.
- Chaque événement est calé sur la voix : `V.at("mot")` donne l'instant où le mot est prononcé, `V.scene("nom")` le début d'une scène. Une apparition commence 0,05 à 0,1 s avant le mot ; un toucher tombe 0,15 à 0,2 s après le début du mot.
- Durées multipliées par la personnalité du mouvement (`d(x)` dans le template) : vif 0,8, équilibré 1, posé 1,25.

## Les 4 règles d'or

1. **Ease-in-out** : `power2.inOut`, `power3.inOut`, `sine.inOut` pour les déplacements ; `expo.out` ou `power3.out` pour une entrée qui arrive vite et se pose ; `back.out(1.4 à 1.7)` pour les apparitions (puces, boutons, icônes) ; `power3.in` pour une sortie. Jamais `linear` sauf pour un défilement continu.
2. **Flou de mouvement** : animer franchement, le rendu (`--sub 6`) mélange plusieurs sous-images par image. Limite : environ 100 px par image sans flou suffisant ; au-delà, ralentir le mouvement ou rendre le passage avec `--sub 10`.
3. **Raccords** : chaque fin de scène prépare la suivante avec un élément qui survit. Jamais deux scènes séparées par un simple fondu au noir.
4. **Son pile sur l'image** : la liste des repères son (`reperes.json`) se construit depuis les mêmes instants que l'animation.

## Durées de référence (personnalité « équilibré »)

| Mouvement | Durée |
|---|---|
| Apparition de puce, icône, bouton | 0,4 à 0,6 s |
| Titre ligne par ligne | 0,7 à 0,9 s, décalage 0,1 s |
| Entrée de téléphone ou de carte | 1 à 1,4 s |
| Raccord entre scènes | 0,7 à 1,1 s |
| Compteur de chiffre | 1 à 1,5 s |
| Toucher (cercle) | 0,2 s de contraction + 0,4 s d'expansion |

## Raccords éprouvés

- La puce ou la carte de la scène vole en arc et devient l'en-tête de l'écran suivant.
- Un bouton s'ouvre en cercle (`clip-path: circle()`) et devient le fond du plan final.
- Zoom dans un élément (une carte, une photo) qui devient le plan suivant.
- Une ligne de liste grandit et devient un écran entier.
- Le téléphone fait un demi-tour (rotation Y) et montre un autre écran.
- Le téléphone se dédouble puis se rejoint (comparaison avant/après).
- Un élément se pose dans une barre d'adresse ou un champ de recherche.
- Balayage par une forme aux couleurs de la marque (bande, cercle) qui découvre la scène suivante.
- Changement de scène caché par un mouvement rapide flouté (le flou de rendu fait la transition).

## Composants du template

- `.carte` (photo ou contenu, coins arrondis, ombre douce) ; effet Ken Burns : agrandir lentement l'image de 1 à 1,08 sur la durée de la scène.
- `.chip` (puce avec icône `V.icon("nom")`).
- `.phone` + `.ecran` + `.ilot` (téléphone générique), dans un conteneur `.persp` pour la 3D (`rotateX`, `rotateY`).
- `.cta` (bouton d'appel à l'action).
- `.chiffre` (police à chiffres, largeur fixe) pour les compteurs.
- `.grain` (texture discrète, déplacée à chaque image).
- Courbe qui se dessine : SVG `path` avec `stroke-dasharray` et animation de `stroke-dashoffset`.
- Saisie de chat : trois points qui pulsent puis la bulle qui apparaît en back.out.
- Ticket ou reçu qui se déroule : `clip-path: inset()` de haut en bas.

## Sous-titres

Gérés par le moteur à partir de `timing.js` : chaque mot apparaît à son instant (opacité, montée, échelle en back.out), jamais en avance.

- **`dynamique` (par défaut)** : aucun fond, aucun bloc. Le texte arrive expression par expression (`motsParGroupe`, 3 par défaut, coupure sur la ponctuation). Le mot en train d'être dit prend la couleur active (suivi de couleur) et grossit légèrement ; les mots clés restent en couleur d'accent une fois dits. Couleurs pilotables par variables CSS sur `#subs` : `--sub-base`, `--sub-active`, `--sub-key` (à changer sur un fond orange, par exemple `tl.set("#subs", {"--sub-active": "#000"}, t)`).
- `carte`, `contour` (blanc à contour noir en ombres sur 16 directions, jamais `-webkit-text-stroke` avec une police variable), `surligne` : à n'utiliser que si l'utilisateur le demande.

Position et taille des groupes dans `design.js` (`sousTitres`). Les mots clés s'écrivent *ainsi* dans le script.

## Mouvement continu

Rien de figé : grain qui bouge, très léger balancement d'un téléphone posé (rotation de 1 à 2 degrés en `sin(t)`), Ken Burns sur les photos. Toujours calculé depuis t dans `V.loop`, jamais avec une horloge.

## À éviter

- Animations qui démarrent toutes en même temps (décaler de 0,08 à 0,15 s).
- Rebonds exagérés (`back.out` au-delà de 2, `elastic`).
- Rotation 3D trop forte qui déforme le texte.
- Texte qui reste moins de 1,2 s à l'écran.
- Plus de 3 éléments qui bougent en même temps.
