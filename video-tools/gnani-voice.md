# Gnani.ai voice (set up 28 Dec 2026)

Key lives in Praveen's Zapier, never in chat or repo. API by Zapier (App235435CLIAPI, action `request`), connection "Gnani 2 #2" = 0232c72b-8d7f-845b-9413-4d40d31acf84.

- Use POST https://api.vachana.ai/api/v1/tts/sse (audio comes as base64 text). `/tts/inference` returns a binary file that Zapier corrupts.
- Body: text (max 2,048 characters), voice, model timbre-v3.0, language `auto` for mixed English + Kannada script, audio_config 24000 Hz, mono, linear_pcm, container raw. MP3 chunks glitch at the joins.
- Save the result to a file, then `python3 -I video-tools/gnani_decode.py <result> out.raw`, then ffmpeg -f s16le -ar 24000 -ac 1, loudnorm.
- A 13 s clip is about 0.9 MB through Zapier, so send long scripts in parts of a few lines. 1 request a second.
- Price on their page: Rs 18 per 10,000 characters plus GST; new accounts get 5,000 credits (1 credit = Rs 1).
- Voices tested: Arko, Devansh, Shubham, Manjunath. Always transcribe and check Tulu words.

## Praveen's cloned voice (works, 28 Dec 2026)
- Zapier code action `code_action_app235435cliapi__gnani_speak_in_cloned_voice`, same connection. Inputs: audio_url, text, model `vachana-vc-v1` (required; the error text suggests timbre-vc-v3.0 but that is refused), sample_rate 44100.
- Reference: https://raw.githubusercontent.com/itsmebhat/ooru-kathe/main/2026-12-07-barkur/voice/clip_29s.wav (his Barkur recording). GitHub links work, Composio temp links don't.
- Decode with `video-tools/gnani_clone_decode.py`. Never print or commit the embedding.
- CAPS words get spelled out letter by letter: write everything in small letters. No audio tags or speed control on this model.
- ElevenLabs clones "Praveen" and "Me" exist but his current plan refuses cloned voices.
- Tags use angle brackets, not [ ]: <whispers> <laugh> <giggle> <sigh> <exhales> <excited> <slow> <pauses> <shouting>. They work on timbre-v3.0 ready-made voices only. Tested 28 Dec: the clone skips them silently (not read aloud, no whisper).
- Pronunciation test on the clone (28 Dec): local names and Tulu words in Kannada letters came out right in our check; in English letters they broke (Sullia, Ullala, "Namma oorudha marga" garbled). Always write them in Kannada letters. Write years in words. Praveen's ear decides.
- He said the first clone sounded shaky. Its MP3 came back at only ~68 kbps, so always ask for container wav, 24000 Hz. Reference clips of about 15 s: video-tools/voice-ref/. Write flowing sentences, not single words.

## Where we stopped (28 Dec 2026, 23:26 IST)
Sent three wav test clips cloned from the Bhat, Belthangady and Barkur recordings. Praveen has not picked one or said whether they still shake. Next: his pick, or one fresh raw 25 s phone recording to re-clone; if still shaky, don't use the clone for reels.

## 29 Dec 2026, 19:45 IST: the shake
- Measured with video-tools/voice_shake.py (tremor_st = fast pitch wobble in semitones). His real recordings 0.34-0.60, clones 0.59-0.74. So the shake is real.
- Fix that works offline: video-tools/gnani_smooth.py (pyworld: removes pitch jumps, smooths pitch and loudness). Clones went to 0.39-0.44, all words kept. Run it on every clone. Waiting for his ear.
- Better references: raw phone recordings of 8 Nov 2026 (tremor 0.28, pitch about 134). In voice-ref/raw1.wav, raw2.wav, raw3.wav. NOT tried yet: Gnani's Cloudflare returned a 403 block page to Zapier from 19:37. One retry at 19:42, still blocked. Don't work around it. Try once another day; if still blocked he should write to Gnani support.
- Voice conversion (kNN-VC, open source: steady Gnani voice turned into his voice) was refused by the app's auto mode check. Do not run it unless he approves.

## DECISION, 29 Dec 2026, 20:08 IST
Praveen heard the smoothed clones: "all 3 are very bad, feels like person is crying and in hurry". Do NOT use the Gnani clone (vachana-vc-v1) for reels, smoothed or not. The wobble number improved but the voice did not, so don't judge by that number alone. Ready-made Gnani voices are a separate thing and still open.

## VOICE PICKED, 29 Dec 2026, 20:18 IST: Avinash (ready-made, timbre-v3.0)
- Praveen made a test himself in app.gnani.ai/voice/text-to-speech and said "this voice seems to be perfect", pronunciation still to fix. Use Avinash for Kannada, English or mixed scripts.
- Our API calls still get the 403 block page at 20:19. Till that clears: Claude writes the paste-ready text, he generates and downloads the WAV in the Gnani app (2,000 characters at a time) and sends it here; Claude checks and joins the parts.
- First test, heard: "ooru" as "or Uru", ನಾಯ್ಕ್ರು as "Nayakaru". So write every local word in Kannada letters, also place names and ooru.
