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

ENCAIXE (pedido do dono 29/11: "não aparecia o console inteiro, o controle inteiro"):
 - "inteiro" (PADRÃO quando o json tem "versao": 2): a imagem/vídeo aparece INTEIRA (largura 1080 × "escala",
   padrão 1,0), centrada em "y" (fração da altura, padrão 0,45 = um pouco acima do meio), por cima de uma cópia
   da mesma imagem cobrindo 1080x1920, bem desfocada e escurecida. Ken Burns suave (no máx. ~5 %, sempre para
   DENTRO do tamanho base, nunca corta além dele) e sem o zoom de HUD. Com "escala" > 1 as laterais saem
   (o "x" escolhe qual parte fica) — use só se o objeto principal continuar inteiro.
 - "cortar" (padrão sem "versao" ou com "versao": 1 — ex.: a demo do CS2): o modo antigo, 16:9 cortado em 9:16
   + zoom de HUD + Ken Burns 8 %. Qualquer trecho pode trocar com "encaixe": "inteiro"/"cortar".
 Opções do fundo desfocado em "tratamento": "fundo_desfoque" (padrão 12, na escala 1/4) e "fundo_luz" (0,45).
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
    enc_padrao = "inteiro" if int(cfg.get("versao", 1)) >= 2 else "cortar"
    fb, fl = float(tr.get("fundo_desfoque", 12)), float(tr.get("fundo_luz", 0.45))
    saida = os.path.join(pasta, cfg.get("saida", "broll/jogo/fundo.mp4"))
    tmp = tempfile.mkdtemp(prefix="fundo_")
    partes, quadros_tot = [], 0
    for n, t in enumerate(trechos):
        f = cfg["fontes"][t["fonte"]]; arq = os.path.join(pasta, f["arquivo"])
        # nº de quadros pelo tempo acumulado (evita deriva de arredondamento)
        q1 = round(t["ate"] * FPS); nq = q1 - quadros_tot; quadros_tot = q1
        x = float(t.get("x", 0.5)); parte = os.path.join(tmp, f"p{n:03d}.mp4")
        enc = t.get("encaixe", enc_padrao)
        esc, yc = float(t.get("escala", 1.0)), float(t.get("y", 0.45))
        if enc == "inteiro" and arq.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            foto_inteira(arq, parte, nq, t.get("kenburns", "in"), x, esc, yc, brilho, desf, fb, fl)
        elif enc == "inteiro":
            fwid = int(round(W * esc / 2) * 2)
            vf = (f"[0:v]fps={FPS},setsar=1,split[a][b];"
                  f"[a]scale={W // 4}:{H // 4}:force_original_aspect_ratio=increase,crop={W // 4}:{H // 4},"
                  f"gblur=sigma={fb},scale={W}:{H},colorchannelmixer=rr={fl}:gg={fl}:bb={fl}[bg];"
                  f"[b]scale={fwid}:-2:flags=lanczos,crop=min(iw\\,{W}):ih:(iw-ow)*{x}:0,"
                  f"eq=brightness={brilho}:saturation=1.05" + (f",gblur=sigma={desf}" if desf > 0 else "") + "[fg];"
                  f"[bg][fg]overlay=({W}-w)/2:{H}*{yc}-h/2,format=yuv420p[v]")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t['inicio']:.3f}", "-i", arq, "-an",
                            "-filter_complex", vf, "-map", "[v]",
                            "-frames:v", str(nq), "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                            "-pix_fmt", "yuv420p", "-r", str(FPS), parte], check=True)
        elif arq.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            foto(arq, parte, nq, t.get("kenburns", "in"), x, brilho, desf)
        else:
            hz = int(round(H * float(t.get("zoom", zoom)) / 2) * 2)
            vf = (f"fps={FPS},scale=-2:{hz}:flags=lanczos,crop={W}:{H}:(iw-{W})*{x}:(ih-{H})/2,setsar=1,"
                  f"eq=brightness={brilho}:saturation=1.05" + (f",gblur=sigma={desf}" if desf > 0 else ""))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t['inicio']:.3f}", "-i", arq, "-an", "-vf", vf,
                            "-frames:v", str(nq), "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                            "-pix_fmt", "yuv420p", "-r", str(FPS), parte], check=True)
        partes.append(parte)
        print(f"{n:02d} {t['de']:6.2f}-{t['ate']:6.2f} {t['fonte']:>4} {enc:7} {t.get('inicio', '')} ({nq} quadros)")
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


def foto_inteira(arq, parte, nq, kb, x, esc, yc, brilho, desf, fb, fl):
    """Print INTEIRO (contain) sobre a mesma imagem desfocada/escurecida cobrindo 9:16; Ken Burns de no máx. 5 %
    que só encolhe/desliza dentro do tamanho base (o objeto nunca é cortado além do enquadramento base)."""
    im = Image.open(arq).convert("RGB")
    # fundo: cobre 1080x1920 numa escala 1/4, desfoca forte, escurece, volta ao tamanho
    w4, h4 = W // 4, H // 4; s = max(w4 / im.width, h4 / im.height)
    bg = im.resize((max(w4, round(im.width * s)), max(h4, round(im.height * s))), Image.LANCZOS)
    l, tp = (bg.width - w4) // 2, (bg.height - h4) // 2
    bg = bg.crop((l, tp, l + w4, tp + h4)).filter(ImageFilter.GaussianBlur(fb)).resize((W, H), Image.BICUBIC)
    bg = ImageEnhance.Brightness(bg).enhance(fl)
    # frente: largura W*esc (limitada a 85 % da altura da tela), com o tratamento leve
    s = min(W * esc / im.width, H * 0.85 / im.height)
    fg = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    fg = ImageEnhance.Brightness(fg).enhance(1 + brilho * 1.6)
    if desf > 0: fg = fg.filter(ImageFilter.GaussianBlur(desf))
    if fg.width > W:   # escala > 1: tira só as laterais (x escolhe a parte), nunca em cima/baixo
        l = round((fg.width - W) * x); fg = fg.crop((l, 0, l + W, fg.height))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                           "-pix_fmt", "yuv420p", parte], stdin=subprocess.PIPE)
    Z = 1 / 1.05
    for k in range(nq):
        u = k / max(1, nq - 1); u = u * u * (3 - 2 * u)
        if kb == "out": z = 1 - (1 - Z) * u
        elif kb in ("esq", "dir"): z = 0.97
        else: z = Z + (1 - Z) * u
        dx = {"esq": 16 - 32 * u, "dir": -16 + 32 * u}.get(kb, 0.0)
        q = bg.copy(); f = fg.resize((round(fg.width * z), round(fg.height * z)), Image.BICUBIC)
        q.paste(f, (round((W - f.width) / 2 + dx), round(H * yc - f.height / 2)))
        ff.stdin.write(q.tobytes())
    ff.stdin.close(); ff.wait()


if __name__ == "__main__":
    principal()
