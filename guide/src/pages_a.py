"""Pages 1 a 17 : couverture, sommaire, introduction, modules 01 a 03."""
from lib import *

MODS = [("01", "Démarrer", "Comptes, skill, deux modes", 4), ("02", "Direction artistique", "Palette, polices, icônes, UI", 7),
        ("03", "Les 4 règles d'or", "Le mouvement qui fait agence", 13), ("04", "Script et voix", "Écrire, créer la voix, caler", 18),
        ("05", "Formats et écrans clés", "Ratios, zones sûres, storyboard", 24), ("06", "Transitions et raccords", "Le catalogue illustré", 27),
        ("07", "Sound design", "Bruitages, musique, mixage", 30), ("08", "Vraie vidéo habillée", "Filmer, dérusher, habiller", 33),
        ("09", "Rendu et livraison", "Contrôle, corrections, export", 36), ("10", "Boîte à outils", "Prompts, checklists, conformité", 38)]


def p01():
    return f'''<section class="page" style="padding-bottom:60px">
 <div style="position:absolute;top:44px;right:58px;display:flex;gap:4px"><i style="width:9px;height:9px;background:{O}"></i><i style="width:9px;height:9px;background:{C}"></i><i style="width:9px;height:9px;background:{W}"></i></div>
 <div class="k">Formation complète · Claude × ElevenLabs</div>
 <h1 style="font-size:100px;font-weight:800;line-height:.86;letter-spacing:-.045em;margin-top:66px">Vibe<br>Motion<br><span style="color:{O}">Design</span></h1>
 <p style="font-size:15.5px;max-width:440px;margin-top:28px;color:#CFCFCB">Créer des vidéos motion design de niveau agence avec Claude, sans écrire une ligne de code.</p>
 <div style="display:flex;gap:14px;margin-top:50px">
  <div class="card or" style="flex:1.4;height:340px;position:relative"><div class="syne" style="font-weight:700;font-size:14px">ease-in-out</div>
   <div style="position:absolute;left:24px;right:24px;bottom:24px">{curve_svg("io", "#000", label=False, axis="#000")}</div></div>
  <div style="flex:1;display:flex;flex-direction:column;gap:14px">
   <div class="card cy" style="flex:1;display:flex;flex-direction:column;justify-content:space-between"><div class="syne" style="font-weight:700;font-size:14px">10 modules</div><div class="syne" style="font-size:62px;font-weight:700;line-height:.8;letter-spacing:-.04em">Aa</div></div>
   <div class="card dk" style="flex:1;display:flex;flex-direction:column;justify-content:space-between"><div class="syne" style="font-weight:700;font-size:14px;color:{O}">Skill + kit</div><div style="font-size:11.5px;color:{G}">Polices, sons, scripts,<br>prompts prêts à l'emploi</div></div>
  </div></div>
 <div class="foot"><span><b style="color:var(--blanc)">Vibe Motion Design</b> · Guide de formation</span><span>Édition 2026</span></div></section>'''


def p02():
    rows = ""
    for n, t, d, pg in MODS:
        rows += (f'<div style="display:grid;grid-template-columns:50px 1fr auto;align-items:center;gap:14px;background:var(--carte);border:1px solid var(--ligne);border-radius:16px;padding:13px 20px">'
                 f'<div class="syne" style="font-weight:800;font-size:21px;color:{O}">{n}</div><div><div class="syne" style="font-weight:700;font-size:16px">{t}</div>'
                 f'<div style="font-size:11px;color:{G};margin-top:2px">{d}</div></div><div style="font-size:11.5px;font-weight:700">p. {pg:02d}</div></div>')
    inner = f'''{head("Sommaire", "Le parcours")}
 <div style="display:flex;flex-direction:column;gap:7px;margin-top:22px">{rows}</div>'''
    return page(inner, 2, "Vibe Motion Design")


