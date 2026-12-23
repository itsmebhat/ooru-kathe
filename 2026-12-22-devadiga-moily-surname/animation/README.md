# Devadiga reel engine ("sound you can see", canvas 2D)
Every frame is a pure function of time, drawn in headless Chromium.
- `captions.py`: words.json (Whisper) -> `timing.js` (captions, drum hits) and `beats.json`. The drum list lives here; picture and sound both read it.
- `lib.js` rings, light, lettering, props. `people.js` faces, players. `scenes.js` scenes and the `SCENES` start times. `main.js` scene changes, bloom, captions.
- `node render.js sheet out.jpg 1.5 20 63` contact sheet. `node render.js cover ../cover.jpg`. `node render.js video <frames> 0 107` full reel (about 2 minutes); delete the frames you want drawn again.
- `python3 mix.py mix.m4a`, then `ffmpeg -framerate 30 -i <frames>/%05d.jpg -i mix.m4a -c:v libx264 -crf 21 -maxrate 6000k -bufsize 12000k -pix_fmt yuv420p -c:a copy ../draft.mp4`. Keep the maxrate: without it the file is over 100 MB.
