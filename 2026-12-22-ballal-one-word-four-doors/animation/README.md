# Ballal reel engine (3D miniature world, Three.js)
Every frame is a pure function of time, rendered with software WebGL in headless Chromium.
- `lib.js` wood material, people with painted faces, houses, palms, buffaloes, bus, 3D letters. `scenes.js` sets, movement, camera shots (`SH`), titles, cover. `main.js` light, tabletop blur, captions, final frame.
- `words.json` (Whisper on voice_raw.mp3, shifted for one shortened pause) + `captions.py` -> `timing.js`. `glyphs.js` letter shapes, from the Pardana reel.
- Setup, outside the repo: `npm pack three@0.170.0`, unpack, then `export THREE_DIR=<path>/package`.
- `node render.js sheet out.jpg 1.5 20 63` contact sheet. `node render.js video <frames folder> 0 97.9` full reel as jpg frames, about 8 minutes; delete the frames you want drawn again. `node render.js cover ../cover.jpg`.
- `python3 mix.py mix.m4a` sound. Then `ffmpeg -framerate 30 -i <frames folder>/%05d.jpg -i mix.m4a -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a copy ../draft.mp4`.