def p03():
    flow = [("Brief", "message-circle"), ("DA", "palette"), ("Script", "file-text"), ("Voix", "microphone"), ("Format", "aspect-ratio"),
            ("Écrans clés", "layout-board"), ("Sons", "music"), ("Animation", "wave-sine"), ("Rendu", "movie"), ("Livraison", "send")]
    cells = ""
    for i, (t, ic) in enumerate(flow):
        val = i in (1, 2, 3, 5, 6)
        bg = O if i == 1 else ("var(--carte)")
        cells += (f'<div style="background:{bg};{"" if i==1 else "border:1px solid var(--ligne);"}border-radius:16px;padding:14px 12px;position:relative;color:{"#000" if i==1 else W}">'
                  f'{icon(ic, 20, "#000" if i==1 else C)}<div class="syne" style="font-weight:700;font-size:12.5px;margin-top:12px">{i+1}. {t}</div>'
                  f'{"<div class=tag style=margin-top:6px;color:" + ("#000" if i==1 else O) + ">validation</div>" if val else ""}</div>')
    inner = f'''{head("Introduction", "Ce que tu vas<br>savoir faire", "Des vidéos qui ne ressemblent pas à des vidéos IA : dans la DA du projet, avec une voix qui colle à la cible, des sous-titres calés au mot près, de vrais bruitages et des transitions fluides. Tu décides, Claude fabrique.")}
 <h3>La méthode en 10 étapes</h3>
 <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:8px">{cells}</div>
 <p style="margin-top:12px;font-size:11.5px;color:{G}">Les étapes marquées « validation » s'arrêtent et attendent ton accord. C'est ce qui évite de tout refaire.</p>
 <div class="grid2" style="margin-top:22px">
  <div class="card dk"><div class="tag" style="color:{O}">Mode A</div><div class="syne" style="font-weight:800;font-size:22px;margin-top:8px;letter-spacing:-.02em">Motion design pur</div>
   <p style="margin-top:8px">Tout est animé : écrans de l'app, textes, chiffres, graphiques, sur une voix off ElevenLabs.</p>
   <div style="display:flex;gap:6px;margin-top:14px">{"".join(f'<div style="flex:1;height:54px;border-radius:10px;background:{c}"></div>' for c in [O, "#1B1B1B", C, "#1B1B1B"])}</div></div>
  <div class="card cy"><div class="tag">Mode B</div><div class="syne" style="font-weight:800;font-size:22px;margin-top:8px;letter-spacing:-.02em">Vraie vidéo habillée</div>
   <p style="margin-top:8px">Tu envoies tes rushs. Claude monte, recadre, nettoie le son et pose le motion design et les sous-titres par-dessus.</p>
   <div style="display:flex;gap:6px;margin-top:14px">{"".join(f'<div style="flex:1;height:54px;border-radius:10px;background:#0B0B0B;position:relative"><div style="position:absolute;left:6px;right:6px;bottom:6px;height:10px;border-radius:4px;background:{W}"></div></div>' for _ in range(4))}</div></div>
 </div>
 <div class="card dk" style="margin-top:12px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px">
  <div><div class="syne" style="font-size:30px;font-weight:800;color:{O}">0</div><p style="font-size:11.5px">ligne de code à écrire</p></div>
  <div><div class="syne" style="font-size:30px;font-weight:800;color:{C}">4</div><p style="font-size:11.5px">règles d'or appliquées à chaque image</p></div>
  <div><div class="syne" style="font-size:30px;font-weight:800">35</div><p style="font-size:11.5px">bruitages réels libres de droits inclus</p></div>
 </div>'''
    return page(inner, 3, "Introduction")


def p04():
    return opener(1, "01", "Démarrer", "Les comptes, l'installation du skill et la façon de lancer un projet. Une demi-heure suffit pour être prêt.",
                  ["Ce qu'il te faut", "Installer le skill", "Ta première demande", "Les deux modes"], C, 4)


def p05():
    acc = [("Claude", "Un abonnement payant, avec les compétences (skills) activées dans les paramètres.", "sparkles", O),
           ("ElevenLabs", "Un compte avec un forfait payant : l'usage commercial des voix l'exige.", "microphone", C),
           ("Ton matériel", "Lien du site ou de l'app, captures d'écran, logo, charte si elle existe.", "folder", W)]
    cards = "".join(f'<div class="card dk">{icon(ic, 26, c)}<div class="syne" style="font-weight:800;font-size:17px;margin-top:14px">{t}</div><p style="margin-top:6px;font-size:11.6px">{d}</p></div>' for t, d, ic, c in acc)
    inner = f'''{head("Module 01 · Préparer", "Ce qu'il te faut")}
 <div class="grid3" style="margin-top:8px">{cards}</div>
 <h3>Installer le skill</h3>
 <div class="grid2">
  <div>{steps(["Récupère le fichier <b>vibe-motion-design.skill</b> fourni avec la formation.",
                "Dans Claude, ouvre les paramètres, rubrique des compétences (skills).",
                "Importe le fichier. Le skill apparaît dans la liste : vérifie qu'il est activé.",
                "Ouvre une nouvelle conversation. Le skill se déclenche dès que tu parles de vidéo motion design, ou quand tu le nommes."])}</div>
  <div class="card dk" style="padding:18px">
   <div class="tag" style="color:{G}">Aperçu schématique</div>
   <div style="margin-top:12px;border-radius:14px;background:#0B0B0B;border:1px solid var(--ligne);padding:12px">
    {"".join(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:9px 10px;border-radius:10px;{"background:#1B1B1B;" if i==0 else ""}margin-top:4px"><span style="display:flex;gap:9px;align-items:center;font-size:11px">{icon(ic,16,O if i==0 else G)}{t}</span><span style="width:28px;height:16px;border-radius:99px;background:{O if i==0 else "#333"};position:relative"><i style="position:absolute;top:2px;{"right:2px" if i==0 else "left:2px"};width:12px;height:12px;border-radius:50%;background:#fff"></i></span></div>' for i,(t,ic) in enumerate([("Vibe Motion Design","movie"),("Autre compétence","tool"),("Autre compétence","tool")]))}
   </div>
   <p style="font-size:10.5px;color:{G};margin-top:10px">L'interface de Claude évolue : le nom exact des menus peut changer, le principe reste le même.</p>
  </div>
 </div>
 <h3>Ce que fait le kit pour toi</h3>
 <div class="grid4">
  {"".join(f'<div class="card dk" style="padding:16px">{icon(ic,22,C)}<div class="syne" style="font-weight:700;font-size:13px;margin-top:10px">{t}</div><p style="font-size:10.8px;margin-top:4px">{d}</p></div>' for t,d,ic in [("Polices","Une bibliothèque de polices libres qui se démarquent.","typography"),("Sons","35 bruitages réels triés, prêts à caler.","volume"),("Scripts","Calage, rendu, mixage : Claude s'en charge.","terminal-2"),("Méthode","Chaque étape, chaque validation, dans l'ordre.","route")])}
 </div>'''
    return page(inner, 5, "Module 01 · Démarrer")


