#!/usr/bin/env python3
"""Genere guide/Vibe-Motion-Design-Guide.pdf a partir de GUIDE.md (Chrome via Playwright)."""
import os, subprocess, markdown
H = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(H, "..", "skill", "vibe-motion-design", "assets", "fonts")
md = open(os.path.join(H, "GUIDE.md"), encoding="utf-8").read()
parts = md.split("\n---\n", 1)
cover_md, body_md = parts[0], parts[1]
body = markdown.markdown(body_md, extensions=["tables"])
html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{os.path.abspath(FONTS)}/fonts.css">
<style>
@page {{ size: A4; margin: 22mm 20mm 22mm 20mm; }}
@page :first {{ margin: 0; }}
:root {{ --fond:#F4F2EE; --encre:#141414; --gris:#6B6B6B; --accent:#FF5A1F; }}
* {{ box-sizing:border-box; }}
body {{ font-family:"Manrope Variable",sans-serif; color:var(--encre); font-size:10.6pt; line-height:1.6; margin:0; }}
.cover {{ height:297mm; background:var(--fond); padding:28mm 22mm; display:flex; flex-direction:column; justify-content:space-between; page-break-after:always; }}
.cover .k {{ font-weight:600; letter-spacing:.16em; text-transform:uppercase; font-size:9pt; color:var(--gris); }}
.cover h1 {{ font-family:"Space Grotesk Variable"; font-weight:700; font-size:58pt; letter-spacing:-.04em; line-height:.92; margin:0; }}
.cover h1 span {{ color:var(--accent); }}
.cover p {{ font-size:14pt; max-width:120mm; color:#333; }}
.cover .bar {{ height:6mm; width:38mm; background:var(--accent); border-radius:3mm; }}
h2 {{ font-family:"Space Grotesk Variable"; font-weight:700; font-size:20pt; letter-spacing:-.02em; margin:0 0 4mm; padding-top:2mm; page-break-after:avoid; break-inside:avoid; }}
h2 {{ background:linear-gradient(var(--accent),var(--accent)) no-repeat 0 0 / 12mm 1.6mm; padding-top:7mm !important; }}
h2:not(:first-child) {{ margin-top:12mm; }}
p {{ margin:0 0 3mm; }}
strong {{ font-weight:750; }}
ul, ol {{ padding-left:6mm; margin:0 0 4mm; }}
li {{ margin-bottom:1.6mm; }}
blockquote {{ margin:0 0 4mm; padding:3.2mm 4.5mm; background:var(--fond); border-radius:3mm; border-left:1.4mm solid var(--accent); font-size:10pt; page-break-inside:avoid; }}
blockquote p {{ margin:0; }}
p:has(+ blockquote) {{ break-after:avoid; page-break-after:avoid; }}
code {{ font-family:"JetBrains Mono Variable"; font-size:9pt; background:#EEE; padding:.2mm 1.2mm; border-radius:1mm; }}
</style></head><body>
<section class="cover"><div class="k">Formation · Guide pratique</div>
<div><h1>Vibe<br>Motion<br><span>Design.</span></h1>
<p>Créer des vidéos motion design de niveau pro avec Claude et ElevenLabs, sans savoir coder.</p></div>
<div class="bar"></div></section>
{body}</body></html>"""
src = os.path.join(H, "build", "guide.html")
open(src, "w", encoding="utf-8").write(html)
js = f"""
const {{ chromium }} = require('playwright-core');
(async () => {{
  const b = await chromium.launch({{ executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome' }});
  const p = await b.newPage(); await p.goto('file://{src}'); await p.evaluate(() => document.fonts.ready);
  await p.pdf({{ path: '{os.path.join(H, "Vibe-Motion-Design-Guide.pdf")}', format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;font-size:8px;color:#999;text-align:center;font-family:sans-serif"><span class="pageNumber"></span></div>' }});
  await b.close();
}})();"""
subprocess.run(["node", "-e", js], check=True, cwd=os.environ.get("NODE_DIR", os.getcwd()))
print("OK guide PDF")
