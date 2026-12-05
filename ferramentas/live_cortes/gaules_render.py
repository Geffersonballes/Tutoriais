"""uso: python3 -I gaules_render.py <raw.mp4> <ini> <fim> "<TÍTULO>" <out.mp4> [camx camy camw camh]
Webcam em cima, centro do jogo embaixo, legenda palavra a palavra, crédito kick.com/gaules. Até 60 s."""
import json, subprocess, sys, os, importlib.util
spec = importlib.util.spec_from_file_location("r", os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_lib.py"))
r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
raw, start, end, title, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
cx, cy, cw, ch = (int(v) for v in sys.argv[6:10]) if len(sys.argv) >= 10 else (1566, 288, 340, 256)
assert end - start <= 60
words = json.load(open(raw[:-4] + ".json"))
camh = round(1080 * ch / cw / 2) * 2
gameh = 1920 - camh
gw = round(1080 * 1080 / gameh / 2) * 2
assf = out[:-4] + ".ass"
open(assf, "w").write(r.ass(words, start, end, title, camh + 30, credit="kick.com/gaules", credit_y=camh - 50))
vf = (f"[0:v]split[a][b];[a]crop={cw}:{ch}:{cx}:{cy},scale=1080:{camh},setsar=1[cam];"
      f"[b]crop={gw}:1080:{(1920-gw)//2}:0,scale=1080:{gameh},setsar=1[game];[cam][game]vstack,ass={assf}[o]")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(start), "-to", str(end), "-i", raw,
                "-filter_complex", vf, "-map", "[o]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium",
                "-crf", "22", "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
print("ok", out)
