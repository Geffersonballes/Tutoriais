"""Automação 04 — Muse, a IA da Meta (cartões 2D + gravação de tela do dono, dados pessoais desfocados/cortados).
Uso: python3 compor.py [previa|capa|storyboard|teste 2 13]"""
import os, sys, glob, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from passo import *

V = Video(AQUI, subst=[("e-mail", "e-mail")], cauda=1.6)
INI, tw = V.ini, V.tw
FIM = {k: (INI[k + 1] if k + 1 < V.nseg else V.dur + 1) for k in range(V.nseg)}
P = Passo(V, chaves={0: ["faz", "brasil"], 1: ["muse", "executa"], 2: ["nuvem", "aprovação"], 3: ["e-mail", "viagens"],
                     4: ["muse", "código"], 5: ["toda", "manhã"], 6: ["cuidado", "precisa"], 7: ["sim", "não"]})
MODO = sys.argv[1] if len(sys.argv) > 1 else "final"
AZ_MUSE = (40, 110, 255)
TELA = {n: sorted(glob.glob(f"{AQUI}/tela/{n}/*.jpg")) for n in os.listdir(f"{AQUI}/tela")}
_cache = {}
def quadro_tela(nome, frac):
    fs = TELA[nome]; i = min(len(fs) - 1, max(0, int(frac * len(fs))))
    k = (nome, i)
    if k not in _cache:
        if len(_cache) > 400: _cache.clear()
        _cache[k] = Image.open(fs[i]).convert("RGB")
    return _cache[k]

ULTIMO = {"clipe": None, "frac": 0.0, "dur": 1.0}
def montagem(t, t0, t1, nomes):
    """Toca os trechos em sequência, cada um com tempo proporcional ao seu tamanho (guarda qual trecho está na tela)."""
    tot = sum(len(TELA[n]) for n in nomes); fr = max(0, min(0.999, (t - t0) / max(0.1, t1 - t0))); p = fr * tot
    for n in nomes:
        if p < len(TELA[n]):
            ULTIMO.update(clipe=n, frac=p / len(TELA[n]), dur=(t1 - t0) * len(TELA[n]) / tot)
            return quadro_tela(n, p / len(TELA[n]))
        p -= len(TELA[n])
    ULTIMO.update(clipe=nomes[-1], frac=0.99, dur=1.0); return quadro_tela(nomes[-1], 0.99)

# foco de cada trecho da gravação (x, y na tela 480x1040) e zoom
FOCO = {"b_email": (240, 230, 1.6), "c_codigo": (240, 455, 2.0), "d_comece": (240, 380, 1.9), "f_nome": (240, 560, 1.9),
        "g_apps": (240, 760, 1.9), "h_gmailok": (240, 330, 1.7), "i_meudia": (300, 650, 1.8), "j_resumo": (300, 420, 1.8),
        "k_ideias": (240, 420, 1.6), "e_config": (240, 520, 1.3)}
def zoom_tela(im):
    """Durante o trecho, aproxima no ponto que importa e volta antes de trocar de tela."""
    n = ULTIMO["clipe"]
    if n not in FOCO: return im
    fx, fy, z = FOCO[n]; dur = max(0.6, ULTIMO["dur"]); tt = ULTIMO["frac"] * dur
    e = envelope(tt, 0.25 * dur, dur - 0.1, rampa=min(0.45, dur / 3))
    return camera(im, 1 + (z - 1) * e, 300 + fx, 260 + fy)

# ênfase nos cartões: (segmento, palavra, duração, x, y, zoom)
ENFASE = [(1, "executa", 1.6, 760, 760, 1.18), (2, "aprovação", 1.4, 650, 1010, 1.22), (3, "viagens", 1.2, 540, 900, 1.08),
          (6, "libere", 1.6, 540, 960, 1.15), (7, "sim", 2.2, 540, 820, 1.15)]
def zoom_cartao(im, t, seg):
    for s, p, d, x, y, z in ENFASE:
        if s == seg:
            t0 = tw(s, p) - 0.15; e = envelope(t, t0, t0 + d, rampa=0.3)
            if e > 0: return camera(im, 1 + (z - 1) * e, x, y)
    return im

def celular(im, tela, t, t0):
    q = entra(t, t0, 0.35); x, y = 300, 260 + int(30 * (1 - q))
    d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", (600, 1160), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([40, 50, 560, 1120], radius=70, fill=(0, 0, 0, 170))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(25)), (x - 60, y - 40))
    d.rounded_rectangle([x - 16, y - 16, x + 496, y + 1056], radius=64, fill=(30, 32, 38), outline=(80, 84, 94), width=3)
    m = Image.new("L", (480, 1040), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 479, 1039], radius=50, fill=255)
    im.paste(tela, (x, y), m)

