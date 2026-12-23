# Alva reel engine (living old map, canvas 2D)
Every frame is a pure function of time, drawn in headless Chromium. Started from the Agoli Manjanna engine.
- `lib.js` ink pen, hatching, lettering, labels, houses, palms. `people.js` faces and bodies. `map.js` projection, camera, coast, waves, hills. `scenes.js` views, camera flights (`KEYS`) and all scenes. `main.js` paper, ink wobble, captions, label.
- `coast.js` coastline only, no borders (Natural Earth, public domain).
- `words.json` (Whisper) + `captions.py` -> `timing.js`.
- `node render.js sheet out.jpg 1.5 20 63` contact sheet. `node render.js cover ../cover.jpg`. `node render.js video <frames folder> 0 95.6` full reel as jpg frames; delete the frames you want drawn again.
- `python3 mix.py mix.m4a` sound. Then `ffmpeg -framerate 30 -i <frames folder>/%05d.jpg -i mix.m4a -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a copy ../draft.mp4`.
