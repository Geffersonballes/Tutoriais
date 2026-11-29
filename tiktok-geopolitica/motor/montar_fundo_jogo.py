"""FUNDO 100 % DO JOGO (demonstração pedida pelo dono em 29/11) — camada OPCIONAL, fora do fluxo diário.
Monta um único vídeo de fundo 1080x1920/30 fps, sem áudio, com trechos dos trailers e prints OFICIAIS do jogo
(ex.: página Steam do CS2, appid 730), na ordem e nos tempos de <pasta>/fundo_jogo.json. Depois o compor.py
usa esse vídeo como fundo quando chamado com FUNDO_JOGO=fundo_jogo.json (sem a variável nada muda).

Uso: python3 montar_fundo_jogo.py <pasta_producao> [fundo_jogo.json]

fundo_jogo.json:
{
 "saida": "broll/jogo/fundo.mp4",
 "fontes": {"L": {"arquivo": "broll/jogo/t0_bruto.mp4", "nome": "Launch Trailer"}, "S2": {"arquivo": "broll/jogo/ss02.jpg"}},
 "tratamento": {"brilho": -0.06, "desfoque": 1.2, "zoom": 1.12},   # leve escurecimento/desfoque p/ a legenda ler bem
 "trechos": [ {"de": 0.0, "ate": 2.6, "fonte": "L", "inicio": 45.4, "x": 0.5}, {"de": 2.6, "ate": 4.7, "fonte": "S2", "kenburns": "in"} ]
}
"de"/"ate" = tempo no vídeo final (s); "inicio" = segundo do trailer; "x" = onde cortar o 16:9 (0 = esquerda,
0,5 = centro, 1 = direita); prints ganham Ken Burns ("in", "out", "esq", "dir"). Os trechos precisam ser
contíguos (o fim de um é o começo do outro) — o script confere.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30


def principal():
    pasta = sys.argv[1]
    cfg = json.load(open(os.path.join(pasta, sys.argv[2] if len(sys.argv) > 2 else "fundo_jogo.json"), encoding="utf-8"))
    tr = cfg.get("tratamento", {})
    brilho, desf = float(tr.get("brilho", -0.06)), float(tr.get("desfoque", 1.2))
    zoom = float(tr.get("zoom", 1.0))   # >1 corta o HUD de cima/baixo dos trailers (placar, barra de vida)
    trechos = cfg["trechos"]
    for a, b in zip(trechos, trechos[1:]):
        if abs(a["ate"] - b["de"]) > 1e-6:
            sys.exit(f"trechos não contíguos: {a['ate']} -> {b['de']}")
    saida = os.path.join(pasta, cfg.get("saida", "broll/jogo/fundo.mp4"))
    tmp = tempfile.mkdtemp(prefix="fundo_")
    partes, quadros_tot = [], 0
    for n, t in enumerate(trechos):
        f = cfg["fontes"][t["fonte"]]; arq = os.path.join(pasta, f["arquivo"])
        # nº de quadros pelo tempo acumulado (evita deriva de arredondamento)
        q1 = round(t["ate"] * FPS); nq = q1 - quadros_tot; quadros_tot = q1
        x = float(t.get("x", 0.5)); parte = os.path.join(tmp, f"p{n:03d}.mp4")
        if arq.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            foto(arq, parte, nq, t.get("kenburns", "in"), x, brilho, desf)
        else:
            hz = int(round(H * float(t.get("zoom", zoom)) / 2) * 2)
            vf = (f"fps={FPS},scale=-2:{hz}:flags=lanczos,crop={W}:{H}:(iw-{W})*{x}:(ih-{H})/2,setsar=1,"
                  f"eq=brightness={brilho}:saturation=1.05" + (f",gblur=sigma={desf}" if desf > 0 else ""))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t['inicio']:.3f}", "-i", arq, "-an", "-vf", vf,
                            "-frames:v", str(nq), "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                            "-pix_fmt", "yuv420p", "-r", str(FPS), parte], check=True)
        partes.append(parte)
        print(f"{n:02d} {t['de']:6.2f}-{t['ate']:6.2f} {t['fonte']:>4} {t.get('inicio', '')} ({nq} quadros)")
    lista = os.path.join(tmp, "lista.txt")
    open(lista, "w").write("".join(f"file '{p}'\n" for p in partes))
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", saida], check=True)
    print("OK", saida, quadros_tot, "quadros")


def foto(arq, parte, nq, kb, x, brilho, desf):
    """Print oficial 16:9 -> 9:16 com Ken Burns leve (zoom 1,00 -> 1,08), quadro a quadro em PIL (sem tremedeira)."""
    M = 1.10
    im = Image.open(arq).convert("RGB")
    s = H * M / im.height; im = im.resize((round(im.width * s), round(H * M)), Image.LANCZOS)
    fw = round(W * M); l = round((im.width - fw) * x); im = im.crop((l, 0, l + fw, im.height))
    im = ImageEnhance.Brightness(im).enhance(1 + brilho * 1.6)
    if desf > 0: im = im.filter(ImageFilter.GaussianBlur(desf))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                           "-pix_fmt", "yuv420p", parte], stdin=subprocess.PIPE)
    fw, fh = im.size
    for k in range(nq):
        u = k / max(1, nq - 1); u = u * u * (3 - 2 * u)
        z = 1 + 0.08 * (u if kb != "out" else 1 - u)
        bw, bh = fw / z, fh / z
        px = {"esq": 0.65 - 0.3 * u, "dir": 0.35 + 0.3 * u}.get(kb, 0.5)
        cx = bw / 2 + (fw - bw) * px; cy = fh / 2
        q = im.transform((W, H), Image.EXTENT, (cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), Image.BICUBIC)
        ff.stdin.write(q.tobytes())
    ff.stdin.close(); ff.wait()


if __name__ == "__main__":
    principal()
