"""Carrossel 01 (qua 09/12) — 5 IAs grátis pra usar hoje, formato BALLES, 1080x1350, 7 lâminas.
Também gera as 3 capas de destaque (perfil/destaques/). 0 crédito. Uso: python3 carrossel.py"""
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

IAS = [  # nome, ícone, cor, faz, use pra, grátis, fonte
 ("ChatGPT", "C", "verde", "Escreve, resume e responde qualquer pergunta.", ["Responder cliente no WhatsApp", "Escrever post e legenda", "Tirar dúvida rápida"], "Conversa por texto sem limite; imagens e arquivos com limite.", "Fonte: TechRepublic e Engadget (2026)"),
 ("Gemini", "G", "azul", "A IA do Google, ligada ao Gmail, Agenda e Docs.", ["Resumir e-mail longo", "Planejar a semana", "Pesquisar com fonte"], "Tem plano gratuito; os pagos dão mais uso.", "Fonte: Google e Olhar Digital"),
 ("Gemini Notebook", "N", "roxo", "O antigo NotebookLM: lê seus PDFs e responde só com base neles.", ["Resumir contrato ou apostila", "Estudar um assunto", "Tirar dúvida de um manual"], "Grátis: 50 fontes por caderno e 50 perguntas por dia.", "Fonte: Hora de Codar e Tecnoblog (2026)"),
 ("Meta AI", "M", "ciano", "Fica dentro do WhatsApp que você já usa.", ["Tirar dúvida sem sair da conversa", "Criar imagem simples", "Pesquisar algo rápido"], "Grátis no WhatsApp, Instagram e Facebook.", "Fonte: Meta e ToolQuestor"),
 ("Canva", "C", "rosa", "Cria post, apresentação e arte com IA.", ["Post para o Instagram", "Cardápio e panfleto", "Apresentação rápida"], "Plano grátis com até 20 usos de IA por mês.", "Fonte: Central de ajuda do Canva (2026)")]

def lamina_capa():
    im = fundo(); topo(im, 1); d = ImageDraw.Draw(im)
    d.text((56, 220), espacado("salva esse post"), font=fonte(26, "Bold"), fill=AMBAR)
    for i, (s, c) in enumerate([("5 IAs grátis", BRANCO), ("que fazem metade", BRANCO), ("do seu trabalho", CIANO)]):
        d.text((56, 280 + i * 108), s, font=fonte(92, "ExtraBold"), fill=c)
    d = card(im, 56, 640, CW_ - 112, 520)
    for i, (nome, ic, cor, *_r) in enumerate(IAS):
        y = 680 + i * 94; icone(d, 90, y, cor, ic, 64); d.text((180, y + 10), nome, font=fonte(40, "Bold"), fill=BRANCO)
        f = fonte(24, "Bold"); tg = "grátis"; w = d.textlength(tg, font=f)
        d.rounded_rectangle([CW_ - 96 - w - 36, y + 12, CW_ - 96, y + 56], radius=14, fill=VERDE_BG); d.text((CW_ - 96 - w - 18, y + 19), tg, font=f, fill=VERDE)
    rodape(im); return im

def lamina_ia(i):
    nome, ic, cor, faz, usos, gratis, fonte_ = IAS[i]
    im = fundo(); topo(im, i + 2); d = ImageDraw.Draw(im)
    icone(d, 56, 190, cor, ic, 110); d.text((190, 196), espacado(f"ia {i + 1} de 5"), font=fonte(24, "Bold"), fill=TXT2)
    f = fonte(72, "ExtraBold"); d.text((190, 230), nome, font=f if d.textlength(nome, font=f) < 820 else fonte(58, "ExtraBold"), fill=BRANCO)
    d = card(im, 56, 360, CW_ - 112, 230); rotulo(d, 90, 392, "o que faz")
    linhas, cur = [], ""
    for w in faz.split():
        if d.textlength((cur + " " + w).strip(), font=fonte(38, "Bold")) > CW_ - 200: linhas.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    linhas.append(cur)
    for k, l in enumerate(linhas): d.text((90, 440 + k * 52), l, font=fonte(38, "Bold"), fill=BRANCO)
    d = card(im, 56, 620, CW_ - 112, 330); titulo_secao(d, 90, 650, "Use pra", tam=36)
    for k, u in enumerate(usos):
        y = 720 + k * 70; d.ellipse([96, y + 12, 120, y + 36], fill=ICONE[cor][0]); d.text((140, y), u, font=fonte(36, "SemiBold"), fill=BRANCO)
    d = card(im, 56, 980, CW_ - 112, 170); d.rounded_rectangle([56, 980, 66, 1150], radius=4, fill=VERDE)
    d.text((90, 1006), "✓ GRÁTIS", font=fonte(30, "ExtraBold"), fill=VERDE)
    f = fonte(30, "SemiBold"); txt = gratis
    if d.textlength(txt, font=f) > CW_ - 200: f = fonte(int(30 * (CW_ - 200) / d.textlength(txt, font=f)), "SemiBold")
    d.text((90, 1060), txt, font=f, fill=BRANCO)
    d.text((90, 1104), fonte_, font=fonte(22, "Medium"), fill=TXT3)
    rodape(im); return im

