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

MATERIAL JÁ VERTICAL (versao 3, pedido do dono 29/11: "imagens da mesma resolução do celular"):
 - "cortar" + "recorte": [x0, y0, largura] (frações da largura/altura da fonte) num print VERTICAL (9:16, 2:3,
   4:5...): recorta uma janela 9:16 começando em (x0, y0) com largura = largura × a da fonte (altura = 16/9 da
   largura, limitada à fonte). Tela cheia, sem faixas, sem zoom de HUD; Ken Burns ≤ 5 % (deixe margem; "kenburns":
   "parado" quando o objeto encosta nas bordas da janela).
 - "estender" (prints/vídeos 4:5 ou 3:4 com fundo liso — produto no branco, parede): a imagem inteira com largura
   1080 × "escala", presa em cima ("ancora": "topo"), embaixo ("base") ou no "y"; o resto da tela é a própria
   borda da imagem esticada e suavizada (mesma cor do fundo da foto, não aparece faixa). Ken Burns ≤ 5 %.

LAYOUT "DIVIDIDA" (pedido do dono 29/11: "tela dividida"): "tamanho": [1080, 960] monta só a metade de CIMA.
 - "caber": foto/vídeo INTEIRO (contain) em W*escala x H*altura_max (tratamento "altura_max", padrão 0,96), sobre a
   mesma imagem desfocada; "corte": [x0, y0, x1, y1] (frações) tira antes o vazio dos prints mobile altos (céu,
   degradê) sem tocar no objeto; "fundo": "borda" troca o desfoque pela cor lisa da borda da foto (produto/
   personagem no branco). Ken Burns ≤ 5 % como no "inteiro".
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30


def principal():
    global W, H
    pasta = sys.argv[1]
    cfg = json.load(open(os.path.join(pasta, sys.argv[2] if len(sys.argv) > 2 else "fundo_jogo.json"), encoding="utf-8"))
    W, H = (int(v) for v in cfg.get("tamanho", (W, H)))   # "tamanho": [1080, 960] = metade de cima do layout "dividida"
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
        foto_arq = arq.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
        if enc == "caber" and foto_arq:
            foto_inteira(arq, parte, nq, t.get("kenburns", "in"), x, esc, yc, brilho, desf, fb, fl,
                         corte=t.get("corte"), amax=float(tr.get("altura_max", 0.96)), liso=t.get("fundo") == "borda")
        elif enc == "caber":
            video_caber(arq, parte, nq, t, esc, yc, brilho, desf, fb, fl, float(tr.get("altura_max", 0.96)))
        elif enc == "cortar" and foto_arq and "recorte" in t:
            foto_recorte(arq, parte, nq, t.get("kenburns", "in"), t["recorte"], brilho, desf)
        elif enc == "estender" and foto_arq:
            foto_estender(arq, parte, nq, t.get("kenburns", "in"), esc, t.get("ancora"), yc, brilho, desf)
        elif enc == "estender":
            video_estender(arq, parte, nq, t, esc, yc, brilho, desf)
        elif enc == "inteiro" and foto_arq:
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


def foto_inteira(arq, parte, nq, kb, x, esc, yc, brilho, desf, fb, fl, corte=None, amax=0.85, liso=False):
    """Print INTEIRO (contain) sobre a mesma imagem desfocada/escurecida cobrindo 9:16; Ken Burns de no máx. 5 %
    que só encolhe/desliza dentro do tamanho base (o objeto nunca é cortado além do enquadramento base).
    "caber" (layout dividida): "corte" [x0, y0, x1, y1] (frações) tira antes o vazio da foto, e a altura vai até amax."""
    im = Image.open(arq).convert("RGB")
    if corte:
        x0, y0, x1, y1 = (float(v) for v in corte)
        im = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
    # fundo: cobre 1080x1920 numa escala 1/4, desfoca forte, escurece, volta ao tamanho
    w4, h4 = W // 4, H // 4; s = max(w4 / im.width, h4 / im.height)
    bg = im.resize((max(w4, round(im.width * s)), max(h4, round(im.height * s))), Image.LANCZOS)
    l, tp = (bg.width - w4) // 2, (bg.height - h4) // 2
    bg = bg.crop((l, tp, l + w4, tp + h4)).filter(ImageFilter.GaussianBlur(fb)).resize((W, H), Image.BICUBIC)
    bg = ImageEnhance.Brightness(bg).enhance(fl)
    if liso:   # "fundo": "borda" (produto/personagem no branco): fundo = cor lisa da borda da própria foto
        from PIL import ImageStat
        borda = [im.crop((0, 0, im.width, 6)), im.crop((0, im.height - 6, im.width, im.height)),
                 im.crop((0, 0, 6, im.height)), im.crop((im.width - 6, 0, im.width, im.height))]
        cor = tuple(int(sum(ImageStat.Stat(b).median[i] for b in borda) / 4) for i in range(3))
        bg = ImageEnhance.Brightness(Image.new("RGB", (W, H), cor)).enhance(1 + brilho * 1.6)
    # frente: largura W*esc (limitada a 85 % da altura da tela), com o tratamento leve
    s = min(W * esc / im.width, H * amax / im.height)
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


