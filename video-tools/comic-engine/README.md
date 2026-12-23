# Comic engine (shared by the 23 Dec 2026 backup reels)
Built from the Agoli Manjanna code. Every frame is a pure function of time, drawn in headless Chromium.
A reel's `animation/` folder needs: `index.html` (copy `index.template.html`), `cap.txt` (script words with `{anchors}`), `words.json` (Whisper), `scenes.js` (`SCENES`, `COVER`).
Run inside `<reel>/animation`:
- `python3 ../../video-tools/comic-engine/captions.py <end seconds>` makes `timing.js`. It lists every word Whisper heard differently.
- `node ../../video-tools/comic-engine/render.js sheet out.jpg 1.5 20 63` contact sheet.
- `sh ../../video-tools/comic-engine/build.sh ../voice/voice_final.m4a <end seconds> <frames folder outside the repo>` makes `final.mp4` and `cover.jpg`. Sound effects follow titles, boxes and scene changes on their own.
`people.js` faces and bodies, `props.js` buffalo, bus, palace, king, book, window, signs.
