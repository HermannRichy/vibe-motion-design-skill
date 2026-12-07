#!/usr/bin/env bash
# Cree un dossier de projet video pret a l'emploi.
#   bash new_project.sh ~/videos/ma-pub
# Contenu : scene/ (page d'animation + polices + GSAP), planche-da/ (propositions de DA), medias/, sons/, sortie/, reperes.json
# Installe les dependances (pnpm si present, sinon npm) et verifie ffmpeg et Chrome.
set -euo pipefail
KIT="$(cd "$(dirname "$0")/.." && pwd)"
DEST="${1:?Donner le dossier du projet}"
mkdir -p "$DEST"/{scene/lib,planche-da,medias,sons,sortie,planches}
cp -n "$KIT"/templates/scene/{index.html,engine.js,design.js,scenes.js,timing.js,icons.js} "$DEST/scene/" 2>/dev/null || true
cp -rn "$KIT/assets/fonts" "$DEST/scene/" 2>/dev/null || true
cp -n "$KIT"/templates/planche-da/{index.html,directions.js} "$DEST/planche-da/" 2>/dev/null || true
cp -n "$KIT"/assets/sons/* "$DEST/sons/" 2>/dev/null || true
cp -n "$KIT/templates/reperes.json" "$DEST/reperes.json" 2>/dev/null || true
cd "$DEST"
[ -f package.json ] || echo '{"name":"video","private":true}' > package.json
PM=npm; command -v pnpm >/dev/null && PM=pnpm
if [ ! -d node_modules/gsap ]; then
  if [ "$PM" = pnpm ]; then pnpm add gsap playwright-core @tabler/icons @phosphor-icons/core lucide-static >/dev/null;
  else npm i gsap playwright-core @tabler/icons @phosphor-icons/core lucide-static --silent; fi
fi
cp node_modules/gsap/dist/gsap.min.js scene/lib/
python3 -c "import numpy, PIL" 2>/dev/null || pip install numpy pillow --break-system-packages -q
command -v ffmpeg >/dev/null || echo "ATTENTION : ffmpeg absent (apt-get install -y ffmpeg)"
CH=""; for c in "${CHROME_PATH:-}" /usr/bin/google-chrome /usr/bin/chromium /usr/bin/chromium-browser; do [ -n "$c" ] && [ -x "$c" ] && CH=$c && break; done
[ -n "$CH" ] || echo "ATTENTION : Chrome absent (npx playwright install chromium, puis CHROME_PATH=chemin)"
echo "Projet pret : $DEST"
