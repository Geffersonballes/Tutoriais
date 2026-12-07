"""Video 2 do dia 07/12 — Música de IA perdeu dinheiro, refeito no formato tutorial escuro com a identidade
visual BALLES (painel, vídeo do dono 07/12). Reaproveita a voz já gerada (0 crédito).
Uso: python3 compor_painel.py [teste t...|storyboard|capa|final]"""
import os, sys, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from painel import *
import importlib.util
_s = importlib.util.spec_from_file_location("cena", f"{AQUI}/cena.py"); _c = importlib.util.module_from_spec(_s); _s.loader.exec_module(_c)
E = _c.ESPEC

V = Video(AQUI, subst=E["subst"], cauda=1.4)
INI, tw = V.ini, V.tw
FIM = {k: (INI[k + 1] if k + 1 < V.nseg else V.dur + 1) for k in range(V.nseg)}
CH = {0: ["dinheiro", "três"], 1: ["youtube", "artistas"], 2: ["tidal", "43"], 3: ["etiqueta"], 4: ["liberado", "máquina"], 5: ["sim", "não"]}
PN = Painel(V, chaves=CH)
ABAS = ["Resumo", "YouTube", "Tidal", "Etiqueta", "Atenção"]
MODO = sys.argv[1] if len(sys.argv) > 1 else "final"
X0, X1 = 56, W - 56; LW = X1 - X0; MEIO = (LW - 24) // 2


def ate(t, t0, d=1.0): return max(0.0, min(1.0, (t - t0) / d))


