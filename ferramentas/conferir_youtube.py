#!/usr/bin/env python3
"""Trava do YouTube (V36, dono 05/12/2026): confere o que dá para medir das diretrizes
de produto/youtube/DIRETRIZES_CONTEUDO.md. Sai com código 1 se algo BLOQUEIA.

Bloqueia:
  1. título vazio ou com mais de 100 caracteres (o YouTube recusa; cortes 01 em 04/12);
  2. silêncio de 0,5 s ou mais começando no quadro 0 (Shorts e longos: voz ou som já no 1º segundo);
  3. tela preta de 0,5 s ou mais no começo do vídeo;
  4. tela preta de 0,5 s ou mais no fim do vídeo (fechamento limpo);
  5. palavrão no título, no texto da capa (--capa) ou na descrição (--descricao <arquivo>)
     (V37, dono 05/12: xingamento passa no corpo do corte, nunca na embalagem — limita anúncios).
Só avisa:
  - título de Short com mais de 70 caracteres (corta no celular);
  - silêncio de 1,5 s ou mais no fim (despedida arrastada / respiro morto).

Uso:
  python3 ferramentas/conferir_youtube.py --titulo "<título>" [--video <arquivo.mp4>] [--short]
      [--capa "<texto da capa>"] [--descricao <descricao.txt>]
"""
import re, subprocess, sys, unicodedata

# V37: palavrão forte fora da embalagem (título, capa, descrição). Comparação sem acento e sem caixa.
PALAVRAO = re.compile(r"\b(porra|caralh\w*|putas?|putos?|putaria\w*|merdas?|fod\w*|fud\w*|fdp|pqp|vsf|vtnc|tnc|"
                      r"bucet\w*|cu|cuzao|arromb\w*|piroc\w*|desgracad\w*)\b")


def palavroes(txt):
    t = unicodedata.normalize("NFKD", txt.lower()).encode("ascii", "ignore").decode()
    return sorted(set(m.group(1) for m in PALAVRAO.finditer(t)))

MAX_TITULO, AVISO_SHORT = 100, 70
MIN_SIL_INICIO, MIN_PRETO, MIN_SIL_FIM = 0.5, 0.5, 1.5


def duracao(v):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def filtro(v, ss, t, af=None, vf=None):
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{ss:.3f}", "-t", f"{t:.3f}", "-i", v]
    cmd += ["-af", af, "-vn"] if af else ["-vf", vf, "-an"]
    cmd += ["-f", "null", "-"]
    return subprocess.run(cmd, capture_output=True, text=True).stderr


def silencios(v, ss, t):
    """Lista (início, fim) de silêncios no trecho, em tempo relativo ao trecho."""
    log = filtro(v, ss, t, af="silencedetect=noise=-40dB:d=0.3")
    ini = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    fim = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", log)]
    return [(max(0.0, a), fim[i] if i < len(fim) else t) for i, a in enumerate(ini)]


def pretos(v, ss, t):
    log = filtro(v, ss, t, vf="blackdetect=d=0.3:pix_th=0.10")
    return [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log)]


def main():
    a = sys.argv[1:]
    if "--titulo" not in a:
        print(__doc__); sys.exit(2)
    titulo = a[a.index("--titulo") + 1].strip()
    video = a[a.index("--video") + 1] if "--video" in a else None
    short = "--short" in a
    erros, avisos = [], []

    n = len(titulo)
    if n == 0:
        erros.append("título vazio")
    elif n > MAX_TITULO:
        erros.append(f"título com {n} caracteres (máx. {MAX_TITULO})")
    elif short and n > AVISO_SHORT:
        avisos.append(f"título de Short com {n} caracteres (acima de {AVISO_SHORT} corta no celular)")
    embal = [("no título", titulo)]
    if "--capa" in a:
        embal.append(("na capa", a[a.index("--capa") + 1]))
    if "--descricao" in a:
        embal.append(("na descrição", open(a[a.index("--descricao") + 1], encoding="utf-8").read()))
    for onde, txt in embal:
        if palavroes(txt):
            erros.append(f"palavrão {onde}: {', '.join(palavroes(txt))} (V37: só no corpo do vídeo, nunca na embalagem)")

    if video:
        if not subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                               "-of", "csv=p=0", video], capture_output=True, text=True).stdout.strip():
            erros.append("vídeo sem áudio")
        d = duracao(video)
        for s, e in silencios(video, 0, min(3.0, d)):
            if s <= 0.05 and e - s >= MIN_SIL_INICIO:
                erros.append(f"silêncio no começo: 0,0 a {e:.1f} s (a voz/som tem de começar no quadro 0)")
        for s, e in pretos(video, 0, min(3.0, d)):
            if s <= 0.05 and e - s >= MIN_PRETO:
                erros.append(f"tela preta no começo: 0,0 a {e:.1f} s")
        janela = min(3.0, d)
        for s, e in pretos(video, d - janela, janela):
            if e >= janela - 0.1 and e - s >= MIN_PRETO:
                erros.append(f"tela preta no fim: últimos {e - s:.1f} s")
        for s, e in silencios(video, d - janela, janela):
            if e >= janela - 0.1 and e - s >= MIN_SIL_FIM:
                avisos.append(f"silêncio no fim: últimos {e - s:.1f} s (fim arrastado?)")

    for x in avisos:
        print("AVISO:", x)
    for x in erros:
        print("BLOQUEIA:", x)
    if erros:
        print("Diretrizes: produto/youtube/DIRETRIZES_CONTEUDO.md"); sys.exit(1)
    print(f"OK: título {n} caracteres" + (f", vídeo {d:.1f} s sem silêncio/preto no começo nem preto no fim" if video else ""))


if __name__ == "__main__":
    main()
