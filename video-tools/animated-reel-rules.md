# Rules for every fully animated Ooru Kathe reel (Claude Code)

Each reel folder has `animation_prompt.md` (scenes) and `voice/eleven_text.txt` (script). Follow this file for everything else.

## Workflow. Stop at each gate and wait for Praveen's OK
1. Read `video-tools/hyperframes/hyperframes/SKILL.md` and `hyperframes-cli/SKILL.md`, then the reel's two files.
2. GATE 1, look: draw 3 still frames (opener, one character scene, the twist) at 1080x1920. Show them. Wait.
3. GATE 2, motion: animate only the first 10 seconds. Show it. Wait.
4. Build the full reel, check a contact sheet of frames, fix, then show the final.
Never post or upload anywhere.

## Audio
- Voice file: `voice/voice_raw.mp3` (or .m4a). If it is missing, do gates 1 and 2 with placeholder timing, then ask for it.
- Word timings: `python3 video-tools/reel-pipeline/voice.py words <audio> words.json medium "<names>"`. Every scene change follows a spoken word, never a guess.
- The voice is ElevenLabs. Do not change its speed. Shorten any silence over 0.6 s. Report words that sound wrong with their time. Do not try to fix the pronunciation.
- Sound effects from `video-tools/reel-pipeline/sfx`, quiet under the voice. No music (Praveen adds a song in Instagram).

## Look: "moving storybook" (default)
If the reel's `animation_prompt.md` has a "## Style" section, that style replaces this look, its palette and the "Style reference" stills. The text, respect, audio and output rules always stay.
- Layered cut-paper illustration drawn in code (SVG, canvas): 4 to 6 depth layers with slow parallax, soft paper grain, warm rim light.
- Palette: laterite red #A6452E, palm green #2F5D3A, turmeric #E3A72F, monsoon blue-grey #3C5566, lamp cream #F6E7C8, night ink #1C1A24.
- Real coastal Karnataka: Mangalore-tile roofs, laterite walls, areca and coconut palms, paddy, red mud roads. Nothing that looks like Kerala, Bengal or Rajasthan.
- Characters need real expressive faces: eyes, brows and mouth that change with the line. No faceless figures, no stick figures, no emoji faces.
- Characters are invented. Do not copy any known cartoon, film or game character or studio style.
- Something new on screen every 2 to 3 seconds. No plain word card as the opener. No black bars, no empty space.
- Motion: ease in and out, small overshoot, only transform and opacity, stagger 40 to 80 ms.

## Text
- Captions: 2 to 4 words at a time, synced to the voice, bottom third (y 1300 to 1500), cream with dark outline, punch words in turmeric. Spelling comes from `eleven_text.txt`, with Kannada words shown in English letters.
- Big title words above y 1100. Keep everything inside x 90 to 990 and y 220 to 1560.
- Kannada text only with a real font (Noto Sans Kannada). Check it renders.
- Small "Illustration" label, top left, all through. Last scene: "Follow @oorukathe".

## Respect
- No joke or cartoon look for gods, daivas or worship. Show them as a lamp, a silhouette or a garland, never a face.
- No blood, no bodies. No community shown as a villain. No real living person.

## Output
`final.mp4` in the reel folder: 1080x1920, 30 fps, H.264, AAC 192k, under 95 MB. Also `cover.jpg`. Commit and push to main.

## Style reference
`video-tools/animated-style/*.jpg` are three stills from the Gowda reel. Match their drawing style, light, paper grain and captions. Do not copy the people in them. If the Gowda reel's code is already in this repo, reuse its engine and helpers.

## Overnight mode (only when the prompt says "overnight mode")
Praveen is asleep, so do not wait at the gates. Replace each gate with your own check:
1. Draw the 3 stills, look at them, fix what is weak, save them as `stills/`.
2. Animate the first 10 seconds, check a contact sheet, fix.
3. Build the full reel. Look at one frame every 2 seconds against the scene table and `eleven_text.txt`: spelling, wrong scene on a line, text cut off, empty space, sound in sync.
4. Save as `draft.mp4` (not `final.mp4`) with `cover.jpg` and `notes.md` (what to check, words that sound wrong with their time, anything skipped).
- Commit and push after each step, so nothing is lost if usage runs out. If the folder already has partial work, continue from it.
- One reel only. Never post, upload or message anyone.
- If push to main is refused, push a branch and write its name in `notes.md`.

## Learned from the first five reels
- The first frame (0:00) must already be the full strong picture with its title. No fade in from an empty scene.
- Do not leave the lower third as plain empty ground. Put something there: people, water, grass, props.
- Never use "THE TWIST" as a title. Use the question of that story.
- Captions must not cover a face or hands.
- The cover must say only what the voice says.
- Reuse engines: comic = `2026-12-22-agoli-manjanna-bhima/animation`, 3D miniature = `2026-12-22-ballal-one-word-four-doors/animation`, shadow play = `2026-12-22-kallurti-sisters-vow/animation`. Copy the code into the new reel folder, never edit the old one.
