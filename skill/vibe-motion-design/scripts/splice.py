#!/usr/bin/env python3
"""Remplace un passage corrige dans une video deja rendue (sans tout re-rendre).

  node render.mjs --page scene/index.html --out sortie/extrait.mp4 --from 8 --to 16
  python3 splice.py sortie/video.mp4 sortie/extrait.mp4 8 sortie/video_corrigee.mp4

L'extrait remplace la video a partir de l'instant donne, sur sa propre duree.
"""
import subprocess, sys


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout.strip())


if len(sys.argv) != 5:
    sys.exit(__doc__)
src, part, t0, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
t1 = t0 + dur(part)
fc = (f"[0:v]trim=0:{t0},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];"
      f"[0:v]trim={t1},setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1:a=0,format=yuv420p[v]")
r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-i", part, "-filter_complex", fc, "-map", "[v]",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", "30", "-movflags", "+faststart", out])
sys.exit(r.returncode or print("OK", out))
