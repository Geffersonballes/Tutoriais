"""Video 1 do dia 07/12 — Muse 5 pedidos, refeito no formato "tutorial escuro" (referência do dono, 07/12).
Fundo preto com piso em grade e bokeh (passo.py), janelas de app estilo Mac, pedido sendo digitado,
gravação de tela recortada e com zoom lento, legenda pequena com palavra-chave em itálico serifado azul
dentro de caixa de seleção, CTA no formato comentário + Direct. Reaproveita a voz já gerada (0 crédito).
Uso: python3 compor_escuro.py [teste t1 t2 ...|storyboard|capa|final]"""
import os, sys, glob, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from passo import *

V = Video(AQUI, subst=[("e-mail.", "e-mail."), ("e-mails", "e-mails")], cauda=1.4)
INI, tw = V.ini, V.tw
FIM = {k: (INI[k + 1] if k + 1 < V.nseg else V.dur + 1) for k in range(V.nseg)}
P = Passo(V, chaves={0: ["muse", "cinco"], 1: ["manhã", "resumo"], 2: ["feed", "jornal"], 3: ["meta", "passos"],
                     4: ["ideias", "finanças"], 5: ["cinco", "rascunho", "você"], 6: ["muse"]})
MODO = sys.argv[1] if len(sys.argv) > 1 else "final"
TELA = {n: sorted(glob.glob(f"{AQUI}/tela/{n}/*.jpg")) for n in os.listdir(f"{AQUI}/tela")}
PEDIDOS = {1: ("Me envia o meu dia toda manhã", ["i_meudia", "j_resumo"], (240, 560)),
           2: ("Cria um feed sobre meus interesses", ["m_feed"], (240, 450)),
           3: ("Me ajuda a criar uma meta", ["p_metas"], (240, 560)),
           4: ("Abre a aba Ideias", ["n_ideias2", "o_metas"], (240, 380)),
           5: ("Vê o que precisa de resposta no meu e-mail", ["h_gmailok"], (240, 600))}
INI_CLIPE = {"p_metas": 20, "h_gmailok": 32, "m_feed": 25}
WX, WY, WW, WH = 70, 330, 940, 900     # janela
AREA = (WX + 30, WY + 190, WW - 60, WH - 220)  # área da gravação dentro da janela
IG_A, IG_B = (254, 218, 117), (214, 41, 118)

_c = {}
def tela(nome, frac):
    fs = TELA[nome][INI_CLIPE.get(nome, 0):]; i = min(len(fs) - 1, max(0, int(frac * len(fs)))); k = (nome, i)
    if k not in _c:
        if len(_c) > 200: _c.clear()
        _c[k] = Image.open(fs[i]).convert("RGB")
    return _c[k]


def janela(titulo, tag=True):
    j = Image.new("RGBA", (WW, WH), (0, 0, 0, 0)); d = ImageDraw.Draw(j)
    d.rounded_rectangle([0, 0, WW - 1, WH - 1], radius=30, fill=(20, 21, 25), outline=(50, 53, 62), width=2)
    d.line([(0, 70), (WW, 70)], fill=(40, 43, 50), width=2)
    for i, cor in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
        d.ellipse([28 + i * 30, 26, 46 + i * 30, 44], fill=cor)
    d.text((130, 22), titulo, font=fonte(26, "SemiBold"), fill=(150, 155, 168))
    if tag:  # @ do perfil, como na referência
        x, y = WW - 118, 96
        d.rounded_rectangle([x, y, x + 40, y + 40], radius=11, outline=BRANCO, width=3)
        d.ellipse([x + 10, y + 10, x + 30, y + 30], outline=BRANCO, width=3); d.ellipse([x + 29, y + 6, x + 34, y + 11], fill=BRANCO)
        f = fonte(15, "ExtraBold"); s = "@GEFFERSONBALLES"; w = d.textlength(s, font=f); d.text((x + 20 - w / 2, y + 48), s, font=f, fill=BRANCO)
    return j, d


