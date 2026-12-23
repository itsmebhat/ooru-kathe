# Mascarenhas reel engine (travel postcards, canvas 2D)
Started from the Shettigar engine. `card.js` flat inks, paper layers (`patch`, `lay`), print grain, stamps, tags, tickets, postmarks. `people.js` faces, bodies. `scenes.js` scenes and cover. `main.js` flights between cards, captions.
- `python3 captions.py` words.json -> timing.js. `node render.js sheet out.jpg 1.5 20 63`. `node render.js video <folder> 0 102.95`. `python3 mix.py mix.m4a`. Then ffmpeg two-pass at 6200k to `../draft.mp4`.