def p06():
    inner = f'''{head("Module 01 · Lancer", "Ta première<br>demande", "Plus le premier message est précis, moins il y a d'allers-retours. Claude pose ensuite ses questions une par une, avec des choix à cliquer.")}
 {prompt("Démarrer un projet (motion design pur)", "Utilise le skill Vibe Motion Design. Je veux une vidéo verticale 9:16 de 40 secondes pour mon app de budget, qui donne envie de la télécharger. Cible : jeunes actifs de 22 à 35 ans. Ton : confiant et chaleureux. À la fin, le spectateur doit aller sur monapp.com. Voici mes captures d'écran et mon logo.", O)}
 {prompt("Démarrer un projet (avec tes vidéos)", "Utilise le skill Vibe Motion Design en mode vraie vidéo. Je t'envoie mes rushs : je parle face caméra. Je veux une vidéo 9:16 de 60 secondes avec sous-titres, motion design par-dessus et sons. Ma charte est en pièce jointe.", C)}
 <h3>Ce que Claude va te demander</h3>
 <div class="grid2">
  <div class="card dk">{ul(["À quoi sert la vidéo, pour qui, sur quelle plateforme.", "La durée et le ton.", "Ce que le spectateur doit faire à la fin.", "Marque visible, ou vidéo sans logo portée par un influenceur.", "Les sources de ta DA : lien, captures, charte, Figma."])}</div>
  <div class="card or"><div class="syne" style="font-weight:800;font-size:19px;line-height:1.05">La règle qui change tout</div>
   <p style="margin-top:10px">Rien n'est produit sans ton feu vert. Brief, DA, script, voix, écrans clés et musique se valident avant de passer à la suite.</p>
   <p style="margin-top:8px">Un retour sur une image clé prend une minute. Le même retour sur une vidéo rendue en prend vingt.</p></div>
 </div>
 <h3>Ce que tu n'as jamais à faire</h3>
 <div class="grid3">
  {"".join(f'<div class="card dk" style="padding:16px;display:flex;gap:12px;align-items:center">{icon(ic,22,O)}<p style="font-size:11.5px">{t}</p></div>' for t,ic in [("Écrire ou lancer du code","code-off"),("Installer des logiciels","download-off"),("Monter sur une timeline","layout-off")])}
 </div>'''
    return page(inner, 6, "Module 01 · Démarrer")


def p07():
    return opener(2, "02", "Direction artistique", "La DA décide de tout le reste. Une même vidéo avec une palette prise au hasard et une police vue partout n'aura jamais le même impact.",
                  ["Pourquoi la DA", "La palette", "Les polices", "Icônes et UI"], O, 7)


def p08():
    gen = budget_screen("#FFFFFF", "#F1F1F1", "#222222", "#3B82F6", title_font="Arial", tw=700, big=26, acc_txt="#fff")
    des = budget_screen("#0B0B0B", "#1B1B1B", W, O, title_font="Syne", tw=800, big=30)
    inner = f'''{head("Module 02 · Pourquoi", "La DA fait la<br>différence", "Même contenu, même animation. À gauche, les choix par défaut : bleu standard, police système. À droite, une palette décidée et une police qui a du caractère.")}
 <div class="grid2" style="margin-top:18px">
  <div class="card dk" style="display:flex;flex-direction:column;align-items:center;padding:24px">
   <div style="align-self:stretch;display:flex;justify-content:space-between"><div class="syne" style="font-weight:700;font-size:13px">Par défaut</div><span class="pill" style="background:{W};color:#000">À éviter</span></div>
   <div style="margin-top:16px">{phone(gen, 180, 350)}</div>
   <p style="font-size:11px;color:{G};margin-top:14px;text-align:center">Bleu générique, Arial, aucune hiérarchie : on a déjà vu cet écran mille fois.</p></div>
  <div class="card dk" style="display:flex;flex-direction:column;align-items:center;padding:24px">
   <div style="align-self:stretch;display:flex;justify-content:space-between"><div class="syne" style="font-weight:700;font-size:13px">Décidé</div><span class="pill" style="background:{C};color:#000">À faire</span></div>
   <div style="margin-top:16px">{phone(des, 180, 350, frame="#2A2A2A")}</div>
   <p style="font-size:11px;color:{G};margin-top:14px;text-align:center">Une couleur d'accent, une police de titre distinctive, des chiffres qui portent le message.</p></div>
 </div>
 <h3>Les quatre décisions de DA</h3>
 <div class="grid4">
  {"".join(f'<div class="card {cl}" style="padding:16px"><div class="syne" style="font-weight:800;font-size:20px">{n}</div><div class="syne" style="font-weight:700;font-size:13px;margin-top:10px">{t}</div><p style="font-size:10.8px;margin-top:4px">{d}</p></div>' for n,t,d,cl in [("1","Palette","Des rôles, une seule couleur d'accent.","or"),("2","Polices","Un titre qui a du caractère, un texte lisible.","dk"),("3","Formes","Arrondis, ombres, densité.","dk"),("4","Mouvement","Vif, équilibré ou posé.","cy")])}
 </div>'''
    return page(inner, 8, "Module 02 · Direction artistique")


