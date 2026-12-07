#!/usr/bin/env python3
"""Outils pour le mode B (vraie video + motion design par-dessus).

  python3 rushes.py probe rush1.mov rush2.mp4             fiche technique de chaque rush
  python3 rushes.py proxy rush.mov rush_cfr.mp4            cadence fixe 30 i/s, rotation appliquee, H.264
  python3 rushes.py speech rush_cfr.mp4 > parole.json      segments de parole (pour le derushage)
  python3 rushes.py cut coupes.json montage.mp4            assemble les morceaux retenus
  python3 rushes.py reframe montage.mp4 cadre.mp4 --ratio 9:16 [--face] [--w 1080]
  python3 rushes.py audio montage.mp4 voix_propre.wav      nettoyage : bruit reduit, volume normalise
  python3 rushes.py overlay cadre.mp4 habillage.mov final_sans_mix.mp4

coupes.json : [{"fichier": "rush1_cfr.mp4", "debut": 2.4, "fin": 7.9}, ...]
Les raccords son ont un fondu de 10 ms pour eviter les clics.
--face recadre en suivant le visage (OpenCV) ; sinon recadrage centre.
"""
import json, os, subprocess, sys


def run(cmd):
    r = subprocess.run(cmd)
    if r.returncode != 0:
        sys.exit("Echec : " + " ".join(cmd[:6]) + " ...")


def ffprobe(f):
    out = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", f],
                         capture_output=True, text=True).stdout
    return json.loads(out or "{}")


def probe(files):
    rep = []
    for f in files:
        d = ffprobe(f)
        v = next((s for s in d.get("streams", []) if s["codec_type"] == "video"), {})
        a = next((s for s in d.get("streams", []) if s["codec_type"] == "audio"), None)
        rot = 0
        for sd in v.get("side_data_list", []):
            rot = int(sd.get("rotation", rot) or 0)
        rot = int(v.get("tags", {}).get("rotate", rot) or rot)
        fr = lambda x: (lambda n, d: round(float(n) / float(d), 3) if float(d) else 0)(*x.split("/")) if x else 0
        r_fps, a_fps = fr(v.get("r_frame_rate")), fr(v.get("avg_frame_rate"))
        w, h = v.get("width"), v.get("height")
        if abs(rot) in (90, 270):
            w, h = h, w
        info = {"fichier": f, "duree_s": round(float(d.get("format", {}).get("duration", 0)), 2),
                "largeur": w, "hauteur": h, "orientation": "verticale" if (h or 0) > (w or 0) else "horizontale",
                "cadence": a_fps, "cadence_variable": abs(r_fps - a_fps) > 0.5, "rotation": rot,
                "codec": v.get("codec_name"), "son": bool(a), "taille_mo": round(os.path.getsize(f) / 1e6, 1)}
        rep.append(info)
        print(json.dumps(info, ensure_ascii=False))
    return rep


def proxy(src, dst, fps=30, maxh=1920):
    vf = f"fps={fps},scale='if(gt(ih,iw),min(iw,{maxh}*iw/ih),-2)':'if(gt(ih,iw),-2,min(ih,{maxh}))':flags=lanczos,format=yuv420p"
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", dst])
    print("OK", dst)


def speech(src, noise="-32dB", d=0.35):
    import re
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", f"silencedetect=noise={noise}:d={d}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    dur = float(ffprobe(src)["format"]["duration"])
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    segs, t = [], 0.0
    for i, s in enumerate(st):
        if s - t > 0.2:
            segs.append({"debut": round(max(0, t - 0.08), 2), "fin": round(s + 0.12, 2)})
        t = en[i] if i < len(en) else dur
    if dur - t > 0.2:
        segs.append({"debut": round(max(0, t - 0.08), 2), "fin": round(dur, 2)})
    print(json.dumps({"fichier": src, "duree_s": round(dur, 2), "parole": segs}, indent=1))


