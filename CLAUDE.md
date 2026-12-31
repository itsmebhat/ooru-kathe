# Working in this repo

This is Praveen's Ooru Kathe content library. One folder per video, named `YYYY-MM-DD-place` (start from `_template/`).

- For every new reel, save the research, script, caption, photos, voice recording and final video in that reel's folder, and commit it.
- When Praveen says "share" a reel, upload `final.mp4` with the caption from `caption.md` to Instagram (@oorukathe), the ಊರு ಕಥೆ Ooru Kathe Facebook page (page id 1467259009804450) and YouTube Shorts. Public file link: `https://raw.githubusercontent.com/itsmebhat/ooru-kathe/main/<folder>/final.mp4`. Then write the post links back into `caption.md`.
- Golden rule (Praveen, 31 Dec 2026): in every video the screen or picture changes at least every 3 seconds. A new picture or a clearly different crop counts, slow zoom alone does not.
- Keep files under 100 MB (GitHub's limit).
- Captions: hook, short story, this-or-that question, a share line, follow line, 3-5 hashtags (no #shorts on Instagram/Facebook), plain keywords last line. YouTube keeps #shorts.

# Keeping token use low

- Keep replies short: no recap of steps, no restating files the user can open.
- Save approved scripts, captions and decisions into the reel folder as soon as approved, so they never need pasting back into chat.
- Make targeted edits instead of rewriting whole files; crop long tool output (tail/head, grep) before reading it.
- Do not re-render a video for a small change unless asked; check frames on a contact sheet first.
- One reel per session where possible; long sessions get compacted and lose detail.

# Model tiers (cost control)

- Default model is Sonnet. Run `/advisor opus` once per session so Opus is consulted only at hard decision points.
- Sonnet: captions, carousel copy, comment replies, fact checks, QA, publishing.
- Opus (advisor): hooks, script strategy, tricky facts or sensitive history, anything where a wrong call is costly.
- Haiku subagents (`formatter`, `searcher` in `.claude/agents/`): meta.json, hashtags, caption formatting, folder setup, file lookups.
