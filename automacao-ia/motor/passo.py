"""Motor 2D do modelo "Passo a passo de tela" (automacao-ia/MODELO_EDICAO_PASSO_A_PASSO.md, regra 22).
Fundo preto com piso em grade e bokeh, cartão central (escuro ou papel), selo do passo com contagem regressiva,
legenda de 2–3 palavras com palavra-chave em itálico serifado e brilho, @ do perfil e selo de IA.
Uso num compor.py: from passo import *; P = Passo(V, chaves={seg: [palavras]}); quadro(t) chama P.base(t), P.cartao(...), P.legenda(...)."""
import os, sys, math, random
AQUI_M = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI_M, "..", "..", "empreendedorismo", "motor"))
from video import *  # Video, chip_fonte, entra, W, H, fonte, ease, cores...
from PIL import ImageFilter

SERIF = os.path.join(AQUI_M, "fontes", "InstrumentSerif-Italic.ttf")
MAO = os.path.join(AQUI_M, "fontes", "Caveat-SemiBold.ttf")
_fc = {}
def serif(t):
    if ("s", t) not in _fc: _fc[("s", t)] = ImageFont.truetype(SERIF, t)
    return _fc[("s", t)]
def mao(t):
    if ("m", t) not in _fc: _fc[("m", t)] = ImageFont.truetype(MAO, t)
    return _fc[("m", t)]

PRETO = (6, 7, 9); ESCURO = (22, 24, 29); ESCURO2 = (34, 37, 44); LINHA = (52, 56, 66)
PAPEL2 = (236, 232, 222); PONTO = (205, 200, 190); TINTA2 = (110, 108, 104)
AZUL_N = (120, 180, 255); VERDE_W = (37, 211, 102); LARANJA = (234, 110, 70)
CW, CH = 840, 760; CX0, CY0 = (W - CW) // 2, 430  # cartão central


def _fundo_fixo():
    im = Image.new("RGB", (W, H), PRETO); d = ImageDraw.Draw(im)
    for y in range(H):  # leve clarão no centro
        k = max(0, 1 - abs(y - 800) / 900); d.line([(0, y), (W, y)], fill=tuple(int(c + 10 * k) for c in PRETO))
    hz, vx = 1180, W // 2  # piso em perspectiva
    for i in range(-14, 15):
        d.line([(vx, hz), (vx + i * 260, H + 200)], fill=(30, 32, 38), width=2)
    for k in range(1, 12):
        y = hz + (H - hz) * (k / 11) ** 1.8
        d.line([(0, y), (W, y)], fill=(30, 32, 38), width=2)
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    for y in range(hz, H): dm.line([(0, y), (W, y)], fill=int(255 * min(1, (y - hz) / 300)))
    base = Image.new("RGB", (W, H), PRETO); d2 = ImageDraw.Draw(base)
    for y in range(H):
        k = max(0, 1 - abs(y - 800) / 900); d2.line([(0, y), (W, y)], fill=tuple(int(c + 10 * k) for c in PRETO))
    base.paste(im, (0, 0), m)
    return base


