# Brief et direction artistique

## 1. Brief (questions à poser, une à la fois)

1. À quoi sert la vidéo ? (vendre, présenter une app, expliquer, recruter, annoncer)
2. Pour qui ? (âge, pays, langue, niveau de connaissance du produit)
3. Où sera-t-elle publiée ? (TikTok, Reels, Shorts, YouTube, LinkedIn, site, écran en boutique) → détermine le format.
4. Durée visée ? (15 s, 30 s, 45 à 60 s, plus)
5. Ton ? (fun, rassurant, premium, énergique, sérieux)
6. Que doit faire le spectateur à la fin ? (télécharger, visiter un site, appeler, s'inscrire)
7. Marque visible ou vidéo sans logo (portée par un influenceur) ?
8. Existe-t-il un site, une app, une charte, des vidéos qui plaisent comme référence ?

Résumer le brief en 5 lignes et le faire valider.

## 2. Récupérer la DA réelle (priorité absolue)

Ordre de fiabilité des sources :

1. **Lien du site ou de l'app** : essayer de l'ouvrir (navigateur ou capture automatique). Si c'est bloqué depuis ton environnement, demander des captures (voir `08-ressources-externes.md`).
2. **Captures d'écran** des écrans principaux (accueil, écran clé du produit, paiement, profil).
3. **Export Figma** (PNG des écrans + couleurs et styles de texte).
4. **Charte graphique** PDF, logo en SVG ou PNG transparent.
5. **Code du projet** : variables de couleur (fichier Tailwind, CSS), polices déclarées.

Si rien n'existe : créer une mini-DA (étape 4 ci-dessous) et la faire valider avant tout.

## 3. Extraire le fichier de style (`scene/design.js`)

Relever, puis écrire dans `design.js` :

- **Couleurs par rôle** : fond, surface (cartes, écrans), encre (texte), encre secondaire, accent (une seule couleur forte), accent 2 éventuel pour les graphiques. Relever les valeurs exactes (pipette sur captures avec PIL si besoin), ne jamais les deviner.
- **Polices** : titre, texte, chiffres. Si la police du projet n'est pas libre ou pas fournie, proposer la plus proche du catalogue (`assets/fonts/CATALOGUE.md`) et le dire. Jamais une police générique en titre.
- **Formes** : rayon des angles (carré, doux, très arrondi), ombres (aucune, douce, marquée), bordures.
- **Icônes** : quelle bibliothèque ressemble au projet (trait fin Tabler ou Lucide, Phosphor pour un style plus doux ou rempli). Une seule.
- **Photos et illustrations** : vraies photos, illustrations plates, 3D, aucune.
- **Personnalité du mouvement** : `vif` (app fun, sport, jeunesse), `equilibre` (la plupart des produits), `pose` (finance, luxe, santé).
- **Style de sous-titres** : `carte`, `contour` ou `surligne`.

## 4. Proposer des directions quand il n'y a pas de DA

Montrer, ne pas décrire : 2 ou 3 directions sur une planche (`planche-da/directions.js` puis rendu de `planche-da/index.html`). Chaque direction a un nom, une ambiance en une phrase, une police de titre distinctive, une police de texte, une palette par rôles. Les directions doivent être réellement différentes (pas trois variantes du même bleu). L'utilisateur peut aussi en mixer deux ou donner sa propre palette et ses polices : on les prend telles quelles.

Polices : jamais Montserrat, Poppins, Space Grotesk, Inter, Arial ou Outfit en titre (vues partout). Voir `assets/fonts/CATALOGUE.md`.

## 5. Créer une palette

- Partir du secteur et de la cible, pas d'une tendance.
- Règle 60 / 30 / 10 : 60 % fond neutre, 30 % surfaces et texte, 10 % accent.
- Fond clair légèrement teinté (pas de blanc pur ni de noir pur en fond).
- Une couleur d'accent saturée, utilisée pour les mots clés, les boutons, les chiffres importants.
- Contraste texte/fond suffisant pour les sous-titres (ratio 4,5 au minimum).
- Proposer 2 palettes sous forme de planche (pastilles + exemple d'écran) et laisser choisir.

## 6. Planche de style [VALIDATION]

Avant les écrans clés, rendre une image qui montre : palette, titre et texte dans les polices choisies, une carte, une puce avec icône, un bouton, un exemple de sous-titre avec mot clé. Rien ne s'anime avant le feu vert. Après le « oui », passer `valide: true` dans `scene/design.js` (sinon le filigrane « DA À VALIDER » reste sur chaque image).

## 7. L'UI dans la vidéo

- Les écrans de l'app sont **reconstruits en HTML** d'après les captures, avec les vrais libellés, prix et noms. Chaque élément s'anime alors séparément (bouton qui s'enfonce, liste qui défile, chiffre qui monte).
- Les écrans trop complexes restent en **capture réelle** (`<img>` dans l'écran du téléphone), avec des repères invisibles posés sur les boutons pour placer les touchers.
- Les éléments d'habillage (puces, cartes, bandeaux, boutons) reprennent les formes et couleurs du projet.
- Cadre de téléphone : générique (pas de marque), ou absent si le projet est un site web (fenêtre de navigateur générique, sans logo de navigateur).

## 8. Vérification anti « vidéo IA »

Avant d'envoyer une planche, vérifier :

- pas de dégradés flous, bulles de lumière, glassmorphism, néons si la marque n'en a pas ;
- une seule couleur d'accent, deux polices au maximum ;
- icônes d'une seule bibliothèque et d'un seul style ;
- aucun tiret cadratin ou demi-cadratin dans les textes ;
- aucun texte de remplissage ni faux chiffre ;
- de l'espace autour des éléments, alignements nets.
