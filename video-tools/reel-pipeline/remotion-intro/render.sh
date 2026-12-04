#!/bin/sh
# usage: sh render.sh props.json out.mov   -> transparent animated title/chips (ProRes 4444)
# first run: (cd remotion-intro && npm install)
cd "$(dirname "$0")" || exit 1
CH=$(python3 -c "from playwright.sync_api import sync_playwright
with sync_playwright() as p: print(p.chromium.executable_path)")
npx remotion render src/index.jsx Intro "$2" --props="$1" --codec=prores --prores-profile=4444 --pixel-format=yuva444p10le \
  --image-format=png --browser-executable="$CH" --log=error
