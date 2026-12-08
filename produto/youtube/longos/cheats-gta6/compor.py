"""Composição do longo 16:9 "Como os Cheats do GTA 6 Quebram o Jogo por Dentro (em 3D)" (1920x1080, 30 fps).
Quadros 3D (frames/00001.png…, do cena.py) + legenda palavra a palavra embaixo + título de cada peça + cartões de motion
graphics (tiktok-geopolitica/motor/cartoes.py, numa faixa à direita) + selo "Conteúdo gerado com IA" + trilha original,
efeitos e voz tratada (tiktok-geopolitica/motor/audio.py, mix -14 LUFS como nos Shorts). Sem pedido de like vertical.
Os últimos 20 s ficam limpos (só a cena do pôr do sol) para a tela final do YouTube.

Uso (dentro ou fora da pasta):
  python compor.py                 -> final.mp4 (o worker do PC roda isto depois do Blender)
  python compor.py capa            -> se já existir capa.jpg (ou capa/capa*.jpg), garante capa.jpg; senão não faz nada
  python compor.py teste t1 t2 …   -> teste2d_<t>.jpg (usa frames/ ou, na falta, a prévia mais próxima em preview/)
  python compor.py folha t1 … t12  -> folha_contato.jpg 6x2 com o compor aplicado sobre as prévias
  python compor.py previa [ini fim]-> previa.mp4 em 960x540 com as prévias (teste na nuvem; nada de render final aqui)
Ambiente: CRF (padrão 22), MAXRATE (padrão 6M: final.mp4 de ~5 min fica < 250 MB para o Picsart)."""
import os, sys, json, math, re, glob, shutil, subprocess, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFont

A = os.path.dirname(os.path.abspath(__file__))
MOTOR = os.path.abspath(os.path.join(A, "..", "..", "..", "..", "tiktok-geopolitica", "motor"))
sys.path.insert(0, MOTOR)
FONTS = os.path.join(MOTOR, "..", "assets", "fonts")
W, H, FPS = 1920, 1080, 30
MODO = sys.argv[1] if len(sys.argv) > 1 else "final"

LEG = json.load(open(os.path.join(A, "legendas.json"), encoding="utf-8"))
BLOCOS = json.load(open(os.path.join(A, "blocos.json"), encoding="utf-8"))
B = [(b["inicio"], b["fim"]) for b in BLOCOS]
FIM_NARR = B[-1][1]
DUR = round(FIM_NARR + 15.2, 2)          # igual ao cena.py (FIM)
TF = DUR - 20.0                          # início da tela final (20 s)

def fonte(tam, peso="ExtraBold", italico=False):
    f = ImageFont.truetype(os.path.join(FONTS, "Montserrat-Italic[wght].ttf" if italico else "Montserrat[wght].ttf"), tam)
    f.set_variation_by_axes([{"Medium": 500, "SemiBold": 600, "Bold": 700, "ExtraBold": 800, "Black": 900}[peso]]); return f

