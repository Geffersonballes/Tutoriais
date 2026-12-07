"""Motor do modelo "Plantão IA" (vídeos de notícias e tutoriais de IA, dono 07/12).
Mistura as 3 referências do dono:
- fundo azul quadriculado (planta técnica), etiqueta da série no alto e cartões escuros com contador ("TROCA 1/9", "MÓDULO 1");
- legenda em CAIXA ALTA, centralizada, com contorno, palavra-chave em amarelo;
- celular com a gravação de tela e zoom de ênfase (regra 29);
- "PRESTA ATENÇÃO" que interrompe e o CTA grande "COMENTA <PALAVRA>" dourado.
Uso: from noticia import *  (traz também tudo de passo.py)."""
from passo import *

AZUL1, AZUL2 = (16, 62, 150), (9, 36, 98)
NAVY = (10, 20, 46); NAVY2 = (18, 32, 66); AMARELO = (255, 210, 63); DOURADO = (255, 196, 40)
VERDE_OK = (46, 204, 113); VERMELHO = (235, 64, 52)

_fundo = None
def fundo_azul():
    global _fundo
    if _fundo is None:
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H; d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(AZUL1, AZUL2)))
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
        for x in range(0, W, 36): dg.line([(x, 0), (x, H)], fill=(255, 255, 255, 34 if x % 180 else 70), width=1)
        for y in range(0, H, 36): dg.line([(0, y), (W, y)], fill=(255, 255, 255, 34 if y % 180 else 70), width=1)
        im = im.convert("RGBA"); im.alpha_composite(g)
        v = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(v)
        for r in range(0, 900, 6): dv.ellipse([W / 2 - 1400 + r, H / 2 - 1700 + r, W / 2 + 1400 - r, H / 2 + 1700 - r], fill=int(110 * (1 - r / 900)))
        escuro = Image.new("RGBA", (W, H), (0, 0, 0, 255)); escuro.putalpha(v.filter(ImageFilter.GaussianBlur(60)))
        im.alpha_composite(escuro); _fundo = im
    return _fundo.copy()

def espacado(s): return " ".join(s.upper())

def tag_topo(im, txt, y=96):
    d = ImageDraw.Draw(im); f = fonte(26, "Bold"); s = espacado(txt).replace("   ", "  "); w = d.textlength(s, font=f)
    d.rounded_rectangle([(W - w) / 2 - 26, y, (W + w) / 2 + 26, y + 50], radius=10, fill=NAVY)
    d.text(((W - w) / 2, y + 11), s, font=f, fill=BRANCO)

def selo_ia_perfil(im, perfil="@geffersonballes"):
    d = ImageDraw.Draw(im); f = fonte(20, "SemiBold"); s = "Conteúdo gerado com IA"
    d.text((40, 40), s, font=f, fill=(200, 215, 240))
    x = W - 140; y = 170
    d.rounded_rectangle([x, y, x + 40, y + 40], radius=11, outline=BRANCO, width=3)
    d.ellipse([x + 10, y + 10, x + 30, y + 30], outline=BRANCO, width=3); d.ellipse([x + 29, y + 6, x + 34, y + 11], fill=BRANCO)
    f2 = fonte(16, "ExtraBold"); w = d.textlength(perfil.upper(), font=f2); d.text((x + 20 - w / 2, y + 46), perfil.upper(), font=f2, fill=BRANCO)

def _contorno(d, x, y, s, f, cor, borda=6):
    d.text((x, y), s, font=f, fill=cor, stroke_width=borda, stroke_fill=(0, 0, 0))

class Legenda:
    """Legenda em CAIXA ALTA, 1 a 3 palavras por vez, palavra-chave em amarelo e a palavra falada com leve pulo."""
    def __init__(self, V, chaves):
        self.V, self.chaves = V, chaves; self.blocos, cur = [], []
        for p in V.pal:
            cur.append(p)
            if len(cur) == 3 or p["w"].endswith((".", "?", "!", ",", ":")): self.blocos.append(cur); cur = []
        if cur: self.blocos.append(cur)
    def __call__(self, im, t, y=1370):
        b = next((b for b in self.blocos if b[0]["s"] - 0.05 <= t <= b[-1]["e"] + 0.15), None)
        if not b: return
        seg = self.V.seg(b[0]["s"] + 0.01); ch = self.chaves.get(seg, [])
        d = ImageDraw.Draw(im); f = fonte(76, "Black"); esp = 22
        pal = [(p["w"].rstrip(".,:;?!").upper(), norm(p["w"]) in ch, p["s"], p["e"]) for p in b]
        larg = sum(d.textlength(w, font=f) for w, *_ in pal) + esp * (len(pal) - 1)
        if larg > W - 100: f = fonte(int(76 * (W - 100) / larg), "Black"); larg = sum(d.textlength(w, font=f) for w, *_ in pal) + esp * (len(pal) - 1)
        x = (W - larg) / 2
        for w, kw, s0, e0 in pal:
            ww = d.textlength(w, font=f)
            if t >= s0 - 0.03:
                pulo = int(10 * max(0, 1 - (t - s0) / 0.15)) if t < s0 + 0.15 else 0
                _contorno(d, x, y - pulo, w, f, AMARELO if kw else BRANCO)
            else:
                _contorno(d, x, y, w, f, (150, 165, 190), 4)
            x += ww + esp

