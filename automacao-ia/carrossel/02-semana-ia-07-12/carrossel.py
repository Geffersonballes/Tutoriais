"""Carrossel 02 (sáb 12/12, 12:15) — A semana da IA em 5 notícias (07 a 12/12), formato BALLES, 1080x1350, 7 lâminas. 0 crédito. Uso: python3 carrossel.py"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from painel import *
CW_, CH_ = 1080, 1350
LOGO = Image.open(os.path.join(AQUI, "..", "..", "motor", "marca", "balles_b.png")).convert("RGBA")

def fundo(w=CW_, h=CH_):
    im = Image.new("RGB", (w, h), NAVY0); d = ImageDraw.Draw(im)
    for y in range(h):
        k = max(0, 1 - abs(y - h * 0.4) / (h * 0.6)); d.line([(0, y), (w, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(NAVY0, NAVY1)))
    im = im.convert("RGBA"); g = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
    for x in range(0, w, 54): dg.line([(x, 0), (x, h)], fill=(60, 90, 150, 22))
    for y in range(0, h, 54): dg.line([(0, y), (w, y)], fill=(60, 90, 150, 22))
    im.alpha_composite(g)
    for cx, cy, r, c in [(w * 0.85, h * 0.12, 160, CIANO), (w * 0.1, h * 0.9, 200, ROSA)]:
        s = Image.new("RGBA", (r * 4, r * 4), (0, 0, 0, 0)); ImageDraw.Draw(s).ellipse([r, r, 3 * r, 3 * r], fill=c + (40,))
        im.alpha_composite(s.filter(ImageFilter.GaussianBlur(r * 0.6)), (int(cx - 2 * r), int(cy - 2 * r)))
    return im

def topo(im, n, tot=7):
    d = ImageDraw.Draw(im); lg = LOGO.resize((int(LOGO.width * 70 / LOGO.height), 70), Image.LANCZOS)
    im.alpha_composite(lg, (56, 52)); xt = 56 + int(lg.width * 0.9) + 6
    d.text((xt, 50), "BALLES", font=fonte(40, "Bold"), fill=BRANCO); w = d.textlength("BALLES ", font=fonte(40, "Bold"))
    d.text((xt + w, 50), "TECH", font=fonte(40, "Medium"), fill=CIANO); d.text((xt + 2, 98), espacado("@geffersonballes"), font=fonte(16, "SemiBold"), fill=TXT2)
    s = f"{n}/{tot}"; f = fonte(26, "Bold"); ws = d.textlength(s, font=f)
    d.rounded_rectangle([CW_ - 56 - ws - 40, 62, CW_ - 56, 112], radius=25, fill=CARD, outline=BORDA, width=2); d.text((CW_ - 56 - ws - 20, 71), s, font=f, fill=TXT2)

def rodape(im, txt="arrasta pro lado →"):
    d = ImageDraw.Draw(im); f = fonte(24, "SemiBold")
    d.text((56, CH_ - 76), "Conteúdo feito com auxílio de IA", font=fonte(20, "Medium"), fill=TXT3)
    w = d.textlength(txt, font=f); d.text((CW_ - 56 - w, CH_ - 80), txt, font=f, fill=CIANO)

def card(im, x, y, w, h):
    sh = Image.new("RGBA", (w + 120, h + 120), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([60, 74, w + 60, h + 74], radius=34, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)), (x - 60, y - 60))
    d = ImageDraw.Draw(im); d.rounded_rectangle([x, y, x + w, y + h], radius=30, fill=CARD, outline=BORDA, width=2); return d

NOT = [  # nome, ícone, cor, dia, o que foi, o que muda, (status, bom?), fonte
 ("Nano Banana 3", "G", "azul", "ter 08/12", "O Google lançou seu editor de fotos com IA mais preciso.", ["Toca no objeto e edita só ele", "Tira o fundo da foto", "Troca o texto da imagem"], ("No app Gemini, liberando no mundo todo", True), "Fonte: blog do Google e Ars Technica"),
 ("Microsoft", "M", "ciano", "ter 08/12", "O presidente Brad Smith disse que a IA está escapando do controle.", ["Pediu lei mais dura nos EUA", "Comparou com aviação e nuclear", "Quer regra já em 2027"], ("Não muda nada no seu app por enquanto", True), "Fonte: blog da Microsoft e The Verge"),
 ("Canva Cora", "C", "rosa", "ter 08/12", "Um agente só que cria e edita post, vídeo e apresentação.", ["Você pede, ele monta o projeto", "Puxa conteúdo do Gmail e Notion", "Tudo fica editável no Canva"], ("Chegando nos planos grátis e Pro", True), "Fonte: TechCrunch e 9to5Mac"),
 ("Midjourney V9", "V", "roxo", "qua 09/12", "Nova versão do gerador de imagens virou a padrão.", ["Ampliação em 4K", "Prévia enquanto você digita", "Modo que pensa antes de criar"], ("Só nos planos pagos do Midjourney", False), "Fonte: The Decoder e Alpha Signal"),
 ("GPT-6.3 Astra", "A", "verde", "sex 11/12", "O ChatGPT ganhou um cérebro novo que entende vídeo e áudio.", ["Manda um vídeo e pergunta", "3x mais uso no plano Plus", "E o aparelho da OpenAI ficou pra 2027"], ("Só nos planos pagos; no grátis ainda não", False), "Fonte: blog da OpenAI e Fortune")]

def lamina_capa():
    im = fundo(); topo(im, 1); d = ImageDraw.Draw(im)
    d.text((56, 220), espacado("de 07 a 12/12"), font=fonte(26, "Bold"), fill=AMBAR)
    for i, (s, c) in enumerate([("A semana da IA", BRANCO), ("em 5 notícias", BRANCO), ("que importam", CIANO)]):
        d.text((56, 280 + i * 108), s, font=fonte(92, "ExtraBold"), fill=c)
    d = card(im, 56, 640, CW_ - 112, 520)
    for i, (nome, ic, cor, dia, *_r) in enumerate(NOT):
        y = 680 + i * 94; icone(d, 90, y, cor, ic, 64); d.text((180, y + 10), nome, font=fonte(40, "Bold"), fill=BRANCO)
        f = fonte(24, "Bold"); tg = dia; w = d.textlength(tg, font=f)
        d.rounded_rectangle([CW_ - 96 - w - 36, y + 12, CW_ - 96, y + 56], radius=14, fill=CARD, outline=BORDA, width=2); d.text((CW_ - 96 - w - 18, y + 19), tg, font=f, fill=TXT2)
    rodape(im); return im

def quebra(d, txt, f, larg):
    linhas, cur = [], ""
    for w in txt.split():
        if d.textlength((cur + " " + w).strip(), font=f) > larg: linhas.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return linhas + [cur]

def lamina_not(i):
    nome, ic, cor, dia, oque, muda, (st, bom), fonte_ = NOT[i]
    im = fundo(); topo(im, i + 2); d = ImageDraw.Draw(im)
    icone(d, 56, 190, cor, ic, 110); d.text((190, 196), espacado(f"notícia {i + 1} de 5 · {dia}"), font=fonte(24, "Bold"), fill=TXT2)
    f = fonte(72, "ExtraBold"); d.text((190, 230), nome, font=f if d.textlength(nome, font=f) < 820 else fonte(58, "ExtraBold"), fill=BRANCO)
    d = card(im, 56, 360, CW_ - 112, 230); rotulo(d, 90, 392, "o que foi")
    for k, l in enumerate(quebra(d, oque, fonte(38, "Bold"), CW_ - 200)): d.text((90, 440 + k * 52), l, font=fonte(38, "Bold"), fill=BRANCO)
    d = card(im, 56, 620, CW_ - 112, 330); titulo_secao(d, 90, 650, "O que muda", tam=36)
    for k, u in enumerate(muda):
        y = 720 + k * 70; d.ellipse([96, y + 12, 120, y + 36], fill=ICONE[cor][0]); d.text((140, y), u, font=fonte(36, "SemiBold"), fill=BRANCO)
    d = card(im, 56, 980, CW_ - 112, 170); cc = VERDE if bom else AMBAR; d.rounded_rectangle([56, 980, 66, 1150], radius=4, fill=cc)
    d.text((90, 1006), "ONDE TEM", font=fonte(30, "ExtraBold"), fill=cc)
    f = fonte(30, "SemiBold")
    if d.textlength(st, font=f) > CW_ - 200: f = fonte(int(30 * (CW_ - 200) / d.textlength(st, font=f)), "SemiBold")
    d.text((90, 1060), st, font=f, fill=BRANCO); d.text((90, 1104), fonte_, font=fonte(22, "Medium"), fill=TXT3)
    rodape(im); return im

def lamina_cta():
    im = fundo(); topo(im, 7); d = ImageDraw.Draw(im)
    for i, (s, c) in enumerate([("Qual dessas", BRANCO), ("foi a maior?", CIANO)]): d.text((56, 220 + i * 104), s, font=fonte(88, "ExtraBold"), fill=c)
    d = card(im, 56, 480, CW_ - 112, 250); icone(d, 90, 516, "azul", "?", 70)
    d.text((190, 520), "Comenta o número aqui embaixo", font=fonte(38, "Bold"), fill=BRANCO)
    d.text((190, 574), "e manda esse post pra quem", font=fonte(32, "Medium"), fill=TXT2); d.text((190, 616), "não acompanhou a semana.", font=fonte(32, "Medium"), fill=TXT2)
    d = card(im, 56, 760, CW_ - 112, 300); icone(d, 90, 796, "ciano", "↗", 70)
    d.text((190, 800), "Segue pra ver as novidades", font=fonte(40, "Bold"), fill=BRANCO)
    d.text((190, 856), "de IA de amanhã, sem enrolação.", font=fonte(32, "Medium"), fill=TXT2)
    d.rounded_rectangle([90, 940, CW_ - 90, 1030], radius=24, fill=(12, 52, 60), outline=CIANO, width=3)
    f = fonte(40, "ExtraBold"); s = "SEGUE @GEFFERSONBALLES"; w = d.textlength(s, font=f); d.text(((CW_ - w) / 2, 961), s, font=f, fill=CIANO)
    rodape(im, "salva pra ler depois"); return im

if __name__ == "__main__":
    lams = [lamina_capa()] + [lamina_not(i) for i in range(5)] + [lamina_cta()]
    for i, l in enumerate(lams): l.convert("RGB").save(f"{AQUI}/lamina_{i + 1}.jpg", quality=94)
    prev = Image.new("RGB", (270 * 7 + 80, 338 + 20), (0, 0, 0))
    for i, l in enumerate(lams): prev.paste(l.convert("RGB").resize((270, 338)), (10 + i * 280, 10))
    prev.save(f"{AQUI}/previa.jpg", quality=88)
    print("ok")
