"""Desenho ilustrativo (0 crédito, feito em código) do aparelho de IA da OpenAI segundo os boatos:
sem tela, do tamanho de uma caixinha de som, com luz e microfone. NÃO é o aparelho real."""
import os
from PIL import Image, ImageDraw, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__))
S = 3                          # supersample
LW, LH = 760, 520              # tamanho final
W, H = LW * S, LH * S
im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
cx, topo, rx, ry, alt = W // 2, int(H * 0.36), int(W * 0.34), int(H * 0.13), int(H * 0.20)

# sombra no chão
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([cx - rx * 1.08, topo + alt + ry * 0.1, cx + rx * 1.08, topo + alt + ry * 1.9], fill=(0, 0, 0, 170))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(28 * S)))
# brilho ciano atrás (aura)
au = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(au).ellipse([cx - rx * 1.15, topo - ry * 1.6, cx + rx * 1.15, topo + alt + ry * 1.2], fill=(40, 200, 230, 70))
im.alpha_composite(au.filter(ImageFilter.GaussianBlur(60 * S)))

# corpo (lateral) com degradê horizontal: claro no meio-esquerda, escuro nas bordas
corpo = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(corpo)
for i in range(-rx, rx + 1):
    f = i / rx; luz = 1 - abs(f + 0.25) ** 1.6 * 0.55
    c = tuple(int(v * luz) for v in (232, 234, 240))
    yb = ry * (1 - f * f) ** 0.5
    dc.line([(cx + i, topo + yb), (cx + i, topo + alt + yb)], fill=c + (255,))
im.alpha_composite(corpo)
d = ImageDraw.Draw(im)
# faixa de tecido (grade do alto-falante) na lateral
for k in range(0, 2 * rx, 9 * S):
    i = -rx + k; f = i / rx; yb = ry * (1 - f * f) ** 0.5
    for j in range(int(alt * 0.30), int(alt * 0.78), 9 * S):
        a = int(90 * (1 - abs(f) ** 2))
        d.ellipse([cx + i - 2 * S, topo + yb + j - 2 * S, cx + i + 2 * S, topo + yb + j + 2 * S], fill=(120, 126, 140, a))
# tampo (elipse) com degradê radial suave
tam = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(tam)
for k in range(40, 0, -1):
    q = k / 40; v = int(250 - 26 * q)
    dt.ellipse([cx - rx * q - rx * 0.12 * (1 - q), topo - ry * q - ry * 0.25 * (1 - q), cx + rx * q - rx * 0.12 * (1 - q), topo + ry * q - ry * 0.25 * (1 - q)], fill=(v, v, min(255, v + 4), 255))
mk = Image.new("L", (W, H), 0); ImageDraw.Draw(mk).ellipse([cx - rx, topo - ry, cx + rx, topo + ry], fill=255)
im.paste(tam, (0, 0), mk)
d = ImageDraw.Draw(im)
d.ellipse([cx - rx, topo - ry, cx + rx, topo + ry], outline=(255, 255, 255, 200), width=2 * S)
# anel de luz ciano no tampo (o "assistente ouvindo")
an = Image.new("RGBA", (W, H), (0, 0, 0, 0)); da = ImageDraw.Draw(an)
r1x, r1y = rx * 0.50, ry * 0.50
da.ellipse([cx - r1x, topo - r1y, cx + r1x, topo + r1y], outline=(60, 220, 240, 255), width=9 * S)
im.alpha_composite(an.filter(ImageFilter.GaussianBlur(10 * S))); im.alpha_composite(an)
d = ImageDraw.Draw(im)
# furinhos do microfone
for i in (-1, 0, 1):
    d.ellipse([cx + i * 26 * S - 4 * S, topo - 4 * S, cx + i * 26 * S + 4 * S, topo + 4 * S], fill=(90, 96, 110, 255))
# reflexo na borda
d.arc([cx - rx + 6 * S, topo - ry + 6 * S, cx + rx - 6 * S, topo + ry - 6 * S], 200, 300, fill=(255, 255, 255, 160), width=3 * S)
im.resize((LW, LH), Image.LANCZOS).save(os.path.join(AQUI, "aparelho.png"))
print("ok", os.path.join(AQUI, "aparelho.png"))
