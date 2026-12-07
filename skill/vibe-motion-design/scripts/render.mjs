#!/usr/bin/env node
// Rendu image par image d'une page d'animation (template du kit) en video.
//
// Contrat de la page : window.READY (Promise, polices et images chargees),
// window.DURATION (secondes), window.seek(t) (place tout a l'instant t).
// La page lit ?w=1080&h=1920 (taille) et ?alpha=1 (fond transparent).
//
// Exemples :
//   node render.mjs --page scene/index.html --out video.mp4
//   node render.mjs --page scene/index.html --out video.mp4 --w 1920 --h 1080 --sub 6 --jobs 4
//   node render.mjs --page scene/index.html --stills 0.5,3.2,7.8 --dir planches
//   node render.mjs --page overlay/index.html --out overlay.mov --alpha     (mode rushs)
//   node render.mjs --page scene/index.html --out extrait.mp4 --from 8 --to 16  (corriger un morceau)
//
// Options : --fps 30, --sub 6 (sous-images par image pour le flou de mouvement ; 8 a 10 si des
// copies fantomes apparaissent sur un mouvement tres rapide, 1 pour un apercu rapide), --jobs 4 (morceaux en parallele), --scale 0.5 (apercu).
import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const args = Object.fromEntries(
  process.argv.slice(2).reduce((acc, a, i, arr) => {
    if (a.startsWith("--")) acc.push([a.slice(2), arr[i + 1] && !arr[i + 1].startsWith("--") ? arr[i + 1] : "1"]);
    return acc;
  }, [])
);
const num = (k, d) => (args[k] !== undefined ? Number(args[k]) : d);
const FPS = num("fps", 30), SUB = Math.max(1, num("sub", 6)), JOBS = Math.max(1, num("jobs", 4));
const W = num("w", 1080), H = num("h", 1920), SCALE = num("scale", 1);
const ALPHA = args.alpha === "1";
const SEEK_TIMEOUT = 15000;

function loadPlaywright() {
  for (const name of ["playwright-core", "playwright"]) {
    try { return require(name); } catch {}
    try { return require(path.join(process.cwd(), "node_modules", name)); } catch {}
  }
  console.error("Playwright introuvable. Installer : pnpm add playwright-core   (ou npm i playwright-core)");
  process.exit(1);
}

function chromePath() {
  const c = [process.env.CHROME_PATH, "/usr/bin/google-chrome", "/usr/bin/google-chrome-stable",
    "/usr/bin/chromium", "/usr/bin/chromium-browser",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "C:/Program Files/Google/Chrome/Application/chrome.exe"].filter(Boolean);
  return c.find((p) => fs.existsSync(p));
}

async function openPage() {
  const { chromium } = loadPlaywright();
  const exe = chromePath();
  const browser = await chromium.launch({ executablePath: exe, args: ["--force-color-profile=srgb", "--disable-gpu-vsync", "--font-render-hinting=none"] });
  const page = await browser.newPage({ viewport: { width: Math.round(W * SCALE), height: Math.round(H * SCALE) }, deviceScaleFactor: 1 });
  page.on("pageerror", (e) => console.error("[page]", e.message));
  const url = pathToFileURL(path.resolve(args.page)).href + `?w=${W}&h=${H}&scale=${SCALE}${ALPHA ? "&alpha=1" : ""}`;
  await page.goto(url, { waitUntil: "domcontentloaded" });
  await page.waitForFunction(() => window.READY !== undefined, null, { timeout: 20000 });
  await page.evaluate(() => window.READY);
  await page.waitForTimeout(1500);
  const duration = await page.evaluate(() => window.DURATION);
  return { browser, page, duration };
}

async function seek(page, t) {
  let timer;
  const to = new Promise((_, rej) => (timer = setTimeout(() => rej(new Error(`seek(${t.toFixed(3)}) bloque`)), SEEK_TIMEOUT)));
  await Promise.race([page.evaluate((tt) => window.seek(tt), t), to]);
  clearTimeout(timer);
}

async function shot(page) {
  return ALPHA ? page.screenshot({ type: "png", omitBackground: true }) : page.screenshot({ type: "jpeg", quality: 92 });
}

