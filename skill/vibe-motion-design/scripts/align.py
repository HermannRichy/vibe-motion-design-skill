#!/usr/bin/env python3
"""Cale le texte sur la voix et produit la table des temps (timing.json).

Trois entrees possibles :
  1) voix + script exact (mode A, voix ElevenLabs) :
       python3 align.py --audio voix.mp3 --script script.txt --out timing.json
     Detection des silences avec ffmpeg, puis repartition des phrases sur les segments
     de parole au prorata des caracteres, bornes recalees sur les silences.
  2) transcription ElevenLabs Speech to Text exportee en JSON (mot par mot) :
       python3 align.py --stt transcription.json --out timing.json
  3) sous-titres SRT (n'importe quel outil) :
       python3 align.py --srt sous-titres.srt --out timing.json
  Avec --out scene/timing.js, le fichier est directement charge par la page d'animation.

Format du script (une phrase ou un bloc de sous-titre par ligne) :
  - les mots cles s'ecrivent *ainsi* (mis en avant a l'ecran) ;
  - une ligne qui commence par "# " ouvre une scene ("# intro") ;
  - les balises ElevenLabs entre crochets ([warm], [pause]) sont ignorees.

Sortie : {"duree": s, "scenes": [{nom, debut}], "phrases": [{texte, debut, fin, scene,
          mots: [{m, debut, fin, cle}]}]}
"""
import argparse, json, re, subprocess, sys

TAG = re.compile(r"\[[^\]]*\]")


def silences(audio, noise="-30dB", d=0.12):
    cmd = ["ffmpeg", "-hide_banner", "-i", audio, "-af", f"silencedetect=noise={noise}:d={d}", "-f", "null", "-"]
    err = subprocess.run(cmd, capture_output=True, text=True).stderr
    dur = 0.0
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    if m:
        dur = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    sil = []
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else dur
        sil.append((max(0.0, s), e))
    # segments de parole = complement des silences
    speech, t = [], 0.0
    for s, e in sil:
        if s - t > 0.1:
            speech.append((t, s))
        t = e
    if dur - t > 0.1:
        speech.append((t, dur))
    return dur, speech


def parse_script(path):
    phrases, scene = [], None
    for raw in open(path, encoding="utf-8"):
        line = raw.strip()
        if not line:
            continue
        if line.startswith("# "):
            scene = line[2:].strip()
            continue
        text = re.sub(r"\s+", " ", TAG.sub("", line)).strip()
        if text:
            phrases.append({"texte": text, "scene": scene})
    return phrases


def words_of(text):
    out = []
    for tok in text.split(" "):
        key = tok.startswith("*") or tok.endswith("*") or "*" in tok
        out.append({"m": tok.replace("*", ""), "cle": False})
    # un mot cle peut couvrir plusieurs mots : *mot1 mot2*
    inside = False
    for w, tok in zip(out, text.split(" ")):
        if tok.startswith("*"):
            inside = True
        if inside:
            w["cle"] = True
        if tok.rstrip(",.;:!?…»\"'").endswith("*"):
            inside = False
    return out


def spread_words_speech(ph, speech):
    """Repartit les mots sur le seul temps de parole de la phrase (les pauses internes sont sautees)."""
    segs = [(max(s, ph["debut"]), min(e, ph["fin"])) for s, e in speech if e > ph["debut"] and s < ph["fin"]]
    segs = [g for g in segs if g[1] - g[0] > 0.02] or [(ph["debut"], ph["fin"])]
    ws = words_of(ph["texte"])
    total = sum(len(w["m"]) + 1 for w in ws) or 1
    span = sum(e - s for s, e in segs)

    def real(x):
        for s, e in segs:
            if x <= e - s + 1e-9:
                return s + x
            x -= e - s
        return segs[-1][1]
    acc = 0.0
    for w in ws:
        dt = span * (len(w["m"]) + 1) / total
        w["debut"], w["fin"] = round(real(acc), 3), round(real(acc + dt), 3)
        acc += dt
    ph["mots"] = ws


def spread_words(ph):
    ws = words_of(ph["texte"])
    total = sum(len(w["m"]) + 1 for w in ws) or 1
    t, span = ph["debut"], ph["fin"] - ph["debut"]
    for w in ws:
        dt = span * (len(w["m"]) + 1) / total
        w["debut"], w["fin"] = round(t, 3), round(t + dt, 3)
        t += dt
    ph["mots"] = ws


