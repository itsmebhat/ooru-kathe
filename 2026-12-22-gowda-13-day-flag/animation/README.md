# Gowda reel engine
Everything on screen is a function of time, drawn in SVG.
- `kit.js` drawing kit (faces, hands, bodies, flag, palms, houses, titles). `layers.js`, `layers2.js` backgrounds, baked to PNG by `node bake.js`.
- `words.json` (Whisper) + `maketiming.py` -> `timing.js` (captions). `reel.js` and `scenes.js` hold the scenes. `node gen.js` writes `index.html`.
- `node peek.js out.png 1.5 20 63` gives a quick contact sheet at those seconds.
- Render: copy index.html, kit.js, timing.js, reel.js, scenes.js and assets/ to a temp folder, then HyperFrames `render --quality delivery --video-bitrate 6M --workers 4`. 103 s took about 14 minutes.
- Speech model download needs `HF_HUB_DISABLE_XET=1`.
