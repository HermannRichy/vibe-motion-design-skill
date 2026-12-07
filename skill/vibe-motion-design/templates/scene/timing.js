/* Exemple. Remplace par scripts/align.py (--out scene/timing.js) a partir de la vraie voix. */
window.TIMING = {
 "duree": 8.6,
 "scenes": [{"nom": "intro", "debut": 0.6}, {"nom": "app", "debut": 3.0}, {"nom": "fin", "debut": 6.0}],
 "phrases": [
  {"texte": "Ton budget, enfin *sous contrôle*.", "scene": "intro", "debut": 0.6, "fin": 2.5, "mots": [
   {"m": "Ton", "cle": false, "debut": 0.6, "fin": 0.82}, {"m": "budget,", "cle": false, "debut": 0.82, "fin": 1.32},
   {"m": "enfin", "cle": false, "debut": 1.32, "fin": 1.7}, {"m": "sous", "cle": true, "debut": 1.7, "fin": 1.98},
   {"m": "contrôle.", "cle": true, "debut": 1.98, "fin": 2.5}]},
  {"texte": "Tes dépenses, triées *automatiquement*.", "scene": "app", "debut": 3.0, "fin": 5.5, "mots": [
   {"m": "Tes", "cle": false, "debut": 3.0, "fin": 3.24}, {"m": "dépenses,", "cle": false, "debut": 3.24, "fin": 3.86},
   {"m": "triées", "cle": false, "debut": 3.86, "fin": 4.32}, {"m": "automatiquement.", "cle": true, "debut": 4.32, "fin": 5.5}]},
  {"texte": "Essaie gratuitement sur *pocket.app*", "scene": "fin", "debut": 6.0, "fin": 8.0, "mots": [
   {"m": "Essaie", "cle": false, "debut": 6.0, "fin": 6.4}, {"m": "gratuitement", "cle": false, "debut": 6.4, "fin": 7.1},
   {"m": "sur", "cle": false, "debut": 7.1, "fin": 7.3}, {"m": "pocket.app", "cle": true, "debut": 7.3, "fin": 8.0}]}
 ]
};
