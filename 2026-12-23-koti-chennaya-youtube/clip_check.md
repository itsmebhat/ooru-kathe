# Voice and clip check (24 Dec)

No clips yet: all scenes will be AI pictures with slow camera movement.

## Fixed 24 Dec: both holes are filled
`edit/join_voice.py` joins the new files at pauses -> `voice/part1_full.mp3`, `part2_full.mp3`. missing_1 was lowered and missing_2 raised in pitch to match. The repeated lines are removed.

## What was missing (found with speech-to-text)
- `voice/part1.mp3` at 2:43: jumps from "ಚೆಂಡಿನಿಂದ" to "ಬುದ್ಯಂತ ಅವಮಾನ ಮಾಡಿದ". The ball game and the water fight are missing. Text: `voice/missing_1.txt`.
- `voice/part2.mp3` at 2:30: jumps from "ಒಟ್ಟಿಗೇ ಹೋದ್ರು" to "ಅಲ್ಲಿ ಗರಡಿ ಉಂಟು". The facts part (dates, 1894, Padumale) is missing. Text: `voice/missing_2.txt`.
- Record both with the same voice and save them as `voice/missing_1.mp3` and `voice/missing_2.mp3`. The first and last lines repeat on purpose, so the join is clean.
- Times in `shotlist.md` after 2:43 do not fit the voice. The edit will follow the spoken lines instead.
