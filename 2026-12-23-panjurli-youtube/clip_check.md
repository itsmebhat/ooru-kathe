# Clip check

Gate 1 (0:00 to 0:31.8). Rebuild: `cd edit && python3 build.py gate1.json out.mp4`

| Shot | Kind | Status | Notes |
|---|---|---|---|
| S01 boar | AI | Usable | Slowed 14 percent. The steam puff is a little big. |
| S02 farmer | AI, second try | Usable only in a tight frame | The full clip has fake film-reel edges and a second torch that appears from nowhere at 4 s. Both are cropped out. A small far light shows behind him for a moment. First try was rejected: it had a sacred thread. |
| S03 hoof prints | AI | Usable only in a tight frame | The near hoof print looks like a clay ring, so it is cropped out. We see the broken rice, rain rings and torch light, not a clear print. |
| S04, S05, S06 | REAL | AI pictures | No real shots were available. |
| All other shots | | AI pictures with camera movement | See `pictures/`. |

S01 to S03 are 720p clips made with Google's video model (Gemini Omni Flash). They are enlarged to fit 1080p.
Cuts moved from the shot list: S02 starts at 5.83 (was 5.7), S03 at 12.88 (was 13.2), both within 0.4 s.
Sound: the rain, fire and insects come from the AI clips. Final sound is made in `edit/sound.py`; see `credits.md`.

## Fixed 24 Dec: both voice holes are filled
`edit/join_voice.py` puts `missing_1.mp3` and `missing_2.mp3` in at pauses -> `voice/part1_full.mp3`, `part2_full.mp3`. missing_1 was read about 2 semitones deeper, so it was raised to match. The film uses the `_full` files.

## What was missing (found 23 Dec with speech-to-text)
- `voice/part1.mp3` at 2:34: jumps from "ಮಣ್ಣು" to "ಆದ್ರೆ ಕೊನೆ ಎರಡರಲ್ಲೂ ಒಂದೇ". Shiva's anger and Parvati standing between are missing. Text: `voice/missing_1.txt`.
- `voice/part2.mp3` at 2:27 (film time 5:45): jumps from "ದೈವದ ಸಿಟ್ಟು" to "ಹೆಸರಿನಲ್ಲಿ? ಊರಿನ ಹೆಸರು ಹಾಕಿ". The whole forest message is missing. Text: `voice/missing_2.txt`.
- The times in `shotlist.md` were made as if the voice was complete, so they do not fit the words after 1:03. The edit now uses `edit/cut.py`: every picture starts on its own line of the script.
