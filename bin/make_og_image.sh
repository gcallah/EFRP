#!/bin/sh
# Render bin/og-image.html to graphics/og-image.png (1200x630) with headless Chrome.
cd "$(dirname "$0")/.." || exit 1
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu \
  --hide-scrollbars --window-size=1200,630 --virtual-time-budget=5000 \
  --screenshot="$PWD/graphics/og-image.png" "file://$PWD/bin/og-image.html"
