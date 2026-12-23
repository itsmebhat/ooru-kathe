# Shettigar reel engine (woven cloth, canvas 2D)
Every frame is a pure function of time, drawn in headless Chromium. Started from the Agoli Manjanna comic engine.
- `lib.js` threads: weave background, satin stitch fills, stitched outlines, `patch()` (cream sewn edge), lettering, props. `people.js` faces, bodies, the cast. `scenes.js` all scenes with start times, and the cover. `main.js` transitions (weave, unravel, shuttle), side borders, captions, label.
- `words.json` (Whisper on voice_raw.mp3) + `captions.py` -> `timing.js`.
- `node render.js sheet out.jpg 1.5 20 63` contact sheet. `node render.js cover ../cover.jpg`. `node render.js video <frames folder> 0 98.2` full reel as jpg frames; delete the frames you want drawn again.
- `python3 mix.py mix.m4a` sound. Then `ffmpeg -framerate 30 -i <frames folder>/%05d.jpg -i mix.m4a -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a copy ../draft.mp4`.
