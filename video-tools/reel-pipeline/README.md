# reel-pipeline

The tools behind Ooru Kathe reels: voice clean-up, word-timed scenes, captions, sound effects, cover.
Full workflow and rules live in the `ooru-kathe-reel-builder` skill; this folder is its code.

| File | What it does |
|---|---|
| `setup.sh` | One-time setup: fonts, faster-whisper |
| `voice.py` | `words` (timestamps), `silences`, `zoom` (find hidden retakes), `build` (keep last takes, tighten pauses, loudnorm) |
| `images.py` | `vertical()` for 9:16 AI images, `card()` for real photos / book lines / maps (blurred full-screen bg + framed image), `sheet()` contact sheet |
| `wm.py` | Wikimedia Commons search + download with retries (free-licence photos) |
| `build_reel.py` | Copy into the work folder as `build.py`, edit FIX / GOOGLE / AI / S, run |
| `render_v3.py` | Renderer used by build.py (zoom, crossfades, word-by-word captions, progress bar) |
| `mix.py` | `nomusic`, `ig <music>`, `yt` (ambient), `song` mixes with SFX + zoom punches |
| `cover.py` | Cover image |
| `frames.py` | One frame per scene, to check before sending |
| `sfx/`, `music/ambient.py`, `fonts/` | Assets |

Not included: the Oppenheimer music (copyrighted, too big). Ask Praveen for the track if he wants that version.
