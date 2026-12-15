Build 4 short animated clips for an Instagram reel about Tulu dialects. Use Remotion (React) or HTML canvas, and export each clip as its own MP4.

SHARED RULES
- 1080x1920 (9:16), 30 fps, H.264 MP4, no audio.
- Background: deep navy #0E1A2B with a soft paper grain. Text: bold rounded sans (Poppins Bold or Baloo 2 ExtraBold).
- Colours: yellow #FFD23F for main words, cream #F6EBD9 for small text, coral #FF6B5B for accents, river blue #4FC3F7.
- Keep every word inside y 280 to 1640, because Instagram covers the top and bottom.
- Easing: cubic-bezier(0.22, 1, 0.36, 1). Elements enter from scale 0.95 with opacity 0 to 1. Animate only transform and opacity, with no bounce longer than 200 ms.
- Spell the words exactly as given, in English letters only. No Kannada or Tulu script.
- Hold the last frame for 0.5 s.

CLIP 1: TALKING MAP (10 s)
- Use real district boundaries for Udupi, Dakshina Kannada and Kasaragod (datameet India district GeoJSON), merged into one Tulunadu shape. The Arabian Sea is on the left.
- 0 to 1.5 s: the outline draws itself in cream.
- 1.5 to 2.2 s: town dots appear at their real coordinates: Kundapura 13.62,74.69; Udupi 13.34,74.75; Karkala 13.21,74.99; Mangaluru 12.87,74.84; Bantwal 12.89,75.03; Puttur 12.76,75.20; Sullia 12.56,75.39; Kasaragod 12.50,74.99.
- 2.2 to 6 s: speech bubbles pop in one after another, about 0.6 s apart. Each bubble has a yellow word with a small cream "= head" under it:
  TARE near the north-west coast (Udupi/Mangaluru)
  HARE near Karkala (north-east)
  SARE near the south-west coast (Kasaragod)
  ARE near Sullia/Puttur (south-east)
  CHARE at one small village dot labelled "Peradala"
- 6 to 8.5 s: a blue line draws along the Netravathi river, from the Ghats past Bantwal to the sea at Mangaluru. Small labels "NORTH" above it and "SOUTH" below it fade in.
- 8.5 to 10 s: hold.

CLIP 2: WORD MORPH (5 s)
- One big yellow word in the centre, 220 px.
- TARE, then HARE, then SARE, then ARE, then CHARE. Only the first letter changes each time: the old letter flips up and out, the new one flips in, about 0.7 s per step. The rest of the word stays still.
- A small coral pop ring appears on each change.
- 4 to 5 s: cream text slides up under the word: "ALL = HEAD".

CLIP 3: HOME VS OUTSIDE SKIT (6 s)
- Flat cartoon style with simple shapes and no detailed face: a boy in a shirt, a house with a red tiled roof and a doorway on the left, and a street on the right.
- 0 to 1.5 s: the boy stands inside the doorway. Speech bubble: "JAADO?" with a small "(what?)" under it.
- 1.5 to 3.5 s: he walks out to the street, and his bubble flips like a card to "DAADA?".
- 3.5 to 4.5 s: he stops, looks back at the house, then at the camera, and shrugs.
- 4.5 to 6 s: cream caption at the top: "Same boy. Same word. Two Tulus."

CLIP 4: 1962 LINGUIST TRAIL (6 s)
- Reuse the map from clip 1 at 50% brightness.
- A small cartoon man with glasses, a white shirt and a notebook hops from dot to dot, 9 hops along a dotted coral path.
- At each hop, a word flies from the dot into his notebook: TARA, HARE, SARE, ARE, TARE, SARE, CHARE, and so on.
- Top text: "1962 · 9 places". At the end the notebook flips open to show "TARE · HARE · SARE · ARE · CHARE".

Export the files as clip1_map.mp4, clip2_morph.mp4, clip3_skit.mp4 and clip4_linguist.mp4.
