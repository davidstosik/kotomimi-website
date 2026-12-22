#!/bin/bash
# Replace the phone pictures with ones cut out of new App Store screenshots. Needs ImageMagick.
# Usage: bash pictures.sh <screenshots folder>
# The folder holds en-US, fr-FR and ja, each with large-1320x2868/<number>-<name>.png.
set -euo pipefail
source="${1:?Name the screenshots folder}"
images="$(cd "$(dirname "$0")" && pwd)/static/images"
for locale in en-US fr-FR ja; do
  for name in scrapbook dark compose read timeline; do
    # The crop is the phone's screen inside the framed 1320-pixel screenshot.
    magick "$source/$locale/large-1320x2868/"*"-$name.png" -crop 1006x2185+157+639 +repage \
      -resize '640x1390!' -strip -quality 82 "$images/${locale%%-*}-$name.webp"
  done
done
