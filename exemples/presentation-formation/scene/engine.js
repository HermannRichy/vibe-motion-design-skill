/* Moteur du kit Vibe Motion Design.
 * Ne pas modifier pour un projet : on ecrit l'animation dans scenes.js, le style dans design.js.
 *
 * Fournit : window.READY, window.DURATION, window.seek(t), et l'objet V (outils).
 * Parametres d'URL : w, h (taille), scale (apercu), alpha=1 (fond transparent, mode rushs),
 *                    guides=1 (zones sures des reseaux), t=12.5 (afficher un instant precis).
 */
(function () {
  const Q = new URLSearchParams(location.search);
  const W = +Q.get("w") || 1080, H = +Q.get("h") || 1920, S = +Q.get("scale") || 1;
  const ALPHA = Q.get("alpha") === "1";
  const D = window.DESIGN || {};
  const root = document.documentElement;
  const stage = document.getElementById("stage");
  const u = Math.min(W, H) / 1080; // unite : 1 = 1 px sur une video 1080 de cote court
  const orient = H > W * 1.05 ? "portrait" : W > H * 1.05 ? "paysage" : "carre";

  // ---------- tokens de design -> variables CSS ----------
  const c = D.couleurs || {};
  const set = (k, v) => v != null && v !== "" && root.style.setProperty(k, v);
  Object.entries(c).forEach(([k, v]) => set(`--${k}`, v));
  set("--police-titre", D.polices?.titre);
  set("--police-texte", D.polices?.texte);
  set("--police-chiffres", D.polices?.chiffres || D.polices?.texte);
  set("--rayon", (D.forme?.rayon ?? 28) * u + "px");
  set("--rayon-petit", (D.forme?.rayonPetit ?? 14) * u + "px");
  set("--ombre", D.forme?.ombre || "0 30px 60px -20px rgba(0,0,0,.25)");
  set("--W", W + "px"); set("--H", H + "px"); set("--u", u + "px");
  document.body.classList.add(orient);
  if (ALPHA) { document.body.classList.add("alpha"); root.style.background = "transparent"; }
  stage.style.width = W + "px"; stage.style.height = H + "px";
  // garde-fou : tant que la DA n'est pas validée, chaque image le montre
  if (D.valide !== true) {
    const f = document.createElement("div"); f.className = "da-filigrane"; f.innerHTML = "<span>DA À VALIDER</span>";
    stage.appendChild(f);
    console.warn("DA non validée : passer DESIGN.valide à true après l'accord de l'utilisateur.");
  }
  if (S !== 1) { stage.style.transform = `scale(${S})`; stage.style.transformOrigin = "0 0"; }

  // ---------- outils ----------
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const loops = [];
  const V = {
    W, H, u, orient, ALPHA, design: D, clamp,
    px: (x) => x * u + "px",                 // V.px(48) -> taille adaptee au format
    tl: gsap.timeline({ paused: true }),
    sg: (t, a, b) => clamp((t - a) / (b - a)),       // progression 0 -> 1 entre a et b
    io: (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2), // ease-in-out
    ob: (x, s = 1.4) => 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2), // ease-out-back
    // fonction appelee a chaque image avec t (mouvements continus : respiration, Ken Burns, grain)
    loop: (fn) => loops.push(fn),
    $: (sel, el = document) => el.querySelector(sel),
    $$: (sel, el = document) => [...el.querySelectorAll(sel)],
    // element HTML a partir d'une chaine
    el(html, parent = stage) {
      const t = document.createElement("template"); t.innerHTML = html.trim();
      const n = t.content.firstElementChild; parent.appendChild(n); return n;
    },
    // icone de bibliotheque (scene/icons.js genere par scripts/icons.mjs)
    // V.icon("wallet") (taille du texte), V.icon("wallet", V.px(46)) ou V.icon("wallet", V.px(46), "#FF5B23")
    icon(name, size, color, cls = "ico") {
      const svg = (window.ICONS || {})[name];
      const st = size || color ? ` style="${size ? `width:${size};height:${size};` : ""}${color ? `color:${color};` : ""}"` : "";
      if (!svg) { console.warn("icone absente :", name, "(lancer scripts/icons.mjs)"); return `<span class="${cls}"${st}></span>`; }
      return `<span class="${cls}"${st}>${svg}</span>`;
    },
    // instant d'un mot ou d'une phrase dans timing.js : V.at("budget") ou V.at(3) (3e phrase)
    at(key, which = "debut") {
      const T = window.TIMING; if (!T) return 0;
      if (typeof key === "number") return T.phrases[key]?.[which] ?? 0;
      const k = key.toLowerCase();
      for (const p of T.phrases) for (const w of p.mots) if (w.m.toLowerCase().replace(/[^\p{L}\p{N}]/gu, "") === k.replace(/[^\p{L}\p{N}]/gu, "")) return w[which];
      console.warn("mot introuvable dans timing :", key); return 0;
    },
    scene(name) { const s = (window.TIMING?.scenes || []).find((x) => x.nom === name); return s ? s.debut : 0; },
  };
  window.V = V;

  // ---------- sous-titres mot par mot ----------
  const ST = Object.assign({ style: "dynamique", position: 0.72, motsParGroupe: 3, motsParLigne: orient === "portrait" ? 4 : 7, lignes: 2 }, D.sousTitres || {});
  const subRoot = document.getElementById("subs");
  const pages = [];
  function buildSubs() {
    const T = window.TIMING; if (!T || ST.style === "aucun") return;
    subRoot.className = "subs style-" + ST.style;
    subRoot.style.top = ST.position * 100 + "%";
    const dyn = ST.style === "dynamique";
    const per = dyn ? (ST.motsParGroupe || 3) : ST.motsParLigne * ST.lignes;
    T.phrases.forEach((p) => {
      // groupes : au plus `per` mots, coupure sur la ponctuation (expression par expression)
      const groups = []; let cur = [];
      p.mots.forEach((w) => { cur.push(w); if (cur.length >= per || /[,.;:!?…]$/.test(w.m)) { groups.push(cur); cur = []; } });
      if (cur.length) groups.push(cur);
      groups.forEach((mots) => {
        const box = document.createElement("div"); box.className = "sub-page";
        const inner = document.createElement("div"); inner.className = "sub-inner"; box.appendChild(inner);
        const spans = mots.map((w) => {
          const s = document.createElement("span"); s.className = "w" + (w.cle ? " key" : ""); s.textContent = w.m;
          inner.appendChild(s); return s;
        });
        subRoot.appendChild(box);
        pages.push({ box, spans, mots, debut: mots[0].debut, fin: mots[mots.length - 1].fin });
      });
    });
    pages.forEach((pg, k) => { const n = pages[k + 1]; pg.hide = n ? Math.min(n.debut, pg.fin + 0.5) : pg.fin + 0.6; });
  }
  function drawSubs(t) {
    const dyn = ST.style === "dynamique";
    if (!drawSubs.ends) { // fin « active » d'un mot = début du mot suivant (jamais deux mots actifs)
      const all = pages.flatMap((pg) => pg.mots); drawSubs.ends = new Map();
      all.forEach((w, i) => drawSubs.ends.set(w, Math.min(w.fin + 0.04, all[i + 1] ? all[i + 1].debut - 0.01 : w.fin + 0.3)));
    }
    for (const pg of pages) {
      const on = t >= pg.debut - 0.12 && t < pg.hide;
      pg.box.style.visibility = on ? "visible" : "hidden";
      if (!on) continue;
      const pout = V.io(V.sg(t, pg.hide - 0.1, pg.hide));
      if (dyn) {
        pg.box.style.opacity = 1 - pout;
        pg.box.style.transform = `translateY(${-pout * 30 * u}px) scale(${1 - 0.04 * pout})`;
      } else {
        const pin = V.io(V.sg(t, pg.debut - 0.12, pg.debut + 0.08));
        pg.box.style.opacity = Math.min(pin, 1 - pout);
        pg.box.style.transform = `translateY(${(1 - pin) * 18 * u}px)`;
      }
      pg.spans.forEach((s, i) => {
        const w = pg.mots[i];
        const p = V.sg(t, w.debut - 0.04, w.debut + 0.16); // jamais en avance sur la voix
        const e = V.ob(p, 1.7);
        s.style.opacity = V.io(V.sg(t, w.debut - 0.04, w.debut + 0.06));
        const active = t >= w.debut - 0.02 && t < drawSubs.ends.get(w);
        const boost = dyn && active ? 1.08 : 1;
        s.style.transform = `translateY(${(1 - e) * (dyn ? 36 : 22) * u}px) scale(${(0.8 + 0.2 * e) * boost})`;
        s.classList.toggle("said", t >= w.debut);
        s.classList.toggle("active", active);
      });
    }
  }

  // ---------- zones sures (Reels, TikTok, Shorts) ----------
  if (Q.get("guides") === "1") {
    const g = V.el(`<div class="guides"></div>`);
    if (orient === "portrait") g.innerHTML = `<i style="top:0;height:12%"></i><i style="bottom:0;height:20%"></i><i style="right:0;top:12%;bottom:20%;width:13%"></i>`;
  }

  // ---------- seek ----------
  window.seek = function (t) {
    V.tl.time(Math.min(t, V.tl.duration() || t), false);
    for (const fn of loops) fn(t);
    drawSubs(t);
  };

  window.READY = (async () => {
    await new Promise((r) => (document.readyState === "complete" ? r() : addEventListener("load", r)));
    if (typeof window.buildScenes === "function") await window.buildScenes(V);
    buildSubs();
    await document.fonts.ready;
    await Promise.all([...document.images].map((im) => (im.complete ? 0 : new Promise((r) => (im.onload = im.onerror = r)))));
    window.DURATION = window.DURATION || (window.TIMING ? window.TIMING.duree + 0.8 : V.tl.duration());
    window.seek(+Q.get("t") || 0);
    if (Q.get("play") === "1") { const t0 = performance.now(); const f = () => { const t = (performance.now() - t0) / 1000 % window.DURATION; window.seek(t); requestAnimationFrame(f); }; f(); }
    return true;
  })();
})();
