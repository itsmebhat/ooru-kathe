# Bhandary reel engine (comic book, canvas 2D)
Every frame is a pure function of time, drawn in headless Chromium.
- `lib.js` ink, halftone, lettering, panels, props. `props.js` key, doors, ship, pot, map. `people.js` faces, bodies, this cast. `scenes.js` all scenes and the `SCENES` start times. `main.js` panel transitions, captions, label.
- `words.json` (Whisper on voice_raw.mp3) + `captions.py` -> `timing.js`.
- `node render.js sheet out.jpg 1.5 20 52` contact sheet. `node render.js cover ../cover.jpg`. `node render.js video <frames folder> 0 82.2` full reel as jpg frames; delete the frames you want drawn again.
- `python3 mix.py mix.m4a` sound. Then `ffmpeg -framerate 30 -i <frames folder>/%05d.jpg -i mix.m4a -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a copy ../draft.mp4`.
