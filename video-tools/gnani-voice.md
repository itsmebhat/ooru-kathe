# Gnani.ai voice (set up 28 Dec 2026)

Key lives in Praveen's Zapier, never in chat or repo. API by Zapier (App235435CLIAPI, action `request`), connection "Gnani 2 #2" = 0232c72b-8d7f-845b-9413-4d40d31acf84.

- Use POST https://api.vachana.ai/api/v1/tts/sse (audio comes as base64 text). `/tts/inference` returns a binary file that Zapier corrupts.
- Body: text (max 2,048 characters), voice, model timbre-v3.0, language `auto` for mixed English + Kannada script, audio_config 24000 Hz, mono, linear_pcm, container raw. MP3 chunks glitch at the joins.
- Save the result to a file, then `python3 -I video-tools/gnani_decode.py <result> out.raw`, then ffmpeg -f s16le -ar 24000 -ac 1, loudnorm.
- A 13 s clip is about 0.9 MB through Zapier, so send long scripts in parts of a few lines. 1 request a second.
- Price on their page: Rs 18 per 10,000 characters plus GST; new accounts get 5,000 credits (1 credit = Rs 1).
- Voices tested: Arko, Devansh, Shubham, Manjunath. Always transcribe and check Tulu words.
