"""Pages 18 a 40 : modules 04 a 10."""
from lib import *


def p18():
    return opener(4, "04", "Script<br>et voix", "Un bon script tient en phrases courtes. Une bonne voix colle à la cible. Les deux se valident avant de produire la moindre image.",
                  ["Structurer", "Écrire", "Créer la voix", "Caler"], C, 18)


def p19():
    segs = [("Accroche", 0, 3, O), ("Problème", 3, 10, "#2A2A2A"), ("Solution", 10, 28, C), ("Preuve", 28, 36, "#2A2A2A"), ("Appel à l'action", 36, 42, O)]
    bar = "".join(f'<div style="flex:{b-a};background:{c};color:{"#000" if c in (O,C) else W};border-radius:10px;padding:10px;min-height:74px;display:flex;flex-direction:column;justify-content:space-between"><div class="syne" style="font-weight:700;font-size:11.5px;line-height:1.1">{n}</div><div style="font-size:9.5px;opacity:.8">{a} à {b} s</div></div>' for n, a, b, c in segs)
    rows = [("1", "Ton budget, enfin sous contrôle.", "Titre qui monte ligne par ligne, puce « Budget du mois »"),
            ("2", "Fini les fins de mois à découvert.", "Solde rouge qui clignote puis s'efface"),
            ("3", "Tes dépenses, triées automatiquement.", "Téléphone en 3D, liste qui se remplit"),
            ("4", "Essaie gratuitement sur monapp point com.", "Le bouton s'ouvre en cercle, logo et adresse")]
    tb = "".join(f'<tr><td style="width:24px;color:{O}">{a}</td><td style="color:{W}">{b}</td><td>{c}</td></tr>' for a, b, c in rows)
    inner = f'''{head("Module 04 · Structurer", "Une idée<br>par phrase", "Le script d'une vidéo courte se construit en blocs. L'accroche doit arrêter le pouce dans les trois premières secondes.")}
 <h3>La structure d'une pub de 42 secondes</h3>
 <div style="display:flex;gap:6px">{bar}</div>
 <div class="grid2" style="margin-top:14px">
  <div class="card dk">{ul(["Phrases de 8 à 14 mots, rythme parlé.", "Le vocabulaire de la cible, tutoiement ou vouvoiement selon la marque.", "Les chiffres et l'adresse écrits comme ils se prononcent pour la voix.", "Aucun tiret cadratin, aucune formule creuse."])}</div>
  <div class="card or"><div class="syne" style="font-weight:800;font-size:15px">Accroches qui marchent</div>{ul(["Une question : « Tu sais où part ton argent ? »", "Un chiffre : « 37 % du salaire, envolé. »", "Une situation : « Le 25 du mois, encore à découvert. »"])}</div>
 </div>
 <h3>Le tableau « voix / à l'écran »</h3>
 <div class="card dk" style="padding:10px 14px"><table class="tb"><tr><th>#</th><th>Voix</th><th>À l'écran</th></tr>{tb}</table></div>'''
    return page(inner, 19, "Module 04 · Script et voix")


def p20():
    models = [("Pub d'app", "Accroche, problème, démo de 3 écrans, appel à l'action."), ("Produit", "Détail en gros plan, bénéfice, usage, prix, où acheter."),
              ("Tuto", "Résultat d'abord, puis 3 à 5 étapes numérotées, rappel final."), ("Annonce", "Date ou nouveauté, ce qui change, pour qui, appel à l'action."),
              ("Témoignage", "Situation avant, déclic, résultat chiffré, recommandation."), ("Événement", "Ambiance, programme, intervenants, date et lieu, billetterie.")]
    mc = "".join(f'<div class="card dk" style="padding:15px"><div class="syne" style="font-weight:800;font-size:13.5px">{t}</div><p style="font-size:10.8px;margin-top:5px">{d}</p></div>' for t, d in models)
    data = [(15, 37), (30, 75), (45, 110), (60, 150)]
    bars = "".join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px"><div class="syne" style="font-weight:800;font-size:15px">{w}</div><div style="width:100%;height:{w*1.0}px;background:{O if d==45 else "#2A2A2A"};border-radius:10px 10px 4px 4px"></div><div style="font-size:10.5px;color:{G}">{d} s</div></div>' for d, w in data)
    inner = f'''{head("Module 04 · Écrire", "Six modèles<br>et la bonne longueur", "Chaque type de vidéo a sa structure. Claude part du bon modèle, puis l'adapte au brief.")}
 <div class="grid3" style="margin-top:14px">{mc}</div>
 <div class="grid2" style="margin-top:14px;align-items:stretch">
  <div class="card dk"><div class="syne" style="font-weight:800;font-size:15px">Nombre de mots</div><p style="font-size:10.8px;margin-top:4px;color:{G}">En français, environ 2,5 mots par seconde.</p><div style="display:flex;gap:10px;height:190px;margin-top:12px">{bars}</div></div>
  <div style="display:flex;flex-direction:column;gap:12px">
   {prompt("Écrire le script", "Écris le script pour 45 secondes, phrases courtes, tutoiement, accroche dans les 2 premières secondes, fin sur monapp point com. Donne le tableau voix / à l'écran.", O)}
   {prompt("Retoucher", "Rends la phrase 3 plus percutante et raccourcis la fin de 5 mots.", C)}
   <div class="card cy" style="padding:16px;flex:1"><div class="syne" style="font-weight:800;font-size:14px">Avant / après</div><p style="font-size:11px;margin-top:6px;text-decoration:line-through;opacity:.6">Révolutionnez la gestion de votre budget au quotidien.</p><p style="font-size:12px;margin-top:4px;font-weight:700">Ton budget, enfin sous contrôle.</p></div>
  </div>
 </div>'''
    return page(inner, 20, "Module 04 · Script et voix")


def p21():
    slots = [("Genre", O), ("Origine", C), ("Âge", O), ("Langue et accent", C), ("Timbre", O), ("Ton", C), ("Débit", O), ("Qualité studio", C)]
    chips = "".join(f'<span style="display:inline-block;background:{c};color:#000;border-radius:99px;padding:5px 11px;font-size:10.5px;font-weight:700;margin:0 6px 6px 0">{t}</span>' for t, c in slots)
    profiles = [("Femme ouest-africaine, 30 ans", "Français, léger accent béninois, voix chaude, ton confiant."), ("Homme ouest-africain, 40 ans", "Français, accent ivoirien doux, voix grave, ton posé."),
                ("Jeune femme française, 25 ans", "Accent parisien neutre, voix claire, ton enjoué."), ("Homme français, 45 ans", "Voix grave et feutrée, ton premium, débit lent."),
                ("Femme américaine, 28 ans", "Anglais américain, voix pétillante, débit dynamique."), ("Homme britannique, 35 ans", "Anglais britannique, voix nette, ton expert."),
                ("Femme québécoise, 32 ans", "Français du Québec, voix souriante, ton complice."), ("Homme nigérian, 30 ans", "Anglais nigérian, voix énergique, ton entraînant.")]
    pc = "".join(f'<div class="card dk" style="padding:13px 14px;display:flex;gap:10px">{icon("microphone",18,O if i%2==0 else C)}<div><div class="syne" style="font-weight:700;font-size:11.8px">{t}</div><p style="font-size:10.3px;margin-top:3px">{d}</p></div></div>' for i, (t, d) in enumerate(profiles))
    inner = f'''{head("Module 04 · Créer la voix", "Une voix taillée<br>pour la cible", "Avant de convertir le script, on crée la voix dans ElevenLabs (Voice Design). Claude rédige la description à partir de la cible et du projet.")}
 <div class="card dk" style="margin-top:14px"><div class="tag" style="color:{G}">Les 8 ingrédients d'une description</div><div style="margin-top:12px">{chips}</div>
  <div style="margin-top:10px;background:#0B0B0B;border:1px solid var(--ligne);border-radius:14px;padding:14px;font-size:12px;line-height:1.6">
   <span style="color:{O}">Femme</span> <span style="color:{C}">ouest-africaine</span> d'environ <span style="color:{O}">30 ans</span>, parle <span style="color:{C}">français avec un léger accent béninois</span>, voix <span style="color:{O}">chaude et souriante</span>, ton <span style="color:{C}">confiant et bienveillant</span>, débit <span style="color:{O}">naturel</span>, <span style="color:{C}">enregistrement studio propre, sans musique ni écho</span>.</div></div>
 <h3>Huit profils prêts à adapter</h3>
 <div class="grid2" style="gap:8px">{pc}</div>'''
    return page(inner, 21, "Module 04 · Script et voix")


