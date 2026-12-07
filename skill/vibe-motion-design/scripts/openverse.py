#!/usr/bin/env python3
"""Recherche et telechargement de sons et photos CC0 (libres de droits) via l'API Openverse.

  python3 openverse.py sons "whoosh" --n 8 --dir sons_projet
  python3 openverse.py musique "lofi chill" --n 6 --dir musique_projet --min 30
  python3 openverse.py photos "coffee shop" --n 10 --dir photos_projet

- Licence filtree sur CC0 uniquement (sons : source freesound ; photos : stocksnap, pexels...).
- Chaque fichier telecharge est ajoute a credits.json (titre, auteur, lien, licence).
- L'API limite fortement le debit sans compte : en cas de refus (429), le script s'arrete et
  affiche la marche a suivre manuelle (ne pas insister, le blocage peut durer plusieurs heures).
"""
import argparse, json, os, sys, time, urllib.error, urllib.parse, urllib.request

UA = {"User-Agent": "vibe-motion-design/1.0"}
MANUEL = """
L'API Openverse refuse les requetes pour le moment (limite de debit ou acces anonyme bloque).
Marche a suivre manuelle pour l'utilisateur :
  Sons    : https://freesound.org/search/?f=license:%22Creative+Commons+0%22  -> taper le mot, ecouter,
            bouton Download (compte gratuit), puis envoyer les fichiers a Claude.
  Musique : meme lien avec le mot "music" ou "loop", ou https://pixabay.com/music/ (licence Pixabay,
            utilisable en commercial sans attribution).
  Photos  : https://stocksnap.io (CC0) ou https://www.pexels.com (licence Pexels), telecharger en
            taille originale puis envoyer a Claude.
"""


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40)


def search(kind, q, n, min_s=0):
    if kind == "photos":
        params = {"q": q, "license": "cc0", "page_size": min(n * 2, 40)}
        url = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(params)
    else:
        params = {"q": q, "license": "cc0", "source": "freesound", "page_size": min(n * 3, 50)}
        if kind == "musique":
            params["category"] = "music"
        url = "https://api.openverse.org/v1/audio/?" + urllib.parse.urlencode(params)
    try:
        res = json.load(get(url))["results"]
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 429):
            print(MANUEL); sys.exit(2)
        raise
    if kind != "photos" and min_s:
        res = [r for r in res if (r.get("duration") or 0) >= min_s * 1000]
    return res[:n]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["sons", "musique", "photos"])
    ap.add_argument("q"); ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--dir", default="medias"); ap.add_argument("--min", type=float, default=0)
    a = ap.parse_args()
    os.makedirs(a.dir, exist_ok=True)
    cred_path = os.path.join(a.dir, "credits.json")
    credits = json.load(open(cred_path)) if os.path.exists(cred_path) else []
    for r in search(a.kind, a.q, a.n, a.min):
        if a.kind == "photos":
            url = f"https://api.openverse.org/v1/images/{r['id']}/thumb/?full_size=true"
            ext = ".jpg"
        else:
            url = r["url"]; ext = os.path.splitext(urllib.parse.urlparse(url).path)[1] or ".mp3"
        slug = "".join(c if c.isalnum() else "-" for c in a.q.lower())[:20]
        fn = os.path.join(a.dir, f"{slug}-{r['id'][:8]}{ext}")
        try:
            open(fn, "wb").write(get(url).read())
        except Exception as e:
            print("echec", r.get("title"), e); continue
        credits.append({"fichier": os.path.basename(fn), "titre": r.get("title"), "auteur": r.get("creator"),
                        "source": r.get("foreign_landing_url"), "licence": "CC0 1.0",
                        "duree_s": round((r.get("duration") or 0) / 1000, 2) if a.kind != "photos" else None})
        print("OK", fn, "|", r.get("title"))
        time.sleep(1.5)
    json.dump(credits, open(cred_path, "w"), indent=1, ensure_ascii=False)
    if a.kind != "photos":
        print("\nVerifier la qualite : python3 audio_check.py", os.path.join(a.dir, "*"))


if __name__ == "__main__":
    main()