def caixa_digitando(d, x, y, w, txt, t, t0, dur=0.9, rot="Pergunte ao Muse"):
    d.rounded_rectangle([x, y, x + w, y + 84], radius=20, fill=(30, 32, 38), outline=(70, 75, 88), width=2)
    n = int(len(txt) * max(0, min(1, (t - t0) / dur)))
    f = fonte(32, "Medium")
    if n == 0: d.text((x + 28, y + 23), rot, font=f, fill=(95, 100, 112))
    s = txt[:n]; d.text((x + 28, y + 23), s, font=f, fill=BRANCO)
    if int(t * 2.4) % 2 == 0 or n < len(txt):
        cx = x + 30 + d.textlength(s, font=f); d.line([(cx, y + 22), (cx, y + 62)], fill=AZUL_N, width=3)
    # botão enviar
    bx = x + w - 66; on = n >= len(txt)
    d.ellipse([bx, y + 14, bx + 56, y + 70], fill=AZUL_N if on else (55, 58, 68))
    d.polygon([(bx + 28, y + 26), (bx + 16, y + 42), (bx + 40, y + 42)], fill=(10, 12, 16)); d.line([(bx + 28, y + 38), (bx + 28, y + 58)], fill=(10, 12, 16), width=5)


def colar(im, j, t, t0, t1, zoom=1.0):
    q = entra(t, t0, 0.3); sai = 1 - max(0, min(1, (t - (t1 - 0.15)) / 0.15)); a = q * sai
    if a <= 0: return
    esc = (0.94 + 0.06 * q) * zoom
    jj = j.resize((int(WW * esc), int(WH * esc)), Image.LANCZOS) if abs(esc - 1) > 0.002 else j
    if a < 1: jj.putalpha(jj.getchannel("A").point(lambda v: int(v * a)))
    sh = Image.new("RGBA", (jj.width + 160, jj.height + 160), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([80, 95, jj.width + 80, jj.height + 95], radius=40, fill=(0, 0, 0, int(170 * a)))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)), (WX + (WW - jj.width) // 2 - 80, WY + (WH - jj.height) // 2 - 80))
    im.alpha_composite(jj, (WX + (WW - jj.width) // 2, WY + (WH - jj.height) // 2 + int(26 * (1 - q))))


def gravacao(j, seg, t, t0, t1):
    _, clipes, (fx, fy) = PEDIDOS[seg]
    frac = max(0, min(0.999, (t - t0) / (t1 - t0))); n = len(clipes); idx = min(n - 1, int(frac * n)); lf = frac * n - idx
    src = tela(clipes[idx], lf)
    ax, ay, aw, ah = AREA; ax -= WX; ay -= WY
    z = 1.0 + 0.10 * suave(frac)          # zoom lento contínuo
    cw = 480 / z; ch = cw * ah / aw
    y0 = min(max(fy - ch / 2, 0), 1040 - ch); x0 = (480 - cw) / 2 + (fx - 240) * 0.3
    rec = src.resize((aw, ah), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    m = Image.new("L", (aw, ah), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, aw - 1, ah - 1], radius=22, fill=255)
    j.paste(rec, (ax, ay), m)
    ImageDraw.Draw(j).rounded_rectangle([ax, ay, ax + aw - 1, ay + ah - 1], radius=22, outline=(60, 64, 74), width=2)


def lista(d, t, abertos, y0, destaque=None):
    for i in range(1, 6):
        y = y0 + (i - 1) * 104; ab = i in abertos
        d.rounded_rectangle([40, y, WW - 40, y + 86], radius=18, fill=(32, 35, 42) if ab else (26, 28, 33), outline=(AZUL_N if destaque == i else (48, 52, 60)), width=2)
        d.text((70, y + 20), str(i), font=fonte(40, "Bold"), fill=AZUL_N if ab else (120, 125, 138))
        if ab: d.text((130, y + 25), PEDIDOS[i][0], font=fonte(30, "SemiBold"), fill=BRANCO)
        else:
            for k in range(3): d.rounded_rectangle([130 + k * 170, y + 36, 280 + k * 170, y + 50], radius=7, fill=(52, 56, 66))
            cx = WW - 100; d.rounded_rectangle([cx, y + 34, cx + 32, y + 60], radius=6, fill=(150, 155, 168))
            d.arc([cx + 5, y + 18, cx + 27, y + 42], 180, 360, fill=(150, 155, 168), width=5)


def dialogo_aprovar(j, t, t0, t_clique):
    q = entra(t, t0, 0.25)
    if q <= 0: return
    ov = Image.new("RGBA", j.size, (0, 0, 0, int(140 * q))); m = Image.new("L", j.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, WW - 1, WH - 1], radius=30, fill=255); j.paste(Image.alpha_composite(j, ov), (0, 0), m)
    d = ImageDraw.Draw(j); x0, y0, x1, y1 = 110, 330 + int(30 * (1 - q)), WW - 110, 650 + int(30 * (1 - q))
    d.rounded_rectangle([x0, y0, x1, y1], radius=26, fill=(28, 30, 36), outline=(254, 188, 46), width=3)
    d.text((x0 + 40, y0 + 34), "Rascunho pronto", font=fonte(40, "Bold"), fill=BRANCO)
    d.text((x0 + 40, y0 + 94), "Enviar a resposta pro cliente?", font=fonte(30, "Medium"), fill=(160, 165, 178))
    clicou = t >= t_clique
    d.rounded_rectangle([x0 + 40, y0 + 180, x0 + 330, y0 + 260], radius=18, fill=(45, 48, 56)); d.text((x0 + 120, y0 + 202), "Editar", font=fonte(32, "SemiBold"), fill=BRANCO)
    bx = x1 - 330
    d.rounded_rectangle([bx, y0 + 180, x1 - 40, y0 + 260], radius=18, fill=VERDE_W if clicou else AZUL_N)
    d.text((bx + 70, y0 + 202), "Aprovar ✓" if clicou else "Aprovar", font=fonte(32, "Bold"), fill=(10, 12, 16))
    k = max(0, min(1, (t - (t_clique - 0.6)) / 0.6)); cursor(d, x1 - 300 + 120 * (1 - k) + 40, y0 + 330 - 90 * suave(k), 1.1)


def ig_grande(im, t, t0):
    q = entra(t, t0, 0.35)
    if q <= 0: return
    s = int(170 * (0.6 + 0.4 * q)); g = Image.new("RGBA", (s, s), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
    for y in range(s):
        k = y / s; dg.line([(0, y), (s, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(IG_A, IG_B)) + (255,))
    m = Image.new("L", (s, s), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * 0.28), fill=255); g.putalpha(m)
    dg = ImageDraw.Draw(g); w = max(4, s // 14)
    dg.rounded_rectangle([s * .2, s * .2, s * .8, s * .8], radius=int(s * .18), outline=BRANCO, width=w)
    dg.ellipse([s * .36, s * .36, s * .64, s * .64], outline=BRANCO, width=w); dg.ellipse([s * .66, s * .27, s * .72, s * .33], fill=BRANCO)
    im.alpha_composite(g, (W // 2 - s // 2, 215 - s // 2))


def legenda(im, t, y=1330):
    """Legenda pequena como a referência; palavra-chave em itálico serifado azul dentro de caixa de seleção."""
    bloco = None
    for b in P.blocos:
        if b[0]["s"] - 0.05 <= t <= b[-1]["e"] + 0.2: bloco = b
    if not bloco: return
    seg = V.seg(bloco[0]["s"] + 0.01); ch = P.chaves.get(seg, [])
    d = ImageDraw.Draw(im); fs, fi = fonte(50, "Medium"), serif(66)
    partes = [((p["w"].rstrip(".,:;?!") if p is bloco[-1] else p["w"].rstrip(",:;")), norm(p["w"]) in ch, p["s"]) for p in bloco]
    larg = sum(d.textlength(w, font=fi if kw else fs) for w, kw, _ in partes) + 18 * (len(partes) - 1)
    x = (W - larg) / 2
    for w, kw, s0 in partes:
        q = entra(t, s0 - 0.04, 0.16); f = fi if kw else fs; ww = d.textlength(w, font=f)
        if q > 0:
            if kw:
                g = Image.new("RGBA", (int(ww) + 80, 130), (0, 0, 0, 0)); ImageDraw.Draw(g).text((40, 20), w, font=fi, fill=AZUL_N + (int(170 * q),))
                im.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)), (int(x) - 40, y - 26))
                d.rectangle([x - 8, y - 4, x + ww + 8, y + 76], fill=(20, 40, 70), outline=AZUL_N, width=2)
                for cx, cy in [(x - 8, y - 4), (x + ww + 8, y - 4), (x - 8, y + 76), (x + ww + 8, y + 76)]: d.rectangle([cx - 5, cy - 5, cx + 5, cy + 5], fill=BRANCO)
                d.text((x, y - 6 + int(8 * (1 - q))), w, font=fi, fill=(225, 236, 255))
            else:
                d.text((x, y + 6 + int(8 * (1 - q))), w, font=fs, fill=tuple(int(c * q) for c in BRANCO))
        x += ww + 18


def quadro(t):
    seg = V.seg(t); im = P.base(t)
    if seg == 0:
        j, d = janela("Muse · nova conversa")
        texto_centro(d, 120, "O que pedir pro Muse?", fonte(46, "Bold"), BRANCO, x=WW // 2 - 40)
        caixa_digitando(d, 40, 200, WW - 80, "me dá 5 ideias do que te pedir", t, 0.2, dur=1.4)
        lista(d, t, [], 330, destaque=int(t / 0.3) % 5 + 1 if t >= tw(0, "copia") - 0.1 else None)
        colar(im, j, t, -1, FIM[0] + 0.05, zoom=1 + 0.06 * max(0, 1 - t / 0.8))
    elif seg in PEDIDOS:
        t0, t1 = INI[seg] - 0.1, FIM[seg] - 0.05
        j, d = janela(f"Muse · pedido {seg}/5")
        caixa_digitando(d, 30, 90, WW - 180, PEDIDOS[seg][0], t, t0 + 0.15, dur=0.8)
        gravacao(j, seg, t, t0, t1)
        for i in range(5):  # progresso
            cx = WW // 2 - 80 + i * 40; d.ellipse([cx - 8, WH - 24, cx + 8, WH - 8], fill=AZUL_N if i < seg else (60, 64, 74))
        if seg == 5: dialogo_aprovar(j, t, tw(5, "rascunho") - 0.2, tw(5, "aprova") + 0.1)
        colar(im, j, t, t0, t1 + 0.1)
    else:
        t0 = INI[6] - 0.1
        j, d = janela("Instagram · comentários", tag=False)
        lista(d, t, [1, 2, 3, 4, 5], 110)
        d.rounded_rectangle([40, 650, WW - 40, 740], radius=18, fill=(30, 32, 38)); d.text((70, 676), "você · agora", font=fonte(26, "SemiBold"), fill=(130, 135, 148))
        k = max(0, min(1, (t - tw(6, "comenta")) / 0.5)); d.text((260, 668), "MUSE"[:int(4 * k)], font=fonte(40, "Bold"), fill=BRANCO)
        if t >= tw(6, "mando") - 0.2:
            d.rounded_rectangle([40, 760, WW - 40, 850], radius=18, fill=(24, 46, 80), outline=AZUL_N, width=2)
            d.text((70, 786), "Enviado! Confere seu direct · 5-pedidos-muse.txt", font=fonte(28, "SemiBold"), fill=BRANCO)
        colar(im, j, t, t0, V.dur + 2)
        ig_grande(im, t, V.dur - 1.6)
    d = ImageDraw.Draw(im); d.text((40, 40), "Conteúdo gerado com IA", font=fonte(22, "SemiBold"), fill=(150, 155, 168))
    legenda(im, t)
    if seg in (1, 4): chip_fonte(im, "Fonte: Meta (Muse no Brasil, dez/2026) e teste no celular do autor")
    return im.convert("RGB")


if __name__ == "__main__":
    if MODO == "teste":
        for s in sys.argv[2:]: quadro(float(s)).save(f"{AQUI}/teste_{s}.png")
        sys.exit(0)
    if MODO == "storyboard":
        ts = [0.0, 1.5, 3.6, (INI[1] + FIM[1]) / 2, (INI[3] + FIM[3]) / 2, (INI[4] + FIM[4]) / 2, tw(5, "aprova") + 0.4, INI[6] + 1.0, V.dur - 0.5]
        sb = Image.new("RGB", (360 * 3 + 40, 640 * 3 + 40), (0, 0, 0))
        for i, tt in enumerate(ts): sb.paste(quadro(tt).resize((360, 640)), (10 + (i % 3) * 370, 10 + (i // 3) * 650))
        sb.save(f"{AQUI}/storyboard_escuro.jpg", quality=88); print("ok storyboard"); sys.exit(0)
    if MODO == "capa":
        quadro(1.6).save(f"{AQUI}/capa_escuro.jpg", quality=92); print("ok capa"); sys.exit(0)
    saida = f"{AQUI}/final_escuro.mp4"
    pops = [INI[k] for k in range(1, V.nseg)]
    a = V.audio(cortes=[INI[k] for k in range(1, V.nseg)], pops=pops, clima="curioso")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", a, "-vf", "noise=alls=2:allf=t+u", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for f in range(int(V.dur * FPS)): ff.stdin.write(quadro(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("ok", saida, round(V.dur, 1), "s")
