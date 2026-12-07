"""Identidade visual BALLES (painel "Balles Sale", vídeo do dono 07/12) aplicada ao formato tutorial escuro.
Fundo azul-marinho com piso em grade e bokeh ciano/rosa, cabeçalho com logo B + abas, cartões escuros com ícone
colorido, rótulo em caixa alta espaçada, número grande, selo colorido (rosa = ruim, verde = bom), barras em gradiente
e linha ciano com brilho. Legenda pequena com a palavra-chave em itálico serifado ciano dentro de caixa de seleção.
Uso: from painel import *  (traz passo.py: Video, fonte, serif, entra, camera...)."""
from passo import *
from passo import _sprite
def espacado(s): return " ".join(s.upper())

NAVY0 = (9, 13, 22); NAVY1 = (13, 18, 31); CARD = (19, 25, 41); CARD2 = (24, 31, 50); BORDA = (38, 47, 72)
TXT2 = (150, 160, 182); TXT3 = (98, 108, 132)
CIANO = (56, 214, 232); ROSA = (255, 77, 128); ROSA_BG = (70, 24, 44); VERDE = (60, 230, 140); VERDE_BG = (16, 60, 44)
ROXO = (124, 92, 255); LILAS = (170, 120, 255); LARANJA_I = (255, 140, 70); AMBAR = (255, 196, 60); AZUL_I = (90, 130, 255)
ICONE = {"rosa": (ROSA, (58, 22, 42)), "azul": (AZUL_I, (26, 34, 70)), "ciano": (CIANO, (12, 52, 60)),
         "laranja": (LARANJA_I, (64, 34, 22)), "roxo": (LILAS, (44, 30, 72)), "verde": (VERDE, (14, 56, 40)), "ambar": (AMBAR, (64, 50, 16))}

def _fundo_painel():
    im = Image.new("RGB", (W, H), NAVY0); d = ImageDraw.Draw(im)
    for y in range(H):
        k = max(0, 1 - abs(y - 760) / 1000); d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(NAVY0, NAVY1)))
    hz, vx = 1260, W // 2; g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
    for i in range(-14, 15): dg.line([(vx, hz), (vx + i * 260, H + 200)], fill=(40, 60, 100, 90), width=2)
    for k in range(1, 12):
        y = hz + (H - hz) * (k / 11) ** 1.8; dg.line([(0, y), (W, y)], fill=(40, 60, 100, 90), width=2)
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    for y in range(hz, H): dm.line([(0, y), (W, y)], fill=int(255 * min(1, (y - hz) / 320)))
    g.putalpha(Image.composite(g.getchannel("A"), Image.new("L", (W, H), 0), m))
    im = im.convert("RGBA"); im.alpha_composite(g); return im