def p22():
    tags = ["[warm]", "[cheerfully]", "[excited]", "[curious]", "[confident]", "[calm]", "[whispers]", "[laughs]", "[short pause]", "[pause]"]
    tc = "".join(f'<span style="display:inline-block;border:1px solid {C};color:{C};border-radius:99px;padding:4px 10px;font-size:10.5px;font-weight:700;margin:0 6px 6px 0">{t}</span>' for t in tags)
    def slider(label, pos, txt):
        return (f'<div style="margin-top:12px"><div style="display:flex;justify-content:space-between;font-size:10.8px"><b>{label}</b><span style="color:{G}">{txt}</span></div>'
                f'<div style="height:6px;border-radius:9px;background:#2A2A2A;margin-top:7px;position:relative"><div style="width:{pos}%;height:100%;border-radius:9px;background:{O}"></div><i style="position:absolute;left:calc({pos}% - 7px);top:-4px;width:14px;height:14px;border-radius:50%;background:{W}"></i></div></div>')
    inner = f'''{head("Module 04 · ElevenLabs", "Tester, puis<br>générer", "Le texte d'essai contient les mots difficiles du vrai script : nom de marque, chiffres, adresse. On écoute avant de générer la voix off complète.")}
 <div class="grid2" style="margin-top:14px">
  <div><h3 style="margin-top:0">Voice Design</h3>{steps(["Menu « Voices », création d'une voix, « Voice Design ».", "Colle la description de la voix écrite par Claude.", "Colle le texte d'essai (au moins 100 caractères).", "Génère, écoute les aperçus, garde le meilleur et nomme la voix."])}</div>
  <div><h3 style="margin-top:0">Text to Speech</h3>{steps(["Menu « Text to Speech », choisis ta voix.", "Modèle Eleven v3 pour les balises d'émotion.", "Colle le texte final balisé par Claude.", "Génère, écoute, télécharge le MP3 et envoie-le à Claude."], 5)}</div>
 </div>
 <div class="grid2" style="margin-top:14px">
  <div class="card dk"><div class="syne" style="font-weight:800;font-size:14px">Balises d'émotion (Eleven v3)</div><p style="font-size:10.8px;margin-top:4px;color:{G}">Une balise toutes les 1 à 3 phrases, jamais plus.</p><div style="margin-top:10px">{tc}</div>
   <div style="margin-top:8px;background:#0B0B0B;border-radius:12px;padding:12px;font-size:11.2px;line-height:1.6"><span style="color:{C}">[warm]</span> Ton budget, enfin sous contrôle. <span style="color:{C}">[short pause]</span><br><span style="color:{C}">[confident]</span> Tes dépenses, triées automatiquement.</div></div>
  <div class="card dk"><div class="syne" style="font-weight:800;font-size:14px">Réglages de départ</div>{slider("Stabilité", 48, "Natural, ou 45 à 50 %")}{slider("Similarité", 75, "environ 75 %")}{slider("Style", 20, "léger")}
   <div class="card or" style="margin-top:16px;padding:14px"><div class="syne" style="font-weight:800;font-size:12.5px">Mot mal prononcé ?</div><p style="font-size:10.8px;margin-top:3px">Écris-le comme il se dit (« monapp point com ») et régénère seulement la phrase.</p></div></div>
 </div>'''
    return page(inner, 22, "Module 04 · Script et voix")


def p23():
    gaps = ((1.9, 2.4), (4.9, 5.4), (7.4, 8.0))
    wv = wave(110, 7, 640, 64, O, gaps=gaps, dur=8.0)
    X = lambda t: 10 + 620 * t / 8.0
    sil = "".join(f'<div style="position:absolute;left:{X(a)/6.4:.2f}%;width:{(X(b)-X(a))/6.4:.2f}%;top:0;bottom:0;background:repeating-linear-gradient(45deg,#ffffff10 0 4px,transparent 4px 8px);border-left:1px dashed {C};border-right:1px dashed {C}"></div>' for a, b in gaps)
    phr = [("Ton budget, enfin sous contrôle.", 0, 1.9), ("Tes dépenses, triées automatiquement.", 2.4, 4.9), ("Essaie sur monapp point com.", 5.4, 7.4)]
    ph = "".join(f'<div style="position:absolute;left:{X(a)/6.4:.2f}%;width:{(X(b)-X(a))/6.4:.2f}%;top:0;height:30px;background:{C};color:#000;border-radius:8px;font-size:9.5px;font-weight:700;padding:8px 8px;white-space:nowrap;overflow:hidden">{t}</div>' for t, a, b in phr)
    words = ["Ton", "budget,", "enfin", "sous", "contrôle."]
    tot = sum(len(w) + 1 for w in words)
    acc = 0; wd = ""
    for i, w in enumerate(words):
        a = acc / tot * 1.9; acc += len(w) + 1; b = acc / tot * 1.9
        wd += f'<div style="position:absolute;left:{X(a)/6.4:.2f}%;width:{(X(b)-X(a))/6.4-0.4:.2f}%;top:0;height:26px;background:{O if i>=3 else "#2A2A2A"};color:{"#000" if i>=3 else W};border-radius:6px;font-size:9px;font-weight:700;padding:7px 5px;overflow:hidden">{w}</div>'
    inner = f'''{head("Module 04 · Caler", "Le calage<br>automatique", "Dès que tu envoies la voix off, Claude repère les silences, place chaque phrase du script sur sa plage de parole, puis chaque mot. Tout le reste se cale sur ces instants.")}
 <div class="card dk" style="margin-top:16px;padding:20px">
  <div class="tag" style="color:{G}">1. La voix et ses silences</div>
  <div style="position:relative;margin-top:10px">{wv}<div style="position:absolute;inset:0">{sil}</div></div>
  <div class="tag" style="color:{G};margin-top:18px">2. Les phrases du script sur la parole</div>
  <div style="position:relative;height:30px;margin-top:10px">{ph}</div>
  <div class="tag" style="color:{G};margin-top:18px">3. Les mots, au prorata de leur longueur</div>
  <div style="position:relative;height:26px;margin-top:10px">{wd}</div>
  <div style="display:flex;justify-content:space-between;font-size:9.5px;color:{G};margin-top:10px">{"".join(f"<span>{t} s</span>" for t in range(9))}</div>
 </div>
 <div class="grid3" style="margin-top:12px">
  <div class="card or" style="padding:15px"><div class="syne" style="font-weight:800;font-size:13px">Script exact</div><p style="font-size:10.8px;margin-top:4px">Le calage est fiable si la voix lit exactement le script validé.</p></div>
  <div class="card dk" style="padding:15px"><div class="syne" style="font-weight:800;font-size:13px">Mots clés</div><p style="font-size:10.8px;margin-top:4px">Marqués *ainsi* dans le script, ils passent en couleur d'accent.</p></div>
  <div class="card dk" style="padding:15px"><div class="syne" style="font-weight:800;font-size:13px">Signal d'alerte</div><p style="font-size:10.8px;margin-top:4px">Une phrase calée sur 0 seconde : une phrase a été oubliée ou ajoutée.</p></div>
 </div>
 <h3>Ce que Claude obtient</h3>
 <div class="card dk" style="padding:10px 14px"><table class="tb"><tr><th>Phrase</th><th>Début</th><th>Fin</th><th>Mot clé</th></tr>
  <tr><td>Ton budget, enfin sous contrôle.</td><td>0,60 s</td><td>2,50 s</td><td style="color:{O}">sous contrôle</td></tr>
  <tr><td>Tes dépenses, triées automatiquement.</td><td>3,00 s</td><td>5,50 s</td><td style="color:{O}">automatiquement</td></tr>
  <tr><td>Essaie sur monapp point com.</td><td>6,00 s</td><td>8,00 s</td><td style="color:{O}">monapp.com</td></tr></table></div>
 <p style="font-size:10.8px;color:{G};margin-top:8px">La voix démarre 0,6 seconde après le début de la vidéo : le temps que la première image s'installe.</p>'''
    return page(inner, 23, "Module 04 · Script et voix")