def kb_quadros(im, parte, nq, kb):
    """im já em 9:16 (>= 1080x1920). Ken Burns de no máx. 5 % (in/out/esq/dir), quadro a quadro, sem tremedeira."""
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                           "-pix_fmt", "yuv420p", parte], stdin=subprocess.PIPE)
    fw, fh = im.size
    for k in range(nq):
        u = k / max(1, nq - 1); u = u * u * (3 - 2 * u)
        if kb == "parado": z = 1.0; px = 0.5   # objeto encosta nas bordas da janela: sem zoom
        elif kb in ("esq", "dir"): z = 1.03; px = 0.5 + (0.5 if kb == "dir" else -0.5) * (2 * u - 1)
        else: z = 1 + 0.05 * (u if kb != "out" else 1 - u); px = 0.5
        bw, bh = fw / z, fh / z
        cx = bw / 2 + (fw - bw) * px; cy = fh / 2
        q = im.transform((W, H), Image.EXTENT, (cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), Image.BICUBIC)
        ff.stdin.write(q.tobytes())
    ff.stdin.close(); ff.wait()


def tratar(im, brilho, desf):
    im = ImageEnhance.Brightness(im).enhance(1 + brilho * 1.6)
    return im.filter(ImageFilter.GaussianBlur(desf)) if desf > 0 else im


def foto_recorte(arq, parte, nq, kb, rec, brilho, desf):
    """Print VERTICAL oficial: janela 9:16 em (x0, y0) com largura = rec[2] × largura da fonte."""
    im = Image.open(arq).convert("RGB")
    x0, y0, lf = (float(v) for v in rec)
    bw = im.width * lf; bh = bw * H / W
    if bh > im.height: bh = im.height; bw = bh * W / H
    l = min(max(0, x0 * im.width), im.width - bw); tp = min(max(0, y0 * im.height), im.height - bh)
    s = max(1.0, W / bw)
    q = im.crop((round(l), round(tp), round(l + bw), round(tp + bh))).resize((round(bw * s), round(bw * s * H / W)), Image.LANCZOS)
    kb_quadros(tratar(q, brilho, desf), parte, nq, kb)