def cut(cfg, dst):
    cuts = json.load(open(cfg, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(cfg))
    ins, fl = [], []
    for k, c in enumerate(cuts):
        f = c["fichier"] if os.path.isabs(c["fichier"]) else os.path.join(base, c["fichier"])
        ins += ["-i", f]
        L = c["fin"] - c["debut"]
        fl.append(f"[{k}:v]trim={c['debut']}:{c['fin']},setpts=PTS-STARTPTS,fps=30,format=yuv420p[v{k}]")
        fl.append(f"[{k}:a]atrim={c['debut']}:{c['fin']},asetpts=PTS-STARTPTS,aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,"
                  f"afade=t=in:d=0.01,afade=t=out:st={max(0, L - 0.01)}:d=0.01[a{k}]")
    fl.append("".join(f"[v{k}][a{k}]" for k in range(len(cuts))) + f"concat=n={len(cuts)}:v=1:a=1[v][a]")
    run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", ";".join(fl), "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-c:a", "aac", "-b:a", "192k", dst])
    print("OK", dst)


def reframe(src, dst, ratio="9:16", face=False, outw=1080):
    rw, rh = [int(x) for x in ratio.split(":")]
    d = ffprobe(src)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    W, H = int(v["width"]), int(v["height"])
    if W / H > rw / rh:
        ch, cw = H, int(round(H * rw / rh / 2) * 2)
    else:
        cw, ch = W, int(round(W * rh / rw / 2) * 2)
    outh = int(round(outw * rh / rw / 2) * 2)
    if not face:
        run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", f"crop={cw}:{ch}:(iw-{cw})/2:(ih-{ch})/2,scale={outw}:{outh}:flags=lanczos,format=yuv420p",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-c:a", "copy", dst])
        print("OK", dst); return
    try:
        import cv2, numpy as np
    except ImportError:
        sys.exit("OpenCV manquant : pip install opencv-python-headless --break-system-packages")
    cap = cv2.VideoCapture(src)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    det = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    # 1) centre du visage toutes les 0,25 s
    step = max(1, int(fps / 4)); cx = {}
    for i in range(0, n, step):
        cap.set(cv2.CAP_PROP_POS_FRAMES, i)
        ok, fr = cap.read()
        if not ok: break
        g = cv2.cvtColor(cv2.resize(fr, (W // 2, H // 2)), cv2.COLOR_BGR2GRAY)
        faces = det.detectMultiScale(g, 1.15, 5, minSize=(40, 40))
        if len(faces):
            x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
            cx[i] = (x + w / 2) * 2, (y + h / 2.6) * 2
    keys = sorted(cx)
    xs = np.interp(range(n), keys, [cx[k][0] for k in keys]) if keys else np.full(n, W / 2)
    ys = np.interp(range(n), keys, [cx[k][1] for k in keys]) if keys else np.full(n, H / 2)
    # 2) lissage fort (camera calme, pas de tremblement)
    k = int(fps * 1.2) | 1
    ker = np.ones(k) / k
    pad = lambda a: np.pad(a, (k // 2, k // 2), mode="edge")
    xs, ys = np.convolve(pad(xs), ker, "valid"), np.convolve(pad(ys), ker, "valid")
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{outw}x{outh}",
                           "-r", str(fps), "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
                           "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", dst],
                          stdin=subprocess.PIPE)
    for i in range(n):
        ok, fr = cap.read()
        if not ok: break
        x0 = int(min(max(xs[i] - cw / 2, 0), W - cw)); y0 = int(min(max(ys[i] - ch / 2, 0), H - ch))
        ff.stdin.write(cv2.resize(fr[y0:y0 + ch, x0:x0 + cw], (outw, outh), interpolation=cv2.INTER_LANCZOS4).tobytes())
    ff.stdin.close(); ff.wait()
    print("OK", dst)


def audio(src, dst):
    af = ("highpass=f=80,afftdn=nf=-25,acompressor=threshold=0.08:ratio=3:attack=10:release=200,"
          "loudnorm=I=-16:TP=-1.5:LRA=11")
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vn", "-af", af, "-ar", "48000", "-ac", "2", dst])
    print("OK", dst)


def overlay(base, ov, dst):
    run(["ffmpeg", "-y", "-v", "error", "-i", base, "-i", ov, "-filter_complex",
         "[1:v]format=yuva444p10le[o];[0:v][o]overlay=0:0:format=auto,format=yuv420p[v]", "-map", "[v]", "-map", "0:a?",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "copy", "-movflags", "+faststart", dst])
    print("OK", dst)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd, a = sys.argv[1], sys.argv[2:]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    if cmd == "probe": probe([x for x in a if not x.startswith("--")])
    elif cmd == "proxy": proxy(a[0], a[1], int(opt("--fps", 30)))
    elif cmd == "speech": speech(a[0])
    elif cmd == "cut": cut(a[0], a[1])
    elif cmd == "reframe": reframe(a[0], a[1], opt("--ratio", "9:16"), "--face" in a, int(opt("--w", 1080)))
    elif cmd == "audio": audio(a[0], a[1])
    elif cmd == "overlay": overlay(a[0], a[1], a[2])
    else: sys.exit(__doc__)


if __name__ == "__main__":
    main()
