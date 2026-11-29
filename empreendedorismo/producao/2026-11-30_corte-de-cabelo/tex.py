"""Texturas da cena 3D do corte de cabelo (PIL). Uso: python3 tex.py -> tex/*.png. Sem marcas.
Copiadas do vídeo do Pix (genéricas): maq_inicio, maq_debito, maq_pix, cartao, nota."""
import os, sys, math
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from visual import *

def piso():  # xadrez de barbearia, 16 x 16 casas
    S = 2048; n = 16; c = S // n; im = Image.new("RGB", (S, S)); d = ImageDraw.Draw(im)
    for i in range(n):
        for j in range(n):
            d.rectangle([i * c, j * c, (i + 1) * c, (j + 1) * c], fill=(26, 26, 28) if (i + j) % 2 else (150, 146, 138))
    im.save(f"{AQUI}/tex/piso.png")

def tela_maq(nome, titulo, valor, rodape):
    w, h = 600, 380; im = Image.new("RGB", (w, h), (16, 70, 48)); d = ImageDraw.Draw(im)
    texto_centro(d, 40, titulo, fonte(56, "ExtraBold"), BRANCO, x=w // 2)
    texto_centro(d, 130, valor, fonte(104, "Black"), BRANCO, x=w // 2)
    texto_centro(d, 285, rodape, fonte(40, "SemiBold"), (190, 230, 210), x=w // 2)
    im.save(f"{AQUI}/tex/maq_{nome}.png")

def nota(valor, cor):
    w, h = 1240, 580; im = Image.new("RGB", (w, h), cor); d = ImageDraw.Draw(im)
    d.rounded_rectangle([24, 24, w - 24, h - 24], radius=30, outline=(255, 255, 255), width=8)
    d.ellipse([140, 160, 420, 440], outline=(255, 255, 255), width=8)
    d.text((w - 80, 70), valor, font=fonte(220, "Black"), fill=BRANCO, anchor="ra")
    d.text((80, 470), "EXEMPLO · REAIS", font=fonte(60, "ExtraBold"), fill=BRANCO, anchor="ls")
    im.save(f"{AQUI}/tex/nota_{valor}.png")

def relogio():
    S = 1024; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = S // 2
    d.ellipse([12, 12, S - 12, S - 12], fill=(236, 232, 222, 255))
    for k in range(60):
        a = math.radians(k * 6); r0 = 440 if k % 5 else 400; w = 4 if k % 5 else 14
        d.line([(c + r0 * math.sin(a), c - r0 * math.cos(a)), (c + 480 * math.sin(a), c - 480 * math.cos(a))], fill=(30, 30, 34), width=w)
    for h in range(1, 13):
        a = math.radians(h * 30); d.text((c + 330 * math.sin(a), c - 330 * math.cos(a)), str(h), font=fonte(78, "Bold"), fill=(30, 30, 34), anchor="mm")
    im.save(f"{AQUI}/tex/relogio.png")

if __name__ == "__main__":
    piso(); relogio()
    tela_maq("inicio", "VALOR", "R$ 40,00", "corte de cabelo")
    tela_maq("debito", "DÉBITO", "R$ 40,00", "aproxime o cartão")
    tela_maq("pix", "PIX", "R$ 40,00", "aponte a câmera")
    nota("20", (190, 120, 50)); nota("5", (120, 70, 150)); nota("2", (40, 110, 160)); print("ok", sorted(os.listdir(f"{AQUI}/tex")))