class Painel:
    def __init__(self, V, chaves=None, marca=("BALLES", "IA"), sub="NOTÍCIAS DE IA", data="07/12", perfil="@geffersonballes"):
        self.V, self.chaves, self.marca, self.sub, self.data, self.perfil = V, chaves or {}, marca, sub, data, perfil
        self.fundo = _fundo_painel(); rnd = random.Random(11)
        self.bok = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(-6, 6), rnd.uniform(-10, -3),
                     _sprite(rnd.choice([10, 16, 24, 34]), cor=rnd.choice([CIANO, ROSA, LILAS]), a=rnd.choice([30, 45, 60]))) for _ in range(16)]
        self.P = Passo(V, chaves=chaves)  # reaproveita os blocos de legenda

    def base(self, t):
        im = self.fundo.copy()
        for x, y, vx, vy, sp in self.bok:
            px = int((x + vx * t) % (W + 200)) - 100; py = int((y + vy * t) % (H + 200)) - 100
            if 0 <= px - sp.width // 2 and px + sp.width // 2 < W and 0 <= py - sp.height // 2 and py + sp.height // 2 < H:
                im.alpha_composite(sp, (px - sp.width // 2, py - sp.height // 2))
        return im

    def cabecalho(self, im, t, abas, ativa):
        d = ImageDraw.Draw(im); x, y = 56, 70
        # logo B
        g = Image.new("RGBA", (84, 84), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
        for i in range(84): dg.line([(0, i), (84, i)], fill=tuple(int(a + (b - a) * i / 84) for a, b in zip((40, 90, 200), (90, 50, 190))) + (255,))
        mk = Image.new("L", (84, 84), 0); ImageDraw.Draw(mk).ellipse([0, 0, 83, 83], fill=255); g.putalpha(mk)
        dg = ImageDraw.Draw(g); fb = fonte(48, "Black"); wb = dg.textlength("B", font=fb); dg.text((42 - wb / 2, 10), "B", font=fb, fill=BRANCO)
        im.alpha_composite(g, (x, y))
        f1 = fonte(52, "Bold"); d.text((x + 104, y - 2), self.marca[0], font=f1, fill=BRANCO)
        w1 = d.textlength(self.marca[0] + " ", font=f1); d.text((x + 104 + w1, y - 2), self.marca[1], font=fonte(52, "Medium"), fill=CIANO)
        d.text((x + 106, y + 58), espacado(self.sub), font=fonte(20, "SemiBold"), fill=TXT2)
        # selo IA à direita
        s = "Conteúdo gerado com IA"; f = fonte(22, "SemiBold"); w = d.textlength(s, font=f)
        d.rounded_rectangle([W - 56 - w - 36, y + 14, W - 56, y + 64], radius=14, fill=CARD, outline=BORDA, width=2)
        d.text((W - 56 - w - 18, y + 25), s, font=f, fill=TXT2)
        # status
        cy = y + 118; on = int(t * 2) % 2 == 0
        d.ellipse([x + 4, cy - 8, x + 20, cy + 8], fill=CIANO if on else (30, 120, 130))
        d.text((x + 34, cy - 15), f"Atualizado em {self.data} · {self.perfil}", font=fonte(24, "Medium"), fill=TXT2)
        # abas
        xx, yy = x, y + 158; f = fonte(26, "SemiBold")
        for i, a in enumerate(abas):
            w = d.textlength(a, font=f) + 44; at = i == ativa
            d.rounded_rectangle([xx, yy, xx + w, yy + 54], radius=27, fill=(30, 44, 74) if at else CARD, outline=CIANO if at else BORDA, width=2)
            d.text((xx + 22, yy + 12), a, font=f, fill=BRANCO if at else TXT2); xx += w + 14
        return y + 240  # topo útil

    def legenda(self, im, t, y=1400):
        bloco = None
        for b in self.P.blocos:
            if b[0]["s"] - 0.05 <= t <= b[-1]["e"] + 0.2: bloco = b
        if not bloco: return
        seg = self.V.seg(bloco[0]["s"] + 0.01); ch = self.chaves.get(seg, [])
        d = ImageDraw.Draw(im); fs, fi = fonte(54, "SemiBold"), serif(70)
        partes = [((p["w"].rstrip(".,:;?!") if p is bloco[-1] else p["w"].rstrip(",:;")), norm(p["w"]) in ch, p["s"]) for p in bloco]
        larg = sum(d.textlength(w, font=fi if kw else fs) for w, kw, _ in partes) + 18 * (len(partes) - 1)
        if larg > W - 80:
            fs, fi = fonte(int(54 * (W - 80) / larg), "SemiBold"), serif(int(70 * (W - 80) / larg))
            larg = sum(d.textlength(w, font=fi if kw else fs) for w, kw, _ in partes) + 18 * (len(partes) - 1)
        x = (W - larg) / 2
        for w, kw, s0 in partes:
            q = entra(t, s0 - 0.04, 0.16); f = fi if kw else fs; ww = d.textlength(w, font=f)
            if q > 0:
                if kw:
                    g = Image.new("RGBA", (int(ww) + 80, 130), (0, 0, 0, 0)); ImageDraw.Draw(g).text((40, 20), w, font=fi, fill=CIANO + (int(160 * q),))
                    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)), (int(x) - 40, y - 26))
                    d.rectangle([x - 8, y - 4, x + ww + 8, y + 80], fill=(12, 44, 58), outline=CIANO, width=2)
                    for cx, cy in [(x - 8, y - 4), (x + ww + 8, y - 4), (x - 8, y + 80), (x + ww + 8, y + 80)]: d.rectangle([cx - 5, cy - 5, cx + 5, cy + 5], fill=BRANCO)
                    d.text((x, y - 6 + int(8 * (1 - q))), w, font=fi, fill=(225, 250, 255))
                else:
                    d.text((x, y + 6 + int(8 * (1 - q))), w, font=fs, fill=tuple(int(c * q) for c in BRANCO))
            x += ww + 18


