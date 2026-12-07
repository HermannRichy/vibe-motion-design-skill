# Script, création de la voix et voix off (ElevenLabs)

L'interface d'ElevenLabs évolue : décrire les boutons par leur nom et, si l'utilisateur ne les trouve pas, lui demander une capture de son écran pour le guider.

## 1. Écrire le script

- Une idée par phrase, phrases courtes (8 à 14 mots), rythme parlé.
- Accroche dans les 2 premières secondes (question, chiffre, situation concrète).
- Vocabulaire de la cible ; tutoiement ou vouvoiement selon la marque.
- Fin sur l'appel à l'action et l'adresse du site.
- Aucun tiret cadratin ou demi-cadratin, aucune formule creuse.
- Les chiffres et adresses s'écrivent comme ils se prononcent dans le texte destiné à ElevenLabs : « flashrend point com », « mille deux cents euros ». À l'écran, on les affiche normalement.
- Livrer un tableau :

| # | Voix | À l'écran |
|---|---|---|
| 1 | Ton budget, enfin sous contrôle. | Titre qui monte ligne par ligne, puce « Budget du mois » |

- Puis le fichier `script.txt` pour le calage (une phrase par ligne, `# scene` pour ouvrir une scène, mots clés entre astérisques) :

```
# intro
Ton budget, enfin *sous contrôle*.
# app
Tes dépenses, triées *automatiquement*.
```

Durée : environ 2,5 mots par seconde en français. 45 s ≈ 110 mots.

## 2. Créer la voix (Voice Design) [VALIDATION]

Le but : une voix qui correspond à la cible et au projet, avant de convertir le script.

### Description de la voix (à donner à l'utilisateur)

Modèle :
> [Genre] [origine] d'environ [âge] ans, parle [langue] avec un accent [précis], voix [timbre : chaude, grave, claire, légèrement voilée], ton [souriant, confiant, posé, énergique], débit [naturel, dynamique, lent], diction nette, enregistrement studio propre, sans musique ni écho.

Exemples :
- Femme ouest-africaine d'environ 30 ans, parle français avec un léger accent béninois, voix chaude et souriante, ton confiant et bienveillant, débit naturel, enregistrement studio propre.
- Homme français d'environ 40 ans, accent parisien neutre, voix grave et posée, ton rassurant et premium, débit lent, enregistrement studio propre.
- Jeune femme américaine d'environ 25 ans, anglais américain général, voix claire et pétillante, ton enjoué, débit dynamique, enregistrement studio propre.

### Texte d'essai

2 à 4 phrases (au moins 100 caractères), dans le ton de la vidéo, qui contiennent les mots difficiles du vrai script : nom de la marque, chiffres, adresse du site, mots étrangers. Exemple :
> Salut ! Avec Pocket, ton budget du mois est enfin clair : mille deux cent quarante euros, triés automatiquement. Essaie gratuitement sur pocket point app.

### Étapes pour l'utilisateur

1. Se connecter sur elevenlabs.io.
2. Menu « Voices », puis le bouton de création d'une voix, puis « Voice Design ».
3. Coller la description dans le champ de description de la voix.
4. Coller le texte d'essai dans le champ du texte d'aperçu.
5. Lancer la génération : plusieurs aperçus sont proposés. Les écouter.
6. Si aucun ne convient, dire à Claude ce qui ne va pas (trop jeune, accent trop fort, trop lent) : Claude ajuste la description.
7. Garder le meilleur aperçu et enregistrer la voix avec un nom clair (« Voix Pocket FR »).

## 3. Générer la voix off

### Texte final avec balises (modèle Eleven v3)

Balises d'émotion entre crochets, placées avant la phrase concernée, avec parcimonie (une toutes les 1 à 3 phrases) :
`[warm]`, `[cheerfully]`, `[excited]`, `[curious]`, `[confident]`, `[calm]`, `[whispers]`, `[laughs]`, `[pause]`, `[short pause]`.

```
[warm] Ton budget, enfin sous contrôle. [short pause]
[confident] Tes dépenses, triées automatiquement.
[cheerfully] Essaie gratuitement sur pocket point app.
```

### Étapes pour l'utilisateur

1. Menu « Text to Speech ».
2. Choisir la voix créée.
3. Modèle : Eleven v3 (sinon Multilingual v2, sans balises entre crochets).
4. Réglages : stabilité « Natural » (ou 45 à 50 % sur les anciens modèles), similarité vers 75 %.
5. Coller le texte, générer, écouter. Régénérer une phrase mal dite plutôt que tout le texte si l'outil le permet.
6. Télécharger en MP3 et l'envoyer à Claude.

### Contrôle à la réception

- Écouter logiquement : `align.py` doit trouver autant de blocs de parole cohérents que de phrases. Une phrase calée sur 0 s ou 10 s signale un problème (phrase oubliée, ajout, longue pause).
- Si un mot est mal prononcé (marque, adresse), l'écrire autrement (« pocket point app ») et ne faire régénérer que cette partie.