def lamina_cta():
    im = fundo(); topo(im, 7); d = ImageDraw.Draw(im)
    for i, (s, c) in enumerate([("Qual dessas", BRANCO), ("você já usa?", CIANO)]): d.text((56, 220 + i * 104), s, font=fonte(88, "ExtraBold"), fill=c)
    d = card(im, 56, 480, CW_ - 112, 250); icone(d, 90, 516, "azul", "?", 70)
    d.text((190, 520), "Comenta o nome aqui embaixo", font=fonte(38, "Bold"), fill=BRANCO)
    d.text((190, 574), "e manda esse post pra quem", font=fonte(32, "Medium"), fill=TXT2); d.text((190, 616), "ainda faz tudo na mão.", font=fonte(32, "Medium"), fill=TXT2)
    d = card(im, 56, 760, CW_ - 112, 300); icone(d, 90, 796, "ciano", "↗", 70)
    d.text((190, 800), "Segue pra ver as novidades", font=fonte(40, "Bold"), fill=BRANCO)
    d.text((190, 856), "de IA de amanhã, sem enrolação.", font=fonte(32, "Medium"), fill=TXT2)
    d.rounded_rectangle([90, 940, CW_ - 90, 1030], radius=24, fill=(12, 52, 60), outline=CIANO, width=3)
    f = fonte(40, "ExtraBold"); s = "SEGUE @GEFFERSONBALLES"; w = d.textlength(s, font=f); d.text(((CW_ - w) / 2, 961), s, font=f, fill=CIANO)
    rodape(im, "salva pra usar depois"); return im

def destaque(nome, desenhar):
    im = Image.new("RGBA", (1080, 1920), NAVY0 + (255,)); bg = fundo(1080, 1920); im.alpha_composite(bg)
    d = ImageDraw.Draw(im); cx, cy = 540, 960
    for r, a in [(330, 40), (290, 255)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(CARD if a == 255 else CIANO) + (a,), outline=BORDA if a == 255 else None, width=4)
    desenhar(im, d, cx, cy)
    im.convert("RGB").save(os.path.join(AQUI, "..", "..", "perfil", "destaques", f"destaque_{nome}.jpg"), quality=94)

def d_ia(im, d, cx, cy):
    f = fonte(200, "ExtraBold"); w = d.textlength("IA", font=f); d.text((cx - w / 2, cy - 140), "IA", font=f, fill=CIANO)
    f2 = fonte(40, "Bold"); s = espacado("do dia"); w2 = d.textlength(s, font=f2); d.text((cx - w2 / 2, cy + 110), s, font=f2, fill=BRANCO)
def d_tut(im, d, cx, cy):
    d.rounded_rectangle([cx - 170, cy - 120, cx + 170, cy + 110], radius=30, outline=BRANCO, width=12)
    d.polygon([(cx - 40, cy - 60), (cx - 40, cy + 50), (cx + 60, cy - 5)], fill=ROSA)
    f2 = fonte(40, "Bold"); s = espacado("passo a passo"); w2 = d.textlength(s, font=f2); d.text((cx - w2 / 2, cy + 150), s, font=f2, fill=BRANCO)
def d_balles(im, d, cx, cy):
    lg = LOGO.resize((int(LOGO.width * 300 / LOGO.height), 300), Image.LANCZOS); im.alpha_composite(lg, (int(cx - lg.width * 0.42), cy - 170))
    f2 = fonte(40, "Bold"); s = espacado("balles tech"); w2 = d.textlength(s, font=f2); d.text((cx - w2 / 2, cy + 160), s, font=f2, fill=BRANCO)

if __name__ == "__main__":
    lams = [lamina_capa()] + [lamina_ia(i) for i in range(5)] + [lamina_cta()]
    for i, l in enumerate(lams): l.convert("RGB").save(f"{AQUI}/lamina_{i + 1}.jpg", quality=94)
    prev = Image.new("RGB", (270 * 7 + 80, 338 + 20), (0, 0, 0))
    for i, l in enumerate(lams): prev.paste(l.convert("RGB").resize((270, 338)), (10 + i * 280, 10))
    prev.save(f"{AQUI}/previa.jpg", quality=88)
    destaque("ia_do_dia", d_ia); destaque("tutoriais", d_tut); destaque("balles_tech", d_balles)
    print("ok")