def p24():
    return opener(5, "05", "Formats et<br>écrans clés", "Le format se choisit selon la plateforme. Les écrans clés se valident avant l'animation : c'est le storyboard de la vidéo.",
                  ["Ratios", "Zones sûres", "Écrans clés", "Corrections"], O, 24)


def p25():
    fmts = [("9:16", 1080, 1920, "Reels, TikTok, Shorts"), ("4:5", 1080, 1350, "Fil Instagram"), ("1:1", 1080, 1080, "Fil, LinkedIn"), ("16:9", 1920, 1080, "YouTube, site"), ("4:3", 1440, 1080, "Écrans, présentations")]
    sc = 0.075
    shapes = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:8px"><div style="width:{w*sc:.0f}px;height:{h*sc:.0f}px;border-radius:8px;background:{O if r=="9:16" else ("#2A2A2A" if i%2 else "#1B1B1B")};border:1px solid #333;display:flex;align-items:center;justify-content:center"><span class="syne" style="font-weight:800;font-size:15px;color:{"#000" if r=="9:16" else W}">{r}</span></div><div style="font-size:9.5px;color:{G};text-align:center">{w} × {h}<br>{u}</div></div>' for i, (r, w, h, u) in enumerate(fmts))
    safe = (f'<div style="width:190px;height:338px;border-radius:22px;background:#1B1B1B;border:2px solid #333;position:relative;overflow:hidden">'
            f'<div style="position:absolute;left:0;right:0;top:0;height:12%;background:{O}33"></div><div style="position:absolute;left:0;right:0;bottom:0;height:20%;background:{O}33"></div>'
            f'<div style="position:absolute;right:0;top:12%;bottom:20%;width:13%;background:{O}33"></div>'
            f'<div style="position:absolute;left:10%;right:17%;top:56%;background:{W};color:#000;border-radius:8px;font-size:9px;font-weight:800;padding:6px;text-align:center">Sous-titres ici</div>'
            f'<div style="position:absolute;left:10%;top:16%;font-family:Syne;font-weight:800;font-size:15px;line-height:1">Titre<br>ici</div>'
            f'<div style="position:absolute;right:3%;top:40%;display:flex;flex-direction:column;gap:9px">{"".join(icon(n,14,W) for n in ["heart","message-circle","share-3"])}</div></div>')
    inner = f'''{head("Module 05 · Formats", "Le bon cadre,<br>la bonne zone", "Chaque plateforme a son format. Si plusieurs formats sont demandés, la mise en page s'adapte à chacun : on ne se contente pas de recadrer.")}
 <h3>Les formats, à l'échelle</h3>
 <div class="card dk" style="display:flex;justify-content:space-between;align-items:flex-end;padding:22px 26px">{shapes}</div>
 <div class="grid2" style="margin-top:14px;align-items:center">
  <div style="display:flex;justify-content:center">{safe}</div>
  <div><h3 style="margin-top:0">Les zones sûres</h3><p style="font-size:11.5px">L'interface des réseaux couvre le haut (environ 12 %), le bas (environ 20 %) et la droite (environ 13 %) de l'écran vertical. Aucun texte important dans ces zones.</p>
   {ul(["Titres dans le tiers haut, sous la barre du réseau.", "Sous-titres au-dessus de la légende et des boutons.", "Logo et adresse finale bien à l'intérieur.", "Claude vérifie chaque écran clé avec les zones affichées."])}
   <div class="card cy" style="padding:14px;margin-top:10px"><div class="syne" style="font-weight:800;font-size:12.5px">Cadence</div><p style="font-size:10.8px;margin-top:3px">30 images par seconde par défaut, 60 pour des interfaces très fluides.</p></div></div>
 </div>'''
    return page(inner, 25, "Module 05 · Formats et écrans clés")


def p26():
    def kf(i, t, voice, draw):
        return (f'<div><div style="aspect-ratio:9/16;border-radius:10px;background:#0B0B0B;border:1px solid var(--ligne);position:relative;overflow:hidden">{draw}'
                f'<div style="position:absolute;top:5px;left:5px;background:{O};color:#000;font-family:Syne;font-weight:800;font-size:9px;border-radius:6px;padding:2px 5px">{i}</div></div>'
                f'<div style="font-size:9px;font-weight:700;margin-top:5px">{t}</div><div style="font-size:8.5px;color:{G};line-height:1.3">{voice}</div></div>')
    title = lambda s: f'<div style="position:absolute;left:10%;top:28%;font-family:Syne;font-weight:800;font-size:9px;line-height:1">{s}</div>'
    ph = lambda c="#1B1B1B": f'<div style="position:absolute;left:22%;right:22%;top:24%;bottom:18%;border-radius:10px;background:{c};border:2px solid #333"></div>'
    sub = '<div style="position:absolute;left:10%;right:10%;bottom:12%;height:9%;background:#F5F5F3;border-radius:5px"></div>'
    frames = [(f"0,6 s", "« Ton budget… »", title("Ton<br>budget,") + sub), ("1,7 s", "« sous contrôle »", title("Ton<br>budget,") + f'<div style="position:absolute;left:10%;top:52%;background:{W};border-radius:99px;width:50%;height:6%"></div>' + sub),
              ("2,7 s", "raccord", ph() + f'<div style="position:absolute;left:30%;top:30%;background:{W};border-radius:99px;width:40%;height:5%"></div>'), ("3,4 s", "« Tes dépenses »", ph() + sub),
              ("4,4 s", "« triées »", ph() + "".join(f'<div style="position:absolute;left:28%;right:28%;top:{40+k*8}%;height:5%;border-radius:4px;background:#333"></div>' for k in range(3)) + sub),
              ("5,5 s", "toucher", ph() + f'<div style="position:absolute;left:28%;right:28%;bottom:22%;height:6%;border-radius:99px;background:{O}"></div><div style="position:absolute;left:42%;bottom:20%;width:16%;aspect-ratio:1;border-radius:50%;border:2px solid #fff"></div>'),
              ("6,2 s", "raccord cercle", f'<div style="position:absolute;inset:0;background:{O};clip-path:circle(55% at 50% 80%)"></div>'), ("7,3 s", "« monapp.com »", f'<div style="position:absolute;inset:0;background:{O}"></div><div style="position:absolute;left:0;right:0;top:40%;text-align:center;font-family:Syne;font-weight:800;font-size:12px;color:#000">Logo</div><div style="position:absolute;left:26%;right:26%;top:52%;height:6%;border-radius:99px;background:#fff"></div>' + sub)]
    grid = "".join(kf(i + 1, t, v, d) for i, (t, v, d) in enumerate(frames))
    inner = f'''{head("Module 05 · Écrans clés", "Le storyboard<br>avant l'animation", "Claude construit les scènes sur le vrai calage, puis t'envoie 8 à 12 images clés avec le minutage et les raccords. Tu valides ou tu demandes des corrections.")}
 <div class="card dk" style="margin-top:14px;padding:16px"><div style="display:grid;grid-template-columns:repeat(8,1fr);gap:8px">{grid}</div></div>
 <div class="grid2" style="margin-top:14px">
  <div class="card dk"><div class="syne" style="font-weight:800;font-size:14px">Comment lire la planche</div>{ul(["Le numéro et l'instant : où l'on est dans la vidéo.", "Ce que dit la voix à ce moment.", "Les raccords : comment on passe à l'image suivante.", "Les sous-titres et les zones sûres, déjà placés."])}</div>
  <div style="display:flex;flex-direction:column;gap:0">
   {prompt("Corriger un écran", "Écran 4 : le téléphone est trop petit et le montant doit être plus visible. Garde le raccord vers l'écran 5.", O)}
   {prompt("Changer un raccord", "Le passage de l'écran 2 au 3 est trop simple. Propose deux autres raccords.", C)}
   {prompt("Valider", "Les écrans clés sont validés, passe aux sons.", W)}
  </div>
 </div>
 <h3>Une correction, avant / après</h3>
 <div class="grid2">
  <div class="card dk" style="display:flex;gap:16px;align-items:center"><div style="width:96px;flex:none">{kf(4, "avant", "téléphone trop petit", ph().replace("left:22%;right:22%;top:24%;bottom:18%", "left:34%;right:34%;top:36%;bottom:30%") + sub)}</div><p style="font-size:11px">Le téléphone se perd dans le cadre, le montant est illisible sur un écran de téléphone.</p></div>
  <div class="card dk" style="display:flex;gap:16px;align-items:center"><div style="width:96px;flex:none">{kf(4, "après", "montant en grand", ph().replace("left:22%;right:22%;top:24%;bottom:18%", "left:12%;right:12%;top:18%;bottom:14%") + '<div style="position:absolute;left:20%;top:26%;font-family:Syne;font-weight:800;font-size:12px">526 €</div>' + sub)}</div><p style="font-size:11px">Téléphone agrandi, montant en titre : le message se lit en une seconde. Le raccord vers l'écran 5 est conservé.</p></div>
 </div>'''
    return page(inner, 26, "Module 05 · Formats et écrans clés")


