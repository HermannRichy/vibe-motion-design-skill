/* Fichier de style du projet. AUCUNE valeur par défaut n'est imposée :
 * tout vient de la DA validée par l'utilisateur (site, app, charte, captures, ou planche proposée).
 *
 * Tant que `valide` vaut false, chaque image rendue porte le filigrane « DA À VALIDER ».
 * Ne passer `valide` à true qu'après le « oui » explicite de l'utilisateur sur la planche de style.
 *
 * Polices : choisir dans assets/fonts/CATALOGUE.md une police de titre qui se démarque
 * (jamais Montserrat, Poppins, Space Grotesk, Inter, Arial, Outfit en titre).
 */
window.DESIGN = {
  valide: false,
  nom: "",
  couleurs: {
    fond: "",       // fond principal
    surface: "",    // cartes, écrans
    encre: "",      // texte principal
    "encre-2": "",  // texte secondaire
    accent: "",     // UNE couleur d'accent, utilisée avec parcimonie
    "accent-2": "", // optionnelle (graphiques, contrepoint)
    ligne: "",      // filets, bordures
  },
  polices: {
    titre: "",      // ex. '"Syne Variable", sans-serif'
    texte: "",      // ex. '"Satoshi", sans-serif' (fichier fourni par l'utilisateur) ou '"Instrument Sans Variable"'
    chiffres: "",   // ex. '"JetBrains Mono Variable", monospace'
  },
  forme: { rayon: 28, rayonPetit: 14, ombre: "" },
  icones: { bibliotheque: "", style: "", trait: 1.75 }, // tabler | phosphor | lucide
  mouvement: "",    // vif | equilibre | pose
  sousTitres: { style: "dynamique", position: 0.72, motsParGroupe: 3 }, // dynamique | carte | contour | surligne | aucun
};
