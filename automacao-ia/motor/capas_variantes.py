"""5 variações de capa com as fotos do dono (enquadramentos diferentes), sem gastar crédito."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from painel import *
from capa_dono import avatar
M = os.path.join(AQUI_M, "marca")
def foto(nome, w, h, fx=0.5, fy=0.4, zoom=1.0):
    f = Image.open(os.path.join(M, nome)).convert("RGB"); fw, fh = f.size; esc = max(w / fw, h / fh) * zoom
    f = f.resize((int(fw * esc) + 1, int(fh * esc) + 1), Image.LANCZOS)
    x = int(min(max(f.width * fx - w / 2, 0), f.width - w)); y = int(min(max(f.height * fy - h / 2, 0), f.height - h))
    return f.crop((x, y, x + w, y + h)).convert("RGBA")
def grad(im, y0, y1, a0=0, a1=235, cor=(6, 10, 20)):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for y in range(y0, y1): d.line([(0, y), (im.width, y)], fill=cor + (int(a0 + (a1 - a0) * (y - y0) / max(1, y1 - y0)),))
    im.alpha_composite(g)
def titulo(d, x, y, linhas, tam=104, cores=(BRANCO, CIANO), larg=W - 120, alinh="l"):
    for i, l in enumerate(linhas):
        f = fonte(tam, "Black"); w = d.textlength(l, font=f)
        if w > larg: f = fonte(int(tam * larg / w), "Black"); w = d.textlength(l, font=f)
        xx = x if alinh == "l" else (W - w) / 2
        d.text((xx, y + i * int(tam * 1.08)), l, font=f, fill=cores[min(i, len(cores) - 1)], stroke_width=5, stroke_fill=(0, 0, 0))
def selo(d, x, y, txt, cor=ROSA):
    f = fonte(30, "Bold"); w = d.textlength(txt, font=f)
    d.rounded_rectangle([x, y, x + w + 40, y + 56], radius=14, fill=cor); d.text((x + 20, y + 10), txt, font=f, fill=BRANCO)
def logo(im, x, y, h=70):
    b = Image.open(os.path.join(M, "balles_b.png")).convert("RGBA"); b = b.resize((int(b.width * h / b.height), h), Image.LANCZOS); im.alpha_composite(b, (x, y))
    d = ImageDraw.Draw(im); d.text((x + int(b.width * 0.9) + 6, y + 6), "BALLES", font=fonte(40, "Bold"), fill=BRANCO)
    d.text((x + int(b.width * 0.9) + 6 + d.textlength("BALLES ", font=fonte(40, "Bold")), y + 6), "TECH", font=fonte(40, "Medium"), fill=CIANO)

L = ["IAs ACHARAM", "BRECHAS NA INTERNET"]
def v1():  # tela cheia, retrato, título embaixo
    im = foto("dono_retrato.jpg", W, H, 0.5, 0.42); grad(im, 900, H); grad(im, 0, 260, 160, 0)
    d = ImageDraw.Draw(im); logo(im, 50, 60); selo(d, 50, 1290, "IA DO DIA #3"); titulo(d, 50, 1380, L); return im
def v2():  # fachada inteira (prédio da Balles), título no céu
    im = foto("dono_fachada.jpg", W, H, 0.45, 0.55); grad(im, 0, 700, 220, 0, (8, 20, 50)); grad(im, 1500, H, 0, 220)
    d = ImageDraw.Draw(im); selo(d, 50, 90, "IA DO DIA #3"); titulo(d, 50, 180, L, tam=100); return im
def v3():  # close no rosto, título no alto, fundo azul-marinho
    im = Image.new("RGBA", (W, H), NAVY0 + (255,)); f = foto("dono_retrato.jpg", W, 1250, 0.52, 0.33, zoom=1.7); im.alpha_composite(f, (0, H - 1250))
    grad(im, H - 1250, H - 1000, 255, 0, NAVY0); grad(im, H - 300, H, 0, 200)
    d = ImageDraw.Draw(im); logo(im, 50, 60); selo(d, 50, 190, "IA DO DIA #3"); titulo(d, 50, 280, L, tam=110); return im
def v4():  # tela dividida: texto em cima (painel), foto embaixo em ângulo cortado
    im = Image.new("RGBA", (W, H), NAVY0 + (255,)); f = foto("dono_retrato.jpg", W, 1100, 0.5, 0.45)
    m = Image.new("L", (W, 1100), 0); ImageDraw.Draw(m).polygon([(0, 160), (W, 0), (W, 1100), (0, 1100)], fill=255); im.paste(f, (0, H - 1100), m)
    ImageDraw.Draw(im).line([(0, H - 940), (W, H - 1100)], fill=CIANO, width=8)
    d = ImageDraw.Draw(im); logo(im, 50, 60); selo(d, 50, 200, "IA DO DIA #3"); titulo(d, 50, 300, L, tam=108)
    d.text((50, 560), "Gefferson Balles · notícias de IA todo dia", font=fonte(32, "SemiBold"), fill=TXT2); return im
def v5():  # pergunta + avatar grande redondo (estilo "jornalista")
    im = Image.new("RGBA", (W, H), NAVY0 + (255,)); bg = foto("dono_fachada.jpg", W, H, 0.5, 0.5).filter(ImageFilter.GaussianBlur(18)); im.alpha_composite(bg)
    grad(im, 0, H, 200, 230, NAVY0); a = avatar(560, lado_frac=0.82, centro=(0.5, 0.5)); im.alpha_composite(a, ((W - 560) // 2, 330))
    d = ImageDraw.Draw(im); logo(im, 50, 60); titulo(d, 0, 1000, ["AS IAs ACHARAM", "BRECHAS NA", "INTERNET?"], tam=110, alinh="c", cores=(BRANCO, BRANCO, CIANO))
    selo(d, (W - 300) // 2, 1400, "IA DO DIA #3"); return im

if __name__ == "__main__":
    out = sys.argv[1]; ims = [v1(), v2(), v3(), v4(), v5()]
    for i, x in enumerate(ims): x.convert("RGB").save(f"{out}/capa_opcao_{i + 1}.jpg", quality=92)
    c = Image.new("RGB", (5 * 360 + 60, 660), (0, 0, 0))
    for i, x in enumerate(ims): c.paste(x.convert("RGB").resize((360, 640)), (10 + i * 370, 10))
    c.save(f"{out}/capas_opcoes.jpg", quality=90); print("ok")
