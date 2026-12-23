# Rai reel engine (comic book, canvas 2D). Copied from the Agoli Manjanna reel, new cast and scenes
Every frame is a pure function of time, drawn in headless Chromium.
- `lib.js` ink, halftone, lettering, panels, props. `people.js` faces and bodies. `scenes.js` the cast (professor, ajja, the RAI crown), all scenes and the `SCENES` start times. `main.js` panel transitions, captions, label.
- `words.json` (Whisper on voice_raw.mp3) + `captions.py` -> `timing.js`. Draft time = raw time minus 0.1 s after 5.65 s (one long pause is cut in `mix.py`).
- `node render.js sheet out.jpg 1.5 20 63` contact sheet. `node render.js cover ../cover.jpg`. `node render.js video <frames folder> 0 86` full reel as jpg frames; delete the frames you want drawn again.
- `python3 mix.py mix.m4a` sound. Then `ffmpeg -framerate 30 -i <frames folder>/%05d.jpg -i mix.m4a -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a copy ../draft.mp4`.
