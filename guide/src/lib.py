"""Briques de mise en page du guide Vibe Motion Design (Syne + Satoshi, noir / orange / cyan)."""
import math, os, re

H = os.path.dirname(os.path.abspath(__file__))
ICON_DIRS = [os.path.join(H, "..", "..", "node_modules", "@tabler", "icons", "icons", "outline"),
             "/home/claude/work/node_modules/@tabler/icons/icons/outline"]

O, C, B, W, G = "#FF5B23", "#18CCCD", "#0B0B0B", "#F5F5F3", "#9A9A96"

CSS = """
@font-face{font-family:Syne;src:url(fonts/syne.woff2);font-weight:400 800}
@font-face{font-family:Sat;src:url(fonts/Satoshi-Variable.ttf);font-weight:300 900}
@font-face{font-family:Bric;src:url(fonts/bricolage.woff2);font-weight:200 800;font-stretch:75% 100%}
@font-face{font-family:ISerif;src:url(fonts/instrument-serif.woff2)}
@font-face{font-family:ISerif;src:url(fonts/instrument-serif-italic.woff2);font-style:italic}
@font-face{font-family:Fraunces;src:url(fonts/fraunces.woff2);font-weight:100 900}
@font-face{font-family:Dela;src:url(fonts/dela.woff2)}
@font-face{font-family:Unb;src:url(fonts/unbounded.woff2);font-weight:200 900}
@font-face{font-family:Mont;src:url(fonts/montserrat.woff2);font-weight:100 900}
@page{size:210mm 297mm;margin:0}
:root{--noir:#000;--fond:#0B0B0B;--carte:#141414;--carte2:#1B1B1B;--orange:#FF5B23;--cyan:#18CCCD;--blanc:#F5F5F3;--gris:#9A9A96;--ligne:#262626}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#0B0B0B}
body{font-family:Sat;color:var(--blanc);-webkit-font-smoothing:antialiased}
.page{width:210mm;height:297mm;background:var(--fond);position:relative;overflow:hidden;padding:60px 58px 80px;page-break-after:always;break-after:page}
h1,h2,h3,h4,.syne{font-family:Syne}
.k{font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--gris);font-weight:600}
h2.t{font-size:40px;font-weight:800;letter-spacing:-.035em;line-height:.95;margin:16px 0 16px}
h3{font-size:18px;font-weight:800;letter-spacing:-.02em;margin:22px 0 10px}
p{font-size:12.3px;line-height:1.62;color:#D6D6D2}
p+p{margin-top:8px}
.lead{font-size:13.2px;max-width:600px}
b,strong{font-weight:700;color:var(--blanc)}
.card{border-radius:22px;padding:22px}
.dk{background:var(--carte);border:1px solid var(--ligne)}
.or{background:var(--orange);color:#000}.or p,.or b{color:#000}
.cy{background:var(--cyan);color:#000}.cy p,.cy b{color:#000}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.foot{position:absolute;left:58px;right:58px;bottom:30px;display:flex;justify-content:space-between;font-size:10px;color:var(--gris);border-top:1px solid var(--ligne);padding-top:11px;letter-spacing:.04em}
.foot b{font-weight:600}
.pill{display:inline-block;font-size:10px;font-weight:700;border-radius:99px;padding:3px 10px}
.ul{list-style:none;margin-top:6px}
.ul li{font-size:12.2px;line-height:1.55;color:#D6D6D2;padding-left:18px;position:relative;margin-bottom:6px}
.ul li:before{content:"";position:absolute;left:0;top:7px;width:7px;height:7px;border-radius:2px;background:var(--orange)}
.or .ul li,.cy .ul li{color:#000}.or .ul li:before,.cy .ul li:before{background:#000}
.num{font-family:Syne;font-weight:800;color:var(--orange)}
.ico{display:inline-flex;width:20px;height:20px}.ico svg{width:100%;height:100%}
.tag{font-size:9.5px;letter-spacing:.14em;text-transform:uppercase;font-weight:700}
.mono{font-family:Sat;font-variant-numeric:tabular-nums}
.prompt{background:var(--carte);border:1px solid var(--ligne);border-radius:18px;padding:16px 18px;display:grid;grid-template-columns:6px 1fr;gap:14px;margin-top:9px}
.prompt i{border-radius:9px}
.prompt .pt{font-family:Syne;font-weight:700;font-size:13px}
.prompt .px{font-size:11.8px;line-height:1.55;color:#D6D6D2;margin-top:5px}
.step{display:grid;grid-template-columns:34px 1fr;gap:12px;align-items:start;margin-top:10px}
.step .n{width:34px;height:34px;border-radius:11px;background:var(--orange);color:#000;font-family:Syne;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:15px}
.step p{margin-top:1px}
table.tb{width:100%;border-collapse:separate;border-spacing:0;font-size:11.5px}
table.tb th{text-align:left;font-family:Syne;font-weight:700;font-size:11px;color:var(--gris);padding:8px 10px;border-bottom:1px solid var(--ligne)}
table.tb td{padding:9px 10px;border-bottom:1px solid var(--ligne);color:#D6D6D2;vertical-align:top}
table.tb td:first-child{color:var(--blanc);font-weight:700}
"""


