"""Texturas das telas e das peças (PIL) para a cena 3D do vídeo 01 — WhatsApp às 22h.
Uso: python3 tex.py  -> grava tex/*.png. Ícones genéricos, sem marca."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "empreendedorismo", "motor"))
from visual import *
os.makedirs(f"{AQUI}/tex", exist_ok=True)
CEL = (720, 1490)  # proporção da tela do celular (1.45 x 3.0)
VZAP = (37, 211, 102); FUNDO_CHAT = (11, 20, 26); BAL_IN = (32, 44, 51); BAL_OUT = (0, 92, 75)

def salvar(im, nome): im.save(f"{AQUI}/tex/{nome}.png")

def icone_chat(d, cx, cy, r, cor=VZAP):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=cor)
    d.polygon([(cx - r * 0.75, cy + r * 0.45), (cx - r * 1.05, cy + r * 1.05), (cx - r * 0.2, cy + r * 0.85)], fill=cor)
    for k in (-1, 0, 1): d.ellipse([cx + k * r * 0.42 - r * 0.12, cy - r * 0.12, cx + k * r * 0.42 + r * 0.12, cy + r * 0.12], fill=(255, 255, 255))

def barra_status(d, hora, w):
    d.text((44, 26), hora, font=fonte(34, "SemiBold"), fill=BRANCO)
    d.rounded_rectangle([w - 110, 34, w - 50, 60], radius=7, outline=BRANCO, width=3); d.rectangle([w - 104, 40, w - 70, 54], fill=BRANCO)

def cel_noite():
    w, h = CEL; im = Image.new("RGB", CEL, (6, 8, 14)); d = ImageDraw.Draw(im)
    for y in range(h):  # degradê noturno
        c = int(18 * (1 - y / h)); d.line([(0, y), (w, y)], fill=(6 + c // 2, 8 + c // 2, 14 + c))
    texto_centro(d, 170, "sábado, 28 de novembro", fonte(36, "Medium"), CINZA, x=w // 2)
    texto_centro(d, 220, "22:14", fonte(210, "Bold"), BRANCO, x=w // 2)
    y = 620; d.rounded_rectangle([40, y, w - 40, y + 230], radius=40, fill=(38, 44, 52))
    icone_chat(d, 112, y + 78, 38)
    d.text((176, y + 44), "MENSAGENS · agora", font=fonte(28, "SemiBold"), fill=CINZA)
    d.text((176, y + 92), "Cliente", font=fonte(40, "Bold"), fill=BRANCO)
    d.text((70, y + 152), "Oi, tem disponível?", font=fonte(40, "Medium"), fill=BRANCO)
    texto_centro(d, h - 120, "deslize para abrir", fonte(28, "Medium"), CINZA2, x=w // 2)
    salvar(im, "cel_noite")

def chat_base(titulo_sub, hora="22:14"):
    w, h = CEL; im = Image.new("RGB", CEL, FUNDO_CHAT); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, 210], fill=(31, 44, 52)); barra_status(d, hora, w)
    d.ellipse([40, 104, 120, 184], fill=(90, 110, 125)); d.text((80, 144), "C", font=fonte(44, "Bold"), fill=BRANCO, anchor="mm")
    d.text((144, 104), "Cliente", font=fonte(40, "Bold"), fill=BRANCO); d.text((144, 152), titulo_sub, font=fonte(28, "Medium"), fill=CINZA)
    return im, d

def balao(d, y, txt, saida, hora, ticks=None, larg=560):
    f = fonte(38, "Medium"); linhas = txt.split("\n"); alt = 70 + 50 * len(linhas)
    x0 = 720 - 36 - larg if saida else 36
    d.rounded_rectangle([x0, y, x0 + larg, y + alt], radius=28, fill=BAL_OUT if saida else BAL_IN)
    for k, l in enumerate(linhas): d.text((x0 + 30, y + 24 + k * 50), l, font=f, fill=BRANCO)
    d.text((x0 + larg - (140 if ticks else 30), y + alt - 44), hora, font=fonte(26, "Medium"), fill=(170, 190, 200), anchor="ra" if not ticks else "la")
    if ticks:
        cor = (83, 189, 235) if ticks == "azul" else (150, 160, 168)
        for dx in (0, 16):
            xx = x0 + larg - 40 + dx; yy = y + alt - 28
            d.line([(xx - 14, yy - 4), (xx - 6, yy + 4), (xx + 8, yy - 12)], fill=cor, width=4)
    return y + alt + 26

def cel_visto():
    im, d = chat_base("visto por último hoje às 22:15", "23:02"); y = 270
    y = balao(d, y, "Oi, tem disponível?", False, "22:14")
    y = balao(d, y, "Ainda está aberto?", False, "22:31")
    y = balao(d, y, "Deixa, vou ver em\noutro lugar", False, "23:02")
    texto_centro(d, y + 40, "sem resposta há 48 min", fonte(30, "SemiBold"), VERM, x=360)
    salvar(im, "cel_visto")

def cel_resposta():
    im, d = chat_base("online"); y = 270
    y = balao(d, y, "Tem açaí de 500 ml?", False, "22:14")
    y = balao(d, y, "Tem sim! O de 500 ml\nsai R$ 18*.\nQuer pedir?", True, "22:14", ticks="azul", larg=600)
    d.rounded_rectangle([150, y + 10, 570, y + 64], radius=27, fill=(20, 60, 45))
    texto_centro(d, y + 20, "respondido em 8 s*", fonte(28, "SemiBold"), VERDE, x=360)
    d.text((40, 1420), "* exemplo", font=fonte(28, "Medium"), fill=CINZA)
    salvar(im, "cel_resposta")

def note_fluxo():
    w, h = 1600, 1000; im = Image.new("RGB", (w, h), (10, 14, 20)); d = ImageDraw.Draw(im)
    d.text((70, 60), "Automação · atendimento", font=fonte(52, "Bold"), fill=BRANCO)
    d.text((70, 130), "rodando 24 h", font=fonte(34, "Medium"), fill=VERDE)
    nos = ["Mensagem", "IA", "Planilha", "Resposta"]; xs = [200, 600, 1000, 1400]
    for k, (x, n) in enumerate(zip(xs, nos)):
        if k: d.line([(xs[k - 1] + 120, 470), (x - 120, 470)], fill=VERDE, width=10)
        d.rounded_rectangle([x - 120, 380, x + 120, 560], radius=36, fill=(20, 40, 32), outline=VERDE, width=6)
        texto_centro(d, 445, n, fonte(40, "Bold"), BRANCO, x=x)
    d.text((70, 720), "Respondidas hoje", font=fonte(36, "Medium"), fill=CINZA); d.text((70, 770), "37*", font=fonte(110, "Bold"), fill=BRANCO)
    d.text((700, 720), "Tempo médio", font=fonte(36, "Medium"), fill=CINZA); d.text((700, 770), "8 s*", font=fonte(110, "Bold"), fill=VERDE)
    d.text((1250, 900), "* exemplo", font=fonte(30, "Medium"), fill=CINZA2)
    salvar(im, "note_fluxo")

def peca(nome, desenho, cor):
    S = 512; im = Image.new("RGB", (S, S), (14, 18, 24)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([18, 18, S - 18, S - 18], radius=90, outline=cor, width=14)
    desenho(d, S, cor); salvar(im, "peca_" + nome)

def d_chat(d, S, c): icone_chat(d, S // 2, S // 2 - 10, 120, c)
def d_ia(d, S, c):
    cx = cy = S // 2
    for r, a in ((150, 0), (60, 1)):
        pts = []
        import math
        for k in range(8):
            rr = r if k % 2 == 0 else r * 0.32; ang = math.pi / 2 + k * math.pi / 4
            pts.append((cx + (-110 if a else 0) + rr * math.cos(ang) * (0.6 if a else 1), cy + (-110 if a else 0) - rr * math.sin(ang) * (0.6 if a else 1)))
        d.polygon(pts, fill=c)
def d_planilha(d, S, c):
    x0, y0, x1, y1 = 120, 130, 392, 382; d.rounded_rectangle([x0, y0, x1, y1], radius=24, outline=c, width=14)
    for k in (1, 2): d.line([(x0, y0 + k * 84), (x1, y0 + k * 84)], fill=c, width=10)
    d.line([(x0 + 100, y0), (x0 + 100, y1)], fill=c, width=10); d.rectangle([x0, y0, x1, y0 + 84], fill=c)
def d_resposta(d, S, c):
    d.rounded_rectangle([96, 140, 416, 340], radius=50, fill=c); d.polygon([(330, 330), (400, 400), (300, 340)], fill=c)
    d.line([(180, 240), (235, 290), (335, 190)], fill=(14, 18, 24), width=26, joint="curve")
def d_sino(d, S, c):
    d.pieslice([126, 110, 386, 380], 180, 360, fill=c); d.rectangle([126, 244, 386, 330], fill=c)
    d.rounded_rectangle([96, 320, 416, 360], radius=20, fill=c); d.ellipse([220, 362, 292, 430], fill=c); d.ellipse([236, 76, 276, 116], fill=c)

if __name__ == "__main__":
    cel_noite(); cel_visto(); cel_resposta(); note_fluxo()
    peca("whats", d_chat, VZAP); peca("ia", d_ia, (170, 120, 255)); peca("planilha", d_planilha, (60, 200, 120))
    peca("resposta", d_resposta, (80, 170, 255)); peca("sino", d_sino, AMBAR)
    print("ok", sorted(os.listdir(f"{AQUI}/tex")))