AMARELO = (255, 214, 10); BRANCO = (255, 255, 255); PRETO = (0, 0, 0); AZUL = (40, 140, 255); LARANJA = (255, 122, 31)
_norm = lambda s: re.sub(r"[^a-z0-9-]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
def T(i, palavra, n=0):
    hits = [x["s"] for x in LEG if x["seg"] == i and _norm(x["w"]) == _norm(palavra)]
    return hits[min(n, len(hits) - 1)]

# ---------------------------------------------------------------- legenda (grafia com números)
SUBST = [(("gta", "seis"), "GTA 6"), (("gta", "cinco"), "GTA 5"), (("sessenta",), "60"), (("três", "d"), "3D"),
         (("número", "um"), "nº 1"), (("número", "dois"), "nº 2"), (("número", "três"), "nº 3"), (("número", "quatro"), "nº 4"),
         (("cinco", "minutos"), "5 minutos"), (("dois", "motivos"), "2 motivos")]
PAL = []
i = 0
while i < len(LEG):
    x = LEG[i]; feito = False
    for seq, rep in SUBST:
        n = len(seq)
        if i + n <= len(LEG) and all(_norm(LEG[i + k]["w"]) == _norm(seq[k]) and LEG[i + k]["seg"] == x["seg"] for k in range(n)):
            pont = re.sub(r"[\wÀ-ÿ-]", "", LEG[i + n - 1]["w"])
            PAL.append({"w": rep + pont, "s": x["s"], "e": LEG[i + n - 1]["e"], "seg": x["seg"]}); i += n; feito = True; break
    if not feito:
        PAL.append(dict(x)); i += 1
# grupos de até 6 palavras / 34 caracteres, quebrando em pontuação
GRUPOS, g = [], []
for p in PAL:
    if g and (p["seg"] != g[-1]["seg"] or len(g) >= 6 or sum(len(q["w"]) + 1 for q in g) + len(p["w"]) > 34):
        GRUPOS.append(g); g = []
    g.append(p)
    if p["w"][-1:] in ".?!:,": GRUPOS.append(g); g = []
if g: GRUPOS.append(g)
F_LEG = fonte(62, "ExtraBold")
def legenda(d, t):
    for k, gr in enumerate(GRUPOS):
        fim = min(gr[-1]["e"] + 0.35, GRUPOS[k + 1][0]["s"] if k + 1 < len(GRUPOS) else 1e9)
        if gr[0]["s"] <= t < fim: break
    else:
        return
    larg = [d.textlength(p["w"], font=F_LEG) for p in gr]; esp = 18
    tot = sum(larg) + esp * (len(gr) - 1); x = W / 2 - tot / 2; y = H * 0.885
    for p, lw in zip(gr, larg):
        atual = p["s"] <= t < (p["e"] + 0.05)
        cor = AMARELO if atual else BRANCO
        d.text((x, y), p["w"], font=F_LEG, fill=cor, anchor="lm", stroke_width=7, stroke_fill=PRETO)
        x += lw + esp

# ---------------------------------------------------------------- títulos das peças, abertura, fontes, selo
PECAS = ["PEÇA 1: O ATALHO NA MEMÓRIA", "PEÇA 2: O NÓ NA CABEÇA DA IA", "PEÇA 3: O DEDO-DURO INVISÍVEL", "PEÇA 4: OS CHEATS CORTADOS"]
F_TIT = fonte(84, "Black", True); F_CHIP = fonte(30, "ExtraBold"); F_ABRE = fonte(92, "Black", True); F_ABRE2 = fonte(44, "ExtraBold")
F_SELO = fonte(24, "SemiBold"); F_FONTE = fonte(24, "Medium")
def ease(u): u = max(0.0, min(1.0, u)); return 1 - (1 - u) ** 3

def camada_txt(txt, fnt, cor, contorno=8):
    bb = fnt.getbbox(txt, stroke_width=contorno)
    im = Image.new("RGBA", (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - bb[0], 10 - bb[1]), txt, font=fnt, fill=cor, stroke_width=contorno, stroke_fill=PRETO); return im

def pilula(d, x, y, txt, fnt, cor_txt, cor_fundo, pad=18, anchor="l"):
    w = d.textlength(txt, font=fnt); h = fnt.size + 20
    x0 = x if anchor == "l" else x - w - 2 * pad
    d.rounded_rectangle((x0, y, x0 + w + 2 * pad, y + h), radius=h // 2, fill=cor_fundo)
    d.text((x0 + pad, y + h / 2), txt, font=fnt, fill=cor_txt, anchor="lm")

def titulo_peca(ov, d, t):
    for k in range(4):
        a = B[k + 1][0] - 0.2; b = B[k + 1][1]
        if not (a <= t < b + 0.8): continue
        u = t - a
        if u < 3.6:     # cartão grande no alto, entra deslizando
            e = ease(u / 0.35); sai = ease((u - 3.2) / 0.4) if u > 3.2 else 0
            im = camada_txt(PECAS[k], F_TIT, AMARELO, 9)
            if im.width > W * 0.9: im = im.resize((int(W * 0.9), int(im.height * W * 0.9 / im.width)), Image.LANCZOS)
            x = int(W / 2 - im.width / 2 + (1 - e) * -260 + sai * 260); y = int(H * 0.07)
            fx = Image.new("RGBA", (im.width + 60, im.height + 24), (12, 14, 24, int(200 * e * (1 - sai))))
            ov.alpha_composite(fx, (x - 30, y - 12))
            if e * (1 - sai) < 1: im.putalpha(im.getchannel("A").point(lambda v: int(v * e * (1 - sai))))
            ov.alpha_composite(im, (x, y))
        else:           # depois vira uma etiqueta pequena no canto
            pilula(d, 36, 30, PECAS[k].replace(": ", " · "), F_CHIP, PRETO, AMARELO)

def abertura(ov, d, t):
    """1º segundo: a promessa do título já na tela (método do canal), some em 3,4 s."""
    if t >= 3.4: return
    a = 1.0 if t < 3.0 else 1 - (t - 3.0) / 0.4
    for txt, fnt, cor, y in (("COMO OS CHEATS QUEBRAM", F_ABRE, BRANCO, 0.06), ("O GTA 6 POR DENTRO", F_ABRE, AMARELO, 0.16)):
        im = camada_txt(txt, fnt, cor, 10)
        if a < 1: im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        ov.alpha_composite(im, (int(W / 2 - im.width / 2), int(H * y)))

FONTES = [   # (de, até, texto) — chip pequeno no canto de baixo à esquerda, acima da legenda
    (lambda: (T(0, "tanque"), T(0, "aconteceu") + 0.6), "60 t: tanque do GTA 5 (descrição do jogo)"),
    (lambda: (B[1][0] + 3.8, B[1][1]), "Explicação simplificada de como jogos de mundo aberto funcionam"),
    (lambda: (B[2][0] + 3.8, B[2][1]), "Explicação simplificada · super pulo e invencibilidade: cheats do GTA 5"),
    (lambda: (T(3, "você"), T(3, "desativados") + 2.0), "GTA 6: cheat desliga troféus na sessão (VGC, The Loadout, GamesRadar+)"),
    (lambda: (T(3, "detalhe") - 0.4, B[3][1]), "GTA 6: com cheat ativo não dá para salvar (VGC, The Loadout, GamesRadar+)"),
    (lambda: (T(4, "nunca") - 0.4, T(4, "segundo") + 4.0), "A Rockstar não explicou oficialmente: motivos são análise"),
    (lambda: (T(4, "cinco", 1) - 1.5, B[4][1]), "GTA 5: invencibilidade de 5 min · GTA 6: cheat só após zerar (VGC, The Loadout)"),
]
FONTES = [(f()[0], f()[1], txt) for f, txt in FONTES]
def fontes(d, t):
    for a, b, txt in FONTES:
        if a <= t < b: pilula(d, 36, int(H * 0.79), txt, F_FONTE, (235, 235, 240), (10, 12, 20, 200))

SELO_IM = None
def selo(ov):
    global SELO_IM
    if SELO_IM is None:
        d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        w = int(d0.textlength("Conteúdo gerado com IA", font=F_SELO)) + 64; h = 44
        SELO_IM = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(SELO_IM)
        d.rounded_rectangle((0, 0, w - 1, h - 1), radius=22, fill=(255, 255, 255, 150))
        d.ellipse((16, 14, 32, 30), fill=AZUL); d.text((42, h / 2), "Conteúdo gerado com IA", font=F_SELO, fill=(25, 25, 25), anchor="lm")
    ov.alpha_composite(SELO_IM, (W - SELO_IM.width - 32, 30))

# ---------------------------------------------------------------- cartões (motor/cartoes.py numa faixa de 860 px à direita)
from cartoes import Cartoes
CW = 860
def _resolver(v):
    if isinstance(v, (int, float)): return float(v)
    seg, pal = v[0], v[1]; n = v[2] if len(v) > 2 else 0; dd = v[3] if len(v) > 3 else 0
    return T(seg, pal, n) + dd
CART = {"cartoes": [
    {"tipo": "contador", "titulo": "tanque.peso", "de": [0, "tanque", 0, 0.2], "ate": [0, "aconteceu", 0, 0.9], "de_valor": 0, "para_valor": 60,
     "sufixo": " t", "legenda": "toneladas (tanque do GTA 5)", "y": 0.58, "larg": 0.92},
    {"tipo": "lista", "titulo": "as 4 peças", "de": [0, "hoje", 0, 0.6], "ate": B[1][0] - 0.3, "y": 0.42, "larg": 0.92, "itens": [
        {"texto": "O atalho na memória", "de": [0, "desmontar"]}, {"texto": "O nó na cabeça da IA", "de": [0, "peça", 1]},
        {"texto": "O dedo-duro invisível", "de": [0, "realmente"]}, {"texto": "Os cheats cortados", "de": [0, "liga"]}]},
    {"tipo": "fluxo", "titulo": "carro normal: o caminho", "de": [1, "normalmente"], "ate": [1, "quando", 0, -0.2], "y": 0.40, "larg": 0.96,
     "passos": ["Região", "Horário", "Tráfego", "Carrega", "Na tela"]},
    {"tipo": "janela", "titulo": "memoria.log", "de": [1, "emergência", 0, -0.3], "ate": [1, "é", 0, -0.2], "y": 0.32, "larg": 0.96,
     "linhas": ["> memória quase cheia", "> modo de emergência", "> apagar fora da câmera"]},
    {"tipo": "janela", "titulo": "sessao.cfg", "de": [3, "interruptor", 0, -0.2], "ate": [3, "no", 1, -0.2], "y": 0.30, "larg": 0.96,
     "linhas": ["cheat_ativo = falso", "troféus: liberados"]},
    {"tipo": "janela", "titulo": "sessao.cfg", "de": [3, "vira", 0, -0.1], "ate": [3, "regra", 0, -0.2], "y": 0.32, "larg": 0.96,
     "linhas": ["cheat_ativo = verdadeiro", "troféus: bloqueados", "salvar: bloqueado"]},
    {"tipo": "lista", "titulo": "por que cortar?", "de": [4, "primeiro", 0, -0.3], "ate": [4, "economia", 0, 1.8], "y": 0.30, "larg": 0.96, "itens": [
        {"texto": "Complexidade técnica", "de": [4, "complexidade"]}, {"texto": "Ecossistema online", "de": [4, "ecossistema"]}]},
    {"tipo": "lista", "titulo": "cheats modernos", "de": [4, "controlados", 0, -0.4], "ate": B[4][1] + 1.0, "y": 0.34, "larg": 0.96, "itens": [
        {"texto": "GTA 5: invencível por 5 min", "de": [4, "minutos"]}, {"texto": "GTA 6: zerar a história", "de": [4, "zera"]},
        {"texto": "GTA 6: cumprir o desafio", "de": [4, "desafio"]}]},
]}
CARTOES = Cartoes(CART, CW, H, fonte, _resolver)

# ---------------------------------------------------------------- base 3D
PREV = sorted(glob.glob(os.path.join(A, "preview", "p_*.jpg")))
PREV_T = [float(os.path.basename(p)[2:-4]) for p in PREV]
def base3d(t):
    q = int(round(t * FPS)) + 1
    for g in (q, q - 1, q + 1):
        arq = os.path.join(A, "frames", f"{g:05d}.png")
        if os.path.exists(arq):
            im = Image.open(arq).convert("RGB")
            return im if im.size == (W, H) else im.resize((W, H), Image.LANCZOS)
    if PREV:   # teste na nuvem: a prévia mais próxima (anterior) do tempo pedido
        k = max([j for j, x in enumerate(PREV_T) if x <= t + 0.05] or [0])
        return Image.open(PREV[k]).convert("RGB").resize((W, H), Image.LANCZOS)
    return Image.new("RGB", (W, H), (20, 24, 40))

_VIN = None
def vinheta(im):
    """Vinheta suave + grão fixo (anti-borda leve; fixo para não pesar no arquivo)."""
    global _VIN
    if _VIN is None:
        yy, xx = np.mgrid[0:H, 0:W].astype("float32")
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / math.sqrt(2)
        _VIN = ((1.0 - 0.22 * np.clip(r, 0, 1) ** 1.8)[..., None], np.random.default_rng(7).normal(0, 1.5, (H, W, 1)).astype("float32"))
    a = np.asarray(im, dtype="float32") * _VIN[0] + _VIN[1]
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGB")

def sombra_baixo(im):
    """Degradê escuro embaixo para a legenda ler em qualquer fundo."""
    global _SB
    try: _SB
    except NameError:
        _SB = Image.new("L", (W, H), 0); dd = ImageDraw.Draw(_SB)
        for y in range(int(H * 0.72), H): dd.line([(0, y), (W, y)], fill=int(150 * max(0.0, (y - H * 0.72) / (H * 0.28)) ** 1.3))
    im.paste((0, 0, 0), (0, 0), _SB)

def quadro(t):
    im = vinheta(base3d(t)).convert("RGBA")
    if t < TF: sombra_baixo(im)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    abertura(ov, d, t)
    titulo_peca(ov, d, t)
    if CARTOES.ativo(t):
        fx = Image.new("RGBA", (CW, H), (0, 0, 0, 0)); CARTOES.desenhar(fx, t); ov.alpha_composite(fx, (W - CW - 20, 0))
    fontes(d, t)
    if t < FIM_NARR + 0.6: legenda(d, t)
    selo(ov)
    im.alpha_composite(ov)
    return im.convert("RGB")

# ---------------------------------------------------------------- áudio (como o motor dos Shorts, sem o like)
def audio():
    import audio as AU
    narr = os.path.join(A, "narracao.mp3"); out = os.path.join(A, "audio_mix.wav")
    cortes = [b[0] for b in B[1:]]
    pops = [_resolver(c["de"]) for c in CART["cartoes"]]
    fx = AU.efeitos(DUR, cortes=cortes, pops=pops, impacto=T(0, "tanque"), riser_ate=B[1][0], ding=None)
    fxw = os.path.join(A, "efeitos.wav"); AU.salvar(fxw, fx * 0.3)
    mus = os.path.join(A, "trilha.wav"); AU.salvar(mus, AU.trilha(DUR, "curioso", entra=1.0, sai=DUR, respiros=[c - 0.6 for c in cortes]))
    fl = [f"[0]aresample=44100,{AU.VOZ_FILTRO},aformat=channel_layouts=stereo,apad=whole_dur={DUR},asplit=2[v][sc]",
          "[2]volume=-16dB[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=6:attack=25:release=350[m]",
          "[v][1][m]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", narr, "-i", fxw, "-i", mus, "-filter_complex", ";".join(fl),
                    "-map", "[a]", "-ar", "44100", "-t", str(DUR), out], check=True)
    return out

def codificar(saida, t0, t1, escala=1.0, audio_wav=None):
    w, h = int(W * escala) // 2 * 2, int(H * escala) // 2 * 2
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-"]
    if audio_wav: cmd += ["-ss", str(t0), "-i", audio_wav]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", os.environ.get("CRF", "22"), "-maxrate", os.environ.get("MAXRATE", "6M"),
            "-bufsize", "12M", "-pix_fmt", "yuv420p", "-profile:v", "high"]
    if audio_wav: cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-movflags", "+faststart", saida]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for q in range(int(round(t0 * FPS)), int(round(t1 * FPS))):
        im = quadro(q / FPS)
        if escala != 1.0: im = im.resize((w, h), Image.LANCZOS)
        ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait()
    if ff.returncode != 0: raise SystemExit("ffmpeg falhou")