def p09():
    bar = (f'<div style="display:flex;height:66px;border-radius:16px;overflow:hidden;margin-top:12px">'
           f'<div style="flex:60;background:#1B1B1B;display:flex;align-items:flex-end;padding:10px;font-size:11px">60 % fond</div>'
           f'<div style="flex:30;background:{W};color:#000;display:flex;align-items:flex-end;padding:10px;font-size:11px">30 % texte, surfaces</div>'
           f'<div style="flex:10;background:{O};color:#000;display:flex;align-items:flex-end;padding:10px;font-size:11px;font-weight:700">10 %</div></div>')
    roles = [("Fond", "#0B0B0B", "La toile. Jamais un noir ou un blanc pur trop violent."), ("Surface", "#1B1B1B", "Cartes, écrans, bulles."),
             ("Texte", W, "Contraste fort avec le fond."), ("Accent", O, "Mots clés, boutons, chiffres forts."), ("Accent 2", C, "Optionnel : graphiques, contrepoint.")]
    rr = "".join(f'<div style="display:grid;grid-template-columns:44px 90px 1fr;gap:12px;align-items:center;padding:8px 0;border-bottom:1px solid var(--ligne)"><i style="width:44px;height:30px;border-radius:9px;background:{c};border:1px solid #333"></i><b class="syne" style="font-size:12.5px">{n}</b><p style="font-size:11.3px">{d}</p></div>' for n, c, d in roles)
    contrast = "".join(f'<div style="flex:1;border-radius:14px;padding:14px;background:{bg};color:{fg}"><div class="syne" style="font-weight:800;font-size:20px">Aa</div><div style="font-size:10px;margin-top:6px;font-weight:700">{lab}</div></div>' for bg, fg, lab in [(O, "#000", "15,1 : 1 lisible"), (O, W, "2,9 : 1 trop faible"), (C, "#000", "11,4 : 1 lisible"), ("#1B1B1B", "#555", "2,2 : 1 illisible")])
    inner = f'''{head("Module 02 · Palette", "Des rôles,<br>pas des couleurs", "Une palette n'est pas une liste de couleurs qu'on aime. C'est une répartition de rôles, avec des proportions.")}
 <h3>La règle 60 / 30 / 10</h3>{bar}
 <div class="grid2" style="margin-top:6px;gap:22px">
  <div><h3>Les rôles</h3>{rr}</div>
  <div><h3>Le contraste des sous-titres</h3><p style="font-size:11.3px">Le texte doit se lire sur un téléphone, en plein soleil. Ratio de contraste de 4,5 : 1 au minimum.</p>
   <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px">{contrast}</div>
   <div class="card cy" style="margin-top:12px;padding:16px"><div class="syne" style="font-weight:800;font-size:14px">Marque existante ?</div><p style="font-size:11.3px;margin-top:4px">Claude relève les couleurs exactes sur tes captures ou ta charte, puis les répartit par rôles. Il ne les devine jamais.</p></div></div>
 </div>'''
    return page(inner, 9, "Module 02 · Direction artistique")


def p10():
    pals = [("Nuit", "#0B0B0B", "#1B1B1B", W, O, "#000"), ("Papier", "#F2EFE8", "#FFFFFF", "#141414", C, "#000"), ("Lagon", "#0E3B3C", "#14504F", "#F2EFE8", "#FFB13D", "#000")]
    ph = "".join(f'<div style="display:flex;flex-direction:column;align-items:center">{phone(budget_screen(f, s, t, a, acc_txt=at, big=24), 150, 300)}<div style="display:flex;gap:4px;margin-top:9px;align-items:center"><i style="width:13px;height:13px;border-radius:4px;background:{f};border:1px solid #333"></i><i style="width:13px;height:13px;border-radius:4px;background:{s};border:1px solid #333"></i><i style="width:13px;height:13px;border-radius:4px;background:{a}"></i><span style="font-size:10.5px;color:{G};margin-left:6px">{n}</span></div></div>' for n, f, s, t, a, at in pals)
    sect = [("Fintech", ["#0B1220", "#E8EDF5", "#3DF2A6"]), ("Beauté", ["#F4E9E1", "#2B1D18", "#C7684E"]), ("Food", ["#FFF4E2", "#1C1A17", "#E5492F"]),
            ("Éducation", ["#F6F3FF", "#1E1B3A", "#6C4CF5"]), ("Événement", ["#111111", "#F5F5F3", "#E4FF3A"]), ("Immobilier", ["#EDE8E0", "#1F2A24", "#B0895B"])]
    grid = "".join(f'<div class="card dk" style="padding:12px"><div style="display:flex;height:44px;border-radius:10px;overflow:hidden">{"".join(f"<div style=flex:{w};background:{c}></div>" for c,w in zip(cs,(6,3,1.4)))}</div><div class="syne" style="font-weight:700;font-size:12px;margin-top:8px">{n}</div><div style="font-size:9.5px;color:{G};margin-top:2px">{" · ".join(cs)}</div></div>' for n, cs in sect)
    inner = f'''{head("Module 02 · Palette", "Même écran,<br>trois palettes", "À contenu identique, la palette change l'émotion : technique et nocturne, clair et éditorial, chaud et tropical.")}
 <div class="grid3" style="margin-top:16px">{ph}</div>
 <h3>Six palettes de départ par secteur</h3>
 <div class="grid3">{grid}</div>
 <p style="font-size:10.8px;color:{G};margin-top:10px">Points de départ, jamais des recettes : la palette finale part toujours du projet et se valide sur une planche.</p>'''
    return page(inner, 10, "Module 02 · Direction artistique")