def icon(name, size=20, color="currentColor", stroke=1.75):
    for d in ICON_DIRS:
        f = os.path.join(d, name + ".svg")
        if os.path.exists(f):
            s = open(f).read()
            s = re.sub(r'stroke-width="[^"]*"', f'stroke-width="{stroke}"', s)
            s = re.sub(r'\s+', ' ', s).replace('class="', 'data-c="')
            return f'<span class="ico" style="width:{size}px;height:{size}px;color:{color}">{s}</span>'
    return f'<span class="ico" style="width:{size}px;height:{size}px"></span>'


def foot(label, n, dark=True):
    if dark:
        return f'<div class="foot"><span><b style="color:var(--blanc)">{label.split("·")[0].strip()}</b>{(" · " + label.split("·",1)[1].strip()) if "·" in label else ""}</span><span>{n:02d}</span></div>'
    return f'<div class="foot" style="color:#000;border-color:#0003"><span><b>{label}</b></span><span>{n:02d}</span></div>'


def page(inner, n, label, bg=None, dark=True):
    style = f' style="background:{bg};color:#000"' if bg else ""
    cls = "page" if bg else "page fit"
    return f'<section class="{cls}"{style}><div class="inner">{inner}</div>{foot(label, n, dark)}</section>'


def head(kicker, title, lead=None):
    s = f'<div class="k">{kicker}</div><h2 class="t">{title}</h2>'
    if lead:
        s += f'<p class="lead">{lead}</p>'
    return s


def opener(n, mod, title, intro, items, color=O, pn=0):
    ink = "#000"
    boxes = "".join(
        f'<div style="background:#000;color:var(--blanc);border-radius:16px;padding:16px">'
        f'<div class="syne" style="color:{color};font-weight:800;font-size:19px">{i+1}</div>'
        f'<div style="font-size:11.5px;margin-top:18px;line-height:1.35">{t}</div></div>' for i, t in enumerate(items))
    cols = len(items)
    inner = (f'<div class="k" style="color:#000;opacity:.6">Module</div>'
             f'<div class="syne" style="font-size:300px;font-weight:800;line-height:.8;letter-spacing:-.06em;margin-top:34px;color:{ink}">{mod}</div>'
             f'<h2 style="font-size:58px;font-weight:800;letter-spacing:-.04em;line-height:.92;margin-top:38px;color:#000">{title}</h2>'
             f'<p style="color:#000;font-size:14px;max-width:470px;margin-top:24px">{intro}</p>'
             f'<div style="position:absolute;left:58px;right:58px;bottom:78px;display:grid;grid-template-columns:repeat({cols},1fr);gap:9px">{boxes}</div>')
    return page(inner, pn, f"Module {mod}", bg=color, dark=False)


def ease_io(x):
    return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2


def curve_svg(kind, color, w=300, h=190, label=True, axis="#ffffff"):
    pad = 10
    if kind == "lin":
        path = f"M{pad} {h-pad} L{w-pad} {pad}"
    else:
        ctrl = {"io": (0.5, 0, 0.5, 1), "out": (0.16, 1, 0.3, 1), "in": (0.7, 0, 0.84, 0), "back": (0.34, 1.56, 0.64, 1)}[kind]
        X = lambda v: pad + v * (w - 2 * pad)
        Y = lambda v: h - pad - v * (h - 2 * pad)
        path = f"M{X(0)} {Y(0)} C {X(ctrl[0])} {Y(ctrl[1])}, {X(ctrl[2])} {Y(ctrl[3])}, {X(1)} {Y(1)}"
    lab = (f'<text x="{w-pad}" y="{h-pad-6}" fill="#9A9A96" font-size="10" text-anchor="end" font-family="Sat">temps</text>'
           f'<text x="{pad+6}" y="{pad+10}" fill="#9A9A96" font-size="10" font-family="Sat">position</text>') if label else ""
    return (f'<svg viewBox="0 0 {w} {h}" style="width:100%;display:block;overflow:visible"><path d="M{pad} {h-pad}H{w-pad}M{pad} {h-pad}V{pad}" stroke="{axis}" stroke-opacity=".22"/>'
            f'{lab}<path d="{path}" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round"/></svg>')


