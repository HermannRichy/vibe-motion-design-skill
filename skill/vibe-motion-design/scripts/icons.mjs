#!/usr/bin/env node
// Icones issues de bibliotheques reconnues (jamais de SVG dessine a la main).
// Bibliotheques : tabler (outline, filled), phosphor (thin, light, regular, bold, fill, duotone), lucide.
// Installation une fois dans le dossier de travail :
//   pnpm add @tabler/icons @phosphor-icons/core lucide-static     (ou npm i ...)
//
//   node icons.mjs --search wallet                         cherche dans les 3 bibliotheques
//   node icons.mjs --lib tabler --style outline --names wallet,bolt,chart-line --dir scene/icons
//   node icons.mjs --lib phosphor --style bold --names wallet,lightning --dir scene/icons
//   node icons.mjs --lib lucide --names wallet,zap --dir scene/icons --stroke 1.75
//
// Les fichiers copies gardent currentColor : la couleur vient du CSS (color: var(--accent)).
// Une seule bibliotheque et un seul style par video.
// Le script ecrit aussi ../icons.js (a cote du dossier d'icones) pour la page : V.icon("wallet").
import fs from "node:fs";
import path from "node:path";

const a = Object.fromEntries(process.argv.slice(2).reduce((acc, x, i, arr) => {
  if (x.startsWith("--")) acc.push([x.slice(2), arr[i + 1] && !arr[i + 1].startsWith("--") ? arr[i + 1] : "1"]);
  return acc;
}, []));

function nm(p) {
  for (const base of [process.cwd(), path.dirname(new URL(import.meta.url).pathname)]) {
    let d = base;
    for (let k = 0; k < 6; k++) {
      const c = path.join(d, "node_modules", p);
      if (fs.existsSync(c)) return c;
      d = path.dirname(d);
    }
  }
  return null;
}

const LIBS = {
  tabler: (style = "outline") => ({ dir: nm(`@tabler/icons/icons/${style}`), file: (n) => `${n}.svg` }),
  phosphor: (style = "regular") => ({ dir: nm(`@phosphor-icons/core/assets/${style}`), file: (n) => (style === "regular" ? `${n}.svg` : `${n}-${style}.svg`) }),
  lucide: () => ({ dir: nm("lucide-static/icons"), file: (n) => `${n}.svg` }),
};

if (a.search) {
  const q = a.search.toLowerCase();
  for (const [lib, f] of Object.entries(LIBS)) {
    const { dir } = f();
    if (!dir) { console.log(`${lib}: non installe`); continue; }
    const hits = fs.readdirSync(dir).filter((x) => x.includes(q)).map((x) => x.replace(/(-(bold|fill|thin|light|duotone))?\.svg$/, "")).slice(0, 25);
    console.log(`${lib}: ${hits.join(", ") || "aucun resultat"}`);
  }
  process.exit(0);
}

const lib = a.lib || "tabler";
const { dir, file } = LIBS[lib](a.style);
if (!dir) { console.error(`Bibliotheque ${lib} absente. Installer : pnpm add @tabler/icons @phosphor-icons/core lucide-static`); process.exit(1); }
const out = a.dir || "icons";
fs.mkdirSync(out, { recursive: true });
const js = {};
for (const n of (a.names || "").split(",").map((s) => s.trim()).filter(Boolean)) {
  const src = path.join(dir, file(n));
  if (!fs.existsSync(src)) { console.error(`introuvable : ${lib}/${n} (essayer --search ${n})`); continue; }
  let svg = fs.readFileSync(src, "utf8").replace(/<!--.*?-->\s*/gs, "");
  if (a.stroke) svg = svg.replace(/stroke-width="[^"]*"/, `stroke-width="${a.stroke}"`);
  fs.writeFileSync(path.join(out, `${n}.svg`), svg);
  js[n] = svg.replace(/\s+/g, " ").trim();
  console.log("OK", path.join(out, `${n}.svg`));
}
// icons.js : les icones disponibles dans la page via V.icon("nom") (fusionne avec l'existant)
const jsPath = path.join(out, "..", "icons.js");
let prev = {};
if (fs.existsSync(jsPath)) { try { prev = JSON.parse(fs.readFileSync(jsPath, "utf8").replace(/^window\.ICONS = /, "").replace(/;\s*$/, "")); } catch {} }
fs.writeFileSync(jsPath, "window.ICONS = " + JSON.stringify({ ...prev, ...js }, null, 1) + ";\n");
console.log("OK", jsPath);