def p27():
    return opener(6, "06", "Transitions<br>et raccords", "Le catalogue des raccords éprouvés et des composants du kit, pour que chaque vidéo enchaîne ses plans sans jamais couper sec.",
                  ["Le catalogue", "Les composants", "Les sous-titres", "Les pièges"], C, 27)


def p28():
    def mini(cells):
        return '<div style="display:flex;gap:5px">' + "".join(f'<div style="flex:1;aspect-ratio:9/13;border-radius:7px;background:#0B0B0B;border:1px solid var(--ligne);position:relative;overflow:hidden">{c}</div>' for c in cells) + '</div>'
    sq = lambda x, y, w, h, c=O, r=6, extra="": f'<div style="position:absolute;left:{x}%;top:{y}%;width:{w}%;height:{h}%;background:{c};border-radius:{r}px;{extra}"></div>'
    items = [
        ("Vol en arc", "Un élément quitte sa scène en arc et devient l'en-tête de la suivante.", [sq(15, 60, 40, 10, W, 99), sq(35, 35, 40, 10, W, 99), sq(30, 15, 40, 10, W, 99) + sq(20, 30, 60, 55, "#1B1B1B", 8)]),
        ("Cercle qui s'ouvre", "Un bouton grandit en cercle et devient le fond du plan suivant.", [sq(25, 75, 50, 9, O, 99), f'<div style="position:absolute;inset:0;background:{O};clip-path:circle(30% at 50% 78%)"></div>', f'<div style="position:absolute;inset:0;background:{O}"></div>']),
        ("Zoom dans l'élément", "On entre dans une carte ou une photo qui remplit l'écran.", [sq(30, 35, 40, 30, C, 8), sq(15, 22, 70, 56, C, 10), sq(0, 0, 100, 100, C, 0)]),
        ("Ligne qui grandit", "Une ligne de liste s'étire jusqu'à devenir un écran entier.", ["".join(sq(15, 25 + k * 14, 70, 9, "#333") for k in range(3)) + sq(15, 39, 70, 9, O), sq(10, 30, 80, 30, O), sq(0, 0, 100, 100, O, 0)]),
        ("Demi-tour du téléphone", "Le téléphone pivote et montre un autre écran.", [sq(25, 15, 50, 70, "#1B1B1B", 9, "border:2px solid #444"), sq(42, 15, 16, 70, "#1B1B1B", 5, "border:2px solid #444"), sq(25, 15, 50, 70, C, 9)]),
        ("Dédoublement", "Avant et après côte à côte, puis fusion.", [sq(25, 15, 50, 70, "#1B1B1B", 9, "border:2px solid #444"), sq(6, 15, 42, 70, "#1B1B1B", 8, "border:2px solid #444") + sq(52, 15, 42, 70, O, 8), sq(25, 15, 50, 70, O, 9)]),
        ("Balayage de marque", "Une bande aux couleurs de la marque découvre la scène suivante.", [sq(0, 0, 100, 100, "#1B1B1B", 0), sq(0, 0, 100, 100, "#1B1B1B", 0) + sq(40, -10, 30, 120, O, 0, "transform:rotate(12deg)"), sq(0, 0, 100, 100, C, 0)]),
        ("Mouvement flouté", "Un déplacement rapide flouté cache le changement de scène.", [sq(20, 40, 25, 18, O), f'<div style="position:absolute;left:10%;top:40%;width:80%;height:18%;border-radius:8px;background:linear-gradient(90deg,transparent,{O})"></div>', sq(55, 40, 25, 18, C)])]
    cards = "".join(f'<div class="card dk" style="padding:13px">{mini(c)}<div class="syne" style="font-weight:700;font-size:12px;margin-top:9px">{t}</div><p style="font-size:10.2px;margin-top:3px">{d}</p></div>' for t, d, c in items)
    inner = f'''{head("Module 06 · Catalogue", "Huit raccords<br>éprouvés", "Chaque raccord est montré en trois temps. Tu peux les demander par leur nom à Claude.")}
 <div class="grid4" style="margin-top:14px">{cards}</div>
 <h3>Quel raccord pour quelle situation</h3>
 <div class="card dk" style="padding:10px 14px"><table class="tb"><tr><th>Situation</th><th>Raccord conseillé</th></tr>
  <tr><td>Passer d'un titre à l'app</td><td>Vol en arc, la puce devient l'en-tête</td></tr>
  <tr><td>Aller vers l'écran final</td><td>Cercle qui s'ouvre depuis le bouton</td></tr>
  <tr><td>Montrer un détail</td><td>Zoom dans l'élément</td></tr>
  <tr><td>Comparer avant et après</td><td>Dédoublement du téléphone</td></tr>
  <tr><td>Changer de sujet</td><td>Balayage aux couleurs de la marque</td></tr></table></div>
 {prompt("Demander un raccord", "Entre la scène 2 et la scène 3, utilise un cercle qui s'ouvre depuis le bouton « Commencer ».", O)}'''
    return page(inner, 28, "Module 06 · Transitions et raccords")


