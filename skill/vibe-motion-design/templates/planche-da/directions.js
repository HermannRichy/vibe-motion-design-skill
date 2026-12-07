/* Directions de DA proposées à l'utilisateur (2 ou 3). Exemple à remplacer.
 * Chaque direction : une police de titre du catalogue qui se démarque, une police de texte,
 * une palette par rôles (fond, surface, encre, accent, accent-2) choisie pour le projet.
 * Rendu : node scripts/render.mjs --page planche-da/index.html --w 2760 --h 1330 --stills 0 --dir planches
 */
window.PROJET = "Nom du projet";
window.DIRECTIONS = [
  { nom: "A · Afro moderne", ambiance: "Chaleur des pigments ouest-africains, rigueur d'un studio graphique.",
    titre: { famille: '"Bricolage Grotesque Variable"', graisse: 800, largeur: "78%", casse: "none", taille: 150, interlettrage: "-.03em" },
    texte: '"Instrument Sans Variable"', policesLegende: "Bricolage Grotesque étroite + Instrument Sans",
    couleurs: { fond: "#F5EEE2", surface: "#FFFFFF", encre: "#17140F", accent: "#C4472D", "accent-2": "#1C1F4A" },
    extra: [{ nom: "Ocre", hex: "#E3A23A" }] },
  { nom: "B · Éditorial", ambiance: "L'élégance d'un magazine : sérif expressive, vert profond, orange signal.",
    titre: { famille: '"Instrument Serif"', graisse: 400, italiqueAccent: true, casse: "none", taille: 168, interlettrage: "-.02em" },
    texte: '"Instrument Sans Variable"', policesLegende: "Instrument Serif + Instrument Sans",
    couleurs: { fond: "#133A2E", surface: "#EFE9DD", encre: "#EFE9DD", accent: "#FF6A3D", "accent-2": "#8FB8A0" }, extra: [] },
  { nom: "C · Graphique", ambiance: "Énergie d'affiche : capitales larges, noir, orange et cyan.",
    titre: { famille: '"Syne Variable"', graisse: 800, casse: "uppercase", taille: 104, interlettrage: "-.04em" },
    texte: '"Onest Variable"', policesLegende: "Syne ExtraBold + Onest",
    couleurs: { fond: "#0B0B0B", surface: "#1B1B1B", encre: "#F5F5F3", accent: "#FF5B23", "accent-2": "#18CCCD" }, extra: [] },
];
