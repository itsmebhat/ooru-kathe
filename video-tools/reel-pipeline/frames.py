"""One frame per scene from a finished reel, as a contact sheet, to check before sending.
  python3 frames.py <video.mp4> [out.jpg]      (reads st.json in the current folder)
Look for: text cards covered by captions, wrong image on a line, captions with wrong words, black bars.
"""
import json, subprocess, sys
from PIL import Image
v = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else "frames_sheet.jpg"
t = json.load(open("st.json")); ims = []
for i, s in enumerate(t):
    f = f"/tmp/_fr{i}.jpg"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(s + 0.9), "-i", v, "-frames:v", "1", "-vf", "scale=180:320", f])
    ims.append(Image.open(f))
Wn = 9; sh = Image.new("RGB", (Wn * 180, ((len(ims) + Wn - 1) // Wn) * 320))
for k, im in enumerate(ims): sh.paste(im, ((k % Wn) * 180, (k // Wn) * 320))
sh.save(out); print(out)