def p29():
    comps = [("Carte photo", "Coins arrondis, ombre douce, zoom lent (Ken Burns).", "photo"), ("Puce", "Icône et texte court, apparition en back.out.", "tag"),
             ("Téléphone 3D", "Rotation légère, écran reconstruit de l'app.", "device-mobile"), ("Compteur", "Chiffre qui monte avec une police à chiffres.", "123"),
             ("Courbe dessinée", "Graphique qui se trace de gauche à droite.", "chart-line"), ("Conversation", "Trois points qui pulsent, puis la bulle.", "messages"),
             ("Ticket", "Reçu qui se déroule de haut en bas.", "receipt"), ("Appel à l'action", "Bouton final, adresse du site bien visible.", "click")]
    cc = "".join(f'<div class="card dk" style="padding:13px;display:flex;gap:10px">{icon(ic,20,C)}<div><div class="syne" style="font-weight:700;font-size:12px">{t}</div><p style="font-size:10.2px;margin-top:2px">{d}</p></div></div>' for t, d, ic in comps)
    def subst(style):
        base = "font-weight:800;font-size:17px;line-height:1.15;text-align:center"
        if style == "carte":
            return f'<div style="background:{W};color:#000;border-radius:10px;padding:8px 10px;{base}">Ton budget, enfin <span style="color:{O}">sous contrôle.</span></div>'
        if style == "contour":
            sh = ",".join(f"{2*math.cos(a*math.pi/8):.1f}px {2*math.sin(a*math.pi/8):.1f}px 0 #000" for a in range(16))
            return f'<div style="color:#fff;text-shadow:{sh};{base}">Ton budget, enfin <span style="color:{O}">sous contrôle.</span></div>'
        return f'<div style="color:#000;{base}">Ton budget, enfin <span style="background:{O};padding:0 4px;border-radius:4px">sous contrôle.</span></div>'
    sb = [("Carte", "#2A2A2A", "carte"), ("Contour", "linear-gradient(135deg,#3a5a5b,#7a5a3a)", "contour"), ("Surligné", "#F2EFE8", "surligne")]
    sc = "".join(f'<div><div style="height:120px;border-radius:14px;background:{bg};display:flex;align-items:center;justify-content:center;padding:12px">{subst(s)}</div><div class="syne" style="font-weight:700;font-size:12px;margin-top:8px">{t}</div></div>' for t, bg, s in sb)
    inner = f'''{head("Module 06 · Composants", "Les briques<br>du kit", "Le kit fournit des composants prêts, toujours habillés aux couleurs et aux polices de la DA validée.")}
 <div class="grid2" style="gap:8px;margin-top:14px">{cc}</div>
 <h3>Trois styles de sous-titres</h3>
 <div class="grid3">{sc}</div>
 <div class="grid2" style="margin-top:14px">
  <div class="card or" style="padding:15px"><div class="syne" style="font-weight:800;font-size:13px">Mot par mot</div><p style="font-size:10.8px;margin-top:3px">Chaque mot apparaît quand il est prononcé. Les mots clés prennent la couleur d'accent.</p></div>
  <div class="card dk" style="padding:15px"><div class="syne" style="font-weight:800;font-size:13px">Les pièges</div><p style="font-size:10.8px;margin-top:3px">Plus de 3 éléments qui bougent ensemble, rebonds exagérés, texte qui reste moins de 1,2 s.</p></div>
 </div>'''
    return page(inner, 29, "Module 06 · Transitions et raccords")


def p30():
    return opener(7, "07", "Sound<br>design", "Ce qui trahit le plus vite une vidéo IA, c'est le son : toujours les mêmes bruitages synthétiques. Ici, de vrais sons enregistrés, choisis et calés.",
                  ["Les bruitages", "Les placer", "La musique", "Le mixage"], O, 30)


def p31():
    cats = [("Clic", "click", "0,3 à 0,4", "Toucher, bouton"), ("Pop", "circle-dot", "0,25 à 0,35", "Apparition d'une puce"), ("Whoosh", "wind", "0,2 à 0,3", "Raccord, vol"),
            ("Swipe", "hand-move", "0,2 à 0,25", "Défilement, glissement"), ("Montée", "trending-up", "0,2 à 0,3", "Avant une révélation"), ("Impact", "bolt", "0,3", "Chiffre fort, logo"),
            ("Notif", "bell", "0,2 à 0,25", "Message, validation"), ("Pièce", "coin", "0,25", "Argent, paiement"), ("Déclencheur", "camera", "0,3", "Photo, capture")]
    cc = "".join(f'<div class="card dk" style="padding:12px 13px;display:flex;gap:10px;align-items:center">{icon(ic,20,O if i%2==0 else C)}<div style="flex:1"><div style="display:flex;justify-content:space-between"><span class="syne" style="font-weight:700;font-size:12px">{t}</span><span style="font-size:9.5px;color:{G}">gain {g}</span></div><p style="font-size:10px;margin-top:2px">{u}</p></div></div>' for i, (t, ic, g, u) in enumerate(cats))
    inner = f'''{head("Module 07 · Bruitages", "Un son par<br>événement", "Un bruitage sur chaque événement important, jamais sur chaque mot. Le début audible du son tombe pile sur l'image.")}
 <h3>La bibliothèque du kit : 35 sons réels CC0</h3>
 <div class="grid3" style="gap:8px">{cc}</div>
 <div class="grid2" style="margin-top:14px">
  <div class="card dk"><div class="syne" style="font-weight:800;font-size:14px">Aligner le début ou le pic</div>
   <svg viewBox="0 0 300 110" style="width:100%;margin-top:10px"><line x1="150" x2="150" y1="0" y2="110" stroke="{C}" stroke-dasharray="4 4"/>
    <text x="156" y="12" fill="{C}" font-size="10" font-family="Sat">événement</text>
    <path d="M150 40 L152 22 L156 46 L160 28 L166 44 L174 36 L186 40 L210 40" stroke="{O}" stroke-width="2" fill="none"/><text x="10" y="44" fill="{G}" font-size="10" font-family="Sat">clic : le début</text>
    <path d="M40 90 Q 110 90 145 76 L150 64 L154 84 L170 88 L210 90" stroke="{O}" stroke-width="2" fill="none"/><text x="10" y="104" fill="{G}" font-size="10" font-family="Sat">montée : le pic</text></svg></div>
  <div class="card or"><div class="syne" style="font-weight:800;font-size:14px">Les règles</div>{ul(["Jamais au-dessus du gain 1 : on n'amplifie pas un bruitage.", "Pas plus de 3 fois le même fichier dans une vidéo.", "Alterner les variantes : clic 1, clic 2, clic 3.", "Couper un son trop long plutôt que le laisser traîner."])}</div>
 </div>'''
    return page(inner, 31, "Module 07 · Sound design")


