"""Voice tools for Ooru Kathe reels.

  python3 voice.py words  <audio> <out.json> [model] ["prompt words"]
      Word timestamps with faster-whisper (default model: medium). Prints "word@start" so you can spot retakes.
  python3 voice.py silences <audio> [threshold_db] [min_sec]
      Lists silences "start-end" (default -38 dB, 0.25 s). Retakes usually sit between two silences.
  python3 voice.py zoom <audio> <start> <end> [model]
      Re-transcribes one region with no VAD, to see hidden false starts ("and then", a repeated name).
  python3 voice.py build <raw audio> <segments.json> <out.m4a> [speed=1.0] [max_pause=0.45]
      segments.json = [[start, end], ...] in raw-audio seconds: the takes to KEEP, in order.
      Joins them with tiny fades, shortens long pauses, high-pass 70 Hz, loudnorm -16 LUFS.

Rules learned with Praveen:
- Always keep the LAST take of a repeated line.
- Default speed 1.0 (he found 1.12 and 1.07 too fast). Only speed up if he asks.
- After building, run `words` on the output and read it end to end: any repeated phrase means a retake slipped through.
"""
import sys, json, wave, subprocess
import numpy as np


def _load16(path):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", "16000", "/tmp/_v16.wav"], check=True)
    w = wave.open("/tmp/_v16.wav")
    return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


def words(path, out, model="medium", prompt=""):
    from faster_whisper import WhisperModel
    a = _load16(path)
    m = WhisperModel(model, compute_type="int8")
    segs, _ = m.transcribe(a, language="en", word_timestamps=True, condition_on_previous_text=False,
                           initial_prompt=prompt or None)
    res = []
    for s in segs:
        res += [dict(w=y.word.strip(), s=round(y.start, 2), e=round(y.end, 2)) for y in s.words]
    json.dump(res, open(out, "w"))
    print(" ".join(f"{x['w']}@{x['s']:.1f}" for x in res))


def silences(path, db="-38", d="0.25"):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", f"silencedetect=n={db}dB:d={d}", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    import re
    st = re.findall(r"silence_start: ([0-9.]+)", r); en = re.findall(r"silence_end: ([0-9.]+)", r)
    print("  ".join(f"{float(a):.2f}-{float(b):.2f}" for a, b in zip(st, en)))


def zoom(path, a, b, model="medium"):
    from faster_whisper import WhisperModel
    a, b = float(a), float(b)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-to", str(b), "-i", path, "-ac", "1", "-ar", "16000", "/tmp/_z.wav"], check=True)
    w = wave.open("/tmp/_z.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    m = WhisperModel(model, compute_type="int8")
    segs, _ = m.transcribe(x, language="en", word_timestamps=True, condition_on_previous_text=False, vad_filter=False)
    print(" ".join(f"{y.word}@{y.start + a:.2f}-{y.end + a:.2f}" for s in segs for y in s.words))


def build(raw, segfile, out, speed="1.0", maxpause="0.45"):
    seg = json.load(open(segfile)); f = []
    for i, (a, b) in enumerate(seg):
        f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b - a - 0.04}:d=0.04[s{i}]")
    f.append("".join(f"[s{i}]" for i in range(len(seg))) + f"concat=n={len(seg)}:v=0:a=1[c]")
    tempo = f"atempo={speed}," if float(speed) != 1.0 else ""
    f.append(f"[c]silenceremove=stop_periods=-1:stop_duration={maxpause}:stop_threshold=-40dB,highpass=f=70,{tempo}loudnorm=I=-16:TP=-1.5:LRA=18[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-filter_complex", ";".join(f), "-map", "[o]",
                    "-ar", "44100", "-c:a", "aac", "-b:a", "192k", out], check=True)
    print(out, subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]).decode().strip(), "s")


if __name__ == "__main__":
    cmd, *a = sys.argv[1:]
    {"words": words, "silences": silences, "zoom": zoom, "build": build}[cmd](*a)
