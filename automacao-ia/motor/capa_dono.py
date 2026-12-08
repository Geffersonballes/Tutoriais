"""Capa BALLES com a foto do dono (autoridade): foto grande em moldura ciano, tarja com nome e cargo,
título da notícia em 2 linhas por cima. Uso: from capa_dono import capa; capa(["LINHA 1","LINHA 2"], "IA DO DIA #3").save(...)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from painel import *
FOTO = os.path.join(AQUI_M, "marca", "dono_retrato.jpg")

class _V:
    pal = []; dur = 10
    def seg(self, t): return 0

def foto_card(im, x, y, w, h, foco_y=0.36):
    f = Image.open(FOTO).convert("RGB"); fw, fh = f.size; esc = max(w / fw, h / fh)
    f = f.resize((int(fw * esc) + 1, int(fh * esc) + 1), Image.LANCZOS)
    cx = (f.width - w) // 2; cy = int(min(max(f.height * foco_y - h * 0.3, 0), f.height - h))
    f = f.crop((cx, cy, cx + w, cy + h))
    g = Image.new("L", (w, h), 0); ImageDraw.Draw(g).rectangle([0, int(h * 0.55), w, h], fill=0)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=30, fill=255)
    im.paste(f, (x, y), m)
    sombra = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ds = ImageDraw.Draw(sombra)
    for yy in range(int(h * 0.5), h): ds.line([(0, yy), (w, yy)], fill=(6, 10, 20, int(230 * (yy - h * 0.5) / (h * 0.5))))
    sm = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sm.paste(sombra, (0, 0), m); im.alpha_composite(sm, (x, y))
    ImageDraw.Draw(im).rounded_rectangle([x, y, x + w, y + h], radius=30, outline=CIANO, width=4)

def capa(linhas, selo_txt="IA DO DIA", abas=("Notícias de IA",), data="hoje"):
    PN = Painel(_V(), data=data); im = PN.base(1.0)
    y0 = PN.cabecalho(im, 1.0, list(abas), 0) + 20; X, LW = 56, W - 112; h = 1180
    foto_card(im, X, y0, LW, h)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([X + 24, y0 + 24, X + 60 + d.textlength(selo_txt, font=fonte(28, "Bold")) + 36, y0 + 80], radius=16, fill=(12, 52, 60))
    d.ellipse([X + 42, y0 + 44, X + 58, y0 + 60], fill=ROSA); d.text((X + 72, y0 + 34), selo_txt, font=fonte(28, "Bold"), fill=BRANCO)
    yy = y0 + h - 120 - 110 * len(linhas)
    for i, l in enumerate(linhas):
        f = fonte(96, "Black"); w = d.textlength(l, font=f)
        if w > LW - 60: f = fonte(int(96 * (LW - 60) / w), "Black")
        d.text((X + 36, yy + i * 110), l, font=f, fill=CIANO if i == len(linhas) - 1 else BRANCO, stroke_width=4, stroke_fill=(0, 0, 0))
    d.rounded_rectangle([X + 24, y0 + h - 96, X + LW - 24, y0 + h - 24], radius=18, fill=(10, 14, 26))
    d.text((X + 48, y0 + h - 86), "Gefferson Balles", font=fonte(32, "Bold"), fill=BRANCO)
    d.text((X + 330, y0 + h - 80), "· CEO da Balles Tech · notícias de IA todo dia", font=fonte(24, "Medium"), fill=CIANO)
    return im.convert("RGB")

if __name__ == "__main__":
    capa(["IAs ACHARAM", "BRECHAS NA INTERNET"], "IA DO DIA #3").save(sys.argv[1] if len(sys.argv) > 1 else "capa_teste.jpg", quality=92)

def avatar(tam, lado_frac=0.42, centro=(0.52, 0.38)):
    """Foto do dono em círculo com borda ciano (cartão "segue" e capa estilo jornalista). lado_frac maior = menos zoom."""
    f = Image.open(FOTO).convert("RGB"); fw, fh = f.size; lado = int(fw * lado_frac)
    cx, cy = int(fw * centro[0]), int(min(fh * centro[1], fh - lado / 2)); f = f.crop((cx - lado // 2, cy - lado // 2, cx + lado // 2, cy + lado // 2)).resize((tam, tam), Image.LANCZOS)
    m = Image.new("L", (tam, tam), 0); ImageDraw.Draw(m).ellipse([0, 0, tam - 1, tam - 1], fill=255)
    a = Image.new("RGBA", (tam, tam), (0, 0, 0, 0)); a.paste(f, (0, 0), m); ImageDraw.Draw(a).ellipse([1, 1, tam - 2, tam - 2], outline=CIANO, width=4)
    return a


def capa_padrao(linhas, selo_txt="IA DO DIA"):
    """Capa padrão (opção 5c aprovada pelo dono, 08/12): foto redonda aberta, título-pergunta, selo e cartão do Instagram."""
    import capas_variantes as cv
    im = cv.Image.new("RGBA", (cv.W, cv.H), cv.NAVY0 + (255,)); bg = cv.foto("dono_fachada.jpg", cv.W, cv.H, 0.5, 0.5).filter(cv.ImageFilter.GaussianBlur(18))
    im.alpha_composite(bg); cv.grad(im, 0, cv.H, 200, 230, cv.NAVY0)
    im.alpha_composite(avatar(560, 0.95, (0.5, 0.55)), ((cv.W - 560) // 2, 300)); d = cv.ImageDraw.Draw(im); cv.logo(im, 50, 60)
    cv.titulo(d, 0, 940, linhas, tam=110, alinh="c", cores=(BRANCO,) * (len(linhas) - 1) + (CIANO,)); cv.selo(d, (cv.W - 300) // 2, 940 + int(110 * 1.08) * len(linhas) + 30, selo_txt)
    x, y, w, h = 56, 1560, cv.W - 112, 150; d.rounded_rectangle([x, y, x + w, y + h], radius=30, fill=CARD, outline=BORDA, width=2)
    im.alpha_composite(avatar(104), (x + 24, y + 23)); d = cv.ImageDraw.Draw(im)
    d.text((x + 150, y + 30), "@geffersonballes", font=fonte(30, "SemiBold"), fill=CIANO)
    d.text((x + 150, y + 72), "Segue pra ver as novidades do mundo da IA", font=fonte(34, "Bold"), fill=BRANCO)
    return im.convert("RGB")
