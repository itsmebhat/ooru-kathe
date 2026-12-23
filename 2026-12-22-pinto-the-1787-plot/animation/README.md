# Pinto reel engine (comic case board, canvas 2D)
Copied from the Rai reel. `board.js`: cork, pinned cards, red string, torch light, Goa map, loaf. `scenes.js`: cast and all scenes. `main.js`: panel transitions, new one is `open` (a pinned card grows into the full page).
- `python3 captions.py`: words.json (Whisper) -> timing.js. `node render.js sheet out.jpg 1 5 9`. `node render.js cover ../cover.jpg`.
- `node render.js video <folder> 0 75.48`, `python3 mix.py mix.m4a`, then ffmpeg two-pass at 6200k to `../draft.mp4`.
- New voice for one line: replace voice_raw.mp3, run voice.py words and captions.py again, then move the scene start times in `scenes.js`.
