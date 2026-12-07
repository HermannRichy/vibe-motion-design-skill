#!/usr/bin/env python3
"""Mixe voix, musique et bruitages a partir d'une liste de reperes, puis assemble avec la video.

Usage :
  python3 mix.py reperes.json                       -> mix.m4a
  python3 mix.py reperes.json --video video.mp4     -> mix + video finale (copie de l'image)

reperes.json :
{
  "duree": 45.0,
  "sortie": "mix.m4a",
  "video_finale": "final.mp4",
  "dossier_sons": "../assets/sons",          (pour lire sons.json : debut reel du son, pic)
  "voix":    {"fichier": "voix.mp3", "decalage": 0.6, "gain": 1.0},
  "musique": {"fichier": "musique.mp3", "gain": 0.22, "fondu_entree": 1.0, "fondu_sortie": 2.5,
              "ducking": true, "debut_dans_fichier": 0},
  "sons": [
    {"t": 1.20, "fichier": "clic-01.mp3", "gain": 0.35},
    {"t": 3.40, "fichier": "montee-02.mp3", "gain": 0.30, "aligner": "pic"}
  ]
}
- "aligner": "debut" (defaut) fait tomber le debut audible du son sur t ; "pic" fait tomber son
  point culminant sur t (montees, impacts).
- Les gains sont plafonnes a 1 : on n'amplifie jamais un bruitage.
- Tout est traite en flottant (fltp) pour eviter les gresillements, fondu de 4 ms sur chaque son,
  limiteur final a 0,9. La voix peut etre une video (mode rushs) : sa piste son est utilisee.
"""
import json, os, subprocess, sys

SR = 48000
FMT = f"aformat=sample_fmts=fltp:sample_rates={SR}:channel_layouts=stereo"


def probe_dur(f):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                         capture_output=True, text=True).stdout.strip()
    return float(out or 0)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cfg_path = sys.argv[1]
    base = os.path.dirname(os.path.abspath(cfg_path))
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    video = sys.argv[sys.argv.index("--video") + 1] if "--video" in sys.argv else None
    P = lambda f: f if os.path.isabs(f) else os.path.join(base, f)
    dur = float(cfg["duree"])
    lib = {}
    sd = cfg.get("dossier_sons")
    if sd and os.path.exists(os.path.join(P(sd), "sons.json")):
        for s in json.load(open(os.path.join(P(sd), "sons.json"), encoding="utf-8")):
            lib[s["fichier"]] = s

    inputs, chains, mixes = [], [], []

    inputs_files = []

    def inp(f, loop=False):
        inputs_files.append(f)
        inputs.extend((["-stream_loop", "-1"] if loop else []) + ["-i", f])
        return len(inputs_files) - 1

    vsc = None
    v = cfg.get("voix")
    if v:
        i = inp(P(v["fichier"]))
        ms = int(round(float(v.get("decalage", 0)) * 1000))
        chains.append(f"[{i}:a]{FMT},volume={min(float(v.get('gain', 1)), 2.0)},adelay={ms}:all=1,apad,atrim=0:{dur},asplit=2[vmix][vsc]")
        mixes.append("[vmix]")
        vsc = "[vsc]"

    m = cfg.get("musique")
    if m:
        mf = P(m["fichier"])
        md = probe_dur(mf) - float(m.get("debut_dans_fichier", 0))
        g = min(float(m.get("gain", 0.22)), 1.0)
        fi, fo = float(m.get("fondu_entree", 1.0)), float(m.get("fondu_sortie", 2.5))
        start = float(m.get("debut_dans_fichier", 0))
        if md >= dur + 0.5:
            i = inp(mf)
            chains.append(f"[{i}:a]{FMT},atrim={start}:{start + dur},asetpts=N/SR/TB[mus0]")
        else:
            # boucle avec fondu enchaine de 1,5 s entre les repetitions
            xf = min(1.5, md / 4)
            n = int((dur - xf) // (md - xf)) + 2
            labels = []
            for k in range(n):
                i = inp(mf)
                chains.append(f"[{i}:a]{FMT},atrim={start},asetpts=N/SR/TB[mr{k}]")
                labels.append(f"[mr{k}]")
            cur = labels[0]
            for k in range(1, n):
                out = f"[mx{k}]"
                chains.append(f"{cur}{labels[k]}acrossfade=d={xf}:c1=tri:c2=tri{out}")
                cur = out
            chains.append(f"{cur}atrim=0:{dur}[mus0]")
        chains.append(f"[mus0]volume={g},afade=t=in:d={fi},afade=t=out:st={max(0, dur - fo)}:d={fo}[mus1]")
        if m.get("ducking", True) and vsc:
            chains.append(f"[mus1]{vsc}sidechaincompress=threshold=0.025:ratio=8:attack=15:release=350:makeup=1[mus]")
        else:
            chains.append("[mus1]anull[mus]")
            if vsc:
                chains.append(f"{vsc}anullsink")
        mixes.append("[mus]")
    elif vsc:
        chains.append(f"{vsc}anullsink")

    for k, s in enumerate(cfg.get("sons", [])):
        f = s["fichier"]
        path = P(f) if os.path.exists(P(f)) else os.path.join(P(sd or "."), f)
        meta = lib.get(os.path.basename(f), {})
        anchor = meta.get("pic_s", 0) if s.get("aligner") == "pic" else meta.get("debut_son_s", 0)
        sdur = meta.get("duree_s") or probe_dur(path)
        maxlen = float(s.get("duree_max", sdur))
        start_in = 0.0
        t = float(s["t"]) - float(anchor)
        if t < 0:
            start_in, t = -t, 0.0
        length = max(0.02, min(sdur - start_in, maxlen))
        g = min(float(s.get("gain", 0.3)), 1.0)
        i = inp(path)
        chains.append(
            f"[{i}:a]{FMT},atrim={start_in}:{start_in + length},asetpts=N/SR/TB,volume={g},"
            f"afade=t=in:d=0.004,afade=t=out:st={max(0, length - min(0.04, length / 3))}:d={min(0.04, length / 3)},"
            f"adelay={int(round(t * 1000))}:all=1[s{k}]")
        mixes.append(f"[s{k}]")

    if not mixes:
        sys.exit("Rien a mixer.")
    lufs = float(cfg.get("loudness", -14))  # volume final : -14 LUFS, la norme des réseaux sociaux
    chains.append(f"{''.join(mixes)}amix=inputs={len(mixes)}:normalize=0:dropout_transition=0,"
                  f"atrim=0:{dur},loudnorm=I={lufs}:TP=-1.5:LRA=11,aresample={SR},"
                  f"alimiter=limit=0.9:level=disabled,afade=t=out:st={max(0, dur - 0.6)}:d=0.6[out]")
    out = P(cfg.get("sortie", "mix.m4a"))
    tmp = out + ".tmp.m4a"
    cmd = ["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(chains), "-map", "[out]",
           "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), tmp]
    r = subprocess.run(cmd)
    if r.returncode != 0:
        sys.exit("ffmpeg a echoue pendant le mixage.")
    os.replace(tmp, out)
    print("OK", out)
    if video:
        final = P(cfg.get("video_finale", "final.mp4"))
        tmpv = final + ".tmp.mp4"
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-i", out, "-map", "0:v:0", "-map", "1:a:0",
                            "-c:v", "copy", "-c:a", "copy", "-t", str(dur), "-movflags", "+faststart", tmpv])
        if r.returncode != 0:
            sys.exit("ffmpeg a echoue pendant l'assemblage.")
        os.replace(tmpv, final)
        print("OK", final)


if __name__ == "__main__":
    main()
