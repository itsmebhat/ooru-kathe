# Pardana reel engine (living letters)
Every frame is a pure function of time, drawn in SVG.
- `glyphs.py` -> `glyphs.js` (letter shapes). `lib.js` letters, people, bird, lamp. `scenes.js` scenes, transitions, captions, cover. `kit.js` palms and houses, from the Gowda reel.
- `words.json` (Whisper on voice_clean.m4a) + `captions.py` -> `timing.js`.
- `node render.js sheet out.jpg 1.5 20 63` contact sheet. `node render.js video out.mp4 0 104.6` full silent video, about 4 minutes. `python3 mix.py mix.m4a` sound. Join the two with ffmpeg.
