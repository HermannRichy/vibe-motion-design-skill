#!/usr/bin/env python3
"""Mesure la qualite de fichiers audio (bruitages, musiques) et signale les mauvais.

Usage : python3 audio_check.py fichier1.mp3 [fichier2.wav ...] [--json rapport.json]

Pour chaque fichier : duree, pic (dBFS), nombre d'echantillons ecretes, bruit de fond
(dBFS, mesure sur les 10 % les plus calmes), part d'energie dans l'aigu au-dessus de 8 kHz,
et un verdict OK / A EVITER avec la raison.
"""
import json, subprocess, sys
import numpy as np

SR = 44100


def decode(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def db(x):
    return 20 * np.log10(max(float(x), 1e-9))


def analyse(path):
    x = decode(path)
    if x.size < SR // 50:
        return {"file": path, "verdict": "A EVITER", "raison": "fichier vide ou trop court"}
    dur = x.size / SR
    peak = float(np.max(np.abs(x)))
    # ecretage reel : suites d'au moins 3 echantillons colles au plafond
    hot = (np.abs(x) >= 0.99).astype(np.int8)
    edges = np.diff(np.concatenate(([0], hot, [0])))
    runs = np.where(edges == -1)[0] - np.where(edges == 1)[0]
    clipped = int(np.sum(runs[runs >= 3]))
    win = 1024
    n = x.size // win
    rms = np.sqrt(np.mean(x[: n * win].reshape(n, win) ** 2, axis=1)) if n else np.array([peak])
    floor = float(np.percentile(rms, 10)) if n > 4 else float(np.min(rms))
    spec = np.abs(np.fft.rfft(x[: min(x.size, SR * 10)]))
    freqs = np.fft.rfftfreq(min(x.size, SR * 10), 1 / SR)
    hf = float(np.sum(spec[freqs > 8000] ** 2) / max(np.sum(spec ** 2), 1e-12))
    reasons = []
    if clipped > 30:
        reasons.append(f"ecretage ({clipped} echantillons)")
    if db(peak) < -24:
        reasons.append("trop faible")
    if dur > 2 and db(floor) > -45:
        reasons.append("bruit de fond eleve")
    notes = []
    if hf < 0.0003:
        notes.append("peu d'aigu (normal pour un pop grave ou un souffle, suspect pour un clic)")
    return {
        "file": path,
        "duree_s": round(dur, 2),
        "pic_dbfs": round(db(peak), 1),
        "ecretage": clipped,
        "bruit_fond_dbfs": round(db(floor), 1),
        "aigu_part": round(hf, 4),
        "verdict": "A EVITER" if reasons else "OK",
        "raison": ", ".join(reasons + notes),
    }


def main():
    args = sys.argv[1:]
    out = None
    if "--json" in args:
        i = args.index("--json")
        out = args[i + 1]
        args = args[:i] + args[i + 2:]
    rep = []
    for p in args:
        try:
            r = analyse(p)
        except Exception as e:  # fichier illisible
            r = {"file": p, "verdict": "A EVITER", "raison": f"illisible: {e}"}
        rep.append(r)
        print(f"{r['verdict']:9} {r.get('pic_dbfs','?'):>6} dB  bruit {r.get('bruit_fond_dbfs','?'):>6}  {p}  {r['raison']}")
    if out:
        json.dump(rep, open(out, "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