def p11():
    pairs = [("Syne", "Satoshi", "font-family:Syne;font-weight:800;letter-spacing:-.03em", "Tech, création, agence"),
             ("Bricolage étroite", "Satoshi", "font-family:Bric;font-weight:800;font-stretch:78%;letter-spacing:-.03em", "Afro moderne, culture, food"),
             ("Instrument Serif", "Switzer", "font-family:ISerif;font-style:italic;letter-spacing:-.01em", "Luxe, beauté, éditorial"),
             ("Unbounded", "Satoshi", "font-family:Unb;font-weight:700;letter-spacing:-.04em", "Événement, musique, jeunesse"),
             ("Fraunces", "Satoshi", "font-family:Fraunces;font-weight:600;letter-spacing:-.02em", "Artisanat, édition, chaleur"),
             ("Dela Gothic", "Satoshi", "font-family:Dela;letter-spacing:-.01em", "Manga, jeux, culture pop")]
    cards = "".join(f'<div class="card dk" style="padding:16px"><div style="{st};font-size:27px;line-height:1">Ton budget,<br>enfin clair.</div><div style="font-size:10.8px;color:#CFCFCB;margin-top:10px">Le texte courant reste simple et lisible pour accompagner le titre.</div><div style="display:flex;justify-content:space-between;margin-top:10px"><span style="font-size:10px;font-weight:700;color:{O}">{a} + {b}</span><span style="font-size:9.5px;color:{G}">{u}</span></div></div>' for a, b, st, u in pairs)
    hier = (f'<div class="card dk" style="padding:18px"><div class="tag" style="color:{G}">Hiérarchie en 9:16</div>'
            f'<div style="display:grid;grid-template-columns:auto 1fr;gap:10px 16px;align-items:baseline;margin-top:12px">'
            f'<span style="font-size:10px;color:{G}">Titre</span><span class="syne" style="font-weight:800;font-size:30px;letter-spacing:-.03em;line-height:1">110 à 140 px</span>'
            f'<span style="font-size:10px;color:{G}">Sous-titres</span><span style="font-weight:800;font-size:20px">56 à 70 px</span>'
            f'<span style="font-size:10px;color:{G}">Étiquette</span><span style="font-weight:600;font-size:13px;letter-spacing:.14em;text-transform:uppercase">24 à 28 px</span></div></div>')
    inner = f'''{head("Module 02 · Polices", "Une police qui<br>a du caractère", "Le titre porte l'identité, le texte porte la lecture. Deux familles au maximum, plus une police à chiffres si besoin.")}
 <div class="grid3" style="margin-top:14px">{cards}</div>
 <div class="grid2" style="margin-top:12px">
  {hier}
  <div class="card or" style="padding:18px"><div class="syne" style="font-weight:800;font-size:17px">Vues et revues</div><p style="margin-top:6px;font-size:11.3px">Montserrat, Poppins, Space Grotesk, Inter : propres mais partout. Bonnes pour du texte, jamais pour porter l'identité d'une vidéo.</p>
   <div style="display:flex;gap:10px;margin-top:10px;font-size:15px"><span style="font-family:Mont;font-weight:700;opacity:.55">Montserrat</span><span style="font-family:Arial;font-weight:700;opacity:.55">Arial</span></div></div>
 </div>'''
    return page(inner, 11, "Module 02 · Direction artistique")


def p12():
    names = ["wallet", "chart-pie", "bell", "user", "settings", "heart"]
    good = "".join(icon(n, 26, C, 1.75) for n in names)
    bad = (f'<svg viewBox="0 0 200 30" style="width:100%"><rect x="2" y="4" width="22" height="22" rx="2" fill="none" stroke="{G}" stroke-width="3"/>'
           f'<circle cx="52" cy="15" r="11" fill="{G}"/><path d="M80 26 L92 4 L104 26 Z" fill="none" stroke="{G}" stroke-width="1"/>'
           f'<path d="M124 8 h20 v14 h-20z M128 4 v4" fill="{G}" opacity=".6"/><circle cx="170" cy="15" r="10" fill="none" stroke="{G}" stroke-width="5"/></svg>')
    rules = [("Pas de bulles de lumière floues ni de néons", "Si la marque ne les utilise pas, c'est la signature de la vidéo IA."),
             ("Aucun tiret cadratin", "Ni « — » ni « – » au milieu des phrases. Virgule, deux-points ou point."),
             ("Contenu réel", "Vrais libellés, vrais prix, vrais noms. Jamais de faux chiffres."),
             ("Une couleur d'accent", "Et de l'espace autour de chaque élément."),
             ("Pas de formules creuses", "« Révolutionnez », « plongez dans », « dans un monde où »."),
             ("Tout bouge un peu", "Grain, léger balancement. Mais rien ne bouge sans raison.")]
    rr = "".join(f'<div class="card dk" style="padding:14px 16px"><div style="display:flex;gap:10px;align-items:flex-start">{icon("circle-check", 18, O)}<div><div class="syne" style="font-weight:700;font-size:12.3px">{t}</div><p style="font-size:10.8px;margin-top:3px">{d}</p></div></div></div>' for t, d in rules)
    inner = f'''{head("Module 02 · Icônes et UI", "Icônes et<br>garde-fous", "Les icônes viennent d'une bibliothèque professionnelle (Tabler, Phosphor ou Lucide), une seule et un seul style par vidéo. Jamais d'icône dessinée au hasard.")}
 <div class="grid2" style="margin-top:14px">
  <div class="card dk"><div style="display:flex;justify-content:space-between"><div class="syne" style="font-weight:700;font-size:13px">Une bibliothèque, un style</div><span class="pill" style="background:{C};color:#000">À faire</span></div><div style="display:flex;justify-content:space-between;margin-top:18px">{good}</div><p style="font-size:10.8px;color:{G};margin-top:14px">Même épaisseur de trait, même grille, même famille.</p></div>
  <div class="card dk"><div style="display:flex;justify-content:space-between"><div class="syne" style="font-weight:700;font-size:13px">Dessinées au hasard</div><span class="pill" style="background:{W};color:#000">À éviter</span></div><div style="margin-top:18px">{bad}</div><p style="font-size:10.8px;color:{G};margin-top:14px">Traits inégaux, styles mélangés : l'œil le sent tout de suite.</p></div>
 </div>
 <h3>L'UI du projet, pas une UI inventée</h3>
 <p style="font-size:11.5px">Les écrans de ton app sont reconstruits d'après tes captures, avec les vrais textes : chaque bouton, chaque ligne peut alors s'animer séparément. Les écrans trop complexes restent en capture réelle.</p>
 <h3>La liste anti « vidéo IA »</h3>
 <div class="grid2" style="gap:9px">{rr}</div>'''
    return page(inner, 12, "Module 02 · Direction artistique")


