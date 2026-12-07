/* Fichier de style du projet (rempli a l'etape « direction artistique »).
 * Toutes les valeurs viennent de la DA reelle du projet : site, app, charte, captures.
 * Ne jamais inventer une couleur ou une police qui n'est pas validee par l'utilisateur.
 */
window.DESIGN = {
  nom: "Pocket (exemple fictif)",
  couleurs: {
    fond: "#F4F2EE",      // fond principal
    surface: "#FFFFFF",   // cartes, ecrans
    encre: "#141414",     // texte principal
    "encre-2": "#6B6B6B", // texte secondaire
    accent: "#FF5A1F",    // UNE couleur d'accent, utilisee avec parcimonie
    "accent-2": "#1F3BFF",// optionnelle, pour les graphiques
    ligne: "rgba(20,20,20,.08)",
  },
  polices: {
    titre: '"Space Grotesk Variable", sans-serif',
    texte: '"Manrope Variable", sans-serif',
    chiffres: '"JetBrains Mono Variable", monospace',
  },
  forme: { rayon: 34, rayonPetit: 16, ombre: "0 40px 80px -30px rgba(20,20,20,.28)" },
  icones: { bibliotheque: "tabler", style: "outline", trait: 1.75 },
  // personnalite du mouvement : "vif" (app fun, sport), "pose" (finance, luxe), "equilibre"
  mouvement: "equilibre",
  sousTitres: { style: "carte", position: 0.76 }, // carte | contour | surligne | aucun
};
