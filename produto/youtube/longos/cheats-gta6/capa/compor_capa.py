"""Põe a tipografia na imagem base da capa (renderizada por cena_capa.py) e salva a capa + a miniatura de celular.
Regras do dono (BRIEF_DONO.md, "Thumbnail"): só 2 linhas no alto à esquerda — "QUEBROU" (branco) / "O GTA 6" (amarelo
#FFD400) —, fonte ultra-bold condensada, contorno preto grosso + sombra suave; nada de selo, subtítulo ou caixa;
canto inferior direito livre.
Uso: python3 compor_capa.py <base.png> <capa.jpg> [--fonte anton|montserrat]"""
import argparse, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", "..", "..", ".."))
FONTES = {"anton": os.path.join(AQUI, "fonte", "Anton-Regular.ttf"),
          "montserrat": os.path.join(RAIZ, "tiktok-geopolitica", "assets", "fonts", "Montserrat[wght].ttf")}
W, H = 1280, 720
LINHAS = [("QUEBROU", (255, 255, 255)), ("O GTA 6", (0xFF, 0xD4, 0x00))]

ap = argparse.ArgumentParser()
ap.add_argument("base"); ap.add_argument("saida"); ap.add_argument("--fonte", default="anton", choices=list(FONTES))
ap.add_argument("--largura", type=float, default=0.43, help="fração da largura que a linha mais longa ocupa")
a = ap.parse_args()

img = Image.open(a.base).convert("RGB")
if img.size != (W, H): img = img.resize((W, H), Image.LANCZOS)
img = ImageEnhance.Contrast(img).enhance(1.05)

# escurecimento suave (degradê, não caixa) atrás do texto, para o contraste no celular
m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
dm.ellipse((-480, -420, 760, 470), fill=140)
m = m.filter(ImageFilter.GaussianBlur(140))
img = Image.composite(Image.new("RGB", (W, H), (20, 6, 30)), img, m)

def fonte(tam):
    f = ImageFont.truetype(FONTES[a.fonte], tam)
    if a.fonte == "montserrat":
        try: f.set_variation_by_axes([900])
        except Exception: pass
    return f

d = ImageDraw.Draw(img)
tam = 300
while max(d.textlength(t, font=fonte(tam)) for t, _ in LINHAS) > W * a.largura: tam -= 2
f = fonte(tam)
contorno = max(8, tam // 16)
x0, y = 46, 24
caixas = []
for t, cor in LINHAS:
    bb = d.textbbox((x0, y), t, font=f, stroke_width=contorno)
    caixas.append((t, cor, (x0, y - (bb[1] - y) + contorno)))
    y += (bb[3] - bb[1]) - contorno * 0.6
# sombra suave
sombra = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(sombra)
for t, cor, (x, yy) in caixas:
    ds.text((x + 10, yy + 12), t, font=f, fill=200, stroke_width=contorno, stroke_fill=200)
sombra = sombra.filter(ImageFilter.GaussianBlur(14))
img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, sombra)
d = ImageDraw.Draw(img)
for t, cor, (x, yy) in caixas:
    d.text((x, yy), t, font=f, fill=cor, stroke_width=contorno, stroke_fill=(0, 0, 0))
    bb = d.textbbox((x, yy), t, font=f, stroke_width=contorno); print("linha", t, "caixa", bb)

img.save(a.saida, quality=90, optimize=True, progressive=True)
mini = os.path.splitext(a.saida)[0] + "_mini.jpg"
img.resize((320, 180), Image.LANCZOS).save(mini, quality=90)
print("ok", a.saida, os.path.getsize(a.saida) // 1024, "KB | fonte", a.fonte, tam, "px | mini", mini)