def p13():
    return opener(3, "03", "Les 4 règles<br>d'or du<br>mouvement", "Ce qui sépare une animation qui « fait IA » d'une animation qui fait agence tient en quatre règles. Toutes les autres décisions en découlent.",
                  ["Vitesse<br>ease-in-out", "Flou de<br>mouvement", "Raccords,<br>jamais de coupe", "Son pile<br>sur l'image"], O, 13)


def p14():
    inner = f'''{head("Module 03 · Règle 1", "Lent, rapide, lent", "Un objet réel ne démarre jamais à pleine vitesse et ne s'arrête jamais net : il accélère, puis freine. Une animation linéaire trahit l'animation automatique. La courbe ease-in-out reproduit cette inertie.")}
 <div class="grid2" style="margin-top:18px">
  <div class="card dk"><div style="display:flex;justify-content:space-between"><div class="syne" style="font-weight:700;font-size:14px">Linéaire</div><span class="pill" style="background:{W};color:#000">À éviter</span></div>
   <div style="margin-top:14px">{curve_svg("lin", G)}</div><div style="margin-top:12px">{spacing_svg(lambda x: x, G)}</div>
   <p style="font-size:10.8px;color:{G};margin-top:6px">Espacement identique à chaque image : mouvement mécanique.</p></div>
  <div class="card dk"><div style="display:flex;justify-content:space-between"><div class="syne" style="font-weight:700;font-size:14px">Ease-in-out</div><span class="pill" style="background:{C};color:#000">À faire</span></div>
   <div style="margin-top:14px">{curve_svg("io", O)}</div><div style="margin-top:12px">{spacing_svg(ease_io, O)}</div>
   <p style="font-size:10.8px;color:{G};margin-top:6px">Images serrées au départ et à l'arrivée, espacées au milieu.</p></div>
 </div>
 <h3>Une courbe par geste</h3>
 <div class="grid4">
  {"".join(f'<div class="card dk" style="padding:14px"><div style="height:80px">{curve_svg(k, c, 200, 120, label=False)}</div><div class="syne" style="font-weight:700;font-size:12.5px;margin-top:10px">{t}</div><div style="font-size:10px;color:{G};margin-top:3px">{e}</div></div>' for k,c,t,e in [("io",O,"Déplacer","power2.inOut"),("out",C,"Entrer","expo.out"),("back",O,"Apparaître","back.out(1.5)"),("in",C,"Sortir","power3.in")])}
 </div>
 <div class="card cy" style="margin-top:12px;display:grid;grid-template-columns:1fr 1.4fr;gap:18px;align-items:center"><div class="syne" style="font-weight:800;font-size:19px;line-height:1.05">Le dépassement<br>du back.out</div><p style="font-size:11.3px">La courbe dépasse légèrement sa cible puis revient : un bouton ou une puce « se pose » avec une petite élasticité. Rester entre 1,4 et 1,7 : au-delà, ça rebondit comme un jouet.</p></div>'''
    return page(inner, 14, "Module 03 · Animation")


