#!/usr/bin/env bash
# Empaquette le skill dans dist/vibe-motion-design.skill (archive zip, SKILL.md dans un dossier).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p dist
rm -f dist/vibe-motion-design.skill
(cd skill && zip -qr ../dist/vibe-motion-design.skill vibe-motion-design -x '*/__pycache__/*' '*.pyc' '*/.DS_Store')
echo "OK dist/vibe-motion-design.skill ($(du -h dist/vibe-motion-design.skill | cut -f1))"
