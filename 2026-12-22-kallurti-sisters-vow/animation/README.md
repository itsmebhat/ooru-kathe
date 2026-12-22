# Kallurti reel engine (lamp-lit shadow play)
Every frame is a pure function of time, drawn on canvas 2D.
- `kit.js` cloth, light, jointed puppets, props, text. `scenes.js` scenes, titles, cover. `words.json` (Whisper) + `captions.py` -> `timing.js`.
- `node render.js sheet out.jpg 1.5 20 63`, `node render.js video out.mp4 0 105.8` (silent), `python3 mix.py mix.m4a`. Join with ffmpeg.
