"""Corrige o início de cada bloco no legendas.json (o Whisper às vezes puxa a 1ª palavra para dentro do respiro).
Os blocos foram gerados separados (1 geração ElevenLabs cada) e juntados com respiros de RESPIRO s, então o início
real de cada bloco é conhecido. Grava blocos.json com {inicio, fim} de cada bloco (usado na cena e no compor)."""
import json, subprocess, os
A = os.path.dirname(os.path.abspath(__file__)); RESPIRO = 1.6
dur = [float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{A}/voz/b{k}.mp3"],
                            capture_output=True, text=True).stdout) for k in range(6)]
ini = [0.0]
for d in dur[:-1]: ini.append(ini[-1] + d + RESPIRO)
L = json.load(open(f"{A}/legendas.json", encoding="utf-8"))
for k in range(6):
    ws = [x for x in L if x["seg"] == k]
    piso = ini[k] + 0.12
    for x in ws:
        if x["s"] < piso: x["s"] = round(piso, 3); piso += 0.12
        if x["e"] <= x["s"]: x["e"] = round(x["s"] + 0.12, 3)
        if x["e"] > ini[k] + dur[k]: x["e"] = round(ini[k] + dur[k], 3)
        piso = max(piso, x["s"])
json.dump(L, open(f"{A}/legendas.json", "w", encoding="utf-8"), ensure_ascii=False)
json.dump([{"inicio": round(ini[k], 3), "fim": round(ini[k] + dur[k], 3)} for k in range(6)],
          open(f"{A}/blocos.json", "w", encoding="utf-8"), indent=1)
print([round(x, 2) for x in ini], round(ini[-1] + dur[-1], 2))