# ---------- peças do painel ----------
def cartao(im, t, t0, x, y, w, h, dy=26):
    """Cartão escuro com entrada (sobe + aparece). Devolve (ImageDraw, x, y) já deslocado, ou None se ainda não entrou."""
    q = entra(t, t0, 0.3)
    if q <= 0: return None
    y = y + int(dy * (1 - q))
    sh = Image.new("RGBA", (w + 120, h + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([60, 74, w + 60, h + 74], radius=34, fill=(0, 0, 0, int(150 * q)))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)), (x - 60, y - 60))
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
    dc.rounded_rectangle([0, 0, w - 1, h - 1], radius=30, fill=CARD + (int(255 * q),), outline=BORDA + (int(255 * q),), width=2)
    im.alpha_composite(c, (x, y))
    return ImageDraw.Draw(im), x, y

def icone(d, x, y, cor="rosa", simb="$", tam=60):
    fg, bg = ICONE[cor]
    d.rounded_rectangle([x, y, x + tam, y + tam], radius=16, fill=bg, outline=tuple(int(c * 0.55) for c in fg), width=2)
    f = fonte(int(tam * 0.5), "Bold"); w = d.textlength(simb, font=f); d.text((x + tam / 2 - w / 2, y + tam * 0.2), simb, font=f, fill=fg)

def rotulo(d, x, y, txt, cor=(205, 212, 228)):
    d.text((x, y), espacado(txt), font=fonte(24, "Bold"), fill=cor)

def selo(d, x, y, txt, bom=False, tam=64):
    f = fonte(tam, "ExtraBold"); w = d.textlength(txt, font=f)
    fg, bg = (VERDE, VERDE_BG) if bom else (ROSA, ROSA_BG)
    d.rounded_rectangle([x, y, x + w + 36, y + tam + 26], radius=18, fill=bg)
    d.text((x + 18, y + 8), txt, font=f, fill=fg); return w + 36

def barra(im, x, y, w, frac, de=ROSA, ate=(255, 60, 90), h=12):
    d = ImageDraw.Draw(im); d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=(34, 42, 64))
    fw = int(w * max(0, min(1, frac)))
    if fw < h: return
    g = Image.new("RGBA", (fw, h), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
    for i in range(fw): dg.line([(i, 0), (i, h)], fill=tuple(int(a + (b - a) * i / max(1, fw)) for a, b in zip(de, ate)) + (255,))
    m = Image.new("L", (fw, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, fw - 1, h - 1], radius=h // 2, fill=255); g.putalpha(m)
    im.alpha_composite(g, (x, y))
    d.ellipse([x + fw - h, y - 4, x + fw + 4, y + h + 4], fill=ate)

def linha_ciano(im, x, y, w, h, pontos, prog):
    """Linha ciano com brilho e área sombreada; pontos em 0..1 (subida); prog 0..1 desenha da esquerda."""
    n = len(pontos); pts = [(x + w * i / (n - 1), y + h - h * p) for i, p in enumerate(pontos)]
    k = max(1, int((n - 1) * prog)); vis = pts[:k + 1]
    if len(vis) < 2: return
    a = Image.new("RGBA", (W, H), (0, 0, 0, 0)); da = ImageDraw.Draw(a)
    da.polygon(vis + [(vis[-1][0], y + h), (vis[0][0], y + h)], fill=CIANO + (40,))
    im.alpha_composite(a)
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(gl).line(vis, fill=CIANO + (200,), width=12)
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.line(vis, fill=CIANO, width=5)
    ex, ey = vis[-1]; d.ellipse([ex - 12, ey - 12, ex + 12, ey + 12], fill=CIANO); d.ellipse([ex - 22, ey - 22, ex + 22, ey + 22], outline=CIANO + (90,), width=3)

def titulo_secao(d, x, y, txt, cor=AZUL_I, tam=44):
    d.rounded_rectangle([x, y + 4, x + 7, y + tam + 6], radius=3, fill=cor)
    d.text((x + 24, y), txt, font=fonte(tam, "Bold"), fill=BRANCO)

def link(d, x, y, txt, cor=CIANO, tam=26):
    f = fonte(tam, "SemiBold"); w = d.textlength(txt, font=f); d.text((x, y), txt, font=f, fill=cor)
    for k in range(0, int(w), 6): d.line([(x + k, y + tam + 8), (x + k + 3, y + tam + 8)], fill=cor, width=2)