def spacing_svg(fn, color, n=12, w=300):
    dots = "".join(f'<circle cx="{10+(w-20)*fn(i/(n-1)):.1f}" cy="14" r="6" fill="{color}" opacity="{0.3+0.7*i/(n-1):.2f}"/>' for i in range(n))
    return f'<svg viewBox="0 0 {w} 28" style="width:100%;display:block">{dots}</svg>'


def phone(inner, w=170, h=340, frame="#000", r=30):
    return (f'<div style="width:{w}px;background:{frame};border-radius:{r}px;padding:6px;box-shadow:0 20px 40px -20px #000">'
            f'<div style="height:{h}px;border-radius:{r-6}px;overflow:hidden;position:relative">{inner}</div></div>')


def budget_screen(fond, surf, txt, acc, title_font="Syne", tw=800, big=30, acc_txt="#000", amount="526 €"):
    rows = "".join(
        f'<div style="display:flex;justify-content:space-between;align-items:center;background:{surf};border-radius:9px;padding:7px 9px;margin-top:6px;font-size:9px;color:{txt}">'
        f'<span style="display:flex;align-items:center;gap:6px"><i style="width:12px;height:12px;border-radius:4px;background:{acc};display:inline-block;opacity:{o}"></i>{n}</span>'
        f'<b style="font-family:{title_font};color:{txt}">{v} €</b></div>' for n, v, o in [("Courses", "312", 1), ("Transport", "86", .6), ("Loisirs", "128", .35)])
    return (f'<div style="background:{fond};height:100%;padding:28px 11px 11px;color:{txt};position:relative">'
            f'<div style="font-size:7.5px;letter-spacing:.14em;text-transform:uppercase;opacity:.6">Ce mois-ci</div>'
            f'<div style="font-family:{title_font};font-weight:{tw};font-size:{big}px;letter-spacing:-.03em;margin-top:2px;line-height:1.05">{amount}</div>'
            f'<div style="height:5px;border-radius:9px;background:{surf};margin-top:8px"><div style="width:64%;height:100%;border-radius:9px;background:{acc}"></div></div>'
            f'{rows}<div style="position:absolute;left:11px;right:11px;bottom:11px;background:{acc};color:{acc_txt};border-radius:99px;text-align:center;padding:8px;font-size:9.5px;font-weight:700">Ajouter une dépense</div></div>')


def prompt(title, text, color=O):
    return (f'<div class="prompt"><i style="background:{color}"></i><div><div class="pt">{title}</div>'
            f'<div class="px">« {text} »</div></div></div>')


def steps(items, start=1):
    return "".join(f'<div class="step"><div class="n">{i+start}</div><p>{t}</p></div>' for i, t in enumerate(items))


def ul(items):
    return '<ul class="ul">' + "".join(f"<li>{t}</li>" for t in items) + "</ul>"


def wave(n=120, seed=3, w=640, h=60, color=O, gaps=(), dur=10.0):
    import random
    random.seed(seed)
    bars = []
    bw = w / n
    for i in range(n):
        t = dur * i / n
        silent = any(a <= t <= b for a, b in gaps)
        amp = 2 if silent else (6 + random.random() * (h / 2 - 8)) * (0.6 + 0.4 * math.sin(i * 0.7) ** 2)
        bars.append(f'<rect x="{i*bw+bw*0.15:.1f}" y="{h/2-amp:.1f}" width="{bw*0.7:.1f}" height="{2*amp:.1f}" rx="{bw*0.35:.1f}" fill="{color}" opacity="{0.25 if silent else 1}"/>')
    return f'<svg viewBox="0 0 {w} {h}" style="width:100%;display:block">{"".join(bars)}</svg>'
