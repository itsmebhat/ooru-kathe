# Saldanha reel engine (3D miniature world, Three.js)
Copied from the Ballal reel, with new sets on one sea. Every frame is a pure function of time.
- `lib.js` wood material, people, houses, palms, ox, 3D letters. `scenes.js` sea, sets, ships, camera shots (`SH`), titles, cover. `main.js` light, tabletop blur, captions, final frame.
- `words.json` (Whisper on voice_raw.mp3) + `captions.py` -> `timing.js`. The voice is used as it is.
- Setup, outside the repo: `npm pack three@0.170.0`, unpack, then `export THREE_DIR=<path>/package`.
- `node render.js sheet out.jpg 1.5 20 63` contact sheet. `node render.js video <frames folder> 0 92.47` full reel as jpg frames; delete the frames you want drawn again. `node render.js cover ../cover.jpg`.
- `python3 mix.py mix.m4a` sound. Then `ffmpeg -framerate 30 -i <frames folder>/%05d.jpg -i mix.m4a -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a copy ../final.mp4`.
