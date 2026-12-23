# Long YouTube videos (8 to 10 minutes), animated

Follow `animated-reel-rules.md` for look, respect, audio and learned lessons. These points replace the reel ones:

- Size 1920x1080, 30 fps, H.264, AAC 192k, about 12 Mbps for the master. Do not commit a file over 95 MB. If the master is bigger, commit a copy that fits and tell Praveen where the master is.
- Voice comes as `voice/part1.mp3` and `voice/part2.mp3`. Join them with a 0.5 s gap, same loudness. Keep pauses up to 0.9 s, this is a story.
- The voice is Kannada. Get word times with `voice.py words <audio> words.json medium "<names>"`, then line them up with `voice/eleven_text.txt`. The text file is always right, Whisper is not.
- Captions: Kannada, one short phrase at a time, Noto Sans Kannada, y 880 to 1000, cream with dark outline. Chapter names in Kannada, small, top right, for 3 seconds.
- Keep titles and faces inside x 100 to 1820, y 80 to 860.
- A new picture or camera move every 4 to 6 seconds. Every chapter gets one new place or light. Reuse characters and sets, never the same frame twice in a row.
- Work chapter by chapter: one file per chapter, render it, check a contact sheet, commit, then the next. Join at the end. If usage runs out, continue from the last finished chapter.
- Gates: 1) three stills, 2) first 30 seconds, 3) full draft. Stop at each and wait for Praveen.
- Quiet sound effects only. If music is used it must be copyright-safe, low, and silent in the saddest scene.
- Output: `final.mp4`, `thumbnail.jpg` (1280x720, big face or shape, 3 to 4 words), `chapters.txt` with real times from the finished video. Never post.
