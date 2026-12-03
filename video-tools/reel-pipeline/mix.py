"""Adds sound effects (+ optional music) and zoom punches to reel_vo.mp4.

  python3 mix.py nomusic <prefix>            -> <prefix>_NO_MUSIC.mp4   (voice + SFX only; Praveen often adds his own song in Instagram)
  python3 mix.py ig <prefix> <music.mp3> [start_sec]  -> <prefix>_INSTAGRAM.mp4 (music at 0.5, ducked under voice, starts at 7.3 s)
  python3 mix.py yt <prefix>                 -> <prefix>_YOUTUBE_safe.mp4 (generated ambient pad, copyright-safe)
  python3 mix.py song <prefix> <song.mp3> [vol=0.45] [delay_ms=0]

Needs st.json (scene starts, written by build.py) and moments.json: {"one": t1, "only": t2, "twist": t3}
= three big moments (seconds) for zoom punch + impact/reveal sounds (e.g. the place name, the big fact, "twist").
"""
import json, subprocess, sys, os
TOOLS = os.path.dirname(os.path.abspath(__file__))
SX = os.path.join(TOOLS, "sfx") + "/"
st = json.load(open("st.json"))
D = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "reel_vo.mp4"]))
tm = json.load(open("moments.json"))
zooms = [0.0, tm["one"], tm["twist"], tm["only"]]
ev = [("impact", 0.0, 0.5)]
for i in range(1, len(st)):
    ev.append((["pop", "whoosh"][i % 2], st[i] - (0.3 if i % 2 else 0), 0.16))
ev += [("bass_impact", zooms[0], 0.2), ("reveal", zooms[1], 0.28), ("bass_impact", zooms[2], 0.2), ("reveal", zooms[3], 0.28), ("metallic_riser", max(0, zooms[3] - 2.0), 0.2)]
for z in zooms: ev.append(("zoom_whoosh", max(0, z - 0.2), 0.18))

def Z():
    terms = "+".join(f"if(gte(t,{z:.3f}),0.16*min(1,(t-{z:.3f})/0.12)*exp(-1.8*(t-{z:.3f})),0)" for z in zooms)
    return f"scale=w='trunc(1080*(1+{terms})/2)*2':h='trunc(1920*(1+{terms})/2)*2':eval=frame,crop=1080:1920"

def build(music, mvol, out, delay=7300):
    ins = ["-i", "reel_vo.mp4", "-i", music]; fc = []
    for i, (n, t, v) in enumerate(ev):
        ins += ["-i", SX + n + ".wav"]; d = int(max(0, t) * 1000)
        fc.append(f"[{i + 2}:a]aresample=48000,volume={v},adelay={d}|{d}[e{i}]")
    fc.append("[0:a]aresample=48000,asplit[v1][v2]")
    fc.append(f"[1:a]aresample=48000,volume={mvol},afade=t=in:d=1.5,adelay={delay}|{delay},apad,atrim=0:{D}[m0]")
    fc.append("[m0][v2]sidechaincompress=threshold=0.04:ratio=2.5:attack=20:release=400[m]")
    fc.append("[v1][m]" + "".join(f"[e{i}]" for i in range(len(ev))) + f"amix=inputs={len(ev) + 2}:normalize=0:duration=first,alimiter=limit=0.95,afade=t=out:st={D - 1.2}:d=1.2[a]")
    fc.append(f"[0:v]{Z()},format=yuv420p,setsar=1[v]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
                    "-movflags", "+faststart", out], check=True)
    print(out)

mode, prefix = sys.argv[1], sys.argv[2]
if mode == "nomusic":
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "5", "silent.wav"], check=True)
    build("silent.wav", 0.0, prefix + "_NO_MUSIC.mp4")
elif mode == "ig":
    start = sys.argv[4] if len(sys.argv) > 4 else "0"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", start, "-t", str(D + 10), "-i", sys.argv[3], "-ac", "2", "music.wav"], check=True)
    build("music.wav", 0.5, prefix + "_INSTAGRAM.mp4")
elif mode == "song":
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", sys.argv[3], "-ac", "2", "song.wav"], check=True)
    build("song.wav", float(sys.argv[4]) if len(sys.argv) > 4 else 0.45, prefix + "_SONG.mp4", delay=int(sys.argv[5]) if len(sys.argv) > 5 else 0)
else:
    subprocess.run(["python3", os.path.join(TOOLS, "music", "ambient.py"), str(int(D) + 10), "amb.wav", "45"], check=True)
    build("amb.wav", 0.42, prefix + "_YOUTUBE_safe.mp4")
