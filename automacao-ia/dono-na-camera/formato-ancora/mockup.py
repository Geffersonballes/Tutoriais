"""Mockup do formato "Âncora BALLES": o dono aparece de verdade (gravação do celular) dentro do painel BALLES,
como um apresentador de jornal de IA. Gera 3 quadros de exemplo com um rosto de espaço reservado."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from painel import *

def rosto(w, h):
    im = Image.new("RGB", (w, h), (40, 48, 70)); d = ImageDraw.Draw(im)
    for y in range(h): d.line([(0, y), (w, y)], fill=(int(40 + 30 * y / h), int(48 + 20 * y / h), int(70 + 10 * y / h)))
    cx = w // 2; d.ellipse([cx - 120, h * 0.18, cx + 120, h * 0.18 + 260], fill=(150, 160, 185))
    d.rounded_rectangle([cx - 230, h * 0.62, cx + 230, h + 80], radius=160, fill=(150, 160, 185))
    f = fonte(34, "Bold"); s = "SEU VÍDEO AQUI"; ws = d.textlength(s, font=f); d.text((cx - ws / 2, h * 0.5), s, font=f, fill=(20, 26, 44))
    return im

class _V:
    pal = []; dur = 10
    def seg(self, t): return 0

def quadro(modo):
    PN = Painel(_V(), data="09/12"); im = PN.base(1.0)
    y0 = PN.cabecalho(im, 1.0, ["IA do dia", "Notícia", "O que muda", "Sua vez"], {"a": 0, "b": 1, "c": 2}[modo]) + 20
    X, LW = 56, W - 112
    if modo == "a":   # abertura: rosto grande + título
        cw, ch = LW, 760; cam = rosto(cw, ch)
        m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], radius=30, fill=255)
        im.paste(cam, (X, y0), m); d = ImageDraw.Draw(im)
        d.rounded_rectangle([X, y0, X + cw, y0 + ch], radius=30, outline=CIANO, width=3)
        d.rounded_rectangle([X + 24, y0 + 24, X + 300, y0 + 76], radius=16, fill=(12, 52, 60)); d.ellipse([X + 40, y0 + 42, X + 56, y0 + 58], fill=ROSA)
        d.text((X + 68, y0 + 34), "IA DO DIA #12", font=fonte(26, "Bold"), fill=BRANCO)
        d.rounded_rectangle([X + 24, y0 + ch - 110, X + cw - 24, y0 + ch - 24], radius=18, fill=(10, 14, 26))
        d.text((X + 48, y0 + ch - 96), "Gefferson Balles", font=fonte(34, "Bold"), fill=BRANCO)
        d.text((X + 48, y0 + ch - 54), "CEO da Balles Tech · notícias de IA todo dia", font=fonte(24, "Medium"), fill=CIANO)
        r = cartao(im, 1.0, -1, X, y0 + ch + 30, LW, 160); d, x, y = r
        icone(d, x + 30, y + 30, "rosa", "!", 64); rotulo(d, x + 112, y + 34, "notícia de ontem"); d.text((x + 112, y + 74), "Título da notícia em uma linha", font=fonte(40, "Bold"), fill=BRANCO)
    else:             # meio: rosto pequeno no canto + cartões da notícia
        r = cartao(im, 1.0, -1, X, y0, LW, 190); d, x, y = r
        icone(d, x + 30, y + 34, "azul", "#", 70); rotulo(d, x + 124, y + 40, "o que aconteceu"); d.text((x + 124, y + 84), "Fato principal da notícia", font=fonte(42, "Bold"), fill=BRANCO)
        r = cartao(im, 1.0, -1, X, y0 + 220, LW, 330); d, x, y = r
        icone(d, x + 30, y + 30, "rosa", "%"); rotulo(d, x + 108, y + 46, "o número"); selo(d, x + 30, y + 112, "43%", tam=110)
        cw, ch = 380, 500; cam = rosto(cw, ch); cx0, cy0 = W - 56 - cw, y0 + 580
        m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], radius=26, fill=255)
        im.paste(cam, (cx0, cy0), m); d = ImageDraw.Draw(im); d.rounded_rectangle([cx0, cy0, cx0 + cw, cy0 + ch], radius=26, outline=CIANO, width=3)
        r = cartao(im, 1.0, -1, X, y0 + 580, LW - cw - 24, 500); d, x, y = r
        titulo_secao(d, x + 30, y + 26, "Pontos", tam=34)
        for i, t in enumerate(["Ponto 1", "Ponto 2", "Ponto 3"]):
            d.rounded_rectangle([x + 24, y + 96 + i * 120, x + LW - cw - 48, y + 196 + i * 120], radius=18, fill=CARD2); d.text((x + 50, y + 128 + i * 120), t, font=fonte(32, "Bold"), fill=BRANCO)
    d = ImageDraw.Draw(im); f = fonte(54, "SemiBold"); s = "legenda palavra por palavra"; ws = d.textlength(s, font=f); d.text(((W - ws) / 2, 1500), s, font=f, fill=BRANCO)
    return im.convert("RGB")

if __name__ == "__main__":
    a, b = quadro("a"), quadro("b")
    c = Image.new("RGB", (1080 * 2 + 40, 1920), (0, 0, 0)); c.paste(a, (0, 0)); c.paste(b, (1120, 0))
    c.resize((1100, 960)).save(f"{AQUI}/mockup_ancora.jpg", quality=90); print("ok")
