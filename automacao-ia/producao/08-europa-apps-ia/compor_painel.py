"""Video 3 do dia 07/12 — Europa proíbe app de IA, no formato BALLES (aprovado pelo dono 07/12).
Reaproveita a voz do dono já gerada (0 crédito). Uso: python3 compor_painel.py [teste t...|storyboard|capa|final]"""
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
CH = {0: ["proibir", "euros"], 1: ["proibidos", "consentimento"], 2: ["cria", "vende", "usa"], 3: ["multa", "faturamento"],
      4: ["atenção", "lojas", "busca"], 5: ["sim", "não"]}
PN = Painel(V, chaves=CH)
ABAS = ["Resumo", "Proibição", "Quem", "Multa", "Atenção"]
MODO = sys.argv[1] if len(sys.argv) > 1 else "final"
X0, X1 = 56, W - 56; LW = X1 - X0; MEIO = (LW - 24) // 2


def ate(t, t0, d=1.0): return max(0.0, min(1.0, (t - t0) / d))


def carimbo(im, t, t0, cx, cy, txt="PROIBIDO", tam=130):
    q = entra(t, t0, 0.22)
    if q <= 0: return
    s = 1.6 - 0.6 * q; f = fonte(int(tam * s), "Black")
    d0 = ImageDraw.Draw(im); w = d0.textlength(txt, font=f); hh = int(tam * s * 1.25)
    g = Image.new("RGBA", (int(w) + 80, hh + 60), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
    dg.rounded_rectangle([8, 8, g.width - 8, g.height - 8], radius=22, outline=ROSA + (255,), width=max(6, int(10 * s)))
    dg.text((40, 22), txt, font=f, fill=ROSA + (255,))
    g = g.rotate(-6, expand=True, resample=Image.BICUBIC)
    if q < 1: g.putalpha(g.getchannel("A").point(lambda v: int(v * q)))
    im.alpha_composite(g, (int(cx - g.width / 2), int(cy - g.height / 2)))


def quadro(t):
    seg = V.seg(t); im = PN.base(t)
    y0 = PN.cabecalho(im, t, ABAS, {0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 0}[seg]) + 20
    foco = None
    if seg == 0:
        d, x, y = cartao(im, t, -1, X0, y0, LW, 190)
        titulo_secao(d, x + 34, y + 30, "Europa proíbe app de IA")
        d.text((x + 58, y + 100), "Regra nova desde 02/12 · vale em toda a União Europeia", font=fonte(28, "Medium"), fill=TXT2)
        d, x, y = cartao(im, t, -1, X0, y0 + 220, MEIO, 300)
        icone(d, x + 30, y + 30, "rosa", "!"); rotulo(d, x + 108, y + 46, "status")
        selo(d, x + 30, y + 120, "PROIBIDO", tam=50); barra(im, x + 30, y + 250, MEIO - 60, 1.0)
        d, x, y = cartao(im, t, -1, X0 + MEIO + 24, y0 + 220, MEIO, 300)
        icone(d, x + 30, y + 30, "laranja", "€"); rotulo(d, x + 108, y + 46, "multa até")
        td = tw(0, "desrespeitar")
        if t < td: d.text((x + 30, y + 112), "€ ??", font=fonte(84, "ExtraBold"), fill=TXT2)
        else: d.text((x + 30, y + 112), f"€ {int(round(35 * ease(ate(t, td + 1.6, 0.8))))} mi", font=fonte(84, "ExtraBold"), fill=BRANCO)
        link(d, x + 30, y + 248, "ver abaixo →")
        d, x, y = cartao(im, t, -1, X0, y0 + 550, LW, 440)
        titulo_secao(d, x + 34, y + 28, "O que diz a regra", tam=38)
        hl = int(t / 0.35) % 3 if t >= 4.6 else -1
        for i in range(3):
            yy = y + 110 + i * 104
            d.rounded_rectangle([x + 30, yy, x + LW - 30, yy + 84], radius=18, fill=CARD2, outline=CIANO if hl == i else BORDA, width=2)
            d.rounded_rectangle([x + 50, yy + 22, x + 90, yy + 62], radius=10, fill=(34, 42, 64)); d.text((x + 62, yy + 26), str(i + 1), font=fonte(28, "Bold"), fill=LILAS)
            barra(im, x + 116, yy + 36, LW - 300, 0.3 + 0.5 * ((t * 0.7 + i * 0.3) % 1))
            cx = x + LW - 110; d.rounded_rectangle([cx, yy + 32, cx + 30, yy + 58], radius=6, fill=TXT2); d.arc([cx + 5, yy + 16, cx + 25, yy + 40], 180, 360, fill=TXT2, width=5)
        im = camera(im, 1 + 0.08 * max(0, 1 - t / 0.7), W / 2, 760)
    elif seg == 1:
        t0 = INI[1] - 0.1
        r = cartao(im, t, t0, X0, y0, LW, 210)
        if r:
            d, x, y = r; icone(d, x + 30, y + 34, "rosa", "×", 70); rotulo(d, x + 124, y + 40, "apps de ia")
            d.text((x + 124, y + 84), "Que \"despem\" pessoas em fotos", font=fonte(42, "Bold"), fill=BRANCO)
        r = cartao(im, t, t0 + 0.6, X0, y0 + 240, LW, 470)
        if r:
            d, x, y = r; rotulo(d, x + 34, y + 34, "situação na união europeia")
            carimbo(im, t, tw(1, "proibidos") - 0.05, x + LW / 2, y + 230)
            if t >= tw(1, "consentimento") - 0.4:
                d.text((x + 34, y + 400), "imagem íntima sem consentimento", font=fonte(32, "SemiBold"), fill=TXT2)
            foco = (W / 2, y + 230, 1.07, tw(1, "proibidos") - 0.1, tw(1, "proibidos") + 2.2)
        r = cartao(im, t, tw(1, "fotos") - 0.2, X0, y0 + 740, LW, 250)
        if r:
            d, x, y = r; titulo_secao(d, x + 34, y + 26, "Linha do tempo", tam=36)
            for i, (lab, val, bom) in enumerate([("Vale desde", "02/12/2026", True), ("Onde", "União Europeia", True)]):
                yy = y + 100 + i * 62; d.text((x + 34, yy), lab, font=fonte(30, "SemiBold"), fill=TXT2)
                f = fonte(30, "Bold"); w = d.textlength(val, font=f); d.text((x + LW - 34 - w, yy), val, font=f, fill=BRANCO)
    elif seg == 2:
        t0 = INI[2] - 0.1
        r = cartao(im, t, t0, X0, y0, LW, 190)
        if r:
            d, x, y = r; icone(d, x + 30, y + 34, "azul", "#", 70); rotulo(d, x + 124, y + 40, "quem responde")
            d.text((x + 124, y + 84), "A regra vale pra toda a cadeia", font=fonte(42, "Bold"), fill=BRANCO)
        r = cartao(im, t, t0 + 0.5, X0, y0 + 220, LW, 600)
        if r:
            d, x, y = r; titulo_secao(d, x + 34, y + 28, "Quem pode ser punido", tam=38)
            itens = [("Quem cria", "desenvolvedor", ROSA, ROSA_BG, "cria"), ("Quem vende", "lojas e sites", AMBAR, (64, 50, 16), "vende"), ("Quem usa", "usuário", AZUL_I, (26, 34, 70), "usa")]
            for i, (lab, tag, fg, bg, pal) in enumerate(itens):
                ti = tw(2, pal) - 0.15; q = entra(t, ti, 0.25)
                if q <= 0: continue
                yy = y + 110 + i * 150 + int(20 * (1 - q))
                d.rounded_rectangle([x + 30, yy, x + LW - 30, yy + 124], radius=22, fill=CARD2, outline=fg if t < ti + 1.0 else BORDA, width=2)
                d.ellipse([x + 60, yy + 46, x + 92, yy + 78], fill=fg); d.text((x + 120, yy + 36), lab, font=fonte(44, "Bold"), fill=BRANCO)
                f = fonte(30, "Bold"); w = d.textlength(tag, font=f)
                d.rounded_rectangle([x + LW - 70 - w - 40, yy + 34, x + LW - 70, yy + 90], radius=16, fill=bg); d.text((x + LW - 70 - w - 20, yy + 44), tag, font=f, fill=fg)
            if t >= tw(2, "europa") - 0.3: link(d, x + 34, y + 560, "dentro da União Europeia →", tam=28)
    elif seg == 3:
        t0 = INI[3] - 0.1; tm = tw(3, "multa"); tf = tw(3, "faturamento")
        r = cartao(im, t, t0, X0, y0, LW, 190)
        if r:
            d, x, y = r; icone(d, x + 30, y + 34, "laranja", "€", 70); rotulo(d, x + 124, y + 40, "multa máxima")
            d.text((x + 124, y + 84), "Quem desrespeitar paga caro", font=fonte(42, "Bold"), fill=BRANCO)
        r = cartao(im, t, tm - 0.3, X0, y0 + 220, LW, 330)
        if r:
            d, x, y = r; icone(d, x + 30, y + 30, "rosa", "€"); rotulo(d, x + 108, y + 46, "até")
            v = int(round(35 * ease(ate(t, tm + 0.7, 1.0)))); selo(d, x + 30, y + 118, f"€ {v} milhões", tam=96)
            barra(im, x + 30, y + 280, LW - 60, ate(t, tm + 0.7, 1.0), de=LARANJA_I, ate=ROSA, h=14)
            foco = (W / 2, y + 180, 1.08, tm + 0.6, tf - 1.3)
        r = cartao(im, t, tf - 1.3, X0, y0 + 580, LW, 330)
        if r:
            d, x, y = r; icone(d, x + 30, y + 30, "roxo", "%"); rotulo(d, x + 108, y + 46, "ou")
            v = int(round(7 * ease(ate(t, tf - 1.2, 0.8)))); w = selo(d, x + 30, y + 118, f"{v}%", tam=96)
            d.text((x + 70 + w, y + 140), "do faturamento", font=fonte(40, "Bold"), fill=BRANCO); d.text((x + 70 + w, y + 190), "mundial da empresa", font=fonte(40, "Bold"), fill=BRANCO)
            barra(im, x + 30, y + 280, LW - 60, 0.07 * 6 * ate(t, tf - 1.2, 0.8), de=ROXO, ate=LILAS, h=14)
    elif seg == 4:
        t0 = INI[4] - 0.1
        if t0 <= t <= t0 + 0.12: im.alpha_composite(Image.new("RGBA", (W, H), AMBAR + (int(110 * (1 - (t - t0) / 0.12)),)))
        r = cartao(im, t, t0, X0, y0, LW, 940)
        if r:
            d, x, y = r; titulo_secao(d, x + 34, y + 34, "Presta atenção", cor=AMBAR, tam=56)
            d.text((x + 58, y + 120), "a Comissão Europeia cobrou as gigantes", font=fonte(28, "Medium"), fill=TXT2)
            for i, (pal, nome, cor) in enumerate([("google", "Google", "azul"), ("apple", "Apple", "roxo"), ("meta", "Meta", "ciano")]):
                ti = tw(4, pal) - 0.15; q = entra(t, ti, 0.22)
                if q <= 0: continue
                yy = y + 190 + i * 118 + int(16 * (1 - q))
                d.rounded_rectangle([x + 30, yy, x + LW - 30, yy + 100], radius=20, fill=CARD2, outline=BORDA, width=2)
                icone(d, x + 54, yy + 20, cor, nome[0]); d.text((x + 136, yy + 26), nome, font=fonte(40, "Bold"), fill=BRANCO)
                f = fonte(28, "Bold"); tg = "cobrada"; w = d.textlength(tg, font=f)
                d.rounded_rectangle([x + LW - 70 - w - 40, yy + 24, x + LW - 70, yy + 76], radius=14, fill=(64, 50, 16)); d.text((x + LW - 70 - w - 20, yy + 32), tg, font=f, fill=AMBAR)
            q = entra(t, tw(4, "explicar") - 0.2, 0.25)
            if q > 0:
                yy = y + 560 + int(20 * (1 - q))
                d.rounded_rectangle([x + 30, yy, x + LW - 30, yy + 330], radius=24, fill=ROSA_BG, outline=ROSA, width=3)
                d.text((x + 64, yy + 34), "TEM QUE EXPLICAR", font=fonte(34, "ExtraBold"), fill=ROSA)
                d.text((x + 64, yy + 100), "Como vão tirar esses apps", font=fonte(44, "Bold"), fill=BRANCO)
                if t >= tw(4, "lojas") - 0.2: d.text((x + 64, yy + 166), "✓ das lojas de apps", font=fonte(40, "Bold"), fill=BRANCO)
                if t >= tw(4, "busca") - 0.2: d.text((x + 64, yy + 230), "✓ da busca", font=fonte(40, "Bold"), fill=BRANCO)
                foco = (W / 2, yy + 160, 1.06, tw(4, "lojas") - 0.3, FIM[4])
    else:
        t0 = INI[5] - 0.1
        r = cartao(im, t, t0, X0, y0, LW, 760)
        if r:
            d, x, y = r; icone(d, x + 30, y + 30, "azul", "?"); rotulo(d, x + 108, y + 46, "enquete do dia")
            for i, s in enumerate(["O Brasil deveria", "proibir também?"]): d.text((x + 30, y + 120 + i * 66), s, font=fonte(54, "ExtraBold"), fill=BRANCO)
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
        ts = [0.0, 8.6, tw(1, "proibidos") + 0.6, FIM[1] - 0.5, tw(2, "usa") + 0.6, tw(3, "faturamento") + 0.8, tw(4, "meta") + 0.4, tw(4, "busca") + 0.4, tw(5, "não") + 0.2]
        sb = Image.new("RGB", (360 * 3 + 40, 640 * 3 + 40), (0, 0, 0))
        for i, tt in enumerate(ts): sb.paste(quadro(tt).resize((360, 640)), (10 + (i % 3) * 370, 10 + (i // 3) * 650))
        sb.save(f"{AQUI}/storyboard_painel.jpg", quality=88); print("ok storyboard"); sys.exit(0)
    if MODO == "capa":
        quadro(8.8).save(f"{AQUI}/capa_painel.jpg", quality=92); print("ok capa"); sys.exit(0)
    saida = f"{AQUI}/final_painel.mp4"
    pops = [INI[k] for k in range(1, V.nseg)] + [tw(5, "comenta")]
    a = V.audio(cortes=[INI[k] for k in range(1, V.nseg)], pops=pops, clima="curioso")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", a, "-vf", "noise=alls=2:allf=t+u", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for f in range(int(V.dur * FPS)): ff.stdin.write(quadro(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("ok", saida, round(V.dur, 1), "s")