def p32():
    W_ = 640
    voice = wave(100, 9, W_, 50, C, gaps=((2.2, 3.0), (5.6, 6.4)), dur=10)
    tt = lambda i: i * 10 / 104
    mus = "M10 22 " + " ".join(f"L{10+6*i} {22 if (2.2<=tt(i)<=3.0 or 5.6<=tt(i)<=6.4 or tt(i)>9.4 or tt(i)<0.4) else 50}" for i in range(104))
    duck = f'<svg viewBox="0 0 {W_} 70" style="width:100%"><path d="{mus}" stroke="{O}" stroke-width="3" fill="none" stroke-linejoin="round"/><text x="10" y="66" fill="{G}" font-size="10" font-family="Sat">volume de la musique</text></svg>'
    chain = ["Voix", "Musique en boucle", "Bruitages calés", "Ducking", "Limiteur 0,9", "Vidéo finale"]
    ch = "".join(f'<div style="display:flex;align-items:center;gap:6px"><div style="background:{O if i in (3,4) else "#1B1B1B"};color:{"#000" if i in (3,4) else W};border:1px solid {"transparent" if i in (3,4) else "#2A2A2A"};border-radius:12px;padding:10px 12px;font-size:10.5px;font-weight:700;white-space:nowrap">{t}</div>{icon("arrow-right",14,G) if i<len(chain)-1 else ""}</div>' for i, t in enumerate(chain))
    inner = f'''{head("Module 07 · Musique et mixage", "La musique<br>s'efface sous la voix", "Le ducking baisse automatiquement la musique quand la voix parle, et la remonte dans les silences. La voix reste toujours au premier plan.")}
 <div class="card dk" style="margin-top:14px;padding:18px"><div class="tag" style="color:{G}">Voix</div><div style="margin-top:8px">{voice}</div><div class="tag" style="color:{G};margin-top:14px">Musique avec ducking</div><div style="margin-top:6px">{duck}</div></div>
 <h3>La chaîne de mixage</h3>
 <div style="display:flex;flex-wrap:wrap;gap:6px 4px">{ch}</div>
 <div class="grid3" style="margin-top:14px">
  <div class="card or" style="padding:15px"><div class="syne" style="font-weight:800;font-size:13px">Choisir la musique</div><p style="font-size:10.8px;margin-top:3px">Claude propose 2 ou 3 morceaux en extraits de 12 secondes. Tu choisis.</p></div>
  <div class="card dk" style="padding:15px"><div class="syne" style="font-weight:800;font-size:13px">Licence</div><p style="font-size:10.8px;margin-top:3px">CC0 ou licence commerciale vérifiée. Les crédits sont conservés.</p></div>
  <div class="card cy" style="padding:15px"><div class="syne" style="font-weight:800;font-size:13px">Aucun grésillement</div><p style="font-size:10.8px;margin-top:3px">Traitement en haute précision, fondu de 4 ms sur chaque son.</p></div>
 </div>
 <h3>Les extraits proposés</h3>
 <div class="grid3">{"".join(f'<div class="card dk" style="padding:14px"><div style="display:flex;gap:10px;align-items:center"><div style="width:32px;height:32px;border-radius:50%;background:{c};display:flex;align-items:center;justify-content:center">{icon("player-play-filled" if False else "player-play",16,"#000")}</div><div><div class="syne" style="font-weight:700;font-size:12px">{t}</div><div style="font-size:9.5px;color:{G}">12 s · {d}</div></div></div><div style="margin-top:10px">{wave(40, k+11, 300, 26, c)}</div></div>' for k,(t,d,c) in enumerate([("Lofi feutré","calme",C),("Pulsation douce","dynamique",O),("Piano léger","élégant",W)]))}</div>
 {prompt("Musique", "Propose-moi 3 musiques lofi élégantes en extraits de 12 secondes, sans paroles.", C)}'''
    return page(inner, 32, "Module 07 · Sound design")


def p33():
    return opener(8, "08", "Vraie vidéo<br>habillée", "Tes propres images, montées, recadrées et nettoyées, avec le motion design, les sous-titres et les sons posés par-dessus.",
                  ["Bien filmer", "Envoyer", "Dérusher", "Habiller"], C, 33)


def p34():
    light = (f'<svg viewBox="0 0 260 170" style="width:100%"><circle cx="130" cy="95" r="16" fill="{W}"/><rect x="112" y="112" width="36" height="40" rx="10" fill="{W}"/>'
             f'<rect x="120" y="150" width="20" height="10" rx="3" fill="#333"/><circle cx="130" cy="30" r="0"/>'
             f'<g fill="{O}"><path d="M40 60 l26 10 l-10 24z"/></g><text x="22" y="52" fill="{O}" font-size="10" font-family="Sat" font-weight="700">principale</text>'
             f'<g fill="{C}"><path d="M220 60 l-26 10 l10 24z"/></g><text x="196" y="52" fill="{C}" font-size="10" font-family="Sat" font-weight="700">douce</text>'
             f'<rect x="118" y="16" width="24" height="16" rx="4" fill="#555"/><text x="148" y="28" fill="{G}" font-size="10" font-family="Sat">caméra</text>'
             f'<line x1="56" y1="82" x2="114" y2="95" stroke="{O}" stroke-dasharray="3 3"/><line x1="204" y1="82" x2="146" y2="95" stroke="{C}" stroke-dasharray="3 3"/></svg>')
    frame = (f'<div style="aspect-ratio:9/16;width:150px;border-radius:14px;background:#1B1B1B;border:1px solid #333;position:relative;overflow:hidden">'
             + "".join(f'<div style="position:absolute;left:{p}%;top:0;bottom:0;width:1px;background:#ffffff30"></div><div style="position:absolute;top:{p}%;left:0;right:0;height:1px;background:#ffffff30"></div>' for p in (33.3, 66.6))
             + f'<div style="position:absolute;left:30%;top:22%;width:40%;aspect-ratio:1;border-radius:50%;background:{W}"></div><div style="position:absolute;left:18%;top:44%;width:64%;height:60%;border-radius:40% 40% 0 0;background:{W}"></div>'
             f'<div style="position:absolute;left:30%;top:32%;width:6px;height:6px;border-radius:50%;background:{O};margin-left:18px"></div></div>')
    inner = f'''{head("Module 08 · Bien filmer", "De bons rushs,<br>une bonne vidéo", "Claude améliore beaucoup de choses, mais il ne rattrape pas une image floue ou un son lointain. Trois réglages font l'essentiel.")}
 <div class="grid3" style="margin-top:14px">
  <div class="card dk"><div class="syne" style="font-weight:800;font-size:14px">Lumière</div><div style="margin-top:8px">{light}</div><p style="font-size:10.6px">Face à une fenêtre ou une lampe douce, jamais dos à la lumière.</p></div>
  <div class="card dk" style="display:flex;flex-direction:column;align-items:center"><div class="syne" style="font-weight:800;font-size:14px;align-self:flex-start">Cadre</div><div style="margin-top:10px">{frame}</div><p style="font-size:10.6px;margin-top:10px">Les yeux sur la ligne du tiers haut, de l'air au-dessus de la tête.</p></div>
  <div class="card dk"><div class="syne" style="font-weight:800;font-size:14px">Son</div><div style="margin-top:14px;display:flex;flex-direction:column;gap:10px">
    {"".join(f'<div style="display:flex;justify-content:space-between;align-items:center;background:#0B0B0B;border-radius:10px;padding:9px 11px;font-size:10.5px"><span>{t}</span>{icon("check" if ok else "x",16,C if ok else O)}</div>' for t,ok in [("Micro-cravate",True),("Pièce meublée, rideaux",True),("Téléphone à moins d'un mètre",True),("Ventilateur, climatisation",False),("Pièce vide qui résonne",False)])}
   </div></div>
 </div>
 <h3>Avant de filmer</h3>
 <div class="grid2">
  <div class="card cy">{ul(["Téléphone en vertical pour du 9:16, en horizontal pour du 16:9.", "Format « Le plus compatible » sur iPhone (Réglages, Appareil photo, Formats).", "1080p à 30 images par seconde suffit."])}</div>
  <div class="card dk">{ul(["Plusieurs prises de chaque phrase : Claude garde la meilleure.", "Une seconde de silence avant et après chaque prise.", "Des plans de coupe : mains, produit, écran, ambiance."])}</div>
 </div>'''
    return page(inner, 34, "Module 08 · Vraie vidéo habillée")