function ffmpegFor(out) {
  const vf = [];
  if (SUB > 1) vf.push(`tmix=frames=${SUB}`, `select='eq(mod(n\\,${SUB})\\,${SUB - 1})'`, `setpts=N/${FPS}/TB`);
  if (SCALE !== 1) vf.push(`scale=${W}:${H}:flags=lanczos`);
  const enc = ALPHA
    ? ["-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le"]
    : ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p"];
  if (!ALPHA) vf.push("format=yuv420p");
  const a = ["-y", "-v", "error", "-f", "image2pipe", "-framerate", String(FPS * SUB), "-c:v", ALPHA ? "png" : "mjpeg", "-i", "-",
    ...(vf.length ? ["-vf", vf.join(",")] : []), "-r", String(FPS), ...enc, "-f", ALPHA ? "mov" : "mp4", out];
  return spawn("ffmpeg", a, { stdio: ["pipe", "inherit", "inherit"] });
}

async function worker(f0, f1, out) {
  const { browser, page } = await openPage();
  const tmp = out + ".part";
  const ff = ffmpegFor(tmp);
  const done = new Promise((res) => ff.on("close", res));
  const write = (buf) => new Promise((res) => (ff.stdin.write(buf) ? res() : ff.stdin.once("drain", res)));
  for (let i = f0; i < f1; i++) {
    for (let j = 0; j < SUB; j++) {
      const t = Math.max(0, i / FPS + (j - (SUB - 1) / 2) / (FPS * SUB));
      await seek(page, t);
      await write(await shot(page));
    }
  }
  ff.stdin.end();
  const code = await done;
  await browser.close();
  if (code !== 0) { console.error(`ffmpeg a echoue (${code}) pour ${out}`); process.exit(1); }
  fs.renameSync(tmp, out);
}

async function stills(times, dir) {
  fs.mkdirSync(dir, { recursive: true });
  const { browser, page } = await openPage();
  for (const t of times) {
    await seek(page, t);
    const f = path.join(dir, `t${t.toFixed(2).padStart(6, "0")}.png`);
    await page.screenshot({ path: f, type: "png", omitBackground: ALPHA });
    console.log(f);
  }
  await browser.close();
}

function run(cmd, a) {
  return new Promise((res, rej) => {
    const p = spawn(cmd, a, { stdio: "inherit" });
    p.on("close", (c) => (c === 0 ? res() : rej(new Error(`${cmd} -> ${c}`))));
  });
}

async function main() {
  if (!args.page) { console.error("--page requis"); process.exit(1); }
  if (args.stills) return stills(args.stills.split(",").map(Number), args.dir || "planches");
  if (args.worker) { const [a, b] = args.worker.split(":").map(Number); return worker(a, b, args.out); }
  const out = args.out || "video.mp4";
  const probe = await openPage();
  const dur = probe.duration; await probe.browser.close();
  const from = num("from", 0), to = Math.min(num("to", dur), dur);
  const F0 = Math.round(from * FPS), F1 = Math.round(to * FPS);
  const n = Math.min(JOBS, Math.max(1, Math.ceil((F1 - F0) / (FPS * 2))));
  const step = Math.ceil((F1 - F0) / n);
  const ext = ALPHA ? ".mov" : ".mp4";
  const parts = [];
  const t0 = Date.now();
  console.log(`Rendu ${W}x${H} ${FPS} i/s, ${SUB} sous-images, ${((F1 - F0) / FPS).toFixed(1)} s en ${n} morceau(x)`);
  const self = fileURLToPath(import.meta.url);
  const passthrough = ["--page", args.page, "--fps", FPS, "--sub", SUB, "--w", W, "--h", H, "--scale", SCALE].map(String);
  if (ALPHA) passthrough.push("--alpha", "1");
  await Promise.all(Array.from({ length: n }, (_, k) => {
    const a = F0 + k * step, b = Math.min(F1, a + step);
    const p = `${out}.chunk${String(k).padStart(2, "0")}${ext}`;
    parts.push(p);
    return run(process.execPath, [self, ...passthrough, "--worker", `${a}:${b}`, "--out", p]);
  }));
  const list = `${out}.list.txt`;
  fs.writeFileSync(list, parts.map((p) => `file '${path.resolve(p)}'`).join("\n"));
  const tmp = out + ".tmp" + ext;
  await run("ffmpeg", ["-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", list, "-c", "copy", ...(ALPHA ? [] : ["-movflags", "+faststart"]), tmp]);
  fs.renameSync(tmp, out);
  for (const p of parts) fs.rmSync(p, { force: true });
  fs.rmSync(list, { force: true });
  console.log(`OK ${out} en ${((Date.now() - t0) / 1000).toFixed(0)} s`);
}

main().catch((e) => { console.error(e); process.exit(1); });
