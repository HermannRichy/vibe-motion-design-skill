#!/usr/bin/env python3
"""Planche d'images (contact sheet) pour verifier une video, des rushs ou des ecrans cles.

  python3 sheet.py --video final.mp4 --n 20 --out planche.jpg          (20 images reparties)
  python3 sheet.py --video final.mp4 --times 1.2,4.5,9 --out p.jpg      (instants precis)
  python3 sheet.py --dir planches --out ecrans-cles.jpg                 (images d'un dossier)
  python3 sheet.py --video inspiration.mp4 --every 2 --out ref.jpg      (une image toutes les 2 s)

Chaque vignette porte son instant (ou le nom du fichier). --cols pour le nombre de colonnes.
"""
import argparse, glob, io, os, subprocess
from PIL import Image, ImageDraw, ImageFont


def duration(v):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v],
                         capture_output=True, text=True).stdout
    return float(out.strip() or 0)


def frame(v, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", v, "-frames:v", "1", "-f", "image2pipe",
                          "-c:v", "png", "-"], capture_output=True).stdout
    return Image.open(io.BytesIO(raw)).convert("RGB") if raw else None


def font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/Library/Fonts/Arial Bold.ttf",
              "C:/Windows/Fonts/arialbd.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video"); ap.add_argument("--dir")
    ap.add_argument("--n", type=int, default=0); ap.add_argument("--times"); ap.add_argument("--every", type=float)
    ap.add_argument("--cols", type=int, default=0); ap.add_argument("--thumb", type=int, default=360)
    ap.add_argument("--out", default="planche.jpg")
    a = ap.parse_args()
    items = []
    if a.dir:
        for f in sorted(glob.glob(os.path.join(a.dir, "*.png")) + glob.glob(os.path.join(a.dir, "*.jpg"))):
            items.append((os.path.splitext(os.path.basename(f))[0], Image.open(f).convert("RGB")))
    elif a.video:
        d = duration(a.video)
        if a.times:
            ts = [float(x) for x in a.times.split(",")]
        elif a.every:
            ts = [i * a.every for i in range(int(d // a.every) + 1)]
        else:
            n = a.n or 20
            ts = [d * (i + 0.5) / n for i in range(n)]
        for t in ts:
            im = frame(a.video, min(t, max(0, d - 0.05)))
            if im:
                items.append((f"{t:.2f} s", im))
    if not items:
        raise SystemExit("Aucune image.")
    w0, h0 = items[0][1].size
    tw = a.thumb
    th = int(tw * h0 / w0)
    cols = a.cols or (6 if h0 > w0 else 4)
    rows = (len(items) + cols - 1) // cols
    pad, lab = 12, 34
    sheet = Image.new("RGB", (cols * (tw + pad) + pad, rows * (th + lab + pad) + pad), (18, 18, 20))
    dr = ImageDraw.Draw(sheet)
    f = font(20)
    for k, (label, im) in enumerate(items):
        x = pad + (k % cols) * (tw + pad)
        y = pad + (k // cols) * (th + lab + pad)
        sheet.paste(im.resize((tw, th), Image.LANCZOS), (x, y + lab))
        dr.text((x + 2, y + 6), label, fill=(235, 235, 235), font=f)
    sheet.save(a.out, quality=88)
    print("OK", a.out, f"{len(items)} images")


if __name__ == "__main__":
    main()
