"""Automação 05 — 5 coisas pra pedir ao Muse (1º vídeo do modelo "Plantão IA", motor automacao-ia/motor/noticia.py).
Gancho nos 3 primeiros segundos: lista com 5 pedidos TRANCADOS que vão abrindo ao longo do vídeo (loop aberto).
Uso: python3 compor.py [previa|capa|storyboard|teste 2 13]"""
import os, sys, glob, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from noticia import *

V = Video(AQUI, subst=[("e-mail.", "e-mail."), ("e-mails", "e-mails")], cauda=1.4)
INI, tw = V.ini, V.tw
FIM = {k: (INI[k + 1] if k + 1 < V.nseg else V.dur + 1) for k in range(V.nseg)}
LEG = Legenda(V, {0: ["muse", "cinco"], 1: ["manhã", "resumo"], 2: ["feed", "jornal"], 3: ["meta", "passos"],
                  4: ["ideias", "finanças"], 5: ["atenção", "aprova", "você"], 6: ["muse", "comenta"]})
MODO = sys.argv[1] if len(sys.argv) > 1 else "final"
TELA = {n: sorted(glob.glob(f"{AQUI}/tela/{n}/*.jpg")) for n in os.listdir(f"{AQUI}/tela")}
_c = {}
def frame(nome, frac, ini=0):
    fs = TELA[nome][ini:]; i = min(len(fs) - 1, max(0, int(frac * len(fs)))); k = (nome, i, ini)
    if k not in _c:
        if len(_c) > 300: _c.clear()
        _c[k] = Image.open(fs[i]).convert("RGB").resize((420, 910), Image.LANCZOS)
    return _c[k]

PEDIDOS = {1: ("Me envia o meu dia toda manhã", "resumo às 7h*", ["i_meudia", "j_resumo"], (300, 560, 1.7)),
           2: ("Cria um feed sobre meus interesses", "jornal só seu", ["m_feed"], (240, 450, 1.7)),
           3: ("Me ajuda a criar uma meta", "plano em passos", ["p_metas"], (240, 560, 1.6)),
           4: ("Abre a aba Ideias", "ele sugere sozinho", ["n_ideias2", "o_metas"], (260, 380, 1.5)),
           5: ("Vê o que precisa de resposta", "você aprova", ["h_gmailok"], (240, 600, 1.6))}
PX, PY = 330, 430  # posição do celular


def lista_trancada(im, t, abertos, destaque=None, y0=560):
    """Cartão-lista dos 5 pedidos: trancados até serem revelados (o loop aberto do vídeo)."""
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([90, y0, W - 90, y0 + 560], radius=28, fill=NAVY, outline=(70, 100, 160), width=3)
    d.text((130, y0 + 30), espacado("5 pedidos"), font=fonte(26, "Bold"), fill=AMARELO)
    for i in range(1, 6):
        y = y0 + 80 + (i - 1) * 92; aberto = i in abertos
        pulso = 1 + 0.04 * math.sin(t * 18) if destaque == i else 1
        d.rounded_rectangle([120, y, W - 120, y + 74], radius=16, fill=(28, 46, 90) if aberto else (20, 30, 58))
        d.text((146, y + 16), f"{i}", font=fonte(int(38 * pulso), "Black"), fill=AMARELO)
        if aberto:
            d.text((200, y + 20), PEDIDOS[i][0], font=fonte(30, "Bold"), fill=BRANCO)
        else:
            for k in range(3): d.rounded_rectangle([200 + k * 150, y + 30, 330 + k * 150, y + 46], radius=8, fill=(60, 74, 110))
            cx = W - 180; d.rounded_rectangle([cx, y + 30, cx + 34, y + 58], radius=6, fill=AMARELO)
            d.arc([cx + 5, y + 14, cx + 29, y + 40], 180, 360, fill=AMARELO, width=5)


def flash(im, t, t0, d=0.12):
    if t0 <= t <= t0 + d:
        a = int(200 * (1 - (t - t0) / d)); im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, a)))