def p15():
    def frame(blur, ghosts):
        g = ""
        if ghosts:
            for k in range(4):
                g += f'<rect x="{40+k*26}" y="34" width="56" height="56" rx="14" fill="{O}" opacity="{0.25+0.25*k}"/>'
        elif blur:
            g = (f'<defs><linearGradient id="mb" x1="0" x2="1"><stop offset="0" stop-color="{O}" stop-opacity="0"/><stop offset=".55" stop-color="{O}" stop-opacity=".8"/><stop offset="1" stop-color="{O}"/></linearGradient></defs>'
                 f'<rect x="40" y="34" width="134" height="56" rx="20" fill="url(#mb)"/><rect x="118" y="34" width="56" height="56" rx="14" fill="{O}"/>')
        else:
            g = f'<rect x="118" y="34" width="56" height="56" rx="14" fill="{O}"/>'
        return f'<svg viewBox="0 0 220 124" style="width:100%;background:#0B0B0B;border-radius:12px">{g}</svg>'
    sub = "".join(f'<div style="flex:1"><svg viewBox="0 0 60 40" style="width:100%;background:#0B0B0B;border-radius:8px"><rect x="{6+k*8}" y="10" width="20" height="20" rx="5" fill="{O}"/></svg><div style="font-size:9px;color:{G};text-align:center;margin-top:4px">sous-image {k+1}</div></div>' for k in range(6))
    inner = f'''{head("Module 03 · Règle 2", "Le flou qui rend<br>le mouvement réel", "Une caméra enregistre le mouvement pendant que l'obturateur est ouvert : un objet rapide laisse une traînée. Sans ce flou, l'animation saccade, surtout sur un téléphone.")}
 <div class="grid3" style="margin-top:16px">
  <div class="card dk" style="padding:16px">{frame(False, False)}<div class="syne" style="font-weight:700;font-size:12.5px;margin-top:10px">Sans flou</div><p style="font-size:10.6px;margin-top:3px">L'objet saute d'une position à l'autre : effet saccadé.</p></div>
  <div class="card dk" style="padding:16px">{frame(False, True)}<div class="syne" style="font-weight:700;font-size:12.5px;margin-top:10px">Copies fantômes</div><p style="font-size:10.6px;margin-top:3px">Trop peu de sous-images pour un mouvement très rapide.</p></div>
  <div class="card or" style="padding:16px">{frame(True, False)}<div class="syne" style="font-weight:700;font-size:12.5px;margin-top:10px">Flou de mouvement</div><p style="font-size:10.6px;margin-top:3px">Traînée continue, mouvement naturel.</p></div>
 </div>
 <h3>Comment Claude le fabrique</h3>
 <p style="font-size:11.5px">Pour chaque image de la vidéo, Claude calcule six instants très proches, puis les fond en une seule image. C'est ce qu'on appelle le rendu par sous-images.</p>
 <div class="card dk" style="margin-top:12px;padding:18px"><div style="display:flex;gap:8px">{sub}</div>
  <div style="display:flex;align-items:center;gap:14px;margin-top:14px"><div style="flex:1;height:2px;background:var(--ligne)"></div>{icon("arrow-down",18,O)}<div style="flex:1;height:2px;background:var(--ligne)"></div></div>
  <div style="display:flex;justify-content:center;margin-top:10px"><div style="width:240px">{frame(True, False)}</div></div>
  <div style="font-size:10px;color:{G};text-align:center;margin-top:6px">1 image finale (1/30 de seconde)</div></div>
 <div class="grid2" style="margin-top:12px">
  <div class="card cy" style="padding:16px"><div class="syne" style="font-weight:800;font-size:14px">La limite à retenir</div><p style="font-size:11.2px;margin-top:4px">Au-delà d'environ 100 pixels de déplacement par image, ralentir le mouvement ou augmenter les sous-images.</p></div>
  <div class="card dk" style="padding:16px"><div class="syne" style="font-weight:800;font-size:14px">Un filtre ne suffit pas</div><p style="font-size:11.2px;margin-top:4px">Un simple flou appliqué sur un élément ne remplace pas ce rendu : il floute aussi quand l'objet est immobile.</p></div>
 </div>'''
    return page(inner, 15, "Module 03 · Animation")


