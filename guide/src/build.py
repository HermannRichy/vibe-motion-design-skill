#!/usr/bin/env python3
"""Construit le guide : src/guide.html puis Vibe-Motion-Design-Guide.pdf (et des apercus PNG).

  python3 guide/src/build.py            PDF complet
  python3 guide/src/build.py --png 1,5  apercus des pages 1 et 5 dans src/apercus/
Prerequis : playwright-core (npm), Chrome, polices dans src/fonts (Satoshi a telecharger sur fontshare.com).
"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import CSS
from pages_a import PAGES_A
try:
    from pages_b import PAGES_B
except ImportError:
    PAGES_B = []

H = os.path.dirname(os.path.abspath(__file__))
pages = [f() for f in PAGES_A + PAGES_B]
html = f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Vibe Motion Design</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
src = os.path.join(H, "guide.html")
open(src, "w", encoding="utf-8").write(html)
out = os.path.join(H, "..", "Vibe-Motion-Design-Guide.pdf")
png = sys.argv[sys.argv.index("--png") + 1] if "--png" in sys.argv else ""
js = f"""
const {{ chromium }} = require('playwright-core');
(async () => {{
  const b = await chromium.launch({{ executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome' }});
  const p = await b.newPage({{ viewport: {{ width: 794, height: 1123 }}, deviceScaleFactor: 1.5 }});
  await p.goto('file://{src}'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  // ajuste chaque page : agrandit le contenu pour remplir la page, ou le reduit s'il deborde
  await p.evaluate(() => {{ for (const s of document.querySelectorAll('section.page.fit')) {{
    const el = s.querySelector('.inner'); const avail = s.clientHeight - 60 - 96;
    let z = 1; el.style.zoom = 1; el.style.width = '100%';
    for (let k = 0; k < 8; k++) {{ const h = el.scrollHeight * z; const nz = Math.max(0.8, Math.min(1.22, z * avail / h)); if (Math.abs(nz - z) < 0.004) break; z = nz; el.style.zoom = z; el.style.width = (100 / z) + '%'; }}
  }} }}); await p.waitForTimeout(200);
  const want = '{png}'.split(',').filter(Boolean).map(Number);
  if (want.length) {{
    require('fs').mkdirSync('{H}/apercus', {{ recursive: true }});
    const secs = await p.$$('section.page');
    for (const n of want) await secs[n - 1].screenshot({{ path: '{H}/apercus/p' + String(n).padStart(2, '0') + '.png' }});
  }} else {{
    await p.pdf({{ path: '{out}', printBackground: true, preferCSSPageSize: true }});
  }}
  await b.close();
}})();"""
subprocess.run(["node", "-e", js], check=True, cwd=os.environ.get("NODE_DIR", os.getcwd()))
print("OK", f"{len(pages)} pages", "apercus" if png else out)
