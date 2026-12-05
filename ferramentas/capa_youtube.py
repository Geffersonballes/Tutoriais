"""Capa 1280x720 para longos do YouTube (V36/G9, dono 05/12/2026).
Promessa única: 1 quadro forte (rosto/reação) + no máximo 4 palavras grandes que COMPLETAM o título (não repetem).

uso: python3 ferramentas/capa_youtube.py <video|m3u8|imagem> <segundo> "<TEXTO ATÉ 4 PALAVRAS>" <saida.jpg>
         [--lado esq|dir] [--cor amarelo|branco|vermelho] [--zoom x y w h]
  --zoom recorta a região do quadro (em px do original) antes de encher a capa — use no rosto/reação do streamer.
Gere 3 capas (A/B/C) por longo: a A vai ao ar, B e C entram no "Testar e comparar" do Studio (GUIA_STUDIO.md, seção 8)."""
import argparse, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTE = os.path.join(RAIZ, "tiktok-geopolitica", "assets", "fonts", "Montserrat[wght].ttf")
CORES = {"amarelo": (255, 214, 0), "branco": (255, 255, 255), "vermelho": (255, 59, 48)}
W, H = 1280, 720

ap = argparse.ArgumentParser()
ap.add_argument("fonte"); ap.add_argument("segundo", type=float); ap.add_argument("texto"); ap.add_argument("saida")
ap.add_argument("--lado", default="esq", choices=["esq", "dir"])
ap.add_argument("--cor", default="amarelo", choices=list(CORES))
ap.add_argument("--zoom", nargs=4, type=int)
a = ap.parse_args()

palavras = a.texto.split()
if len(palavras) > 4:
    sys.exit("BLOQUEADO: capa com mais de 4 palavras (V36: promessa em segundos)")

if a.fonte.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
    img = Image.open(a.fonte).convert("RGB")
else:
    tmp = tempfile.mktemp(suffix=".png")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(a.segundo), "-i", a.fonte,
                    "-frames:v", "1", tmp], check=True)
    img = Image.open(tmp).convert("RGB"); os.remove(tmp)
if a.zoom:
    x, y, w, h = a.zoom; img = img.crop((x, y, x + w, y + h))

# encher 16:9 sem distorcer
r = max(W / img.width, H / img.height)
img = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
l, t = (img.width - W) // 2, (img.height - H) // 2
img = img.crop((l, t, l + W, t + H))
img = ImageEnhance.Color(img).enhance(1.25); img = ImageEnhance.Contrast(img).enhance(1.12)

# faixa escura do lado do texto para contraste
grad = Image.new("L", (W, 1))
for i in range(W):
    p = i / W if a.lado == "dir" else 1 - i / W
    grad.putpixel((i, 0), int(210 * max(0, p - 0.25) / 0.75))
grad = grad.resize((W, H))
img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, grad)

d = ImageDraw.Draw(img)
def fonte(tam):
    f = ImageFont.truetype(FONTE, tam)
    try: f.set_variation_by_axes([900])
    except Exception: pass
    return f
linhas = [" ".join(palavras[:2]), " ".join(palavras[2:])] if len(palavras) > 2 else [" ".join(palavras)]
linhas = [s.upper() for s in linhas if s]
tam = 170
while tam > 60 and max(d.textlength(s, font=fonte(tam)) for s in linhas) > W * 0.58:
    tam -= 6
f = fonte(tam); alt = tam * 1.05
y0 = (H - alt * len(linhas)) / 2
for i, s in enumerate(linhas):
    tw = d.textlength(s, font=f)
    x = 60 if a.lado == "esq" else W - 60 - tw
    d.text((x, y0 + i * alt), s, font=f, fill=CORES[a.cor] if i == 0 else (255, 255, 255),
           stroke_width=max(6, tam // 14), stroke_fill=(0, 0, 0))
img.save(a.saida, quality=92)
print("ok", a.saida, f"{len(palavras)} palavras, fonte {tam}px")
