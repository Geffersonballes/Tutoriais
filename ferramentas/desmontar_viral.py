#!/usr/bin/env python3
"""Desmonta um vídeo viral (arquivo que o DONO mandou ou gravou) e gera a ficha de estilo.
Mede: duração, gancho (texto falado nos 3 primeiros s), palavras/s, cortes por minuto, paleta, loudness,
e faz uma folha de contato (16 quadros) para leitura visual.
Uso: python3 ferramentas/desmontar_viral.py <video> <nome-do-estilo>
Saída: referencias/estilos/<nome>/{ficha.md, folha.jpg, transcricao.txt}"""
import sys, os, subprocess, wave, json, collections
import numpy as np
from PIL import Image

def sh(c): return subprocess.run(c, shell=True, capture_output=True, text=True)

def main(v, nome):
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "referencias", "estilos", nome)
    os.makedirs(out, exist_ok=True); tmp = os.path.join(out, "_tmp"); os.makedirs(tmp, exist_ok=True)
    dur = float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{v}"').stdout.strip())
    wh = sh(f'ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "{v}"').stdout.strip()
    sh(f'ffmpeg -v error -y -i "{v}" -vf "fps=16/{dur:.3f},scale=270:-1,tile=8x2" -frames:v 1 "{out}/folha.jpg"')
    cortes = [l for l in sh(f'ffmpeg -i "{v}" -vf "select=\'gt(scene,0.3)\',showinfo" -f null - 2>&1').stdout.splitlines() if "pts_time" in l]
    cortes += [l for l in sh(f'ffmpeg -i "{v}" -vf "select=\'gt(scene,0.3)\',showinfo" -f null -').stderr.splitlines() if "pts_time" in l]
    tempos = sorted({float(l.split("pts_time:")[1].split()[0]) for l in cortes})
    lufs = sh(f'ffmpeg -i "{v}" -af ebur128=framelog=quiet -f null - 2>&1').stderr.split("I:")[-1].split("LUFS")[0].strip()
    sh(f'ffmpeg -v error -y -i "{v}" -vf "fps=2,scale=64:-1" "{tmp}/f%04d.png"')
    cont = collections.Counter()
    for f in os.listdir(tmp):
        im = Image.open(os.path.join(tmp, f)).convert("RGB").quantize(6).convert("RGB")
        for n, c in im.getcolors(64): cont[tuple(x // 24 * 24 for x in c)] += n
    paleta = ["#%02x%02x%02x" % c for c, _ in cont.most_common(6)]
    sh(f'ffmpeg -v error -y -i "{v}" -vn -ac 1 -ar 16000 "{tmp}/a.wav"')
    segs = []
    try:
        from faster_whisper import WhisperModel
        w = wave.open(f"{tmp}/a.wav"); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        s, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(a, language="pt", word_timestamps=True)
        segs = list(s)
    except Exception as e:
        print("transcrição falhou:", e)
    palavras = [p for s in segs for p in (s.words or [])]
    gancho = " ".join(p.word.strip() for p in palavras if p.start < 3.0)
    falado = (palavras[-1].end - palavras[0].start) if palavras else 0
    pps = len(palavras) / falado if falado else 0
    open(f"{out}/transcricao.txt", "w").write("\n".join(f"{s.start:.1f}s {s.text.strip()}" for s in segs))
    for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)
    ficha = f"""# Ficha de estilo — {nome}

Fonte: arquivo enviado pelo dono ({os.path.basename(v)}). Copiamos SÓ a estrutura; nada de imagem, voz, personagem ou texto do original.

| Medida | Valor |
|---|---|
| Duração | {dur:.1f} s ({wh}) |
| Gancho falado (0–3 s) | "{gancho}" |
| Palavras por segundo | {pps:.1f} (nosso padrão: ~2,6) |
| Cortes secos (cena > 0,3) | {len(tempos)} → {len(tempos) / dur * 60:.0f} por minuto {('em ' + ', '.join(f'{t:.1f}s' for t in tempos[:12])) if tempos else '(câmera contínua)'} |
| Paleta dominante | {' '.join(paleta)} |
| Loudness | {lufs} LUFS |

## Leitura visual (preencher olhando folha.jpg)
- Estrutura em blocos (o que acontece a cada ~3 s):
- Texto na tela (posição, estilo, tamanho):
- Câmera / movimento:
- CTA final:

## Como aplicar nas nossas séries
- (o que muda no roteiro, no grafismos.json e no compor.py)
"""
    open(f"{out}/ficha.md", "w").write(ficha)
    print(json.dumps({"pasta": out, "duracao": dur, "pps": round(pps, 2), "cortes": len(tempos), "paleta": paleta, "gancho": gancho}, ensure_ascii=False))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
