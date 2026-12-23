# Poojary reel engine (lamp-lit shadow play)
Copied from the Kallurti reel. New in `props.js`: bow, hand lamp, sword, shield, stone, garadi hall, temple, name plate, umbrella, mango, bright cut-out gym boy, dawn orange light `train`.
- `python3 captions.py`: words.json (Whisper) -> timing.js. `node render.js sheet out.jpg 1.5 5.5 -1` (-1 is the cover).
- `node render.js video <folder> 0 103.83`, `python3 mix.py mix.m4a`, then ffmpeg two-pass at 6200k to `../draft.mp4`.
- New voice for one word: replace voice_raw.mp3, run voice.py words and captions.py again, then check the scene start times in `scenes.js` (`SC`) and the titles (`TEXT`).
