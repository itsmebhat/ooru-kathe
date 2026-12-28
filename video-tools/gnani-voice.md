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
