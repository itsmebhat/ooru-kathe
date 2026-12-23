# Hebbar reel engine (3D miniature world, Three.js)
Copied from the Saldanha reel, with a toy train and new inland sets. Every frame is a pure function of time.
- `lib.js` wood material, people, houses, palms, 3D letters. `scenes.js` cast, train, sets, camera shots (`SH`), titles, cover. `main.js` light, tabletop blur, captions, final frame.
- `words.json` (Whisper on voice_raw.mp3) + `captions.py` -> `timing.js`. One pause is 0.16 s shorter (5.32-5.48 in the raw file), in `captions.py` and `mix.py`.
- Setup, outside the repo: `npm pack three@0.170.0`, unpack, then `export THREE_DIR=<path>/package`.
- `node render.js sheet out.jpg 1.5 20 63` contact sheet. `node render.js video <frames folder> 0 95.08` full reel as jpg frames; delete the frames you want drawn again. `node render.js cover ../cover.jpg`.
- `python3 mix.py mix.m4a` sound. Then `ffmpeg -framerate 30 -i <frames folder>/%05d.jpg -i mix.m4a -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a copy ../draft.mp4`.