def p35():
    flow = [("Rushs", "Tu envoies tes vidéos", "upload"), ("Analyse", "Format, cadence, son", "search"), ("Dérushage", "Meilleures prises, silences retirés", "scissors"),
            ("Montage", "Coupes et recadrage au visage", "crop"), ("Son", "Bruit réduit, volume normalisé", "volume"), ("Habillage", "Motion, sous-titres, sons", "sparkles")]
    fc = "".join(f'<div class="card {"or" if i==5 else "dk"}" style="padding:13px">{icon(ic,20,"#000" if i==5 else C)}<div class="syne" style="font-weight:700;font-size:12.5px;margin-top:9px">{i+1}. {t}</div><p style="font-size:10.2px;margin-top:3px">{d}</p>{"<div class=tag style=margin-top:6px;color:" + ("#000" if i==5 else O) + ">validation</div>" if i in (2,5) else ""}</div>' for i, (t, d, ic) in enumerate(flow))
    over = (f'<div style="position:relative;width:170px;aspect-ratio:9/16;border-radius:14px;overflow:hidden;background:linear-gradient(160deg,#3a4a4b,#1a1a1a 60%,#4a3a2a)">'
            f'<div style="position:absolute;left:28%;top:28%;width:44%;aspect-ratio:1;border-radius:50%;background:#ffffff22"></div><div style="position:absolute;left:16%;top:50%;width:68%;height:55%;border-radius:40% 40% 0 0;background:#ffffff1c"></div>'
            f'<div style="position:absolute;left:8%;top:9%;font-family:Syne;font-weight:800;font-size:15px;line-height:1">3 erreurs<br><span style="color:{O}">à éviter</span></div>'
            f'<div style="position:absolute;left:8%;top:38%;background:{C};color:#000;border-radius:99px;font-size:8.5px;font-weight:700;padding:3px 8px">1. Filmer à contre-jour</div>'
            f'<div style="position:absolute;left:8%;right:8%;bottom:20%;background:{W};color:#000;border-radius:8px;font-size:9.5px;font-weight:800;padding:6px;text-align:center">Le premier piège, <span style="color:{O}">la lumière</span></div></div>')
    inner = f'''{head("Module 08 · Le parcours des rushs", "De tes vidéos<br>à la vidéo finale")}
 <div class="grid3" style="gap:8px;margin-top:12px">{fc}</div>
 <div class="grid2" style="margin-top:14px;align-items:center">
  <div style="display:flex;justify-content:center">{over}</div>
  <div><h3 style="margin-top:0">Deux cas</h3>
   <div class="card dk" style="padding:14px"><div class="syne" style="font-weight:800;font-size:13px">Face caméra</div><p style="font-size:10.8px;margin-top:3px">On garde ta voix. Tu fais transcrire la vidéo montée dans ElevenLabs (Speech to Text), tu exportes en SRT et Claude cale les sous-titres dessus.</p></div>
   <div class="card dk" style="padding:14px;margin-top:8px"><div class="syne" style="font-weight:800;font-size:13px">Images + voix off</div><p style="font-size:10.8px;margin-top:3px">Script, création de la voix et voix off comme au module 04, puis les images sont montées sur la voix.</p></div>
   <div class="card cy" style="padding:14px;margin-top:8px"><div class="syne" style="font-weight:800;font-size:13px">Fichiers lourds</div><p style="font-size:10.8px;margin-top:3px">Moins de 500 Mo par fichier, en 1080p. Sinon, dépose-les dans un dossier relié à l'application Claude.</p></div></div>
 </div>'''
    return page(inner, 35, "Module 08 · Vraie vidéo habillée")


def strip(mod, title, color=O):
    return (f'<div style="display:flex;align-items:center;gap:18px;background:{color};color:#000;border-radius:22px;padding:18px 22px;margin-bottom:18px">'
            f'<div class="syne" style="font-weight:800;font-size:54px;letter-spacing:-.05em;line-height:.8">{mod}</div>'
            f'<div><div class="tag" style="opacity:.6">Module</div><div class="syne" style="font-weight:800;font-size:26px;letter-spacing:-.03em;line-height:1">{title}</div></div></div>')


def p36():
    checks = [("Images clés", "Les moments les plus chargés, avant le rendu complet.", "photo-check"), ("Planche finale", "20 images de la vidéo rendue, vérifiées une à une.", "layout-grid"),
              ("Son", "Aucun écrêtage, musique sous la voix, chaque bruitage à sa place.", "volume"), ("Textes", "Aucun tiret cadratin, zones sûres, sous-titres jamais en avance.", "text-caption")]
    cc = "".join(f'<div class="card dk" style="padding:14px;display:flex;gap:11px">{icon(ic,20,O)}<div><div class="syne" style="font-weight:700;font-size:12.5px">{t}</div><p style="font-size:10.6px;margin-top:3px">{d}</p></div></div>' for t, d, ic in checks)
    timeline = "".join(f'<div style="flex:{w};background:{c};border-radius:8px;height:34px;display:flex;align-items:center;justify-content:center;font-size:9.5px;font-weight:700;color:{"#000" if c!="#2A2A2A" else W}">{t}</div>' for t, w, c in [("0 à 8 s", 8, "#2A2A2A"), ("8 à 16 s corrigé", 8, O), ("16 à 40 s", 24, "#2A2A2A")])
    inner = f'''{strip("09", "Rendu et livraison")}
 <p class="lead">Le rendu calcule chaque image avec son flou de mouvement, puis Claude mixe le son et assemble la vidéo. Avant de te livrer, il vérifie tout image par image.</p>
 <h3>Les contrôles avant livraison</h3>
 <div class="grid2" style="gap:8px">{cc}</div>
 <h3>Corriger sans tout refaire</h3>
 <p style="font-size:11.5px">Une correction ne concerne qu'un passage : seul ce passage est recalculé, puis remis à sa place.</p>
 <div class="card dk" style="margin-top:10px;padding:16px"><div style="display:flex;gap:5px">{timeline}</div><div style="font-size:10px;color:{G};margin-top:8px">Seul le passage orange est recalculé. Si la voix change, tout est recalé puis recalculé.</div></div>
 <div class="card dk" style="margin-top:12px;display:grid;grid-template-columns:repeat(4,1fr);gap:12px">
  <div><div class="syne" style="font-size:26px;font-weight:800;color:{O}">30</div><p style="font-size:10.5px">images par seconde</p></div>
  <div><div class="syne" style="font-size:26px;font-weight:800;color:{C}">6</div><p style="font-size:10.5px">sous-images fondues par image</p></div>
  <div><div class="syne" style="font-size:26px;font-weight:800">20</div><p style="font-size:10.5px">images vérifiées sur la planche finale</p></div>
  <div><div class="syne" style="font-size:26px;font-weight:800;color:{O}">MP4</div><p style="font-size:10.5px">H.264 et AAC, prêt à publier</p></div>
 </div>
 <div class="grid2" style="margin-top:12px">
  {prompt("Rendu final", "C'est validé, lance le rendu final et envoie-moi la planche de contrôle avec la vidéo.", O)}
  {prompt("Correction", "À 12 secondes, le chiffre apparaît trop tard. Corrige seulement ce passage.", C)}
 </div>'''
    return page(inner, 36, "Module 09 · Rendu et livraison")


