"""Composição do vídeo "Corte de R$ 40 na barbearia do bairro: quanto sobra?": quadros 3D + fotos reais + camadas 2D + áudio.
Uso:
  python3 compor.py previa          -> usa frames_previa/ (540x960, passo 2), gera previa.mp4
  python3 compor.py                 -> usa frames/ (1080x1920), gera final.mp4
  python3 compor.py capa            -> capa.jpg (gancho completo em 3 s, sem legenda)
  python3 compor.py teste 1.5 30    -> salva teste2d_<s>.png"""
import os, sys, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from video import *  # Video, chip_fonte, entra + visual (W, H, cores, fonte, brl, barras...)

V = Video(AQUI, subst=[
    ("vinte e nove reais e quarenta", "R$ 29,40"), ("vinte e nove e quarenta", "R$ 29,40"), ("quarenta reais", "R$ 40"),
    ("um a dois vírgula quatro por cento", "1 a 2,4%"), ("cinquenta e seis centavos", "R$ 0,56"), ("três reais", "R$ 3"),
    ("mil reais", "R$ 1.000"), ("cento e sessenta", "160"), ("seis e vinte e cinco", "R$ 6,25"), ("dois mil e vinte e seis", "2026"),
    ("oitenta e seis reais e cinco centavos", "R$ 86,05"), ("cinquenta e quatro centavos", "R$ 0,54"), ("uns vinte e cinco", "uns 25 centavos"),
    ("quarenta minutos", "40 minutos"), ("quarenta e quatro reais", "R$ 44"), ("cento e setenta e seis", "176"),
    ("vinte e seis e setenta", "R$ 26,70"), ("décimo terceiro", "13º")], cauda=1.5)
INI, tw = V.ini, V.tw
MODO = sys.argv[1] if len(sys.argv) > 1 else "final"
PASTAS = [f"{AQUI}/frames", f"{AQUI}/frames_previa"] if MODO != "previa" else [f"{AQUI}/frames_previa"]
FOTOS = {2: "ferramentas", 3: "cadeiras", 7: "cadeira_vazia"}
_fotos = {}

def base3d(t):
    f = int(round(t * FPS)) + 1
    for p in PASTAS:
        for g in (f, f - 1, f + 1, f - 2):
            arq = f"{p}/{g:05d}.png"
            if os.path.exists(arq):
                im = Image.open(arq).convert("RGB")
                return im if im.size == (W, H) else im.resize((W, H), Image.LANCZOS)
    return fundo()

def foto(seg, t):
    """Foto real em tela cheia, recortada em 9:16, com zoom lento (Ken Burns) e um pouco escurecida."""
    if seg not in _fotos:
        im = Image.open(f"{AQUI}/fotos/{FOTOS[seg]}.jpg").convert("RGB"); w, h = im.size
        if w / h > W / H: nw = int(h * W / H); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else: nh = int(w * H / W); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
        _fotos[seg] = im.resize((int(W * 1.12), int(H * 1.12)), Image.LANCZOS)
    big = _fotos[seg]; p = max(0, min(1, (t - INI[seg]) / max(1, V.fim[seg] - INI[seg])))
    z = 1.12 - 0.1 * p; ww, hh = int(W * z), int(H * z)
    x0 = (big.width - ww) // 2; y0 = (big.height - hh) // 2
    im = big.crop((x0, y0, x0 + ww, y0 + hh)).resize((W, H), Image.BILINEAR)
    return Image.blend(im, Image.new("RGB", (W, H), BG), 0.35)

_sombra = None
def sombra_topo(im):
    global _sombra
    if _sombra is None:
        _sombra = Image.new("L", (W, H), 0); d = ImageDraw.Draw(_sombra)
        for y in range(0, 1000): d.line([(0, y), (W, y)], fill=int(215 * (1 - y / 1000) ** 1.3))
    im.paste((5, 8, 12), (0, 0), _sombra)

def escurecer(im, a): return Image.blend(im, Image.new("RGB", (W, H), BG), a) if a > 0 else im

