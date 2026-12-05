import sys, json, glob, os, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
for f in sorted(glob.glob(sys.argv[1] + "/*.mp4")):
    out = f[:-4] + ".json"
    if os.path.exists(out): continue
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.float32)
    segs, _ = m.transcribe(a, language="pt", word_timestamps=True, vad_filter=True)
    words = [{"s": w.start, "e": w.end, "w": w.word} for s in segs for w in (s.words or [])]
    json.dump(words, open(out, "w"), ensure_ascii=False)
    print(f, len(words), flush=True)
