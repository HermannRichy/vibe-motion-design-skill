/* Vidéo de présentation de la formation Vibe Motion Design (9:16, 31 s).
 * DA : Syne 800 (titres), Satoshi (texte), noir #0B0B0B, orange #FF5B23, cyan #18CCCD.
 * Règles : ease-in-out, flou au rendu, raccords (carte -> cercle -> fond, fond -> pastille,
 * téléphone qui pivote, onde qui devient ligne de temps, pages -> couverture), son calé sur la voix.
 */
window.buildScenes = function (V) {
  const tl = V.tl, P = V.px, T = window.TIMING;
  const O = "#FF5B23", C = "#18CCCD", B = "#0B0B0B", W = "#F5F5F3", G = "#9A9A96";
  const S = V.$("#scenes");
  const norm = (s) => s.toLowerCase().replace(/[^\p{L}\p{N}]/gu, "");
  const at = (pi, w) => { const m = T.phrases[pi].mots.find((x) => norm(x.m) === norm(w)); return m ? m.debut : T.phrases[pi].debut; };
  const sc = (i) => T.phrases[i].debut, ec = (i) => T.phrases[i].fin;
  const END = T.duree + 1.2;
  window.DURATION = END;
  tl.set({}, {}, END);
  const el = (h, p = S) => V.el(h, p);
  const vis = (e, t, on = true) => tl.set(e, { autoAlpha: on ? 1 : 0 }, t);
  // repères son : chaque bruitage est posé sur l'événement visuel qu'il accompagne
  window.SFX = [];
  const sfx = (t, fichier, gain, opt = {}) => window.SFX.push({ t: +t.toFixed(3), fichier, gain, ...opt });

  // ---------- fond permanent : grain + repère trois carrés ----------
  const bg = V.$("#bg");
  const grain = el(`<div class="grain" style="opacity:.06;mix-blend-mode:screen"></div>`, bg);
  V.loop((t) => { grain.style.transform = `translate(${(Math.floor(t * 12) % 7) * 9}px, ${(Math.floor(t * 12) % 5) * 11}px)`; });
  const mark = el(`<div style="position:absolute;top:${P(150)};right:${P(80)};display:flex;gap:${P(6)};z-index:40">
    <i style="width:${P(16)};height:${P(16)};background:${O}"></i><i style="width:${P(16)};height:${P(16)};background:${C}"></i><i style="width:${P(16)};height:${P(16)};background:${W}"></i></div>`);
  tl.from(mark.children, { scale: 0, duration: 0.4, ease: "back.out(2)", stagger: 0.06 }, 0.2);

  // =====================================================================
  // 1. ACCROCHE : une « vidéo IA » générique, puis « ÇA FAIT IA ? »
  // =====================================================================
  const s1 = el(`<div class="layer"></div>`);
  const gen = el(`<div style="position:absolute;left:${P(110)};top:${P(300)};width:${P(860)};height:${P(560)};border-radius:${P(36)};overflow:hidden;background:#15131f">
      <div class="b1" style="position:absolute;width:${P(520)};height:${P(520)};border-radius:50%;background:#7b4dff;filter:blur(${P(70)});left:${P(-60)};top:${P(-80)};opacity:.85"></div>
      <div class="b2" style="position:absolute;width:${P(480)};height:${P(480)};border-radius:50%;background:#2fa8ff;filter:blur(${P(80)});right:${P(-80)};bottom:${P(-120)};opacity:.8"></div>
      <div class="gt" style="position:absolute;left:${P(60)};top:${P(200)};font-family:Arial;font-weight:700;font-size:${P(64)};color:#fff;line-height:1.05">Révolutionnez<br>votre contenu ✨</div>
      <div style="position:absolute;left:${P(60)};bottom:${P(50)};width:${P(260)};height:${P(64)};border-radius:${P(14)};background:linear-gradient(90deg,#7b4dff,#2fa8ff)"></div>
    </div>`, s1);
  const strike = el(`<div style="position:absolute;left:${P(70)};top:${P(560)};width:${P(940)};height:${P(34)};background:${O};border-radius:${P(6)};transform-origin:0 50%;rotate:-8deg;z-index:3"></div>`, s1);
  const hook = el(`<div style="position:absolute;left:${P(90)};top:${P(900)};font-family:'Syne Variable';font-weight:800;text-transform:uppercase;letter-spacing:-.045em;line-height:.86">
      <div style="overflow:hidden"><div class="h1" style="font-size:${P(132)};color:${W}">Ça fait</div></div>
      <div style="overflow:hidden"><div class="h2" style="font-size:${P(196)};color:${O}">IA ?</div></div></div>`, s1);
  const timer = el(`<div style="position:absolute;right:${P(110)};top:${P(250)};z-index:4;background:${W};color:#000;border-radius:999px;padding:${P(14)} ${P(26)};font-weight:800;font-size:${P(36)};white-space:nowrap;display:flex;gap:${P(10)};align-items:center">${V.icon("clock", P(36))}<span class="n">0,0</span> s</div>`, s1);
  // la carte générique arrive en mouvement linéaire saccadé (volontairement « mauvais »)
  tl.fromTo(gen, { autoAlpha: 0, y: P(40) }, { autoAlpha: 1, y: 0, duration: 0.5, ease: "power2.out" }, 0.1);
  sfx(0.12, "whoosh-02.mp3", 0.18);
  V.loop((t) => {
    const k = Math.floor(t * 8) / 8; // saccades à 8 i/s
    V.$(".gt", gen).style.transform = `translateX(${(k % 2) * 14 * V.u}px)`;
    V.$(".b1", gen).style.transform = `translate(${Math.sin(k * 2) * 60 * V.u}px, ${Math.cos(k * 2) * 40 * V.u}px)`;
    V.$(".b2", gen).style.transform = `translate(${Math.cos(k * 1.7) * 60 * V.u}px, ${Math.sin(k * 1.7) * 40 * V.u}px)`;
  });
  const tIA = at(0, "IA");
  tl.from(V.$(".h1", hook), { yPercent: 110, duration: 0.5, ease: "expo.out" }, tIA - 0.32);
  sfx(tIA - 0.06, "impact-02.mp3", 0.26, { duree_max: 1.4 });
  tl.from(V.$(".h2", hook), { yPercent: 110, scale: 1.2, duration: 0.55, ease: "back.out(1.6)", transformOrigin: "0% 100%" }, tIA - 0.08);
  const tDeux = at(0, "deux");
  tl.fromTo(timer, { scale: 0, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: 0.45, ease: "back.out(1.8)" }, tDeux - 0.25);
  sfx(tDeux - 0.22, "clic-01.mp3", 0.35);
  const tc = { v: 0 };
  tl.to(tc, { v: 2, duration: 0.9, ease: "power1.inOut", onUpdate: () => (V.$(".n", timer).textContent = tc.v.toFixed(1).replace(".", ",")) }, tDeux - 0.1);
  tl.fromTo(strike, { scaleX: 0 }, { scaleX: 1, duration: 0.45, ease: "expo.out" }, at(0, "secondes") + 0.15);
  sfx(at(0, "secondes") + 0.15, "swipe-01.mp3", 0.3);
  sfx(sc(1) - 0.35, "whoosh-02.mp3", 0.22);
  // sortie : tout part vers le haut, la carte rétrécit
  const t1out = sc(1) - 0.35;
  tl.to([gen, strike, timer], { y: -P(260), autoAlpha: 0, duration: 0.5, ease: "power3.in", stagger: 0.04 }, t1out);
  tl.to(hook, { y: -P(160), autoAlpha: 0, duration: 0.45, ease: "power3.in" }, t1out + 0.08);

  // =====================================================================
  // 2. DÉJÀ VU : trois cartes qui tombent, puis une carte orange
  // =====================================================================
  const s2 = el(`<div class="layer"></div>`);
  const card = (txt, sub, inner, x, y, r) => el(`<div style="position:absolute;left:${P(x)};top:${P(y)};width:${P(740)};height:${P(330)};rotate:${r}deg;background:#1B1B1B;border:${P(2)} solid #2A2A2A;border-radius:${P(36)};padding:${P(36)};box-shadow:0 30px 60px -20px #000">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:${P(20)}"><div style="font-family:'Syne Variable';font-weight:800;font-size:${P(36)};letter-spacing:-.03em;white-space:nowrap">${txt}</div>
      <div style="font-size:${P(20)};font-weight:800;letter-spacing:.12em;color:#000;background:${W};border-radius:999px;padding:${P(9)} ${P(18)};white-space:nowrap;flex:none">DÉJÀ VU</div></div>
      <div style="font-size:${P(26)};color:${G};margin-top:${P(6)};white-space:nowrap">${sub}</div><div style="margin-top:${P(30)}">${inner}</div></div>`, s2);
  const bars = Array.from({ length: 26 }, (_, i) => `<i style="display:inline-block;width:${P(10)};margin-right:${P(8)};height:${P(20 + 60 * Math.abs(Math.sin(i * 1.3)))};background:${G};border-radius:${P(5)};vertical-align:middle"></i>`).join("");
  const c1 = card("Mêmes sons", "Le whoosh que tout le monde utilise", `<div style="white-space:nowrap">${bars}</div>`, 90, 290, -6);
  const c2 = card("Mêmes polices", "Arial, Montserrat, Poppins", `<div style="font-family:Arial;font-weight:700;font-size:${P(84)};color:${W}">Aa Bb Cc</div>`, 250, 550, 5);
  const c3 = card("Mêmes couleurs", "Le dégradé violet bleu", `<div style="height:${P(90)};border-radius:${P(20)};background:linear-gradient(90deg,#7b4dff,#2fa8ff)"></div>`, 70, 810, -3);
  [[c1, at(1, "sons")], [c2, at(1, "polices")], [c3, at(1, "couleurs")]].forEach(([c, t]) => {
    sfx(t + 0.2, "papier-01.mp3", 0.32, { duree_max: 0.6 });
    tl.fromTo(c, { y: -P(900), autoAlpha: 0, rotate: "+=14" }, { y: 0, autoAlpha: 1, rotate: "-=14", duration: 0.6, ease: "back.out(1.3)" }, t - 0.3);
  });
  // la quatrième carte, orange, arrive et s'ouvre en cercle (raccord vers la promesse)
  const t2 = ec(1) + 0.15;
  const oc = el(`<div style="position:absolute;left:${P(420)};top:${P(1080)};width:${P(240)};height:${P(240)};border-radius:${P(40)};background:${O};z-index:5;display:flex;align-items:center;justify-content:center">${V.icon("sparkles", P(100), "#000")}</div>`, s2);
  tl.fromTo(oc, { scale: 0, rotate: -30, autoAlpha: 0 }, { scale: 1, rotate: 0, autoAlpha: 1, duration: 0.5, ease: "back.out(1.7)" }, t2);
  sfx(t2 + 0.05, "pop-02.mp3", 0.32);
  tl.to([c1, c2, c3], { scale: 0.92, autoAlpha: 0.25, duration: 0.5, ease: "power2.inOut" }, t2);

  // =====================================================================
  // 3. PROMESSE : fond orange, Vibe Motion Design
  // =====================================================================
  const s3 = el(`<div class="layer" style="background:${O};clip-path:circle(0% at 50% 62%)"></div>`);
  const tOpen = sc(2) - 0.55;
  sfx(tOpen + 0.45, "whoosh-01.mp3", 0.3, { aligner: "pic", duree_max: 1.6 });
  tl.to(s3, { clipPath: "circle(150% at 50% 62%)", duration: 0.9, ease: "power3.inOut" }, tOpen);
  vis(s2, tOpen + 0.9, false);
  const subs = V.$("#subs");
  tl.set(subs, { "--sub-active": "#000", "--sub-key": "#000" }, tOpen + 0.5);
  const ttl = el(`<div style="position:absolute;left:${P(80)};top:${P(330)};font-family:'Syne Variable';font-weight:800;letter-spacing:-.05em;line-height:.84;color:#000">
      ${["Vibe", "Motion", "Design"].map((w) => `<div style="overflow:hidden"><div class="ln" style="font-size:${P(158)}">${w}</div></div>`).join("")}</div>`, s3);
  sfx(at(2, "Vibe") - 0.15, "clic-02.mp3", 0.25);
  tl.from(V.$$(".ln", ttl), { yPercent: 110, duration: 0.65, ease: "expo.out", stagger: 0.1 }, at(2, "Vibe") - 0.2);
  const chip = (html, bgc, fg, x, y) => el(`<div style="position:absolute;left:${P(x)};top:${P(y)};display:inline-flex;align-items:center;gap:${P(14)};padding:${P(22)} ${P(34)};border-radius:999px;background:${bgc};color:${fg};font-weight:800;font-size:${P(40)};white-space:nowrap">${html}</div>`, s3);
  const k1 = chip(`${V.icon("wand", P(40), O)}Niveau agence`, "#000", W, 80, 1010);
  const k2 = chip(`${V.icon("sparkles", P(40), "#000")}avec Claude`, W, "#000", 520, 1010);
  const k3 = chip(`${V.icon("code-off", P(40), "#000")}Sans coder`, C, "#000", 80, 1140);
  sfx(at(2, "agence") - 0.05, "pop-03.mp3", 0.28); sfx(at(2, "Claude") - 0.05, "pop-03.mp3", 0.25); sfx(at(2, "Sans") - 0.03, "pop-01.mp3", 0.28);
  tl.from(k1, { scale: 0.5, autoAlpha: 0, duration: 0.45, ease: "back.out(1.7)", transformOrigin: "0% 50%" }, at(2, "agence") - 0.1);
  tl.from(k2, { scale: 0.5, autoAlpha: 0, duration: 0.45, ease: "back.out(1.7)", transformOrigin: "0% 50%" }, at(2, "Claude") - 0.1);
  tl.from(k3, { scale: 0.5, autoAlpha: 0, rotate: -8, duration: 0.5, ease: "back.out(2)", transformOrigin: "0% 50%" }, at(2, "Sans") - 0.08);

  // =====================================================================
  // 4. DIRECTION ARTISTIQUE : le fond orange se replie en pastille, téléphone, palettes
  // =====================================================================
  const s4 = el(`<div class="layer"></div>`);
  vis(s4, 0, false);
  const tDA = sc(3) - 0.45;
  vis(s4, tDA);
  sfx(tDA + 0.1, "whoosh-03.mp3", 0.25, { duree_max: 1.4 });
  tl.to(s3, { clipPath: "circle(4% at 66.5% 66.5%)", duration: 0.75, ease: "power3.inOut" }, tDA);
  tl.to([ttl, k1, k2, k3], { autoAlpha: 0, duration: 0.3, ease: "power2.in" }, tDA);
  vis(s3, tDA + 0.78, false);
  tl.set(subs, { "--sub-active": O, "--sub-key": O }, tDA + 0.6);
  const pals = [
    { f: "#FFFFFF", s: "#F1F1F1", t: "#222", a: "#3B82F6", font: "Arial", n: "Par défaut" },
    { f: "#F2EFE8", s: "#FFFFFF", t: "#141414", a: C, font: "'Instrument Serif'", n: "Papier" },
    { f: "#0B0B0B", s: "#1B1B1B", t: W, a: O, font: "'Syne Variable'", n: "Nuit" }];
  const phone = el(`<div style="position:absolute;left:${P(295)};top:${P(230)};width:${P(490)};height:${P(960)};border-radius:${P(74)};background:#000;padding:${P(16)};box-shadow:0 60px 120px -40px #000, inset 0 0 0 ${P(3)} #2A2A2A;transform-style:preserve-3d">
      <div class="scr" style="position:relative;width:100%;height:100%;border-radius:${P(64)};overflow:hidden"></div>
      <div style="position:absolute;top:${P(40)};left:50%;width:${P(150)};height:${P(42)};margin-left:${P(-75)};border-radius:999px;background:#000;z-index:9"></div></div>`, s4);
  const wrap4 = el(`<div class="layer" style="perspective:${P(2600)}"></div>`, s4); wrap4.appendChild(phone);
  const scr = V.$(".scr", phone);
  const screens = pals.map((p, i) => el(`<div class="layer" style="background:${p.f};color:${p.t};padding:${P(120)} ${P(40)} ${P(40)}">
      <div style="font-size:${P(22)};letter-spacing:.16em;text-transform:uppercase;opacity:.6;font-family:Satoshi;font-weight:700">Ce mois-ci</div>
      <div style="font-family:${p.font};font-weight:${i === 1 ? 400 : 800};font-size:${P(i === 2 ? 70 : 92)};letter-spacing:-.03em;margin-top:${P(6)};white-space:nowrap">526 €</div>
      <div style="height:${P(14)};border-radius:99px;background:${p.s};margin-top:${P(20)}"><div style="width:64%;height:100%;border-radius:99px;background:${p.a}"></div></div>
      ${[["Courses", "312", 1], ["Transport", "86", .6], ["Loisirs", "128", .35]].map(([n, v, o]) => `<div style="display:flex;justify-content:space-between;align-items:center;background:${p.s};border-radius:${P(22)};padding:${P(26)} ${P(26)};margin-top:${P(16)};font-family:Satoshi;font-weight:700;font-size:${P(32)}"><span style="display:flex;align-items:center;gap:${P(16)}"><i style="width:${P(30)};height:${P(30)};border-radius:${P(9)};background:${p.a};opacity:${o}"></i>${n}</span><span style="font-family:${p.font}">${v} €</span></div>`).join("")}
      <div style="position:absolute;left:${P(40)};right:${P(40)};bottom:${P(44)};height:${P(110)};border-radius:999px;background:${p.a};color:${i === 2 ? "#000" : "#fff"};display:flex;align-items:center;justify-content:center;font-family:Satoshi;font-weight:800;font-size:${P(34)}">Ajouter une dépense</div></div>`, scr));
  const swatches = el(`<div style="position:absolute;left:${P(215)};top:${P(1215)};display:flex;gap:${P(18)}">${[B, "#1B1B1B", W, O, C].map((c) => `<i style="width:${P(115)};height:${P(115)};border-radius:${P(28)};background:${c};border:${P(2)} solid #333"></i>`).join("")}</div>`, s4);
  const pLabel = el(`<div style="position:absolute;left:0;right:0;top:${P(150)};height:${P(40)};font-size:${P(28)};font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:${G}">
      ${["Par défaut", "Papier", "Nuit · validée"].map((t) => `<span class="pl" style="position:absolute;left:0;right:0;text-align:center;white-space:nowrap">${t}</span>`).join("")}</div>`, s4);
  const pls = V.$$(".pl", pLabel);
  tl.fromTo(phone, { y: P(500), rotateX: 30, rotateY: -14, autoAlpha: 0 }, { y: 0, rotateX: 0, rotateY: 0, autoAlpha: 1, duration: 0.9, ease: "power3.out" }, tDA + 0.15);
  tl.from(swatches.children, { scale: 0, duration: 0.4, ease: "back.out(1.8)", stagger: 0.06 }, tDA + 0.55);
  tl.from(pLabel, { autoAlpha: 0, duration: 0.3 }, tDA + 0.4);
  vis(screens[1], 0, false); vis(screens[2], 0, false);
  const tP1 = at(3, "direction") - 0.1, tP2 = at(3, "artistique") + 0.1;
  sfx(tP1 + 0.05, "clic-03.mp3", 0.3); sfx(tP2 + 0.05, "clic-03.mp3", 0.3);
  [[1, tP1], [2, tP2]].forEach(([i, t]) => {
    tl.fromTo(screens[i], { clipPath: "inset(0 0 100% 0)", autoAlpha: 1 }, { clipPath: "inset(0 0 0% 0)", duration: 0.5, ease: "power3.inOut" }, t);
    tl.call(() => {}, [], t);
  });
  // les étiquettes se croisent en fondu (pas de changement de texte brutal)
  tl.set([pls[1], pls[2]], { autoAlpha: 0 }, 0);
  [[0, 1, tP1], [1, 2, tP2]].forEach(([a, b, t]) => {
    tl.to(pls[a], { autoAlpha: 0, y: -P(16), duration: 0.25, ease: "power2.in" }, t + 0.1);
    tl.fromTo(pls[b], { autoAlpha: 0, y: P(16) }, { autoAlpha: 1, y: 0, duration: 0.3, ease: "power2.out", immediateRender: false }, t + 0.3);
  });
  const stamp = el(`<div style="position:absolute;left:${P(560)};top:${P(960)};z-index:12;display:flex;align-items:center;gap:${P(12)};white-space:nowrap;background:${C};color:#000;font-family:'Syne Variable';font-weight:800;font-size:${P(54)};letter-spacing:-.02em;padding:${P(20)} ${P(34)};border-radius:${P(24)};rotate:-8deg;box-shadow:0 20px 40px -10px #000">${V.icon("circle-check", P(54), "#000")}Validé</div>`, s4);
  sfx(at(3, "validée") + 0.12, "declencheur-03.mp3", 0.32);
  tl.fromTo(stamp, { scale: 2.2, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: 0.45, ease: "back.out(1.5)" }, at(3, "validée") - 0.08);

  // =====================================================================
  // 5. VOIX : le téléphone pivote, l'écran montre la voix (onde réelle)
  // =====================================================================
  const tV = sc(4) - 0.4;
  tl.to([swatches, stamp, pLabel], { autoAlpha: 0, y: P(40), duration: 0.35, ease: "power2.in" }, tV - 0.1);
  tl.to(phone, { rotateY: 90, duration: 0.3, ease: "power2.in" }, tV);
  sfx(tV + 0.1, "swipe-02.mp3", 0.22, { duree_max: 0.8 });
  const vscr = el(`<div class="layer" style="background:#0B0B0B;display:flex;flex-direction:column;align-items:center;padding-top:${P(170)}">
      <div style="width:${P(190)};height:${P(190)};border-radius:50%;background:${O};display:flex;align-items:center;justify-content:center">${V.icon("microphone", P(96), "#000")}</div>
      <div style="font-family:'Syne Variable';font-weight:800;font-size:${P(48)};margin-top:${P(36)};letter-spacing:-.02em">Voix Vibe</div>
      <div style="font-family:Satoshi;font-size:${P(26)};color:${G};margin-top:${P(6)}">Voice Design · Eleven v3</div>
      <div class="vw" style="display:flex;align-items:center;gap:${P(7)};height:${P(240)};margin-top:${P(60)}">${Array.from({ length: 22 }, () => `<i style="width:${P(11)};border-radius:${P(6)};background:${C};height:${P(10)}"></i>`).join("")}</div></div>`, scr);
  vis(vscr, 0, false); vis(vscr, tV + 0.3);
  tl.fromTo(phone, { rotateY: -90 }, { rotateY: 0, duration: 0.4, ease: "power2.out", immediateRender: false }, tV + 0.3);
  const vbars = V.$$(".vw i", vscr);
  const rms = (t) => { const a = window.RMS || []; const i = Math.round(t * 30); return a[i] || 0; };
  V.loop((t) => { vbars.forEach((b, i) => { const v = rms(t - i * 0.012) * (0.55 + 0.45 * Math.abs(Math.sin(i * 1.7 + t * 3))); b.style.height = (10 + v * 220) * V.u + "px"; }); });
  const tags = [["Genre", "user", O, 70, 470], ["Âge", "clock", C, 760, 560], ["Accent", "map-pin", W, 40, 880], ["Ton", "mood-smile", O, 790, 960]];
  const tagEls = tags.map(([n, ic, c, x, y]) => el(`<div style="position:absolute;left:${P(x)};top:${P(y)};z-index:14;display:inline-flex;align-items:center;gap:${P(10)};background:${c};color:#000;border-radius:999px;padding:${P(16)} ${P(26)};font-weight:800;font-size:${P(34)};white-space:nowrap;box-shadow:0 16px 30px -10px #000">${V.icon(ic, P(34), "#000")}${n}</div>`, s4));
  const tTag = at(4, "taillée") - 0.1;
  tagEls.forEach((e, i) => sfx(tTag + i * 0.16 + 0.05, "pop-02.mp3", 0.2));
  tagEls.forEach((e, i) => tl.fromTo(e, { scale: 0, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: 0.4, ease: "back.out(1.9)" }, tTag + i * 0.16));

  // =====================================================================
  // 6. CALAGE : l'onde sort du téléphone et devient une ligne de temps
  // =====================================================================
  const s6 = el(`<div class="layer"></div>`);
  vis(s6, 0, false);
  const tCal = sc(5) - 0.45;
  tl.to(tagEls, { scale: 0, autoAlpha: 0, duration: 0.3, ease: "power2.in", stagger: 0.03 }, tCal - 0.1);
  tl.to(phone, { scale: 0.6, autoAlpha: 0, duration: 0.55, ease: "power3.in" }, tCal);
  vis(s6, tCal + 0.2);
  sfx(tCal + 0.1, "whoosh-01.mp3", 0.24, { aligner: "pic", duree_max: 1.6 });
  const ph = T.phrases[5];
  const t0 = ph.debut - 0.2, t1 = ph.fin + 0.2;
  const X = (t) => 80 + 920 * (t - t0) / (t1 - t0);
  const NB = 80;
  const tlBars = el(`<div style="position:absolute;left:${P(80)};top:${P(640)};width:${P(920)};height:${P(220)};display:flex;align-items:center;justify-content:space-between">${Array.from({ length: NB }, () => `<i style="width:${P(7)};border-radius:${P(4)};background:${C};height:${P(6)}"></i>`).join("")}</div>`, s6);
  const tb = V.$$("i", tlBars);
  tb.forEach((b, i) => { const t = t0 + (t1 - t0) * i / (NB - 1); b.style.height = (6 + rms(t) * 200) * V.u + "px"; });
  tl.from(tlBars, { scaleX: 0.25, scaleY: 0.4, autoAlpha: 0, duration: 0.6, ease: "power3.out" }, tCal + 0.2);
  const head6 = el(`<div style="position:absolute;left:${P(80)};top:${P(290)};font-family:'Syne Variable';font-weight:800;font-size:${P(92)};letter-spacing:-.04em;line-height:.9">Calé<br><span style="color:${O}">au mot près.</span></div>`, s6);
  tl.from(head6, { y: P(60), autoAlpha: 0, duration: 0.6, ease: "expo.out" }, tCal + 0.3);
  const playhead = el(`<div style="position:absolute;top:${P(590)};height:${P(420)};width:${P(4)};background:${W};border-radius:${P(2)}"></div>`, s6);
  V.loop((t) => { playhead.style.left = Math.min(1000, Math.max(80, X(t))) * V.u + "px"; playhead.style.opacity = t > tCal + 0.4 && t < t1 + 0.4 ? 1 : 0; });
  // les mots se posent dans l'ordre, chacun à l'instant où il est dit
  const flow = el(`<div style="position:absolute;left:${P(80)};right:${P(80)};top:${P(900)};display:flex;flex-wrap:wrap;gap:${P(14)}"></div>`, s6);
  const pills = ph.mots.map((w) => {
    const e = el(`<div style="white-space:nowrap;background:${w.cle ? O : "#1B1B1B"};color:${w.cle ? "#000" : W};border:${P(2)} solid ${w.cle ? O : "#333"};border-radius:${P(16)};padding:${P(10)} ${P(20)};font-weight:800;font-size:${P(38)}">${w.m.replace(/[,.]$/, "")}</div>`, flow);
    tl.fromTo(e, { y: -P(50), autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.3, ease: "back.out(2)" }, w.debut - 0.06);
    return e;
  });
  const snd = ["music", "volume", "music"].map((ic, i) => el(`<div style="position:absolute;left:${P(X(at(5, "vrais")) + i * 90)};top:${P(530)};width:${P(70)};height:${P(70)};border-radius:${P(20)};background:${C};display:flex;align-items:center;justify-content:center">${V.icon(ic, P(38), "#000")}</div>`, s6));
  sfx(at(5, "sons") - 0.05, "notif-02.mp3", 0.2, { duree_max: 1.2 });
  snd.forEach((e, i) => tl.fromTo(e, { scale: 0, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: 0.35, ease: "back.out(2)" }, at(5, "sons") - 0.1 + i * 0.1));
  const curve = el(`<svg viewBox="0 0 920 300" style="position:absolute;left:${P(80)};top:${P(1150)};width:${P(920)};height:${P(160)};overflow:visible" preserveAspectRatio="none">
      <path d="M0 290H920M0 290V0" stroke="#fff" stroke-opacity=".18" stroke-width="2"/>
      <path class="cv" d="M0 290 C 460 290, 460 10, 920 10" fill="none" stroke="${O}" stroke-width="12" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
      <circle class="dot" cx="0" cy="290" r="18" fill="${W}"/></svg>`, s6);
  const cv = V.$(".cv", curve), dot = V.$(".dot", curve);
  const tCurve = at(5, "transitions") - 0.1;
  sfx(tCurve + 1.05, "montee-04.mp3", 0.16, { aligner: "pic", duree_max: 2.5 });
  const cvp = { v: 0 };
  tl.to(cvp, { v: 1, duration: 1.1, ease: "power2.inOut", onUpdate: () => {
    cv.setAttribute("stroke-dashoffset", 1 - cvp.v);
    const L = cv.getTotalLength ? cv.getTotalLength() : 0;
    if (L) { const pt = cv.getPointAtLength(L * cvp.v); dot.setAttribute("cx", pt.x); dot.setAttribute("cy", pt.y); }
  } }, tCurve);

  // =====================================================================
  // 7. LE KIT : quatre briques, puis le guide en éventail
  // =====================================================================
  const s7 = el(`<div class="layer"></div>`);
  vis(s7, 0, false);
  const tKit = sc(6) - 0.4;
  tl.to([head6, tlBars, curve, flow, ...snd], { x: -P(700), autoAlpha: 0, duration: 0.5, ease: "power3.in", stagger: 0.01 }, tKit);
  vis(s6, tKit + 0.6, false);
  sfx(tKit + 0.1, "whoosh-02.mp3", 0.24);
  vis(s7, tKit + 0.2);
  const brick = (ic, t, sub, c, x, y) => el(`<div style="position:absolute;left:${P(x)};top:${P(y)};width:${P(440)};height:${P(190)};border-radius:${P(32)};background:${c};color:${c === "#1B1B1B" ? W : "#000"};padding:${P(26)};${c === "#1B1B1B" ? `border:${P(2)} solid #2A2A2A;` : ""}display:flex;flex-direction:column;justify-content:space-between">
      ${V.icon(ic, P(46), c === "#1B1B1B" ? O : "#000")}<div><div style="font-family:'Syne Variable';font-weight:800;font-size:${P(42)};letter-spacing:-.03em;line-height:1">${t}</div><div style="font-size:${P(24)};margin-top:${P(6)};opacity:.75;font-weight:600">${sub}</div></div></div>`, s7);
  const b1 = brick("sparkles", "Le skill", "La méthode complète", O, 80, 270);
  const b2 = brick("typography", "Polices", "28 familles libres", "#1B1B1B", 560, 270);
  const b3 = brick("volume", "Sons", "35 bruitages réels", "#1B1B1B", 80, 480);
  const b4 = brick("file-text", "Guide", "40 pages illustrées", C, 560, 480);
  [at(6, "skill"), at(6, "polices"), at(6, "sons"), at(6, "guide")].forEach((t) => sfx(t - 0.05, "pop-03.mp3", 0.22));
  [[b1, at(6, "skill")], [b2, at(6, "polices")], [b3, at(6, "sons")], [b4, at(6, "guide")]].forEach(([b, t]) => tl.fromTo(b, { y: P(80), scale: 0.85, autoAlpha: 0 }, { y: 0, scale: 1, autoAlpha: 1, duration: 0.45, ease: "back.out(1.6)" }, t - 0.12));
  const imgs = ["guide26", "guide23", "guide14", "guide08", "guide01"];
  const fan = imgs.map((n, i) => el(`<div style="position:absolute;left:${P(370)};top:${P(740)};width:${P(340)};height:${P(481)};border-radius:${P(18)};overflow:hidden;box-shadow:0 30px 60px -20px #000;transform-origin:50% 120%"><img src="img/${n}.jpg" style="width:100%;height:100%;object-fit:cover"></div>`, s7));
  const tFan = at(6, "quarante") - 0.15;
  sfx(tFan + 0.1, "papier-01.mp3", 0.35, { duree_max: 1.0 });
  fan.forEach((p, i) => {
    const rot = (i - 2) * 9;
    tl.fromTo(p, { y: P(700), rotate: 0, autoAlpha: 0 }, { y: 0, rotate: rot, x: P((i - 2) * 60), autoAlpha: 1, duration: 0.7, ease: "power3.out" }, tFan + i * 0.06);
  });

  // =====================================================================
  // 8. FIN : les pages se rassemblent, la couverture devient le plan final
  // =====================================================================
  const tEnd = sc(7) - 0.45;
  tl.to([b1, b2, b3, b4], { autoAlpha: 0, y: -P(60), duration: 0.35, ease: "power2.in", stagger: 0.03 }, tEnd - 0.1);
  fan.slice(0, 4).forEach((p) => tl.to(p, { rotate: 0, x: 0, autoAlpha: 0, duration: 0.45, ease: "power3.inOut" }, tEnd));
  const cover = fan[4];
  tl.to(cover, { rotate: 0, x: 0, duration: 0.4, ease: "power3.inOut" }, tEnd);
  sfx(tEnd + 0.4, "whoosh-03.mp3", 0.28, { duree_max: 1.4 });
  tl.to(cover, { left: 0, top: 0, width: V.W, height: V.H, borderRadius: 0, duration: 0.7, ease: "power3.inOut" }, tEnd + 0.35);
  const fin = el(`<div class="layer" style="background:${B}"></div>`);
  vis(fin, 0, false); vis(fin, tEnd + 1.0);
  tl.fromTo(fin, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.25, ease: "power1.inOut", immediateRender: false }, tEnd + 0.95);
  const fT = el(`<div style="position:absolute;left:${P(80)};top:${P(250)};font-family:'Syne Variable';font-weight:800;letter-spacing:-.05em;line-height:.84">
      ${["Vibe", "Motion"].map((w) => `<div style="overflow:hidden"><div class="ln" style="font-size:${P(158)};color:${W}">${w}</div></div>`).join("")}
      <div style="overflow:hidden"><div class="ln" style="font-size:${P(158)};color:${O}">Design</div></div></div>`, fin);
  tl.from(V.$$(".ln", fT), { yPercent: 110, duration: 0.6, ease: "expo.out", stagger: 0.08 }, tEnd + 1.0);
  const tag = el(`<div style="position:absolute;left:${P(80)};top:${P(720)};font-size:${P(46)};font-weight:700;color:${W};white-space:nowrap">Passe au <span style="color:${C}">niveau agence.</span></div>`, fin);
  tl.from(tag, { y: P(30), autoAlpha: 0, duration: 0.5, ease: "power3.out" }, at(7, "Passe") - 0.1);
  const price = el(`<div style="position:absolute;left:${P(80)};top:${P(820)};display:flex;align-items:baseline;gap:${P(18)};white-space:nowrap">
      <span style="font-family:'Syne Variable';font-weight:800;font-size:${P(112)};letter-spacing:-.04em;color:${W}"><span class="pv">0</span></span>
      <span style="font-family:'Syne Variable';font-weight:800;font-size:${P(46)};color:${O}">FCFA</span></div>`, fin);
  const tPrice = at(7, "Passe") + 0.35;
  tl.from(price, { y: P(40), autoAlpha: 0, duration: 0.5, ease: "back.out(1.5)" }, tPrice);
  const pv = { v: 0 };
  tl.to(pv, { v: 29999, duration: 0.9, ease: "power3.out", onUpdate: () => (V.$(".pv", price).textContent = Math.round(pv.v).toLocaleString("fr-FR").replace(/\u202f|\u00a0/g, " ")) }, tPrice);
  sfx(tPrice + 0.85, "piece-01.mp3", 0.32);
  const cta = el(`<div style="position:absolute;left:${P(80)};top:${P(1010)};display:inline-flex;align-items:center;gap:${P(16)};white-space:nowrap;background:${O};color:#000;border-radius:999px;padding:${P(28)} ${P(44)};font-weight:800;font-size:${P(42)}">Découvrir la formation ${V.icon("arrow-right", P(42), "#000")}</div>`, fin);
  tl.from(cta, { scale: 0.6, autoAlpha: 0, duration: 0.5, ease: "back.out(1.7)", transformOrigin: "0% 50%" }, at(7, "agence") + 0.05);
  sfx(at(7, "agence") + 0.08, "clic-02.mp3", 0.3);
  const card3 = el(`<div style="position:absolute;left:${P(80)};right:${P(80)};top:${P(1160)};display:flex;gap:${P(16)}">
      ${[["Skill", O], ["Kit", "#1B1B1B"], ["Guide", C]].map(([n, c]) => `<div style="flex:1;height:${P(120)};border-radius:${P(28)};background:${c};color:${c === "#1B1B1B" ? W : "#000"};display:flex;align-items:flex-end;padding:${P(22)};font-family:'Syne Variable';font-weight:800;font-size:${P(36)};white-space:nowrap;${c === "#1B1B1B" ? `border:${P(2)} solid #2A2A2A` : ""}">${n}</div>`).join("")}</div>`, fin);
  tl.from(card3.children, { y: P(60), autoAlpha: 0, duration: 0.45, ease: "back.out(1.5)", stagger: 0.08 }, at(7, "agence") + 0.25);
  V.loop((t) => { if (t > tEnd + 1.5) cta.style.transform = `scale(${1 + 0.02 * Math.sin((t - tEnd) * 4)})`; });
};
