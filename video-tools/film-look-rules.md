# Film-look YouTube videos (Claude Code is the editor)

Use for Panjurli and Koti Chennaya. This replaces `animated-youtube-rules.md` and each folder's old `animation_prompt.md`. Do not draw or animate any scene in code. Every picture is a real clip or an AI video clip that Praveen puts in `clips/`.

## Before editing
1. Read `shotlist.md`. List which clips in `clips/` are present, missing or shorter than needed. Never replace a missing clip with a drawing. Put a black frame with the shot number in the draft.
2. Look at 3 frames of each AI clip. Reject and list: extra fingers, changing faces, melting objects, garbled text, plastic skin, wrong clothes, anything that looks like another region.
3. The same person must look the same in all shots. List the ones that do not.

## Edit
- 1920x1080, 24 fps. Voice: `voice/part1.mp3`, 0.5 s gap, `voice/part2.mp3`. Do not change its speed. Cut times come from `shotlist.md`. They are estimates made from the pauses, so move a cut up to 0.4 s to land on a pause.
- Golden rule: a new picture or a clearly different crop at least every 3 seconds. No shot over 3.0 s.
- Straight cuts. A dissolve only when time passes. No zoom punches, whooshes, stickers, bouncing titles or word-by-word captions.
- If a clip is short, slow it by 15 percent at most, or use a second part of it. No frozen frames.
- One colour grade over everything, real and AI together: slightly lower contrast, muted green, warm skin, the same fine film grain, very light vignette. Match brightness between neighbouring shots.
- 2.39:1 film bars are fine on this video. Subtitles: small, plain, Kannada from `voice/eleven_text.txt`, inside the picture, soft shadow. Also save `subtitles_kn.srt`.
- CARD shots: small quiet film titles. Old book pages only as real scans.
- Sound does half the work: rain, crickets, frogs, river, wind in palms, footsteps in mud, temple bell far away, cloth, fire. Real recordings with a free licence, listed in `credits.md`. Room tone under the whole film. Silence for one second at the arrow shot in Koti Chennaya.
- Music: slow, low, copyright-safe, none under the hook.

## Respect and honesty
- No daiva face, no god's face. No blood, wounds or bodies.
- Last card, small: "Story scenes made with AI. Voice: AI audio." On YouTube set "AI use" to Yes. Never write "real footage" about an AI shot.

## Gates. Stop and wait for Praveen at each
1. First 30 seconds. 2. Full rough cut. 3. Final with grade and sound: `final.mp4`, `thumbnail.jpg`, `chapters.txt`. Never post.
Commit scripts and lists. Files over 95 MB stay out of git: tell Praveen where they are.