def quadro(t):
    seg = V.seg(t); im = PN.base(t)
    y0 = PN.cabecalho(im, t, ABAS, {0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 0}[seg]) + 20
    foco = None
    if seg == 0:
        r = cartao(im, t, -1, X0, y0, LW, 190)
        d, x, y = r; titulo_secao(d, x + 34, y + 30, "Música de IA perdeu dinheiro")
        d.text((x + 58, y + 100), "3 mudanças em uma semana · YouTube, Tidal e etiqueta", font=fonte(28, "Medium"), fill=TXT2)
        r = cartao(im, t, -1, X0, y0 + 220, MEIO, 300)
        d, x, y = r; icone(d, x + 30, y + 30, "rosa", "$"); rotulo(d, x + 108, y + 46, "dinheiro da IA")
        selo(d, x + 30, y + 120, "▼ caiu", tam=56); barra(im, x + 30, y + 250, MEIO - 60, 0.25 + 0.6 * (1 - ate(t, 0, 2.5)))
        r = cartao(im, t, -1, X0 + MEIO + 24, y0 + 220, MEIO, 300)
        d, x, y = r; icone(d, x + 30, y + 30, "azul", "#"); rotulo(d, x + 108, y + 46, "mudanças")
        d.text((x + 30, y + 110), "3", font=fonte(110, "ExtraBold"), fill=BRANCO); link(d, x + 30, y + 248, "ver abaixo →")
        r = cartao(im, t, -1, X0, y0 + 550, LW, 440)
        d, x, y = r; titulo_secao(d, x + 34, y + 28, "O que mudou", tam=38)
        hl = int(t / 0.35) % 3 if t >= tw(0, "três") - 0.1 else -1
        for i in range(3):
            yy = y + 110 + i * 104
            d.rounded_rectangle([x + 30, yy, x + LW - 30, yy + 84], radius=18, fill=CARD2, outline=CIANO if hl == i else BORDA, width=2)
            d.rounded_rectangle([x + 50, yy + 22, x + 90, yy + 62], radius=10, fill=(34, 42, 64)); d.text((x + 62, yy + 26), str(i + 1), font=fonte(28, "Bold"), fill=LILAS)
            barra(im, x + 116, yy + 36, LW - 300, 0.3 + 0.5 * ((t * 0.7 + i * 0.3) % 1))
            cx = x + LW - 110; d.rounded_rectangle([cx, yy + 32, cx + 30, yy + 58], radius=6, fill=TXT2); d.arc([cx + 5, yy + 16, cx + 25, yy + 40], 180, 360, fill=TXT2, width=5)
        im = camera(im, 1 + 0.08 * max(0, 1 - t / 0.7), W / 2, 760)
    elif seg == 1:
        t0 = INI[1] - 0.1
        r = cartao(im, t, t0, X0, y0, LW, 190)
        if r:
            d, x, y = r; icone(d, x + 30, y + 34, "laranja", "▶", 70); rotulo(d, x + 124, y + 40, "youtube music")
            d.text((x + 124, y + 84), "Muda a divisão das assinaturas", font=fonte(40, "Bold"), fill=BRANCO)
        r = cartao(im, t, tw(1, "parar") - 0.1, X0, y0 + 220, MEIO, 330)
        if r:
            d, x, y = r; icone(d, x + 30, y + 30, "rosa", "×"); rotulo(d, x + 108, y + 46, "música 100% IA")
            selo(d, x + 30, y + 120, "R$ 0", tam=64); d.text((x + 30, y + 236), "da parte das assinaturas", font=fonte(26, "Medium"), fill=TXT2)
            barra(im, x + 30, y + 290, MEIO - 60, 0.04)
        r = cartao(im, t, tw(1, "artistas") - 0.4, X0 + MEIO + 24, y0 + 220, MEIO, 330)
        if r:
            d, x, y = r; icone(d, x + 30, y + 30, "verde", "✓"); rotulo(d, x + 108, y + 46, "artistas")
            selo(d, x + 30, y + 120, "recebe", bom=True, tam=64); d.text((x + 30, y + 236), "artistas de verdade", font=fonte(26, "Medium"), fill=TXT2)
            barra(im, x + 30, y + 290, MEIO - 60, ate(t, tw(1, "artistas"), 0.8), de=(30, 160, 110), ate=VERDE)
        r = cartao(im, t, tw(1, "dinheiro") - 0.2, X0, y0 + 580, LW, 400)
        if r:
            d, x, y = r; icone(d, x + 30, y + 30, "ciano", "↗"); rotulo(d, x + 108, y + 46, "dinheiro das assinaturas")
            d.text((x + 30, y + 110), "fica com quem cria", font=fonte(54, "ExtraBold"), fill=BRANCO)
            d.text((x + 30, y + 182), "▲ artistas de verdade", font=fonte(28, "Bold"), fill=CIANO)
            linha_ciano(im, x + 30, y + 240, LW - 80, 110, [0.05, 0.12, 0.2, 0.32, 0.45, 0.62, 0.85], ate(t, tw(1, "dinheiro"), 1.2))
            foco = (W / 2, y + 200, 1.07, tw(1, "dinheiro"), FIM[1])
    elif seg == 2:
        t0 = INI[2] - 0.1
        r = cartao(im, t, t0, X0, y0, LW, 210)
        if r:
            d, x, y = r; icone(d, x + 30, y + 34, "roxo", "T", 70); rotulo(d, x + 124, y + 40, "tidal")
            d.text((x + 124, y + 84), "Apaga música 100% IA", font=fonte(44, "Bold"), fill=BRANCO)
            if t >= tw(2, "nove") - 0.2: selo(d, x + LW - 290, y + 60, "a partir de 9/12", tam=30)
        tq = tw(2, "quarenta")
        r = cartao(im, t, INI[2] + 1.0, X0, y0 + 240, LW, 420)
        if r:
            d, x, y = r; icone(d, x + 30, y + 30, "rosa", "%"); rotulo(d, x + 108, y + 46, "envios nos últimos 90 dias")
            v = int(round(43 * ease(ate(t, tq - 0.1, 0.9)))); selo(d, x + 30, y + 120, f"{v}%" if t >= tq - 0.1 else "??%", tam=120)
            d.text((x + 330, y + 160), "eram 100%", font=fonte(40, "Bold"), fill=BRANCO); d.text((x + 330, y + 210), "feitos por IA", font=fonte(40, "Bold"), fill=BRANCO)
            barra(im, x + 30, y + 340, LW - 60, 0.43 * ease(ate(t, tq - 0.1, 0.9)), de=ROXO, ate=ROSA, h=16)
            link(d, x + 30, y + 372, "meta: 0% · música só de máquina sai")
            foco = (W / 2, y + 200, 1.10, tq - 0.2, tq + 2.6)
        r = cartao(im, t, tq + 1.2, X0, y0 + 690, LW, 300)
        if r:
            d, x, y = r; titulo_secao(d, x + 34, y + 26, "Funil de envios", tam=36)
            for i, (lab, val, fr, c1, c2) in enumerate([("Envios totais", "100%", 1.0, ROXO, LILAS), ("100% feitos por IA", "43%", 0.43, ROXO, ROSA)]):
                yy = y + 100 + i * 96
                d.text((x + 34, yy), lab, font=fonte(30, "SemiBold"), fill=BRANCO); w = d.textlength(val, font=fonte(32, "Bold")); d.text((x + LW - 34 - w, yy), val, font=fonte(32, "Bold"), fill=BRANCO)
                barra(im, x + 34, yy + 50, LW - 68, fr * ate(t, tq + 1.3, 0.8), de=c1, ate=c2)
    elif seg == 3:
        t0 = INI[3] - 0.1
        r = cartao(im, t, t0, X0, y0, LW, 190)
        if r:
            d, x, y = r; icone(d, x + 30, y + 34, "ciano", "#", 70); rotulo(d, x + 124, y + 40, "transparência")
            d.text((x + 124, y + 84), "Etiqueta em cada música", font=fonte(44, "Bold"), fill=BRANCO)
        r = cartao(im, t, tw(3, "etiqueta") - 0.2, X0, y0 + 220, LW, 600)
        if r:
            d, x, y = r; titulo_secao(d, x + 34, y + 28, "O que você vai ver", tam=38)
            itens = [("Feita por IA", "100% IA", ROSA, ROSA_BG, "feita"), ("Parte IA", "parte", AMBAR, (64, 50, 16), "parte"), ("Sem IA", "humano", VERDE, VERDE_BG, "sem")]
            for i, (lab, tag, fg, bg, pal) in enumerate(itens):
                ti = tw(3, pal) - 0.15; q = entra(t, ti, 0.25)
                if q <= 0: continue
                yy = y + 110 + i * 150 + int(20 * (1 - q))
                d.rounded_rectangle([x + 30, yy, x + LW - 30, yy + 124], radius=22, fill=CARD2, outline=fg if t < ti + 1.2 else BORDA, width=2)
                d.ellipse([x + 60, yy + 46, x + 92, yy + 78], fill=fg)
                d.text((x + 120, yy + 36), lab, font=fonte(44, "Bold"), fill=BRANCO)
                f = fonte(30, "Bold"); w = d.textlength(tag, font=f)
                d.rounded_rectangle([x + LW - 70 - w - 40, yy + 34, x + LW - 70, yy + 90], radius=16, fill=bg); d.text((x + LW - 70 - w - 20, yy + 44), tag, font=f, fill=fg)
            if t >= tw(3, "você") - 0.1: link(d, x + 34, y + 560, "você vai saber o que está ouvindo →", tam=28)
    elif seg == 4:
        t0 = INI[4] - 0.1
        if t0 <= t <= t0 + 0.12: im.alpha_composite(Image.new("RGBA", (W, H), AMBAR + (int(110 * (1 - (t - t0) / 0.12)),)))
        r = cartao(im, t, t0, X0, y0, LW, 900)
        if r:
            d, x, y = r; titulo_secao(d, x + 34, y + 34, "Presta atenção", cor=AMBAR, tam=56)
            d.text((x + 58, y + 120), "o que muda pra quem usa IA na música", font=fonte(28, "Medium"), fill=TXT2)
            for i, (pal, cab, txt, fg, bg, bom) in enumerate([("usar", "LIBERADO", "Usar IA pra ajudar a criar", VERDE, VERDE_BG, True),
                                                               ("perde", "PERDE DINHEIRO", "Música feita inteira pela máquina", ROSA, ROSA_BG, False)]):
                ti = tw(4, pal) - 0.2; q = entra(t, ti, 0.25)
                if q <= 0: continue
                yy = y + 200 + i * 330 + int(24 * (1 - q))
                d.rounded_rectangle([x + 30, yy, x + LW - 30, yy + 290], radius=24, fill=bg, outline=fg, width=3)
                d.text((x + 64, yy + 34), ("✓ " if bom else "✗ ") + cab, font=fonte(36, "ExtraBold"), fill=fg)
                d.text((x + 64, yy + 104), txt, font=fonte(44, "Bold"), fill=BRANCO)
                d.text((x + 64, yy + 176), "YouTube e Tidal, dez/2026", font=fonte(26, "Medium"), fill=TXT2)
            foco = (W / 2, y + 520, 1.06, tw(4, "perde") - 0.2, FIM[4])
    else:
        t0 = INI[5] - 0.1
        r = cartao(im, t, t0, X0, y0, LW, 760)
        if r:
            d, x, y = r; icone(d, x + 30, y + 30, "azul", "?"); rotulo(d, x + 108, y + 46, "enquete do dia")
            for i, s in enumerate(["Música só de IA", "deveria ganhar igual?"]): d.text((x + 30, y + 120 + i * 66), s, font=fonte(54, "ExtraBold"), fill=BRANCO)
            ts, tn = tw(5, "sim"), tw(5, "não")
            for i, (lab, fg, bg, tt) in enumerate([("SIM", VERDE, VERDE_BG, ts), ("NÃO", ROSA, ROSA_BG, tn)]):
                bx = x + 30 + i * (MEIO + 12); pul = 1 + 0.06 * max(0, 1 - abs(t - tt - 0.15) / 0.3)
                bw, bh = int((MEIO - 42) * pul), int(170 * pul); cx, cy = bx + (MEIO - 42) // 2, y + 380
                d.rounded_rectangle([cx - bw // 2, cy - bh // 2, cx + bw // 2, cy + bh // 2], radius=28, fill=bg, outline=fg, width=4)
                f = fonte(int(90 * pul), "Black"); w = d.textlength(lab, font=f); d.text((cx - w / 2, cy - 56 * pul), lab, font=f, fill=fg)
            d.rounded_rectangle([x + 30, y + 510, x + LW - 30, y + 600], radius=18, fill=CARD2)
            d.text((x + 60, y + 538), "você · agora", font=fonte(26, "SemiBold"), fill=TXT3)
            k = ate(t, tw(5, "comenta"), 0.4); d.text((x + 250, y + 530), "SIM"[:int(3 * k)], font=fonte(40, "Bold"), fill=BRANCO)
            link(d, x + 34, y + 640, "comenta aqui embaixo ↓", tam=30)
        r = cartao(im, t, tw(5, "comenta") + 0.3, X0, y0 + 790, LW, 130)
        if r:
            d, x, y = r; icone(d, x + 30, y + 34, "ciano", "↗"); d.text((x + 108, y + 44), "Todo dia 3 novidades de IA · segue", font=fonte(32, "Bold"), fill=BRANCO)
    if foco:
        fx, fy, z, a0, a1 = foco; e = envelope(t, a0, a1, 0.4)
        if e > 0: im = camera(im, 1 + (z - 1) * e, fx, fy)
    PN.legenda(im, t, y=1390)
    if seg in E["fontes"]: chip_fonte(im, E["fontes"][seg])
    return im.convert("RGB")


if __name__ == "__main__":
    if MODO == "teste":
        for s in sys.argv[2:]: quadro(float(s)).save(f"{AQUI}/teste_{s}.png")
        sys.exit(0)
    if MODO == "storyboard":
        ts = [0.0, 3.0, tw(1, "artistas") + 0.5, tw(1, "dinheiro") + 1.5, tw(2, "quarenta") + 1, FIM[2] - 0.6, tw(3, "você"), tw(4, "perde") + 1, tw(5, "não") + 0.2]
        sb = Image.new("RGB", (360 * 3 + 40, 640 * 3 + 40), (0, 0, 0))
        for i, tt in enumerate(ts): sb.paste(quadro(tt).resize((360, 640)), (10 + (i % 3) * 370, 10 + (i // 3) * 650))
        sb.save(f"{AQUI}/storyboard_painel.jpg", quality=88); print("ok storyboard"); sys.exit(0)
    if MODO == "capa":
        quadro(2.0).save(f"{AQUI}/capa_painel.jpg", quality=92); print("ok capa"); sys.exit(0)
    saida = f"{AQUI}/final_painel.mp4"
    pops = [INI[k] for k in range(1, V.nseg)] + [tw(5, "comenta")]
    a = V.audio(cortes=[INI[k] for k in range(1, V.nseg)], pops=pops, clima="curioso")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", a, "-vf", "noise=alls=2:allf=t+u", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for f in range(int(V.dur * FPS)): ff.stdin.write(quadro(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("ok", saida, round(V.dur, 1), "s")
