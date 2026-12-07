/* Animation du projet. Exemple fictif de 8,6 s (structure uniquement : couleurs et polices viennent
 * de design.js, rien n'est impose ici). Il applique les 4 regles d'or :
 *  1. ease-in-out partout (rien ne demarre ni ne s'arrete net), apparitions en back.out leger ;
 *  2. flou de mouvement : gere au rendu (sous-images), il suffit d'animer franchement ;
 *  3. raccords : la puce devient l'en-tete de l'ecran, le bouton devient le plan final ;
 *  4. son pile sur l'image : chaque evenement est cale sur un mot avec V.at("mot").
 * Toutes les animations passent par V.tl (timeline GSAP en pause) ou V.loop (continu).
 */
window.buildScenes = function (V) {
  const tl = V.tl, P = V.px, port = V.orient === "portrait";
  const S = V.$("#scenes");
  const MV = { vif: 0.8, equilibre: 1, pose: 1.25 }[V.design.mouvement || "equilibre"];
  const d = (x) => x * MV; // durees adaptees a la personnalite du mouvement
  tl.set({}, {}, window.TIMING ? window.TIMING.duree + 0.8 : 9);

  // ---------- fond : leger mouvement continu (rien n'est jamais fige) ----------
  const bg = V.el(`<div class="layer"><div class="grain"></div></div>`, V.$("#bg"));
  // pas de bulles de lumiere floues (effet « video IA ») : un grain discret suffit
  V.loop((t) => {
    bg.firstElementChild.style.transform = `translate(${(Math.floor(t * 12) % 7) * 9}px, ${(Math.floor(t * 12) % 5) * 11}px)`;
  });

  // ---------- scene 1 : titre ----------
  const s1 = V.el(`<div class="layer"></div>`, S);
  const title = V.el(`<div style="position:absolute;left:8%;right:8%;top:${port ? "20%" : "26%"};">
      <div class="surtitre">Pocket</div>
      <div class="titre" style="font-size:${P(port ? 128 : 112)};margin-top:${P(24)}">
        <div class="ln"><span>Ton budget,</span></div><div class="ln"><span>enfin sous</span></div><div class="ln"><span style="color:var(--accent)">contrôle.</span></div>
      </div></div>`, s1);
  V.$$(".ln", title).forEach((l) => (l.style.overflow = "hidden"));
  const lines = V.$$(".ln span", title).map((s) => { s.style.display = "inline-block"; return s; });
  tl.from(V.$(".surtitre", title), { opacity: 0, y: P(20), duration: d(0.6), ease: "power2.inOut" }, 0.3);
  tl.from(lines, { yPercent: 110, duration: d(0.8), ease: "expo.out", stagger: 0.12 }, V.at("Ton") - 0.1);

  const chip = V.el(`<div class="chip" style="left:8%;top:${port ? "47%" : "62%"}">${V.icon("wallet")}<span>Budget du mois</span><span class="chiffre" style="color:var(--encre-2)">1 240 €</span></div>`, s1);
  tl.from(chip, { scale: 0.6, opacity: 0, duration: d(0.55), ease: "back.out(1.6)", transformOrigin: "0% 50%" }, V.at("sous") - 0.05);

  // ---------- raccord 1 : le titre sort, la puce vole en arc vers l'ecran du telephone ----------
  const tOut = V.scene("app") - 0.45;
  tl.to(title, { y: -P(140), opacity: 0, duration: d(0.6), ease: "power3.in" }, tOut);

  // ---------- scene 2 : telephone en 3D ----------
  const wrap = V.el(`<div class="layer persp"></div>`, S);
  const phone = V.el(`<div class="phone" style="left:50%;top:${port ? "41%" : "50%"};margin-left:${P(-280)};margin-top:${P(-590)};scale:${port ? 0.86 : 0.78}">
      <div class="ilot"></div><div class="ecran"><div class="app" style="position:absolute;inset:0;padding:${P(130)} ${P(36)} ${P(40)}"></div></div></div>`, wrap);
  if (!port) phone.style.left = "68%";
  const app = V.$(".app", phone);
  const head = V.el(`<div style="display:flex;justify-content:space-between;align-items:end;margin-bottom:${P(34)}">
      <div><div class="surtitre" style="font-size:${P(20)}">Ce mois-ci</div><div class="chiffre" style="font-size:${P(70)};font-weight:700;margin-top:${P(8)}"><span class="n">0</span> €</div></div>
      ${V.icon("chart-pie", P(56))}</div>`, app);
  const rows = [["Courses", "shopping-cart", "312"], ["Transport", "bus", "86"], ["Abonnements", "device-tv", "45"], ["Restaurants", "tools-kitchen-2", "128"]].map(([n, i, v]) =>
    V.el(`<div style="display:flex;align-items:center;gap:${P(20)};padding:${P(24)} ${P(22)};margin-bottom:${P(16)};border-radius:var(--rayon-petit);background:var(--fond)">
      ${V.icon(i, P(46))}<div style="flex:1;font-weight:650;font-size:${P(30)}">${n}</div>
      <div class="chiffre" style="font-size:${P(28)};color:var(--encre-2)">${v} €</div></div>`, app));
  const btn = V.el(`<div style="position:absolute;left:${P(36)};right:${P(36)};bottom:${P(48)};height:${P(104)};border-radius:999px;background:var(--accent);color:#fff;
      display:flex;align-items:center;justify-content:center;font-weight:700;font-size:${P(32)}">Créer mon budget</div>`, app);

  const tApp = V.scene("app");
  tl.fromTo(phone, { y: V.H * 0.62, rotateX: 34, rotateY: -16, rotateZ: 5, autoAlpha: 0 },
    { y: 0, rotateX: 8, rotateY: -10, rotateZ: 0, autoAlpha: 1, duration: d(1.3), ease: "power3.inOut" }, tApp - 0.7);
  tl.to(phone, { rotateX: 0, rotateY: 0, duration: d(1.6), ease: "sine.inOut" }, tApp + 0.6);
  // la puce de la scene 1 rejoint l'en-tete : elle se fond dans le total (raccord)
  tl.to(chip, { x: () => V.W * (port ? 0.38 : 0.5), y: () => -V.H * (port ? 0.01 : 0.2), scale: 0.7, opacity: 0, duration: d(0.75), ease: "power3.inOut" }, tApp - 0.35);
  tl.from(head, { opacity: 0, y: P(30), duration: d(0.5), ease: "power2.out" }, tApp + 0.1);
  const n = V.$(".n", head), cnt = { v: 0 };
  tl.to(cnt, { v: 571, duration: d(1.2), ease: "power2.inOut", onUpdate: () => (n.textContent = Math.round(cnt.v)) }, tApp + 0.2);
  tl.from(rows, { opacity: 0, x: P(60), duration: d(0.55), ease: "back.out(1.4)", stagger: 0.12 }, V.at("triées") - 0.1);
  tl.from(btn, { scale: 0.8, opacity: 0, duration: d(0.5), ease: "back.out(1.6)" }, V.at("automatiquement.") + 0.2);

  // toucher sur le bouton, pile avant la scene finale
  const tap = V.el(`<div style="position:absolute;width:${P(120)};height:${P(120)};border-radius:50%;border:${P(6)} solid #fff;opacity:0;z-index:9"></div>`, app);
  tap.style.left = "50%"; tap.style.bottom = P(40); tap.style.marginLeft = P(-60);
  const tTap = V.scene("fin") - 0.55;
  tl.fromTo(tap, { scale: 1.4, opacity: 0 }, { scale: 0.7, opacity: 1, duration: 0.18, ease: "power2.in" }, tTap - 0.18);
  tl.to(tap, { scale: 2.2, opacity: 0, duration: 0.4, ease: "power2.out" }, tTap);
  tl.to(btn, { scale: 0.94, duration: 0.09, yoyo: true, repeat: 1, ease: "power1.inOut" }, tTap - 0.05);

  // ---------- raccord 2 : le bouton s'ouvre en cercle et devient le plan final ----------
  const fin = V.el(`<div class="layer center" style="background:var(--accent);clip-path:circle(0% at 50% 78%);flex-direction:column;gap:${P(46)}">
      <div class="titre" style="font-size:${P(port ? 120 : 104)};color:#fff;text-align:center">Pocket</div>
      <div class="cta" style="position:relative;background:#fff;color:var(--encre)">pocket.app <span class="ico" style="color:var(--accent)">${V.icon("arrow-right")}</span></div></div>`, S);
  tl.to(fin, { clipPath: "circle(150% at 50% 78%)", duration: d(1.1), ease: "power3.inOut" }, tTap + 0.08);
  tl.to(wrap, { scale: 1.15, duration: d(0.9), ease: "expo.inOut" }, tTap + 0.08);
  tl.from(V.$(".titre", fin), { y: P(60), opacity: 0, duration: d(0.7), ease: "expo.out" }, tTap + 0.55);
  tl.from(V.$(".cta", fin), { y: P(40), opacity: 0, scale: 0.9, duration: d(0.6), ease: "back.out(1.5)" }, V.at("pocket.app") - 0.1);
};
