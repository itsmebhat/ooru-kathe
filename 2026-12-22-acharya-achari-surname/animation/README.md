# Acharya reel engine (carved stone relief)
Every frame is a pure function of time. Shapes write a height map; one low light, cast shadows and hollows turn it into stone.
- `engine.c` height map and lighting (built by itself on first use, needs gcc). `stone.py` drawing layer, stone texture, gold letters. `people.py` faces and bodies. `props.py` tools, elephant, temple, lamps. `scenes.py` all scenes, start times in `SC`, and the cover. `main.py` stone transitions, dust, flames, captions, label.
- `words.json` (Whisper on voice_raw.mp3) + `captions.py` -> `timing.js`. Captions and sound mix come from the Agoli reel.
- Setup: `pip install opencv-python-headless`.
- `SS=1 python3 main.py sheet out.jpg 1.5 20 63` fast contact sheet. `python3 main.py cover ../cover.jpg`. `python3 main.py video <frames folder> 0 98.9` full reel (about 12 minutes); delete the frames you want drawn again.
- `python3 mix.py mix.m4a`, then `ffmpeg -framerate 30 -i <frames>/%05d.jpg -i mix.m4a -c:v libx264 -preset fast -crf 21 -maxrate 7000k -bufsize 14000k -pix_fmt yuv420p -c:a copy ../draft.mp4`.
- New stone colour: change the colour in `stage(...)` of that scene.