def titulo_topo(im, l1, l2=None, cor2=None):
    d = ImageDraw.Draw(im)
    texto_centro(d, 92, l1, fonte(50, "Black"), BRANCO)
    if l2: texto_centro(d, 152, l2, fonte(50, "Black"), cor2 or (120, 170, 255))
    f = fonte(22, "SemiBold"); s = "Conteúdo gerado com IA"; w = d.textlength(s, font=f)
    d.rounded_rectangle([W - w - 80, 30, W - 40, 68], radius=19, fill=(24, 26, 31), outline=(48, 52, 60), width=2); d.text((W - w - 60, 37), s, font=f, fill=CINZA)

def ap(t, t0, d=0.3): return max(0.0, min(1.0, entra(t, t0, d)))

def pilula(d, x, y, txt, cor, f=None, cor_t=BRANCO):
    f = f or fonte(30, "Bold"); w = d.textlength(txt, font=f)
    d.rounded_rectangle([x, y, x + w + 40, y + 54], radius=27, fill=cor); d.text((x + 20, y + 10), txt, font=f, fill=cor_t)
    return w + 40


# ---------- cartões ----------
def c_agente(t):
    c, d = P.novo_cartao(claro=True)
    texto_centro(d, 50, "Chatbot × Agente", fonte(46, "Bold"), TINTA, x=CW // 2)
    d.rounded_rectangle([40, 140, CW // 2 - 20, 560], radius=24, fill=(255, 255, 255), outline=(220, 214, 200), width=3)
    texto_centro(d, 165, "Chatbot", fonte(38, "Bold"), TINTA2, x=CW // 4 + 10)
    balao(d, 70, 240, "Para reservar, acesse o site...", fonte(28, "Medium"), larg_max=320, cor=(235, 235, 235), cor_t=TINTA, dir=False)
    texto_centro(d, 470, "só responde", fonte(32, "SemiBold"), TINTA2, x=CW // 4 + 10)
    q = ap(t, tw(1, "agente") - 0.1, 0.3)
    if q > 0:
        x0 = CW // 2 + 20
        d.rounded_rectangle([x0, 140, CW - 40, 560], radius=24, fill=(232, 240, 255), outline=AZ_MUSE, width=4)
        texto_centro(d, 165, "Agente", fonte(38, "Bold"), AZ_MUSE, x=(x0 + CW - 40) // 2)
        for i, s in enumerate(["e-mail respondido", "horário marcado", "reserva feita"]):
            qq = ap(t, tw(1, "executa") + i * 0.25, 0.2)
            if qq > 0: d.text((x0 + 30, 250 + i * 64), "✓ " + s, font=fonte(30, "SemiBold"), fill=(30, 140, 80))
        if t >= tw(1, "executa"): texto_centro(d, 470, "executa", fonte(36, "Black"), AZ_MUSE, x=(x0 + CW - 40) // 2)
    return c

def c_nuvem(t):
    c, d = P.novo_cartao(claro=False)
    d.text((40, 70), "Como funciona", font=fonte(40, "Bold"), fill=BRANCO)
    cx = CW // 2
    for dx, r in [(-120, 90), (0, 130), (120, 90)]: d.ellipse([cx + dx - r, 250 - r * 0.7, cx + dx + r, 250 + r * 0.7], fill=(44, 50, 64))
    d.rounded_rectangle([cx - 90, 210, cx + 90, 320], radius=12, fill=(20, 24, 30), outline=AZ_MUSE, width=4)
    texto_centro(d, 240, "Muse", fonte(36, "Black"), (120, 170, 255), x=cx)
    texto_centro(d, 370, "computador próprio na nuvem", fonte(32, "SemiBold"), CINZA, x=cx)
    q = ap(t, tw(2, "fechado") - 0.2, 0.3)
    if q > 0:
        d.rounded_rectangle([60, 440, 220, 640], radius=24, fill=(40, 42, 48), outline=LINHA, width=3)
        texto_centro(d, 520, "app", fonte(30, "Bold"), CINZA2, x=140); texto_centro(d, 560, "fechado", fonte(26, "Bold"), CINZA2, x=140)
        texto_centro(d, 470, "e ele continua trabalhando...", fonte(32, "SemiBold"), BRANCO, x=cx + 110)
    q = ap(t, tw(2, "aprovação") - 0.3, 0.3)
    if q > 0:
        d.rounded_rectangle([280, 540, CW - 50, 620], radius=40, fill=AZ_MUSE)
        texto_centro(d, 557, "Aprovar envio do e-mail?", fonte(30, "Bold"), BRANCO, x=(280 + CW - 50) // 2)
    return c

def c_faz(t):
    c, d = P.novo_cartao(claro=False)
    d.text((40, 70), "O que ele faz", font=fonte(40, "Bold"), fill=BRANCO)
    itens = [("Lê e-mails e prepara respostas", "e-mail", (234, 67, 53)), ("Organiza a agenda", "agenda", (66, 133, 244)),
             ("Manda o resumo do dia", "resumo", (251, 188, 5)), ("Faz compras", "compras", (52, 168, 83)), ("Reserva viagens", "viagens", (160, 90, 230))]
    for i, (s, p, cor) in enumerate(itens):
        q = ap(t, tw(3, p) - 0.15, 0.25)
        if q <= 0: continue
        y = 150 + i * 108 + int(16 * (1 - q))
        d.rounded_rectangle([40, y, CW - 40, y + 88], radius=20, fill=ESCURO2)
        d.ellipse([62, y + 18, 114, y + 70], fill=cor)
        d.text((136, y + 24), s, font=fonte(34, "SemiBold"), fill=BRANCO)
    if t >= tw(3, "viagens"): texto_centro(d, CH - 62, "sempre pedindo a sua aprovação", fonte(30, "SemiBold"), (120, 170, 255), x=CW // 2)
    return c

def c_cuidado(t):
    c, d = P.novo_cartao(claro=True)
    cx = CW // 2
    d.rounded_rectangle([cx - 70, 120, cx + 70, 240], radius=20, fill=TINTA); d.arc([cx - 50, 50, cx + 50, 170], 180, 360, fill=TINTA, width=18)
    texto_centro(d, 160, "!", fonte(60, "Black"), AMBAR, x=cx)
    texto_centro(d, 280, "Libere só o que precisa", fonte(44, "Bold"), TINTA, x=cx)
    for i, (s, on) in enumerate([("E-mail", True), ("Agenda", True), ("Pagamentos", False), ("Saúde", False)]):
        y = 370 + i * 80
        d.text((140, y + 6), s, font=fonte(34, "SemiBold"), fill=TINTA)
        chave_onoff(d, CW - 220, y, on, ap(t, tw(6, "libere") + i * 0.2, 0.25))
    return c

def c_cta(t):
    c, d = P.novo_cartao(claro=False)
    texto_centro(d, 80, "Você deixaria uma IA", fonte(44, "Bold"), BRANCO, x=CW // 2)
    texto_centro(d, 140, "mexer no seu e-mail?", fonte(44, "Bold"), BRANCO, x=CW // 2)
    qs = ap(t, tw(7, "sim") - 0.1, 0.25); qn = ap(t, tw(7, "não") - 0.1, 0.25)
    if qs > 0:
        d.rounded_rectangle([80, 280, CW // 2 - 30, 440], radius=30, fill=(30, 150, 80)); texto_centro(d, 315, "SIM", fonte(90, "Black"), BRANCO, x=(80 + CW // 2 - 30) // 2)
    if qn > 0:
        d.rounded_rectangle([CW // 2 + 30, 280, CW - 80, 440], radius=30, fill=VERM); texto_centro(d, 315, "NÃO", fonte(90, "Black"), BRANCO, x=(CW // 2 + 30 + CW - 80) // 2)
    d.rounded_rectangle([40, 540, CW - 40, 640], radius=50, fill=ESCURO2, outline=LARANJA if qn > 0 else LINHA, width=3)
    d.text((80, 566), "Comenta aqui 👇".replace("👇", ""), font=fonte(38, "Bold"), fill=BRANCO if qn > 0 else CINZA2)
    return c


CARTOES = {1: c_agente, 2: c_nuvem, 3: c_faz, 6: c_cuidado, 7: c_cta}
SELOS = {1: "O que é", 2: "Como funciona", 3: "O que faz", 6: "Um cuidado", 7: "E você?"}
FONTE = "Fonte: Meta (anúncio do Muse, set e dez/2026) · Meio & Mensagem · TechRepublic"
PASSOS4 = [("baixe o app Muse", "baixa"), ("entre com seu e-mail", "entra"), ("confirme o código", "confirma"),
           ("continue com a conta Meta", "continua"), ("escolha o seu nome", "escolhe")]


def quadro(t):
    seg = V.seg(t); im = P.base(t)
    if seg in (0, 4, 5):
        pil = None
        if seg == 0:
            tit = ("A IA DA META QUE FAZ", "AS COISAS POR VOCÊ")
            tela = montagem(t, 0, FIM[0], ["a_splash", "a_splash", "h_gmailok", "k_ideias"]); celular(im, tela, t, -1)
        elif seg == 4:
            tit = ("COMO INSTALAR", None)
            marcos = [INI[4] - 0.15] + [tw(4, p) - 0.1 for _, p in PASSOS4[1:]] + [FIM[4]]
            clipes = [["a_splash"], ["b_email"], ["c_codigo"], ["d_comece"], ["e_config", "f_nome"]]
            k = max(i for i in range(5) if t >= marcos[i]) if t >= marcos[0] else 0
            tela = montagem(t, marcos[k], marcos[k + 1], clipes[k]); celular(im, tela, t, INI[4] - 0.15)
            atual = [i for i, (_, p) in enumerate(PASSOS4) if t >= tw(4, p) - 0.1]
            if atual: i = atual[-1]; pil = (f"{i + 1}/5 · {PASSOS4[i][0]}", AZ_MUSE)
        else:
            tit = ("MEU PRIMEIRO PEDIDO", None)
            tela = montagem(t, INI[5], FIM[5], ["g_apps", "h_gmailok", "i_meudia", "j_resumo"]); celular(im, tela, t, INI[5] - 0.15)
            if t >= tw(5, "pronto") - 0.1: pil = ("✓ resumo do dia configurado", (30, 150, 80))
        im = zoom_tela(im)
        faixa = Image.new("RGBA", (W, 280), (0, 0, 0, 0)); dfx = ImageDraw.Draw(faixa)
        for yy in range(280): dfx.line([(0, yy), (W, yy)], fill=(0, 0, 0, int(200 * (1 - yy / 280) ** 0.8)))
        im.alpha_composite(faixa, (0, 0))
        base = Image.new("RGBA", (W, 330), (0, 0, 0, 0)); dbs = ImageDraw.Draw(base)
        for yy in range(330): dbs.line([(0, yy), (W, yy)], fill=(0, 0, 0, int(210 * min(1, yy / 90))))
        im.alpha_composite(base, (0, 1270))
        titulo_topo(im, *tit)
        if pil:
            d = ImageDraw.Draw(im); f = fonte(32, "Bold"); w = d.textlength(pil[0], font=f)
            pilula(d, (W - w - 40) // 2, 196 if tit[1] is None else 214, pil[0], pil[1], f)
        P.legenda(im, t, y=1330)
        P.perfil_tag(im, y=1440)
    else:
        P.topo(im); P.selo(im, t, SELOS[seg], INI[seg] - 0.15)
        P.colar_cartao(im, CARTOES[seg](t), t, INI[seg] - 0.15, FIM[seg] - 0.15 if seg < V.nseg - 1 else V.dur + 5)
        im = zoom_cartao(im, t, seg)
        P.perfil_tag(im); P.legenda(im, t)
    if seg in (0, 1, 2, 3): chip_fonte(im, FONTE)
    return im.convert("RGB")


if __name__ == "__main__":
    if MODO == "teste":
        for s in sys.argv[2:]: quadro(float(s)).save(f"{AQUI}/teste_{s}.png")
        sys.exit(0)
    if MODO == "storyboard":
        ts = [2.0, FIM[1] - 0.5, FIM[2] - 0.5, FIM[3] - 0.4, INI[4] + 3, FIM[4] - 0.5, FIM[5] - 0.5, FIM[6] - 0.4, V.dur - 0.5]
        sb = Image.new("RGB", (360 * 3 + 40, 640 * 3 + 40), (0, 0, 0))
        for i, tt in enumerate(ts): sb.paste(quadro(tt).resize((360, 640)), (10 + (i % 3) * 370, 10 + (i // 3) * 650))
        sb.save(f"{AQUI}/storyboard.jpg", quality=88); print("ok storyboard"); sys.exit(0)
    if MODO == "capa":
        quadro(1.0).save(f"{AQUI}/capa.jpg", quality=92); print("ok capa"); sys.exit(0)
    saida = f"{AQUI}/previa.mp4" if MODO == "previa" else f"{AQUI}/final.mp4"
    pops = [tw(1, "executa"), tw(2, "aprovação"), tw(3, "e-mail"), tw(3, "agenda"), tw(3, "resumo"), tw(3, "compras"), tw(3, "viagens"),
            tw(5, "pronto"), tw(7, "sim"), tw(7, "não")]
    a = V.audio(cortes=[INI[k] for k in range(1, V.nseg)], pops=pops, clima="curioso")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", a, "-vf", "noise=alls=2:allf=t+u", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for f in range(int(V.dur * FPS)): ff.stdin.write(quadro(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("ok", saida, round(V.dur, 1), "s")
