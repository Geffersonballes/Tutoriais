"""Composição do vídeo 01 da série Automação Peça por Peça: quadros 3D + camadas 2D + áudio.
Uso:
  python3 compor.py previa          -> usa frames_previa/ (540x960, passo 2), gera previa.mp4
  python3 compor.py                 -> usa frames/ (1080x1920), gera final.mp4
  python3 compor.py capa           -> capa.jpg (gancho em 3 s, sem legenda)
  python3 compor.py teste 1.5 12    -> salva teste2d_<s>.png"""
import os, sys, subprocess, math
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "empreendedorismo", "motor"))
from video import *  # Video, chip_fonte, entra + visual (W, H, cores, fonte, ...)

V = Video(AQUI, subst=[
    ("dez da noite", "22h"), ("trinta a cinquenta e um por cento", "30 a 51%"), ("cinco minutos", "5 minutos"),
    ("seis em cada dez", "6 em cada 10"), ("quinhentos mililitros", "500 ml"), ("inteligência artificial", "IA")], cauda=1.5)
INI, tw = V.ini, V.tw
MODO = sys.argv[1] if len(sys.argv) > 1 else "final"
PASTAS = [f"{AQUI}/frames", f"{AQUI}/frames_previa"] if MODO != "previa" else [f"{AQUI}/frames_previa"]
SERIE = "AUTOMAÇÃO PEÇA POR PEÇA"

def base3d(t):
    f = int(round(t * FPS)) + 1
    for p in PASTAS:
        for g in (f, f - 1, f + 1, f - 2):
            arq = f"{p}/{g:05d}.png"
            if os.path.exists(arq):
                im = Image.open(arq).convert("RGB")
                return im if im.size == (W, H) else im.resize((W, H), Image.LANCZOS)
    return fundo()

_sombra = None
def sombra_topo(im):
    global _sombra
    if _sombra is None:
        _sombra = Image.new("L", (W, H), 0); d = ImageDraw.Draw(_sombra)
        for y in range(0, 950): d.line([(0, y), (W, y)], fill=int(210 * (1 - y / 950) ** 1.4))
    im.paste((5, 8, 12), (0, 0), _sombra)

def pilula(d, y, txt, f, cor_txt, cor_fundo, pad=24):
    ln = d.textlength(txt, font=f); a = f.size
    d.rounded_rectangle([540 - ln / 2 - pad, y - 10, 540 + ln / 2 + pad, y + a + 14], radius=(a + 24) // 2, fill=cor_fundo)
    texto_centro(d, y, txt, f, cor_txt)

def cartao_num(im, t, t0, valor, rot, cor, y=210):
    """Cartão do alto com o número grande que entra junto com a fala."""
    d = ImageDraw.Draw(im); q = entra(t, t0, 0.35); yy = y + int(36 * (1 - q))
    d.rounded_rectangle([70, yy, 1010, yy + 360], radius=36, fill=BG2, outline=cor, width=4)
    texto_centro(d, yy + 40, valor, fonte(int(150 * (0.9 + 0.1 * q)), "Black"), cor)
    texto_centro(d, yy + 230, rot, fonte(44, "ExtraBold"), BRANCO)

def cena0(im, t):
    """Gancho: tudo na tela antes dos 3 s."""
    d = ImageDraw.Draw(im)
    texto_centro(d, 190, "CLIENTE MANDOU MENSAGEM ÀS 22h", fonte(54, "ExtraBold"), BRANCO)
    if t >= 0.5:
        q = entra(t, 0.5, 0.3); texto_centro(d, 268 + int(30 * (1 - q)), "QUEM RESPONDEU?", fonte(100, "Black"), AMBAR)
    if t >= 2.2:
        q = entra(t, 2.2, 0.25); esc = 1 + 0.15 * (1 - q); f = fonte(int(128 * esc), "Black"); txt = "54 a 56%"
        larg = d.textlength(txt, font=f); y = 430
        d.rounded_rectangle([540 - larg / 2 - 50, y - 16, 540 + larg / 2 + 50, y + 170 * esc], radius=40, fill=(18, 150, 82))
        texto_centro(d, y, txt, f, BRANCO)
        texto_centro(d, 625, "compram à noite ou de madrugada", fonte(44, "ExtraBold"), BRANCO)
    if t >= 2.5:
        pilula(d, 708, "Fonte: CX Trends e E-commerce Trends 2026 (Octadesk + Opinion Box)", fonte(28, "SemiBold"), CINZA, BG2)

def relogio(im, t, t0, t1, cx=540, cy=820, r=150):
    """Relógio que corre de 0:00 a 5:00 enquanto a fala explica a espera."""
    d = ImageDraw.Draw(im); p = max(0, min(1, (t - t0) / max(0.1, t1 - t0)))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BG2, outline=GRADE, width=14)
    if p > 0: d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * p, fill=AMBAR, width=14)
    seg = int(300 * p); texto_centro(d, cy - 48, f"{seg // 60}:{seg % 60:02d}", fonte(84, "Black"), BRANCO, x=cx)