def p37():
    rows = [("TikTok", "9:16", "1080 × 1920", "15 à 60 s"), ("Instagram Reels", "9:16", "1080 × 1920", "15 à 90 s"), ("Fil Instagram, Facebook", "4:5", "1080 × 1350", "15 à 60 s"),
            ("YouTube Shorts", "9:16", "1080 × 1920", "jusqu'à 60 s"), ("YouTube", "16:9", "1920 × 1080", "libre"), ("LinkedIn", "1:1 ou 4:5", "1080 × 1080", "30 à 90 s"), ("Site, présentation", "16:9", "1920 × 1080", "libre")]
    tb = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in rows)
    inner = f'''{head("Module 09 · Export", "Une vidéo,<br>plusieurs plateformes", "La vidéo est livrée en MP4 (H.264 et AAC), prête à publier. Pour chaque plateforme supplémentaire, Claude adapte la mise en page au format.")}
 <div class="card dk" style="margin-top:14px;padding:10px 14px"><table class="tb"><tr><th>Plateforme</th><th>Format</th><th>Taille</th><th>Durée conseillée</th></tr>{tb}</table></div>
 <div class="grid3" style="margin-top:14px">
  <div class="card or" style="padding:15px"><div class="syne" style="font-weight:800;font-size:13px">Les 3 premières secondes</div><p style="font-size:10.8px;margin-top:3px">C'est là que se joue la rétention : l'accroche visuelle et sonore doit être immédiate.</p></div>
  <div class="card dk" style="padding:15px"><div class="syne" style="font-weight:800;font-size:13px">Image de couverture</div><p style="font-size:10.8px;margin-top:3px">Demande à Claude d'extraire l'image la plus forte comme miniature.</p></div>
  <div class="card cy" style="padding:15px"><div class="syne" style="font-weight:800;font-size:13px">Durées indicatives</div><p style="font-size:10.8px;margin-top:3px">Les limites des plateformes changent : vérifie-les au moment de publier.</p></div>
 </div>
 {prompt("Déclinaison", "Fais aussi une version 1:1 pour LinkedIn et une version 16:9 pour YouTube, avec la mise en page adaptée.", O)}'''
    return page(inner, 37, "Module 09 · Rendu et livraison")


def p38():
    ps = [("Démarrer", "Utilise le skill Vibe Motion Design. Je veux une vidéo [format] de [durée] pour [projet], qui [objectif]. Cible : [qui]. Ton : [ton]. À la fin : [action]. Voici [lien, captures, charte].", O),
          ("Direction artistique", "Voici les captures de mon app. Extrais la palette par rôles et les polices, puis montre-moi la planche de style avant d'aller plus loin.", C),
          ("Sans charte", "Je n'ai pas de charte. Propose-moi 2 palettes et 2 associations de polices distinctives, adaptées à [secteur et cible], sur une planche.", O),
          ("Script", "Écris le script pour [durée] secondes, phrases courtes, accroche dans les 2 premières secondes, fin sur [appel à l'action], avec le tableau voix / à l'écran.", C),
          ("Voix", "Prépare la création de voix : [femme ou homme], environ [âge] ans, [origine], accent [précis], ton [ton]. Donne la description, le texte d'essai et les étapes dans ElevenLabs.", O),
          ("Voix à ajuster", "Aucun aperçu ne va : la voix est trop [jeune, lente, aiguë]. Ajuste la description.", C),
          ("Voix off reçue", "Voici la voix off en MP3. Cale les sous-titres et prépare les écrans clés en [format].", O)]
    inner = f'''{strip("10", "Boîte à outils", C)}
 <h2 class="t" style="font-size:32px;margin-top:0">Prompts prêts à l'emploi</h2>
 <p style="font-size:11.5px">Copie, remplace ce qui est entre crochets, envoie.</p>
 {"".join(prompt(t, x, c) for t, x, c in ps)}'''
    return page(inner, 38, "Module 10 · Boîte à outils")


def box(x, c):
    return f'<div style="display:flex;gap:8px;align-items:center;font-size:11px"><i style="width:13px;height:13px;border-radius:4px;border:1.6px solid {c};display:inline-block;flex:none"></i>{x}</div>'


def p39():
    ps = [("Écrans clés", "Écran [n] : [ce qui ne va pas]. Garde le raccord vers l'écran suivant.", O), ("Sons", "Le son du toucher est trop fort et trop aigu, remplace-le par un clic plus doux.", C),
          ("Rushs", "Utilise le skill en mode vraie vidéo. Voici mes rushs face caméra. Propose la liste des coupes avant de monter.", O), ("Livrer", "C'est validé, lance le rendu final et envoie la planche de contrôle.", C)]
    lists = [("Avant de produire", ["Brief résumé et validé", "DA validée : palette, polices, icônes", "Script validé, sans tiret cadratin", "Voix créée et testée"]),
             ("Avant le rendu", ["Écrans clés validés", "Zones sûres respectées", "Musique validée", "Une seule bibliothèque d'icônes"]),
             ("Avant de publier", ["Planche finale vérifiée", "Son sans écrêtage", "Mentions légales si pub", "Crédits des sons conservés"])]
    lc = "".join(f'<div class="card {"or" if i==1 else "dk"}" style="padding:16px"><div class="syne" style="font-weight:800;font-size:13.5px">{t}</div><div style="margin-top:10px;display:flex;flex-direction:column;gap:7px">{"".join(box(x, "#000" if i==1 else W) for x in items)}</div></div>' for i, (t, items) in enumerate(lists))
    inner = f'''{head("Module 10 · Boîte à outils", "Corriger et<br>tout vérifier")}
 {"".join(prompt(t, x, c) for t, x, c in ps)}
 <h3>Les checklists</h3>
 <div class="grid3">{lc}</div>'''
    return page(inner, 39, "Module 10 · Boîte à outils")


def p40():
    comp = [("Publicité d'influence", "Mention « Publicité » ou « Collaboration commerciale » lisible pendant toute la vidéo (France, loi de 2023)."),
            ("Finance, investissement", "Aucune promesse de gain, risques mentionnés, pas de ciblage de personnes fragiles."),
            ("Images retouchées", "Mention « Image retouchée » ou « Image virtuelle » quand c'est requis."),
            ("Droits", "Accord des personnes filmées, sons et musiques sous licence libre ou commerciale.")]
    cc = "".join(f'<div class="card dk" style="padding:14px"><div class="syne" style="font-weight:700;font-size:12.5px">{t}</div><p style="font-size:10.6px;margin-top:3px">{d}</p></div>' for t, d in comp)
    res = [("Sons", "freesound.org, filtre « Creative Commons 0 »"), ("Musique", "Freesound, bibliothèque musicale de Pixabay"), ("Photos", "stocksnap.io, pexels.com"), ("Polices", "Kit inclus, fontshare.com pour Satoshi et Switzer"), ("Voix", "elevenlabs.io : Voice Design, Text to Speech, Speech to Text")]
    rr = "".join(f'<div style="display:grid;grid-template-columns:80px 1fr;gap:10px;padding:8px 0;border-bottom:1px solid #0002"><b class="syne" style="font-size:12px;color:#000">{t}</b><span style="font-size:11px">{d}</span></div>' for t, d in res)
    inner = f'''{head("Module 10 · Conformité et ressources", "Publier en<br>toute sérénité")}
 <div class="grid2" style="gap:8px;margin-top:12px">{cc}</div>
 <p style="font-size:10.5px;color:{G};margin-top:8px">Ce guide ne remplace pas un avis juridique : vérifie les règles de ton pays et de la plateforme.</p>
 <div class="card cy" style="margin-top:14px"><div class="syne" style="font-weight:800;font-size:15px">Où trouver les ressources</div><div style="margin-top:8px">{rr}</div></div>
 <div class="card or" style="margin-top:14px;display:flex;justify-content:space-between;align-items:flex-end;padding:26px">
  <div class="syne" style="font-weight:800;font-size:34px;letter-spacing:-.04em;line-height:.92">À toi de<br>jouer.</div>
  <div style="font-size:11px;text-align:right;max-width:230px">Ouvre une conversation, nomme le skill, et commence par le brief.</div></div>'''
    return page(inner, 40, "Vibe Motion Design")


PAGES_B = [p18, p19, p20, p21, p22, p23, p24, p25, p26, p27, p28, p29, p30, p31, p32, p33, p34, p35, p36, p37, p38, p39, p40]