def _sprite(r, cor=(150, 160, 180), a=70):
    s = Image.new("RGBA", (r * 4, r * 4), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.ellipse([r, r, 3 * r, 3 * r], fill=cor + (a,))
    return s.filter(ImageFilter.GaussianBlur(r * 0.45))


class Passo:
    def __init__(self, V, chaves=None, perfil="@geffersonballes"):
        self.V, self.chaves, self.perfil = V, chaves or {}, perfil
        self.fundo = _fundo_fixo().convert("RGBA")
        rnd = random.Random(7)
        self.bok = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(-6, 6), rnd.uniform(-10, -3),
                     _sprite(rnd.choice([10, 16, 24, 34]), a=rnd.choice([40, 60, 85]))) for _ in range(18)]
        self.blocos = self._blocos()

    # ---------- fundo ----------
    def base(self, t):
        im = self.fundo.copy()
        for x, y, vx, vy, sp in self.bok:
            px = int((x + vx * t) % (W + 200)) - 100; py = int((y + vy * t) % (H + 200)) - 100
            im.alpha_composite(sp, (px - sp.width // 2, py - sp.height // 2)) if 0 <= px - sp.width // 2 and px + sp.width // 2 < W and 0 <= py - sp.height // 2 and py + sp.height // 2 < H else None
        return im

    # ---------- cartão ----------
    def novo_cartao(self, claro=False):
        c = Image.new("RGBA", (CW, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        if claro:
            d.rounded_rectangle([0, 0, CW - 1, CH - 1], radius=34, fill=PAPEL)
            for x in range(40, CW - 20, 34):
                for y in range(40, CH - 20, 34): d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=PONTO)
            d.rounded_rectangle([0, 0, CW - 1, CH - 1], radius=34, outline=(255, 255, 255), width=3)
        else:
            d.rounded_rectangle([0, 0, CW - 1, CH - 1], radius=34, fill=ESCURO, outline=LINHA, width=3)
            for i, cor in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
                d.ellipse([28 + i * 30, 26, 46 + i * 30, 44], fill=cor)
        return c, d

    def colar_cartao(self, im, c, t, t0, t1):
        """Entra com zoom e fade em t0; sai rápido antes de t1."""
        q = entra(t, t0, 0.35); sai = 1 - max(0, min(1, (t - (t1 - 0.18)) / 0.18))
        a = q * sai
        if a <= 0: return
        esc = 0.93 + 0.07 * q
        cc = c.resize((int(CW * esc), int(CH * esc)), Image.LANCZOS) if esc < 0.999 else c
        if a < 1:
            al = cc.getchannel("A").point(lambda v: int(v * a)); cc.putalpha(al)
        sh = Image.new("RGBA", (cc.width + 120, cc.height + 120), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([60, 70, cc.width + 60, cc.height + 70], radius=40, fill=(0, 0, 0, int(150 * a)))
        sh = sh.filter(ImageFilter.GaussianBlur(28))
        x = (W - cc.width) // 2; y = CY0 + (CH - cc.height) // 2 + int(30 * (1 - q))
        im.alpha_composite(sh, (x - 60, y - 60)); im.alpha_composite(cc, (x, y))

    # ---------- selo do passo ----------
    def selo(self, im, t, txt, t0):
        d = ImageDraw.Draw(im); q = entra(t, t0, 0.3)
        if q <= 0: return
        f = fonte(34, "Bold"); rest = max(0, int(self.V.dur - t))
        larg = d.textlength(txt, font=f) + 110; x0 = (W - larg) / 2; y = 340 + int(14 * (1 - q))
        d.rounded_rectangle([x0, y, x0 + larg, y + 64], radius=32, fill=(24, 26, 31), outline=(48, 52, 60), width=2)
        cx, cy = x0 + 40, y + 32
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], outline=(70, 74, 84), width=4)
        frac = (self.V.dur - t) / self.V.dur
        d.arc([cx - 22, cy - 22, cx + 22, cy + 22], -90, -90 + 360 * frac, fill=LARANJA, width=4)
        texto_centro(d, cy - 13, str(rest), fonte(22, "Bold"), BRANCO, x=cx)
        d.text((x0 + 78, y + 13), txt, font=f, fill=BRANCO)

    def topo(self, im):
        d = ImageDraw.Draw(im)
        texto_centro(d, 150, "AUTOMAÇÃO PEÇA POR PEÇA", fonte(30, "ExtraBold"), CINZA)
        f = fonte(24, "SemiBold"); s = "Conteúdo gerado com IA"; w = d.textlength(s, font=f)
        d.rounded_rectangle([W - w - 90, 210, W - 50, 254], radius=22, fill=(24, 26, 31), outline=(48, 52, 60), width=2)
        d.text((W - w - 70, 219), s, font=f, fill=CINZA)

    def perfil_tag(self, im, y=1410):
        d = ImageDraw.Draw(im); x = W // 2 - 150
        d.rounded_rectangle([x, y, x + 46, y + 46], radius=13, outline=BRANCO, width=4)
        d.ellipse([x + 12, y + 12, x + 34, y + 34], outline=BRANCO, width=4); d.ellipse([x + 33, y + 7, x + 39, y + 13], fill=BRANCO)
        d.text((x + 62, y + 9), self.perfil.upper(), font=fonte(26, "ExtraBold"), fill=BRANCO)

    # ---------- legenda ----------
    def _blocos(self):
        out, cur = [], []
        for p in self.V.pal:
            cur.append(p)
            if len(cur) == 3 or p["w"].endswith((".", "?", "!", ",", ":")):
                out.append(cur); cur = []
        if cur: out.append(cur)
        return out

    def legenda(self, im, t, y=1300):
        bloco = None
        for b in self.blocos:
            if b[0]["s"] - 0.05 <= t <= b[-1]["e"] + 0.2: bloco = b
        if not bloco: return
        seg = self.V.seg(bloco[0]["s"] + 0.01); ch = self.chaves.get(seg, [])
        d = ImageDraw.Draw(im); fs, fi = fonte(62, "SemiBold"), serif(84)
        partes = []
        for p in bloco:
            w = p["w"].rstrip(".,:;?!") if p is bloco[-1] else p["w"].rstrip(",:;")
            kw = norm(p["w"]) in ch
            partes.append((w, kw, p["s"]))
        larg = sum(d.textlength(w, font=fi if kw else fs) for w, kw, _ in partes) + 20 * (len(partes) - 1)
        x = (W - larg) / 2
        for w, kw, s0 in partes:
            q = entra(t, s0 - 0.04, 0.18)
            if q <= 0: x += d.textlength(w, font=fi if kw else fs) + 20; continue
            if kw:
                g = Image.new("RGBA", (int(d.textlength(w, font=fi)) + 80, 140), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
                dg.text((40, 20), w, font=fi, fill=AZUL_N + (int(200 * q),)); g = g.filter(ImageFilter.GaussianBlur(10))
                im.alpha_composite(g, (int(x) - 40, y - 32))
                d.text((x, y - 12 + int(10 * (1 - q))), w, font=fi, fill=(235, 242, 255))
                x += d.textlength(w, font=fi) + 20
            else:
                cor = tuple(int(c * q) for c in BRANCO)
                d.text((x, y + int(10 * (1 - q))), w, font=fs, fill=cor); x += d.textlength(w, font=fs) + 20


# ---------- peças de interface (desenhadas dentro do cartão) ----------
def cursor(d, x, y, esc=1.0):
    p = [(0, 0), (0, 42), (11, 32), (19, 50), (27, 46), (19, 29), (33, 29)]
    d.polygon([(x + a * esc, y + b * esc) for a, b in p], fill=(255, 255, 255), outline=(0, 0, 0))

def chave_onoff(d, x, y, on, q=1.0):
    p = q if on else 0
    cor = tuple(int(a + (b - a) * p) for a, b in zip((90, 94, 104), VERDE_W))
    d.rounded_rectangle([x, y, x + 76, y + 42], radius=21, fill=cor)
    cx = x + 21 + 34 * p; d.ellipse([cx - 16, y + 5, cx + 16, y + 37], fill=(255, 255, 255))

def contador(d, x, y, n, tot, cor=CINZA, f=None):
    d.text((x, y), f"{n}/{tot}", font=f or fonte(40, "Bold"), fill=cor)

def nota_mao(d, cx, y, txt, q, cor=(200, 60, 40), tam=58):
    if q <= 0: return
    f = mao(tam); w = d.textlength(txt, font=f)
    d.text((cx - w / 2, y), txt, font=f, fill=TINTA)
    if q > 0.3:
        k = min(1, (q - 0.3) / 0.7); d.line([(cx - w / 2, y + tam + 6), (cx - w / 2 + w * k, y + tam + 2)], fill=cor, width=5)

def balao(d, x, y, txt, f, larg_max=560, cor=(32, 82, 62), cor_t=BRANCO, dir=True):
    linhas, cur = [], ""
    for w in txt.split():
        if d.textlength((cur + " " + w).strip(), font=f) > larg_max - 40: linhas.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    linhas.append(cur); lh = f.size + 10
    larg = max(d.textlength(l, font=f) for l in linhas) + 44; alt = lh * len(linhas) + 28
    x0 = x - larg if dir else x
    d.rounded_rectangle([x0, y, x0 + larg, y + alt], radius=22, fill=cor)
    for i, l in enumerate(linhas): d.text((x0 + 22, y + 14 + i * lh), l, font=f, fill=cor_t)
    return alt


# ---------- câmera dinâmica (zoom de ênfase; pedido do dono 05/12) ----------
def suave(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

def envelope(t, t0, t1, rampa=0.35):
    """0→1 em t0..t0+rampa, segura, 1→0 em t1-rampa..t1."""
    if t <= t0 or t >= t1: return 0.0
    return min(suave((t - t0) / rampa), suave((t1 - t) / rampa))

def camera(im, z, fx, fy):
    """Zoom no quadro inteiro, centrado em (fx, fy) do quadro 1080x1920, sem sair da borda."""
    if z <= 1.001: return im
    w, h = im.size; cw, ch = w / z, h / z
    x0 = min(max(fx - cw / 2, 0), w - cw); y0 = min(max(fy - ch / 2, 0), h - ch)
    return im.resize((w, h), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