def cena1(im, t):
    cartao_num(im, t, tw(1, "trinta"), "30 a 51%", "acham ideal resposta em até 5 min", AMBAR)
    relogio(im, t, tw(1, "trinta"), tw(1, "minutos") + 0.4)

def cena2(im, t):
    if t >= tw(2, "mais"): cartao_num(im, t, tw(2, "mais"), "62 a 67%", "já desistiram de uma compra", VERM)
    else:
        d = ImageDraw.Draw(im); q = entra(t, INI[2], 0.3)
        texto_centro(d, 230 + int(30 * (1 - q)), "NINGUÉM RESPONDEU", fonte(86, "Black"), VERM)
        texto_centro(d, 340, "o cliente foi pro concorrente", fonte(44, "ExtraBold"), BRANCO)

PASSOS = [("1", "Mensagem chega", (3, "whatsapp")), ("2", "IA entende o pedido", (3, "inteligência")),
          ("3", "Confere preço e estoque", (3, "confere")), ("4", "Responde em segundos", (3, "responde", 1)),
          ("5", "Te avisa se for complicado", (4, "avisa"))]
CORP = [(37, 211, 102), (170, 120, 255), (60, 200, 120), (80, 170, 255), AMBAR]
def lista_passos(im, t):
    d = ImageDraw.Draw(im)
    texto_centro(d, 185, "PEÇA POR PEÇA", fonte(76, "Black"), BRANCO)
    for k, ((n, txt, ref), cor) in enumerate(zip(PASSOS, CORP)):
        t0 = tw(*ref)
        if t < t0 - 0.1: continue
        q = entra(t, t0 - 0.1, 0.3); y = 290 + k * 92; x = 120 + int(-40 * (1 - q))
        d.rounded_rectangle([x, y, x + 64, y + 64], radius=18, fill=cor)
        d.text((x + 32, y + 32), n, font=fonte(40, "Black"), fill=BG, anchor="mm")
        d.text((x + 90, y + 6), txt, font=fonte(46, "ExtraBold"), fill=BRANCO)

def cena4(im, t):
    if t < tw(4, "exemplo"): lista_passos(im, t); return
    d = ImageDraw.Draw(im); q = entra(t, tw(4, "exemplo"), 0.3)
    texto_centro(d, 200 + int(30 * (1 - q)), "EXEMPLO*", fonte(90, "Black"), VERDE)
    texto_centro(d, 315, "respondeu às 22:14, com o preço", fonte(44, "ExtraBold"), BRANCO)

def cena5(im, t):
    d = ImageDraw.Draw(im)
    texto_centro(d, 200, "QUER VER MONTADA", fonte(76, "Black"), BRANCO)
    texto_centro(d, 290, "NO SEU NEGÓCIO?", fonte(76, "Black"), BRANCO)
    if t >= tw(5, "comenta") - 0.1:
        q = entra(t, tw(5, "comenta") - 0.1, 0.25); esc = 1 + 0.12 * (1 - q)
        pilula(d, 420, "COMENTA", fonte(int(70 * esc), "Black"), BRANCO, BG2, 40)
        pilula(d, 540, "AUTOMAÇÃO", fonte(int(110 * esc), "Black"), BG, VERDE, 50)

FONTES = {0: "", 1: "Fonte: CX Trends 2026 (Octadesk + Opinion Box) e infográfico Octadesk/Opinion Box 2025",
          2: "Fonte: Opinion Box (desistência no WhatsApp: 62%) e CX Trends 2026 (compras online: 67%)",
          3: "", 4: "* exemplo ilustrativo: preço e tempo de resposta variam", 5: ""}

def quadro(t):
    seg = V.seg(t); im = base3d(t)
    sombra_topo(im); cabecalho(im, "ATENDIMENTO 24 h", serie=SERIE)
    [cena0, cena1, cena2, lista_passos, cena4, cena5][seg](im, t)
    if FONTES.get(seg) and not (seg == 4 and t < tw(4, "exemplo")): chip_fonte(im, FONTES[seg])
    legenda(im, V.pal, t)
    return V.transicao(im, t, range(1, 6))

if __name__ == "__main__":
    if MODO == "capa":  # capa do Reel: gancho completo (3 s), sem a legenda falada
        t = 3.0; im = base3d(t); sombra_topo(im); cabecalho(im, "ATENDIMENTO 24 h", serie=SERIE); cena0(im, t)
        im.save(f"{AQUI}/capa.jpg", quality=92); print("ok capa.jpg"); sys.exit()
    if MODO == "teste":
        for s in sys.argv[2:]: quadro(float(s)).save(f"{AQUI}/teste2d_{s}.png")
        sys.exit()
    saida = f"{AQUI}/previa.mp4" if MODO == "previa" else f"{AQUI}/final.mp4"
    pops = [2.2] + [tw(*r) for _, _, r in PASSOS] + [tw(5, "comenta")]
    a = V.audio(cortes=[INI[k] for k in range(1, 6)], pops=pops, riser_ate=INI[3])
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", a, "-vf", "vignette=a=PI/5,noise=alls=3:allf=t+u", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for f in range(int(V.dur * FPS)): ff.stdin.write(quadro(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("ok", saida, round(V.dur, 1), "s")