def pilula(d, y, txt, f, cor_txt, cor_fundo, pad=26):
    ln = d.textlength(txt, font=f); a = f.size
    d.rounded_rectangle([540 - ln / 2 - pad, y - 12, 540 + ln / 2 + pad, y + a + 16], radius=(a + 28) // 2, fill=cor_fundo)
    texto_centro(d, y, txt, f, cor_txt)

# ---------- cupom compacto que vai imprimindo os custos (cenas 1 a 4) ----------
ITENS = [("Taxa no débito (1,4%*)", 0.56, (1, "cinquenta")), ("Produtos*", 3.00, (2, "três")),
         ("Aluguel da cadeira*", 6.25, (3, "seis")), ("DAS MEI", 0.54, (4, "cinquenta")), ("Energia*", 0.25, (4, "vinte", 1))]
def cupom_corte(im, t, x=90, y=170, larg=900):
    ativos = [(desc, v, tw(*ref)) for desc, v, ref in ITENS if t >= tw(*ref) - 0.05]
    sobra = 40 - sum(v for _, v, _ in ativos)
    n = 2 + len(ativos); alt = 96 + 54 * n
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle([x + 12, y + 16, x + larg + 12, y + alt + 16], fill=(0, 0, 0, 120))
    L = L.filter(ImageFilter.GaussianBlur(14)); d = ImageDraw.Draw(L)
    pts = [(x, y), (x + larg, y), (x + larg, y + alt)] + [(x + larg * k / 24, y + alt + (12 if k % 2 else 0)) for k in range(24, -1, -1)]
    d.polygon(pts, fill=PAPEL + (255,))
    fm = fonte(30, "Bold", mono=True); fr = fonte(28, "Regular", mono=True)
    texto_centro(d, y + 26, "CUPOM — CORTE DE CABELO", fm, TINTA, x=x + larg // 2)
    d.line([(x + 36, y + 76), (x + larg - 36, y + 76)], fill=(170, 165, 155), width=2)
    yy = y + 92
    def linha(desc, val, cor, f, prog=1.0):
        d.text((x + 36, yy), desc, font=f, fill=cor); d.text((x + larg - 36, yy), val, font=fm, fill=cor, anchor="ra")
        if prog < 1: d.rectangle([x + 36 + (larg - 72) * prog, yy - 4, x + larg - 26, yy + 44], fill=PAPEL + (255,))
    linha("Corte", brl(40), TINTA, fm); yy += 54
    for desc, v, t0 in ativos:
        linha(desc, "- " + brl(v), (200, 50, 40), fr, ease(min(1, (t - t0 + 0.05) / 0.4))); yy += 54
    d.line([(x + 36, yy - 8), (x + larg - 36, yy - 8)], fill=(170, 165, 155), width=2)
    linha("SOBRA", brl(sobra), (20, 140, 70), fm)
    im.paste(L, (0, 0), L)
    return y + alt + 20

def cartao(im, t, t0, y, linhas, cor):
    """Cartão escuro no meio da tela: linhas = [(texto, tamanho, peso, cor)]."""
    d = ImageDraw.Draw(im); q = entra(t, t0, 0.35); yy = y + int(30 * (1 - q))
    alt = 40 + sum(tam + 22 for _, tam, _, _ in linhas)
    d.rounded_rectangle([70, yy, 1010, yy + alt], radius=32, fill=BG2, outline=cor, width=4)
    yy += 28
    for txt, tam, peso, c in linhas:
        texto_centro(d, yy, txt, fonte(tam, peso), c); yy += tam + 22

# ---------- cenas ----------
def cena0(im, t, capa=False):
    d = ImageDraw.Draw(im)
    texto_centro(d, 180, "CORTE DE R$ 40", fonte(108, "Black"), BRANCO)
    texto_centro(d, 310, "SOBRA QUANTO PRO BARBEIRO?", fonte(56, "ExtraBold"), AMBAR)
    if t >= 2.0:
        q = entra(t, 2.0, 0.25); esc = 1 + 0.15 * (1 - q); f = fonte(int(130 * esc), "Black"); txt = "R$ 29,40*"
        larg = d.textlength(txt, font=f); y = 420
        d.rounded_rectangle([540 - larg / 2 - 50, y - 16, 540 + larg / 2 + 50, y + 172 * esc], radius=40, fill=(18, 150, 82))
        texto_centro(d, y, txt, f, BRANCO)
        texto_centro(d, 620, "por corte", fonte(46, "ExtraBold"), BRANCO)
    if t >= max(2.6, tw(0, "mas") - 0.1) or capa:
        pilula(d, 710, "mas a hora real vale bem menos", fonte(44, "ExtraBold"), BG, AMBAR)

def cena1(im, t):
    cupom_corte(im, t)
    if t >= tw(1, "débito") - 0.1:
        cartao(im, t, tw(1, "débito") - 0.1, 470, [("DÉBITO: 1 a 2,4%", 60, "Black", AZUL), ("PIX: 0 a 0,9%", 46, "ExtraBold", VERDE)], AZUL)

def cena3(im, t):
    cupom_corte(im, t)
    if t >= tw(3, "em") - 0.1:
        cartao(im, t, tw(3, "em") - 0.1, 640, [("R$ 1.000* ÷ 160 cortes*", 54, "Black", BRANCO), ("= R$ 6,25 por corte", 50, "ExtraBold", AMBAR)], AMBAR)

def cena4(im, t):
    cupom_corte(im, t)
    if t < tw(4, "luz") - 0.1:
        cartao(im, t, INI[4], 640, [("DAS MEI SERVIÇOS 2026", 44, "ExtraBold", CINZA), ("R$ 86,05/mês ÷ 160", 58, "Black", BRANCO),
                                    ("= R$ 0,54 por corte", 50, "ExtraBold", AMBAR)], AMBAR)
    else:
        cartao(im, t, tw(4, "luz") - 0.1, 700, [("LUZ DO SECADOR*", 44, "ExtraBold", CINZA), ("≈ 0,2 kWh* = R$ 0,25*", 56, "Black", BRANCO)], AMBAR)

def cena5(im, t):
    d = ImageDraw.Draw(im); q = entra(t, INI[5], 0.3); esc = 1 + 0.2 * (1 - q)
    texto_centro(d, 220, "SOBRAM", fonte(64, "ExtraBold"), BRANCO)
    f = fonte(int(190 * esc), "Black"); txt = "R$ 29,40"; larg = d.textlength(txt, font=f)
    d.rounded_rectangle([540 - larg / 2 - 50, 320, 540 + larg / 2 + 50, 320 + 250 * esc], radius=46, fill=(18, 150, 82))
    texto_centro(d, 334, txt, f, BRANCO)
    texto_centro(d, 620, "por corte · 73,5% do preço", fonte(46, "ExtraBold"), BRANCO)

def cena6(im, t):
    d = ImageDraw.Draw(im)
    texto_centro(d, 200, "QUANTO VALE A HORA?", fonte(74, "Black"), BRANCO)
    itens = [("Por hora na cadeira (1,5 corte/h*)", 44.10, AZUL)]
    if t >= tw(6, "ninguém") - 0.1: itens.append(("Por hora de porta aberta", 26.73, VERDE))
    barras(im, itens, min(1, (t - tw(6, "dá") + 0.2) / 1.2), y=360, maxv=44.10)
    if t >= tw(6, "ninguém"): texto_centro(d, 900, "160 cortes* em 176 h* (8 h × 22 dias*)", fonte(38, "SemiBold"), CINZA)

def cena7(im, t):
    d = ImageDraw.Draw(im)
    for k, (txt, ref) in enumerate((("SEM FÉRIAS", "férias"), ("SEM 13º", "décimo"), ("SEM DESGASTE DA MÁQUINA", "desgaste"))):
        t0 = tw(7, ref) - 0.1
        if t >= t0:
            q = entra(t, t0, 0.3); pilula(d, 200 + k * 120 + int(20 * (1 - q)), txt, fonte(56, "Black"), BRANCO, (150, 40, 34))
    if t >= tw(7, "cadeira") - 0.1:
        q = entra(t, tw(7, "cadeira") - 0.1, 0.35)
        texto_centro(d, 640 + int(30 * (1 - q)), "CADEIRA VAZIA PESA", fonte(70, "Black"), AMBAR)
        texto_centro(d, 730 + int(30 * (1 - q)), "TANTO QUANTO O PREÇO", fonte(70, "Black"), AMBAR)

def cena8(im, t):
    d = ImageDraw.Draw(im)
    texto_centro(d, 200, "QUANTO CUSTA O CORTE", fonte(72, "Black"), BRANCO)
    texto_centro(d, 290, "NA SUA CIDADE?", fonte(72, "Black"), BRANCO)
    if t >= tw(8, "aluguel") - 0.1: texto_centro(d, 400, "e o aluguel da cadeira, bate?", fonte(46, "ExtraBold"), AMBAR)
    if t >= tw(8, "comenta") - 0.1:
        q = entra(t, tw(8, "comenta") - 0.1, 0.25); pilula(d, 520, "COMENTA AQUI", fonte(int(96 * (1 + 0.12 * (1 - q))), "Black"), BG, VERDE, 50)

FONTES = {1: "Taxas: tabelas oficiais SumUp, InfinitePay e PagBank (nov/2026)",
          2: "Foto: Pixabay · * exemplo, varia na sua cidade",
          3: "Foto: JJ Shev / Unsplash · * exemplo, varia na sua cidade",
          4: "DAS: Receita Federal e Agência Brasil (2026) · Luz: ANEEL e Canal Solar (2026)",
          5: "* inclui custos de exemplo, que variam na sua cidade",
          6: "* exemplo: 40 min por corte, 8 h por dia, 22 dias por mês",
          7: "Foto: Caio Coelho / Unsplash", 8: ""}

def quadro(t, capa=False):
    seg = 0 if capa else V.seg(t)
    im = foto(seg, t) if seg in FOTOS else base3d(t)
    if seg == 6: im = escurecer(im, 0.45)
    elif seg == 5: im = escurecer(im, 0.15)
    sombra_topo(im); cabecalho(im, "CONTAS REAIS")
    {0: lambda: cena0(im, t, capa), 1: lambda: cena1(im, t), 2: lambda: cupom_corte(im, t), 3: lambda: cena3(im, t),
     4: lambda: cena4(im, t), 5: lambda: cena5(im, t), 6: lambda: cena6(im, t), 7: lambda: cena7(im, t), 8: lambda: cena8(im, t)}[seg]()
    if capa: return im
    chip_fonte(im, FONTES.get(seg, ""))
    legenda(im, V.pal, t)
    return V.transicao(im, t, range(1, 9))

if __name__ == "__main__":
    if MODO == "capa":
        quadro(3.0, capa=True).save(f"{AQUI}/capa.jpg", quality=92); print("ok capa.jpg"); sys.exit()
    if MODO == "teste":
        for s in sys.argv[2:]: quadro(float(s)).save(f"{AQUI}/teste2d_{s}.png")
        sys.exit()
    saida = f"{AQUI}/previa.mp4" if MODO == "previa" else f"{AQUI}/final.mp4"
    pops = [2.0] + [tw(*r) for _, _, r in ITENS] + [INI[5], tw(6, "ninguém"), tw(8, "comenta")]
    a = V.audio(cortes=[INI[k] for k in range(1, 9)], pops=pops, riser_ate=INI[5])
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", a, "-vf", "vignette=a=PI/5,noise=alls=3:allf=t+u", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for f in range(int(V.dur * FPS)): ff.stdin.write(quadro(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("ok", saida, round(V.dur, 1), "s")