if __name__ == "__main__":
    if MODO == "capa":
        alvo = os.path.join(A, "capa.jpg")
        if not os.path.exists(alvo):
            cands = sorted(glob.glob(os.path.join(A, "capa", "capa*.jpg")))
            if cands: shutil.copy(cands[0], alvo)
        print("capa.jpg:", "ok" if os.path.exists(alvo) else "ainda não existe (a capa é feita à parte)"); sys.exit(0)
    if MODO == "teste":
        for s in sys.argv[2:]: quadro(float(s)).save(os.path.join(A, f"teste2d_{float(s):06.2f}.jpg"), quality=90)
        sys.exit(0)
    if MODO == "folha":
        ts = [float(x) for x in sys.argv[2:]]
        tw, th = 640, 360; folha = Image.new("RGB", (tw * 6 + 7 * 8, th * 2 + 3 * 8 + 2 * 34), (14, 16, 24)); dd = ImageDraw.Draw(folha)
        for k, t in enumerate(ts[:12]):
            c, l = k % 6, k // 6; x = 8 + c * (tw + 8); y = 8 + l * (th + 8 + 34)
            folha.paste(quadro(t).resize((tw, th), Image.LANCZOS), (x, y))
            dd.text((x + 6, y + th + 4), f"{int(t // 60)}:{t % 60:05.2f}", font=fonte(24, "Bold"), fill=(230, 230, 235))
        folha.save(os.path.join(A, "folha_contato.jpg"), quality=88); print("ok folha_contato.jpg"); sys.exit(0)
    if MODO == "previa":
        t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0; t1 = float(sys.argv[3]) if len(sys.argv) > 3 else DUR
        codificar(os.path.join(A, "previa.mp4"), t0, t1, 0.5, audio()); print("ok previa.mp4"); sys.exit(0)
    n = len(glob.glob(os.path.join(A, "frames", "*.png")))
    if n < int(DUR * FPS) - 2: raise SystemExit(f"faltam quadros em frames/: {n}/{int(DUR * FPS)}")
    codificar(os.path.join(A, "final.mp4"), 0.0, DUR, 1.0, audio())
    mb = os.path.getsize(os.path.join(A, "final.mp4")) / 1e6
    print(f"ok final.mp4 {DUR:.1f} s, {mb:.0f} MB")