def celular(im, tela, t, t0, x=300, y=300, w=480, h=1040):
    q = entra(t, t0, 0.35); y = y + int(30 * (1 - q))
    sh = Image.new("RGBA", (w + 120, h + 120), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([40, 50, w + 80, h + 80], radius=70, fill=(0, 0, 0, 160))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(25)), (x - 60, y - 40))
    d = ImageDraw.Draw(im); d.rounded_rectangle([x - 16, y - 16, x + w + 16, y + h + 16], radius=64, fill=(14, 16, 22), outline=(120, 140, 180), width=3)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=50, fill=255)
    im.paste(tela, (x, y), m)

def cartao_passo(im, t, t0, rotulo, titulo, sub=None, y=200, cor_chip=None, chip=None):
    """Cartão escuro do alto (como 'TROCA 1/9'): rótulo espaçado, título branco e chip colorido opcional."""
    q = entra(t, t0, 0.3)
    if q <= 0: return
    d = ImageDraw.Draw(im); y = y + int(24 * (1 - q))
    d.text((80, y), espacado(rotulo), font=fonte(24, "Bold"), fill=AMARELO)
    f = fonte(44, "ExtraBold"); w = d.textlength(titulo, font=f)
    livre = W - 220 - (d.textlength(chip, font=fonte(26, "Bold")) + 50 if chip else 0)
    if w > livre: f = fonte(int(44 * livre / w), "ExtraBold")
    d.rounded_rectangle([60, y + 40, W - 60, y + 150 + (40 if sub else 0)], radius=22, fill=NAVY, outline=(60, 90, 150), width=2)
    d.text((96, y + 66), titulo, font=f, fill=BRANCO)
    if sub: d.text((96, y + 128), sub, font=fonte(28, "Medium"), fill=(160, 175, 205))
    if chip:
        fc = fonte(26, "Bold"); wc = d.textlength(chip, font=fc)
        d.rounded_rectangle([W - 96 - wc - 30, y + 70, W - 96, y + 118], radius=12, fill=cor_chip or VERDE_OK); d.text((W - 96 - wc - 15, y + 79), chip, font=fc, fill=(10, 20, 30))

def progresso(im, n, tot, y=1300):
    d = ImageDraw.Draw(im); r = 13; gap = 46; x0 = W / 2 - (tot - 1) * gap / 2
    for i in range(tot):
        cx = x0 + i * gap
        if i < n: d.ellipse([cx - r, y - r, cx + r, y + r], fill=AMARELO)
        else: d.ellipse([cx - r, y - r, cx + r, y + r], outline=(200, 210, 235), width=3)

def presta_atencao(im, t, t0, dur=1.6):
    """Interrupção: tela escurece, 'PRESTA ATENÇÃO' entra batendo, com tremida."""
    if not (t0 <= t <= t0 + dur): return im
    k = envelope(t, t0, t0 + dur, 0.2)
    esc = Image.new("RGBA", (W, H), (0, 0, 0, int(170 * k))); im.alpha_composite(esc)
    d = ImageDraw.Draw(im); q = min(1, (t - t0) / 0.18); s = 1.6 - 0.6 * q
    sx = int(8 * math.sin((t - t0) * 70) * max(0, 1 - (t - t0) / 0.5))
    f1 = fonte(int(120 * s), "Black"); f2 = fonte(int(130 * s), "Black")
    for txt, f, y, cor in [("PRESTA", f1, 760, BRANCO), ("ATENÇÃO", f2, 900, VERMELHO)]:
        w = d.textlength(txt, font=f); _contorno(d, (W - w) / 2 + sx, y, txt, f, cor, 8)
    return im

def cta_comenta(im, t, t0, palavra, sub):
    q = entra(t, t0, 0.3)
    if q <= 0: return
    esc = Image.new("RGBA", (W, H), (0, 0, 0, int(140 * q))); im.alpha_composite(esc)
    d = ImageDraw.Draw(im)
    f1 = fonte(110, "Black"); w = d.textlength("COMENTA", font=f1); _contorno(d, (W - w) / 2, 640, "COMENTA", f1, BRANCO, 8)
    s = 1.25 - 0.25 * q; base = 190
    if d.textlength(palavra, font=fonte(base, "Black")) > W - 120: base = int(base * (W - 120) / d.textlength(palavra, font=fonte(base, "Black")))
    f2 = fonte(int(base * s), "Black"); w2 = d.textlength(palavra, font=f2)
    g = Image.new("RGBA", (W, 360), (0, 0, 0, 0)); ImageDraw.Draw(g).text(((W - w2) / 2, 60), palavra, font=f2, fill=DOURADO + (230,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(24)), (0, 720))
    _contorno(d, (W - w2) / 2, 780, palavra, f2, DOURADO, 8)
    f3 = fonte(32, "Bold"); w3 = d.textlength(espacado(sub), font=f3); d.text(((W - w3) / 2, 1030), espacado(sub), font=f3, fill=(230, 236, 250))