def _estende(fg, top, alto):
    """Tela 9:16 com fg (largura W) em y=top; acima/abaixo, a cor do fundo liso da própria foto (mediana das
    linhas da borda, 4–16 px para dentro), costura suave de 48 px — sem faixa desfocada nem listras."""
    from PIL import ImageDraw, ImageStat
    fg = fg.crop((0, 3, W, fg.height - 3)); fim = top + fg.height
    cor = lambda y0, y1: tuple(int(v) for v in ImageStat.Stat(fg.crop((0, y0, W, y1))).median)
    q = Image.new("RGB", (W, alto), cor(4, 16))
    q.paste(Image.new("RGB", (W, alto - top - fg.height // 2), cor(fg.height - 16, fg.height - 4)), (0, top + fg.height // 2))
    m = Image.new("L", fg.size, 255); d = 48; dr = ImageDraw.Draw(m)
    for i in range(d):
        a = round(255 * ((i + 1) / (d + 1)) ** 1.5)
        if top > 0: dr.line([(0, i), (W, i)], fill=a)
        if fim < alto: dr.line([(0, fg.height - 1 - i), (W, fg.height - 1 - i)], fill=a)
    q.paste(fg, (0, top), m)
    return q


def foto_estender(arq, parte, nq, kb, esc, ancora, yc, brilho, desf):
    im = Image.open(arq).convert("RGB")
    s = W * esc / im.width; fg = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    if fg.width != W:   # escala < 1: completa as laterais com a própria borda (fundo liso)
        from PIL import ImageStat
        lado = tuple(int(v) for v in ImageStat.Stat(fg.crop((0, 0, 6, fg.height))).median)
        base = Image.new("RGB", (W, fg.height), lado); base.paste(fg, ((W - fg.width) // 2, 0)); fg = base
    if fg.height >= H:   # já mais alto que a tela: corta em cima/embaixo pela âncora
        tp = {"topo": 0, "base": fg.height - H}.get(ancora, round((fg.height - H) * yc)); q = fg.crop((0, tp, W, tp + H))
    else:
        top = {"topo": 0, "base": H - fg.height}.get(ancora, round(H * yc - fg.height / 2))
        q = _estende(fg, max(0, min(H - fg.height, top)), H)
    kb_quadros(tratar(q, brilho, desf), parte, nq, kb)


def video_estender(arq, parte, nq, t, esc, yc, brilho, desf):
    """Vídeo oficial 4:5/3:4: largura 1080, borda de cima/baixo esticada (fillborders smear) e desfocada por baixo."""
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                         "-of", "csv=p=0", arq], capture_output=True, text=True, check=True).stdout.split(",")
    vh = int(round(int(pr[1]) * W / int(pr[0]) / 2) * 2)
    top = {"topo": 0, "base": H - vh}.get(t.get("ancora"), int(round((H * yc - vh / 2) / 2) * 2))
    top = max(0, min(H - vh, top)); bot = H - vh - top
    vf = (f"[0:v]fps={FPS},setsar=1,scale={W}:{vh}:flags=lanczos,eq=brightness={brilho}:saturation=1.05"
          + (f",gblur=sigma={desf}" if desf > 0 else "") + ",split[a][b];"
          f"[a]pad={W}:{H}:0:{top},fillborders=top={top}:bottom={bot}:mode=smear,gblur=sigma=40[bg];"
          f"[bg][b]overlay=0:{top},format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t['inicio']:.3f}", "-i", arq, "-an",
                    "-filter_complex", vf, "-map", "[v]", "-frames:v", str(nq), "-c:v", "libx264", "-preset",
                    "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), parte], check=True)


def video_caber(arq, parte, nq, t, esc, yc, brilho, desf, fb, fl, amax):
    """Vídeo oficial INTEIRO (contain, layout "dividida"): "corte" [x0, y0, x1, y1] opcional, cabe em
    W*escala x H*amax, sobre a mesma imagem desfocada/escurecida cobrindo o quadro."""
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                         "-of", "csv=p=0", arq], capture_output=True, text=True, check=True).stdout.split(",")
    vw, vh = int(pr[0]), int(pr[1]); x0, y0, x1, y1 = (float(v) for v in t.get("corte", (0, 0, 1, 1)))
    cw, ch = round(vw * (x1 - x0) / 2) * 2, round(vh * (y1 - y0) / 2) * 2
    s = min(W * esc / cw, H * amax / ch); fw, fh = round(cw * s / 2) * 2, round(ch * s / 2) * 2
    top = max(0, min(H - fh, round(H * yc - fh / 2)))
    vf = (f"[0:v]fps={FPS},setsar=1,crop={cw}:{ch}:{round(vw * x0)}:{round(vh * y0)},split[a][b];"
          f"[a]scale={W // 4}:{H // 4}:force_original_aspect_ratio=increase,crop={W // 4}:{H // 4},"
          f"gblur=sigma={fb},scale={W}:{H},colorchannelmixer=rr={fl}:gg={fl}:bb={fl}[bg];"
          f"[b]scale={fw}:{fh}:flags=lanczos,eq=brightness={brilho}:saturation=1.05"
          + (f",gblur=sigma={desf}" if desf > 0 else "") + "[fg];"
          f"[bg][fg]overlay=({W}-w)/2:{top},format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t.get('inicio', 0):.3f}", "-i", arq, "-an",
                    "-filter_complex", vf, "-map", "[v]", "-frames:v", str(nq), "-c:v", "libx264", "-preset",
                    "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), parte], check=True)


if __name__ == "__main__":
    principal()