def p16():
    def seq(frames, title, desc):
        cells = "".join(f'<div style="flex:1"><div style="aspect-ratio:9/14;border-radius:10px;background:#0B0B0B;position:relative;overflow:hidden;border:1px solid var(--ligne)">{f}</div><div style="font-size:9px;color:{G};margin-top:4px;text-align:center">{t}</div></div>' for f, t in frames)
        return f'<div class="card dk" style="padding:16px"><div class="syne" style="font-weight:700;font-size:13px">{title}</div><p style="font-size:10.6px;margin-top:3px;color:{G}">{desc}</p><div style="display:flex;gap:7px;margin-top:12px">{cells}</div></div>'
    chip = lambda x, y, s=1, o=1: f'<div style="position:absolute;left:{x}%;top:{y}%;transform:scale({s});transform-origin:0 0;opacity:{o};background:{W};color:#000;border-radius:99px;padding:3px 7px;font-size:7px;font-weight:700;white-space:nowrap">● 1 240 €</div>'
    ph = lambda y, o=1: f'<div style="position:absolute;left:22%;right:22%;top:{y}%;height:70%;border-radius:12px;background:#1B1B1B;border:2px solid #333;opacity:{o}"></div>'
    a = [(chip(14, 50), "0,0 s"), (chip(30, 36, .9) + ph(60, .6), "0,2 s"), (ph(26) + chip(40, 30, .8), "0,4 s"), (ph(20) + f'<div style="position:absolute;left:30%;top:27%;font-family:Syne;font-weight:800;font-size:11px">1 240 €</div>', "0,6 s")]
    circ = lambda r: f'<div style="position:absolute;inset:0;background:{O};clip-path:circle({r}% at 50% 80%)"></div>'
    btn = f'<div style="position:absolute;left:22%;right:22%;top:76%;height:8%;border-radius:99px;background:{O}"></div>'
    b = [(btn, "0,0 s"), (btn + circ(14), "0,15 s"), (circ(60), "0,4 s"), (circ(150) + f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:Syne;font-weight:800;font-size:13px;color:#000">Logo</div>', "0,7 s")]
    inner = f'''{head("Module 03 · Règle 3", "Jamais de coupe<br>sèche", "Un raccord fait survivre un élément d'un plan au suivant : l'œil suit, l'histoire continue. Une coupe sèche casse le rythme et rappelle le diaporama.")}
 <div style="display:flex;flex-direction:column;gap:12px;margin-top:16px">
  {seq(a, "La puce devient l'en-tête", "La puce du titre vole vers l'écran du téléphone et devient le montant affiché.")}
  {seq(b, "Le bouton s'ouvre en cercle", "Le bouton touché s'agrandit en cercle et devient le fond du plan final.")}
 </div>
 <div class="grid3" style="margin-top:12px">
  {"".join(f'<div class="card {cl}" style="padding:14px"><div class="syne" style="font-weight:800;font-size:13px">{t}</div><p style="font-size:10.6px;margin-top:4px">{d}</p></div>' for t,d,cl in [("Prépare la sortie","Chaque fin de scène annonce la suivante.","dk"),("Un seul fil","L'œil suit un élément à la fois.","dk"),("0,7 à 1,1 s","Durée type d'un raccord.","cy")])}
 </div>'''
    return page(inner, 16, "Module 03 · Animation")


def p17():
    words = [("Ton", 0.6), ("budget,", 0.85), ("enfin", 1.35), ("sous", 1.72), ("contrôle.", 2.0), ("Tes", 3.0), ("dépenses", 3.25), ("triées", 3.9)]
    W_ = 640
    X = lambda t: 10 + (W_ - 20) * t / 4.6
    wl = "".join(f'<text x="{X(t):.0f}" y="16" fill="{W if i not in (3,4) else O}" font-size="11" font-family="Sat" font-weight="700">{w}</text><line x1="{X(t):.0f}" x2="{X(t):.0f}" y1="22" y2="150" stroke="#ffffff" stroke-opacity=".08"/>' for i, (w, t) in enumerate(words))
    ev = [("Titre", 0.5, O), ("Puce", 1.65, C), ("Pop", 1.7, W), ("Raccord", 2.6, O), ("Whoosh", 2.65, W), ("Liste", 3.85, C)]
    evs = "".join(f'<g><rect x="{X(t):.0f}" y="{112 if c==W else 92}" width="{58 if c!=W else 44}" height="16" rx="8" fill="{c}"/><text x="{X(t)+7:.0f}" y="{124 if c==W else 104}" fill="#000" font-size="9" font-family="Sat" font-weight="700">{n}</text></g>' for n, t, c in ev)
    ticks = "".join(f'<text x="{X(t):.0f}" y="146" fill="{G}" font-size="9" font-family="Sat">{t:.0f} s</text>' for t in range(5))
    timeline = f'<svg viewBox="0 0 {W_} 150" style="width:100%;display:block">{wl}<g transform="translate(0,28)">{wave(90, 5, W_, 56, O, gaps=((2.5,3.0),), dur=4.6)[len("<svg "):].split(">",1)[1].rsplit("</svg>",1)[0]}</g>{evs}{ticks}</svg>'
    durs = [("Apparition de puce, icône, bouton", "0,4 à 0,6 s"), ("Titre ligne par ligne", "0,7 à 0,9 s"), ("Entrée de téléphone ou de carte", "1 à 1,4 s"), ("Raccord entre scènes", "0,7 à 1,1 s"), ("Compteur de chiffre", "1 à 1,5 s"), ("Texte à l'écran, minimum", "1,2 s")]
    tb = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in durs)
    inner = f'''{head("Module 03 · Règle 4", "Le son pile<br>sur l'image", "Chaque apparition, chaque bruitage et chaque mot de sous-titre tombe sur le mot prononcé. Claude cale tout sur la voix, au centième de seconde.")}
 <div class="card dk" style="margin-top:16px;padding:18px"><div class="tag" style="color:{G};margin-bottom:10px">Une ligne de temps type</div>{timeline}
  <div style="display:flex;gap:14px;margin-top:10px;font-size:10px;color:{G}"><span><i style="display:inline-block;width:9px;height:9px;border-radius:3px;background:{O}"></i> animation</span><span><i style="display:inline-block;width:9px;height:9px;border-radius:3px;background:{C}"></i> apparition</span><span><i style="display:inline-block;width:9px;height:9px;border-radius:3px;background:{W}"></i> bruitage</span><span>mots clés en orange</span></div></div>
 <div class="grid2" style="margin-top:12px">
  <div class="card or" style="padding:18px"><div class="syne" style="font-weight:800;font-size:15px">Les deux réglages qui comptent</div>{ul(["Une apparition commence 0,05 à 0,1 s avant le mot.", "Un toucher de doigt tombe 0,15 à 0,2 s après le début du mot.", "Un sous-titre n'est jamais en avance sur la voix."])}</div>
  <div class="card dk" style="padding:12px 14px"><table class="tb"><tr><th>Mouvement</th><th>Durée</th></tr>{tb}</table></div>
 </div>'''
    return page(inner, 17, "Module 03 · Animation")


PAGES_A = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15, p16, p17]