def align_script(audio, script, noise, d):
    dur, speech = silences(audio, noise, d)
    phrases = parse_script(script)
    if not speech or not phrases:
        sys.exit("Rien a caler : pas de parole detectee ou script vide.")
    # temps de parole cumule -> temps reel
    cum, acc = [], 0.0
    for s, e in speech:
        cum.append((acc, s, e))
        acc += e - s
    total_speech = acc

    def real(tt):
        for a, s, e in cum:
            if tt <= a + (e - s) + 1e-9:
                return s + (tt - a)
        return speech[-1][1]

    chars = [len(p["texte"].replace("*", "")) for p in phrases]
    tot = sum(chars)
    gaps = [(speech[i][1], speech[i + 1][0]) for i in range(len(speech) - 1)]
    # frontieres entre phrases : temps de parole cumule au prorata des caracteres,
    # recalees sur le silence le plus proche (a 0,6 s pres)
    t, cuts = 0.0, []
    for c in chars[:-1]:
        t += total_speech * c / tot
        x = real(t)
        best = min(gaps, key=lambda g: abs((g[0] + g[1]) / 2 - x), default=None)
        if best and abs((best[0] + best[1]) / 2 - x) < 0.6 and (not cuts or best[0] > cuts[-1][1]):
            cuts.append(best)
        else:
            cuts.append((x, x))
    starts = [speech[0][0]] + [g[1] for g in cuts]
    ends = [g[0] for g in cuts] + [speech[-1][1]]
    for i, p in enumerate(phrases):
        p["debut"], p["fin"] = round(starts[i], 3), round(ends[i], 3)
        spread_words_speech(p, speech)
    return dur, phrases


def from_stt(path):
    d = json.load(open(path, encoding="utf-8"))
    words = d.get("words") or d.get("segments") or []
    ws = [w for w in words if w.get("type", "word") == "word" and "start" in w]
    phrases, cur = [], []
    for w in ws:
        cur.append(w)
        txt = w.get("text", w.get("word", "")).strip()
        if re.search(r"[.!?…]$", txt) or len(cur) >= 9:
            phrases.append(cur)
            cur = []
    if cur:
        phrases.append(cur)
    out = []
    for grp in phrases:
        mots = [{"m": g.get("text", g.get("word", "")).strip(), "cle": False,
                 "debut": round(g["start"], 3), "fin": round(g["end"], 3)} for g in grp]
        out.append({"texte": " ".join(m["m"] for m in mots), "scene": None,
                    "debut": mots[0]["debut"], "fin": mots[-1]["fin"], "mots": mots})
    dur = out[-1]["fin"] if out else 0
    return dur, out


def from_srt(path):
    txt = open(path, encoding="utf-8-sig").read()
    blocks = re.split(r"\n\s*\n", txt.strip())
    ts = lambda s: sum(float(x) * f for x, f in zip(s.replace(",", ".").split(":"), (3600, 60, 1)))
    out = []
    for b in blocks:
        lines = b.strip().splitlines()
        m = next((l for l in lines if "-->" in l), None)
        if not m:
            continue
        a, z = [x.strip() for x in m.split("-->")]
        text = " ".join(l for l in lines[lines.index(m) + 1:]).strip()
        p = {"texte": text, "scene": None, "debut": round(ts(a), 3), "fin": round(ts(z), 3)}
        spread_words(p)
        out.append(p)
    return (out[-1]["fin"] if out else 0), out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio")
    ap.add_argument("--script")
    ap.add_argument("--stt")
    ap.add_argument("--srt")
    ap.add_argument("--out", default="timing.json")
    ap.add_argument("--offset", type=float, default=0.0, help="decalage de la voix dans la video (s)")
    ap.add_argument("--noise", default="-30dB")
    ap.add_argument("--d", type=float, default=0.12)
    a = ap.parse_args()
    if a.stt:
        dur, ph = from_stt(a.stt)
    elif a.srt:
        dur, ph = from_srt(a.srt)
    elif a.audio and a.script:
        dur, ph = align_script(a.audio, a.script, a.noise, a.d)
    else:
        sys.exit("Donner --audio + --script, ou --stt, ou --srt.")
    if a.offset:
        for p in ph:
            p["debut"] += a.offset; p["fin"] += a.offset
            for w in p["mots"]:
                w["debut"] += a.offset; w["fin"] += a.offset
    scenes, seen = [], set()
    for p in ph:
        if p.get("scene") and p["scene"] not in seen:
            seen.add(p["scene"])
            scenes.append({"nom": p["scene"], "debut": p["debut"]})
    for p in ph:
        p["debut"], p["fin"] = round(p["debut"], 3), round(p["fin"], 3)
        for w in p["mots"]:
            w["debut"], w["fin"] = round(w["debut"], 3), round(w["fin"], 3)
    res = {"duree": round(dur + a.offset, 3), "scenes": scenes, "phrases": ph}
    txt = json.dumps(res, indent=1, ensure_ascii=False)
    # .js : directement chargeable par la page (file:// interdit fetch)
    open(a.out, "w", encoding="utf-8").write(f"window.TIMING = {txt};\n" if a.out.endswith(".js") else txt)
    for p in ph:
        print(f"{p['debut']:7.2f} {p['fin']:7.2f}  {p['texte'][:70]}")


if __name__ == "__main__":
    main()