def quadro(t):
    seg = V.seg(t); im = fundo_azul()
    if seg == 0:
        # 1º quadro já completo: título + lista trancada; leve zoom de entrada para dar movimento
        tag_topo(im, "MUSE NA PRÁTICA #2")
        d = ImageDraw.Draw(im)
        f = fonte(96, "Black")
        for i, (s, cor) in enumerate([("5 PEDIDOS", AMARELO), ("PRO MUSE", BRANCO)]):
            w = d.textlength(s, font=f); d.text(((W - w) / 2, 250 + i * 110), s, font=f, fill=cor, stroke_width=7, stroke_fill=(0, 0, 0))
        lista_trancada(im, t, [], destaque=int(t / 0.35) % 5 + 1 if t >= tw(0, "copia") - 0.1 else None)
        im = camera(im, 1 + 0.12 * max(0, 1 - t / 0.7), W / 2, 700)
    elif seg in PEDIDOS:
        tit, chip, clipes, (fx, fy, z) = PEDIDOS[seg]
        t0, t1 = INI[seg] - 0.1, FIM[seg] - 0.1
        frac = max(0, min(0.999, (t - t0) / (t1 - t0)))
        n = len(clipes); idx = min(n - 1, int(frac * n)); lf = frac * n - idx
        tela = frame(clipes[idx], lf, ini={"p_metas": 20, "h_gmailok": 32, "m_feed": 25}.get(clipes[idx], 0))
        celular(im, tela, t, t0, x=PX, y=PY, w=420, h=910)
        e = envelope(t, t0 + 0.6, t1 - 0.15, rampa=0.4)
        im = camera(im, 1 + (z - 1) * e, PX + fx * 420 / 480, PY + fy * 910 / 1040)
        faixa = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); df = ImageDraw.Draw(faixa)
        for yy in range(420): df.line([(0, yy), (W, yy)], fill=(6, 16, 40, int(235 * min(1, yy / 120))))
        im.alpha_composite(faixa, (0, 1300))
        topo = Image.new("RGBA", (W, 360), (0, 0, 0, 0)); dt = ImageDraw.Draw(topo)
        for yy in range(360): dt.line([(0, yy), (W, yy)], fill=(6, 16, 40, int(220 * min(1, (360 - yy) / 120))))
        im.alpha_composite(topo, (0, 0))
        tag_topo(im, "MUSE NA PRÁTICA #2")
        cartao_passo(im, t, t0, f"pedido {seg}/5", tit, chip=chip, cor_chip=VERDE_OK if seg != 5 else AMARELO, y=180)
        progresso(im, seg, 5, y=1540)
        flash(im, t, t0)
        if seg == 5: im = presta_atencao(im, t, tw(5, "presta") - 0.05, dur=1.5)
    else:  # CTA: a lista abre inteira (paga o loop) e o COMENTA MUSE entra
        tag_topo(im, "MUSE NA PRÁTICA #2")
        lista_trancada(im, t, [1, 2, 3, 4, 5], y0=520)
        flash(im, t, INI[6] - 0.1)
        cta_comenta(im, t, tw(6, "comenta") - 0.15, "MUSE", "os 5 pedidos prontos")
    selo_ia_perfil(im)
    LEG(im, t, y=1390)
    if seg in (1, 4): chip_fonte(im, "Fonte: Meta (Muse no Brasil, dez/2026) e teste no celular do autor")
    return im.convert("RGB")


if __name__ == "__main__":
    if MODO == "teste":
        for s in sys.argv[2:]: quadro(float(s)).save(f"{AQUI}/teste_{s}.png")
        sys.exit(0)
    if MODO == "storyboard":
        ts = [0.0, 1.5, 3.6, (INI[1] + FIM[1]) / 2, (INI[3] + FIM[3]) / 2, tw(5, "presta") + 0.4, (INI[5] + FIM[5]) / 2 + 2, INI[6] + 0.5, V.dur - 0.5]
        sb = Image.new("RGB", (360 * 3 + 40, 640 * 3 + 40), (0, 0, 0))
        for i, tt in enumerate(ts): sb.paste(quadro(tt).resize((360, 640)), (10 + (i % 3) * 370, 10 + (i // 3) * 650))
        sb.save(f"{AQUI}/storyboard.jpg", quality=88); print("ok storyboard"); sys.exit(0)
    if MODO == "capa":
        quadro(0.8).save(f"{AQUI}/capa.jpg", quality=92); print("ok capa"); sys.exit(0)
    saida = f"{AQUI}/previa.mp4" if MODO == "previa" else f"{AQUI}/final.mp4"
    pops = [INI[k] for k in range(1, V.nseg)] + [tw(5, "presta"), tw(6, "comenta")]
    a = V.audio(cortes=[INI[k] for k in range(1, V.nseg)], pops=pops, clima="curioso")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", a, "-vf", "noise=alls=2:allf=t+u", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for f in range(int(V.dur * FPS)): ff.stdin.write(quadro(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("ok", saida, round(V.dur, 1), "s")
