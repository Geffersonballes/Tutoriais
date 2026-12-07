"""Compositor: frames do Blender + legenda palavra-a-palavra + rótulos + pílulas + CTA -> final.mp4
Uso: python3 compor.py <pasta_producao> <grafismos.json>"""
import json, os, sys, subprocess, re, math
from PIL import Image, ImageDraw, ImageFont

PASTA, GRAF = sys.argv[1], sys.argv[2]
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts")
W, H, FPS = 1080, 1920, 30
G = json.load(open(GRAF, encoding="utf-8"))
LEG = json.load(open(os.path.join(PASTA, "legendas.json"), encoding="utf-8"))

def fonte(tam, peso="ExtraBold", italico=False):
    f = ImageFont.truetype(os.path.join(FONTS, "Montserrat-Italic[wght].ttf" if italico else "Montserrat[wght].ttf"), tam)
    pesos = {"Medium": 500, "SemiBold": 600, "Bold": 700, "ExtraBold": 800, "Black": 900}
    f.set_variation_by_axes([pesos[peso]]); return f

F_LEG = fonte(84); F_ROT = fonte(96, "Black", True); F_PIL = fonte(38, "ExtraBold"); F_SELO = fonte(26, "SemiBold")
F_CTA1 = fonte(46, "ExtraBold"); F_CTA2 = fonte(104, "Black"); F_FONTE = fonte(26, "Medium")
# posições (fração da altura) que o layout "dividida" do fundo_jogo.json troca; sem ele ficam estas
Y_LEG, Y_FONTE, Y_CRED, Y_ROT, Y_PIL = 0.63, 0.80, 0.865, None, None
# layout "pixel" (grafismos.json "layout": "pixel", formato só com o Pixel em tela cheia — QC 07/12): o texto fica todo
# no alto (rótulo, pílula e legenda na parede vazia), e o Pixel e os objetos embaixo ficam limpos. A cena 3D NÃO
# escreve título nem frase (só etiqueta curta em objeto) — ferramentas/conferir_texto3d.py confere.
# "posicoes" (legenda, fontes, rotulo, pilula) ajusta as alturas sem fundo_jogo.json.
_POS = dict({"legenda": 0.445, "rotulo": 0.20, "pilula": 0.28} if G.get("layout") == "pixel" else {}, **G.get("posicoes", {}))
Y_LEG, Y_FONTE = _POS.get("legenda", Y_LEG), _POS.get("fontes", Y_FONTE)
Y_ROT, Y_PIL = _POS.get("rotulo", Y_ROT), _POS.get("pilula", Y_PIL)
AMARELO = (255, 214, 10); VERM = (230, 45, 40); AZUL = (40, 140, 255); BRANCO = (255, 255, 255); PRETO = (0, 0, 0)

# ---------- palavras da legenda ----------
def tempo(seg, palavra, n=0):
    hits = [x["s"] for x in LEG if x["seg"] == seg and palavra.lower() in x["w"].lower()]
    return hits[min(n, len(hits) - 1)]

SUBST = G.get("subst", {"quatro": "4", "cem": "100", "I-F-F.": "IFF"})
palavras = []
pular = 0
for i, x in enumerate(LEG):
    if pular: pular -= 1; continue
    w = x["w"]; lw = re.sub(r"[^\wÀ-ÿ-]", "", w)
    # substituição de sequências ("vinte e um" -> "21"): chave com espaços no "subst"; pontuação final é mantida
    multi = None
    for chave, val in SUBST.items():
        partes = chave.lower().split()
        if len(partes) < 2 or i + len(partes) > len(LEG): continue
        seq = LEG[i:i + len(partes)]
        if all(re.sub(r"[^\wÀ-ÿ-]", "", y["w"]).lower() == pt and y["seg"] == x["seg"] for y, pt in zip(seq, partes)):
            multi = (val + re.sub(r"[\wÀ-ÿ-]", "", seq[-1]["w"]), seq[-1]["e"], len(partes) - 1); break
    if multi:
        palavras.append({"w": multi[0], "s": x["s"], "e": multi[1], "seg": x["seg"], "i": i + multi[2]}); pular = multi[2]; continue
    LEGADO = "subst" not in G   # ajustes fixos do vídeo 01 só valem sem "subst" no grafismos.json
    if LEGADO and lw.lower() == "trinta": lw = "35"; pular = 2
    elif LEGADO and lw.lower() == "cinco" and x["seg"] == 5: lw = "5x"
    else: lw = SUBST.get(w, SUBST.get(lw.lower(), lw))
    if not lw: continue
    palavras.append({"w": lw[:1].upper() + lw[1:], "s": x["s"], "e": x["e"], "seg": x["seg"], "i": i})
# palavras-chave em amarelo: tudo depois de "Esse/Essa é" até o fim da frase + CTA
amarelas = set()
for k, p in enumerate(palavras):
    if p["w"] in ("Esse", "Essa") and k + 1 < len(palavras) and palavras[k + 1]["w"] in ("É", "é"):
        j = k + 2
        while j < len(palavras) and palavras[j]["seg"] == p["seg"]:
            amarelas.add(j); src = LEG[palavras[j]["i"]]["w"]
            if src.endswith((".", "?", "!")): break
            j += 1
for k, p in enumerate(palavras):
    if p["w"].lower() in ("general", "recruta", "antiaérea", "parabéns") or (p["seg"] == 11 and p["w"].lower() == "defesa"): amarelas.add(k)
for k in list(amarelas):
    if palavras[k]["w"].lower() in ("o", "a", "de", "em", "e"): amarelas.discard(k)

def resolver(t):
    """Aceita número ou ["seg", "palavra", n]."""
    if isinstance(t, (int, float)): return float(t)
    seg, pal = t[0], t[1]; n = t[2] if len(t) > 2 else 0; d = t[3] if len(t) > 3 else 0
    if pal == "@fim": return max(x["e"] for x in LEG if x["seg"] == seg) + d
    if pal == "@ini": return min(x["s"] for x in LEG if x["seg"] == seg) + d
    return tempo(seg, pal, n) + d

for item in G["rotulos"] + G["pilulas"]:
    item["_a"] = resolver(item["de"]); item["_b"] = resolver(item["ate"])

# cartões de motion graphics 2D (janela, lista, barras, fluxo, contador) — opcional, "cartoes" no grafismos.json
from cartoes import Cartoes
CARTOES = Cartoes(G, W, H, fonte, resolver) if G.get("cartoes") else None
# palavras em destaque na legenda (itálico com caixa azul de "seleção"): "destaques": ["Steam", "Epic"]
DESTAQ = {re.sub(r"[^\wÀ-ÿ]", "", x).lower() for x in G.get("destaques", [])}

# ---------- desenho ----------
def texto_contorno(d, xy, txt, fnt, cor, contorno=8, anchor="mm"):
    d.text(xy, txt, font=fnt, fill=cor, anchor=anchor, stroke_width=contorno, stroke_fill=PRETO)

def escala_pop(t, a, dur=0.18):
    u = (t - a) / dur
    if u >= 1: return 1.0
    if u <= 0: return 0.0
    return 0.6 + 0.55 * math.sin(u * math.pi * 0.75) if u < 1 else 1

def camada_texto(txt, fnt, cor, contorno, escala):
    """Renderiza um texto numa camada própria para poder escalar (efeito pop)."""
    bb = fnt.getbbox(txt, stroke_width=contorno)
    im = Image.new("RGBA", (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - bb[0], 10 - bb[1]), txt, font=fnt, fill=cor, stroke_width=contorno, stroke_fill=PRETO)
    if escala != 1.0:
        im = im.resize((max(1, int(im.width * escala)), max(1, int(im.height * escala))), Image.LANCZOS)
    return im

_FROT = {}
def fonte_rotulo(txt):
    """Rótulo longo ("PEÇA 2: O PREÇO REGIONAL") saía cortado nas bordas (QC 07/12): reduz a fonte até caber em 92 % da largura."""
    if txt not in _FROT:
        f = F_ROT if len(txt) < 14 else fonte(74, "Black", True)
        while f.size > 40 and f.getbbox(txt, stroke_width=9)[2] - f.getbbox(txt, stroke_width=9)[0] > W * 0.92:
            f = fonte(f.size - 2, "Black", True)
        _FROT[txt] = f
    return _FROT[txt]

F_DEST = fonte(88, "Bold", True)
def palavra_destaque(txt, escala):
    """Palavra-chave em itálico branco sobre caixa azul de "seleção" com alças nos cantos (referência do dono 07/12)."""
    bb = F_DEST.getbbox(txt); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    im = Image.new("RGBA", (tw + 64, th + 56), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((16, 12, tw + 48, th + 44), fill=(40, 110, 255, 215), outline=(150, 200, 255, 255), width=3)
    for x, y in ((16, 12), (tw + 48, 12), (16, th + 44), (tw + 48, th + 44)):
        d.rectangle((x - 6, y - 6, x + 6, y + 6), fill=(255, 255, 255, 255))
    d.text((32 - bb[0], 28 - bb[1]), txt, font=F_DEST, fill=BRANCO, stroke_width=2, stroke_fill=(10, 30, 90))
    if escala != 1.0: im = im.resize((max(1, int(im.width * escala)), max(1, int(im.height * escala))), Image.LANCZOS)
    return im

def colar_centro(base, im, cx, cy):
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def pilula(txt, ponto, escala=1.0, fnt=None):
    fnt = fnt or F_PIL
    # pílula longa (> ~38 caracteres) passava da borda (backlog 25/11): reduz a fonte até caber em 76 % da largura
    while fnt.size > 24 and fnt.getbbox(txt)[2] - fnt.getbbox(txt)[0] + 90 > W * 0.76:
        fnt = fonte(fnt.size - 2, "ExtraBold")
    bb = fnt.getbbox(txt); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad, dot = 26, 22; w = tw + pad * 2 + dot + 16; h = th + 34
    im = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 6, w + 4, h + 6), radius=h // 2, fill=(0, 0, 0, 90))
    d.rounded_rectangle((2, 2, w + 2, h + 2), radius=h // 2, fill=(255, 255, 255, 245))
    cor = VERM if ponto == "vermelho" else AZUL
    cy = 2 + h // 2; d.ellipse((pad, cy - dot // 2, pad + dot, cy + dot // 2), fill=cor)
    d.text((pad + dot + 16 - bb[0], cy - th // 2 - bb[1]), txt, font=fnt, fill=(25, 25, 25))
    if escala != 1.0: im = im.resize((max(1, int(im.width * escala)), max(1, int(im.height * escala))), Image.LANCZOS)
    return im

# Selo "Conteúdo gerado com IA" na tela: LIGADO (decisão do dono, 24/11), além de isAigc / isAiGeneratedContent no post.
SELO = None
if G.get("selo_ia", True):
    SELO = pilula("Conteúdo gerado com IA", "azul", fnt=F_SELO); SELO.putalpha(SELO.getchannel("A").point(lambda a: int(a * 0.55)))

# ---------- capa: título grande no meio nos primeiros segundos ----------
# O TikTok (conta pessoal) usa o 1º quadro como capa na grade do perfil; por isso o título entra no início
# do vídeo e some em fade. Em grafismos.json: "capa": {"linhas": ["33 KM", "QUE PODEM", "PARAR O MUNDO"],
# "destaque": [0], "dur": 1.3}. Linhas de destaque saem em amarelo; as outras em branco.
def camada_capa():
    c = G.get("capa")
    if not c: return None
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # faixa escura suave atrás do título (gradiente vertical)
    for y in range(int(H * 0.30), int(H * 0.62)):
        u = (y - H * 0.30) / (H * 0.32); a = int(150 * math.sin(math.pi * u))
        d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    linhas = c["linhas"]; dest = set(c.get("destaque", [0]))
    tams = []
    for txt in linhas:
        tam = 190
        while tam > 60 and fonte(tam, "Black").getbbox(txt, stroke_width=12)[2] > W * 0.90: tam -= 6
        tams.append(tam)
    alt = sum(t * 1.08 for t in tams); y = H * 0.46 - alt / 2
    for txt, tam, i in zip(linhas, tams, range(len(linhas))):
        y += tam * 0.54
        texto_contorno(d, (W / 2, y), txt, fonte(tam, "Black"), AMARELO if i in dest else BRANCO, 12)
        y += tam * 0.54
    return im
CAPA = camada_capa()
CAPA_DUR = G.get("capa", {}).get("dur", 1.3)

# Pedido de like no final (decisão do dono, 24/11): voz + tela, LIGADO por padrão. "curtir": false desliga.
CURTIR = G.get("curtir", True)
CURTIR_FALA = G.get("curtir_fala", "Gostou do conteúdo? Então deixa o seu like!") if CURTIR else None
_BALAO = {}
def balao_comentario(txt, escala=1.0):
    """Balão branco de comentário com rabinho, cabeçalho cinza genérico e texto escuro (sem nome/foto/@)."""
    if txt not in _BALAO:
        f1, f2 = fonte(30, "SemiBold"), fonte(46, "Bold")
        lw = int(f2.getlength(txt)); bw = min(W - 90, lw + 96); bh = 168
        im = Image.new("RGBA", (bw + 30, bh + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((12, 16, 12 + bw, 16 + bh), 34, fill=(0, 0, 0, 90))
        d.rounded_rectangle((4, 6, 4 + bw, 6 + bh), 34, fill=(255, 255, 255, 250))
        d.polygon([(70, 6 + bh - 2), (130, 6 + bh - 2), (64, 6 + bh + 44)], fill=(255, 255, 255, 250))
        d.rounded_rectangle((48, 34, 84, 60), 7, fill=(150, 154, 160)); d.polygon([(56, 59), (66, 59), (54, 69)], fill=(150, 154, 160))
        d.text((96, 30), "comentário", font=f1, fill=(120, 124, 130))
        d.text((48, 82), txt, font=f2, fill=(25, 25, 30))
        _BALAO[txt] = im
    im = _BALAO[txt]
    if abs(escala - 1) < 1e-3: return im
    return im.resize((max(1, int(im.width * escala)), max(1, int(im.height * escala))), Image.LANCZOS)

def _dur(a): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a], capture_output=True, text=True).stdout)
DUR_NARR = _dur(os.path.join(PASTA, "narracao.mp3"))

def overlay(t):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if CAPA is not None and t < CAPA_DUR:
        f = min(1.0, (CAPA_DUR - t) / 0.3)
        cam = CAPA if f >= 1 else CAPA.copy()
        if f < 1: cam.putalpha(cam.getchannel("A").point(lambda a: int(a * f)))
        ov.alpha_composite(cam)
        if SELO is not None: ov.alpha_composite(SELO, (36, 60))
        return ov  # durante a capa, só o título (e o selo de IA)
    # selo IA
    if SELO is not None: ov.alpha_composite(SELO, (36, 60))
    # rótulos (nome do conceito)
    for r in G["rotulos"]:
        if r["_a"] <= t < r["_b"]:
            s = escala_pop(t, r["_a"], 0.25)
            colar_centro(ov, camada_texto(r["texto"], fonte_rotulo(r["texto"]), AMARELO, 9, s), W / 2, H * (Y_ROT or r.get("y", 0.22)))
    # pílulas
    for p in G["pilulas"]:
        if p["_a"] <= t < p["_b"]:
            s = escala_pop(t, p["_a"])
            im = pilula(p["texto"], p["ponto"], s, fonte(p["tam"], "ExtraBold") if "tam" in p else None)
            colar_centro(ov, im, W * p.get("x", 0.5), H * (Y_PIL or p.get("y", 0.34)))
    if CARTOES: CARTOES.desenhar(ov, t)
    # fontes
    for fo in G.get("fontes", []):
        a, b = resolver(fo["de"]), resolver(fo["ate"])
        if a <= t < b:
            texto_contorno(d, (W / 2, H * Y_FONTE), fo["texto"], F_FONTE, (235, 235, 235), 3)
    # balão de comentário (formato resposta ao comentário): sem nome, foto nem @
    com = G.get("comentario")
    if com and resolver(com["de"]) <= t < resolver(com["ate"]):
        colar_centro(ov, balao_comentario(com["texto"], escala_pop(t, resolver(com["de"]), 0.25)), W / 2, H * com.get("y", 0.30))
    # pedido de like (depois da narração): só ele + marca, por cima de uma faixa escura
    if CURTIR and t >= DUR_NARR + 0.1:
        a = DUR_NARR + 0.1
        faixa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(faixa)
        fd.rectangle((0, int(H * 0.36), W, int(H * 0.60)), fill=(0, 0, 0, 150)); ov.alpha_composite(faixa)
        colar_centro(ov, camada_texto("GOSTOU DO CONTEÚDO?", F_CTA1, BRANCO, 6, escala_pop(t, a)), W / 2, H * 0.42)
        colar_centro(ov, camada_texto("DEIXA O LIKE", F_CTA2, AMARELO, 10, escala_pop(t, a + 0.4)), W / 2, H * 0.51)
        if SELO is not None: ov.alpha_composite(SELO, (36, 60))
        return ov
    # CTA final
    cta = G.get("cta")
    if cta:
        a1 = resolver(cta["linha1"]); a2 = resolver(cta["linha2"]) if "linha2" in cta else 1e9
        if t >= a1:
            colar_centro(ov, camada_texto(cta["t1a"], F_CTA1, BRANCO, 6, escala_pop(t, a1)), W / 2, H * 0.14)
            colar_centro(ov, camada_texto(cta["t1b"], F_CTA2, BRANCO, 10, escala_pop(t, a1 + 0.5)), W / 2, H * 0.205)
        if t >= a2 and cta.get("t2a") is not None:
            if cta["t2a"]: colar_centro(ov, camada_texto(cta["t2a"], F_CTA1, BRANCO, 6, escala_pop(t, a2)), W / 2, H * 0.28)
            colar_centro(ov, camada_texto(cta["t2b"], F_CTA2, (80, 170, 255), 10, escala_pop(t, a2 + 0.5)), W / 2, H * 0.345)
        if t >= resolver(cta["marca_de"]):
            im = pilula(G.get("marca_canal", "PEÇA POR PEÇA"), "vermelho", escala_pop(t, resolver(cta["marca_de"])), fonte(40, "ExtraBold"))
            colar_centro(ov, im, W / 2, H * 0.74)
    # legenda palavra-a-palavra
    atual = None
    for k, p in enumerate(palavras):
        if p["s"] <= t + 0.03:
            atual = k
        else:
            break
    if atual is not None:
        p = palavras[atual]
        prox = palavras[atual + 1]["s"] if atual + 1 < len(palavras) else p["e"] + 1.0
        if t < max(p["e"] + 0.35, prox - 0.02) and t < prox:
            cor = AMARELO if atual in amarelas else BRANCO
            if re.sub(r"[^\wÀ-ÿ]", "", p["w"]).lower() in DESTAQ:
                colar_centro(ov, palavra_destaque(p["w"], escala_pop(t, p["s"], 0.12)), W / 2, H * Y_LEG)
            else:
                colar_centro(ov, camada_texto(p["w"], F_LEG, cor, 9, escala_pop(t, p["s"], 0.12)), W / 2, H * Y_LEG)
    return ov

# ---------- áudio: narração + whooshes nos cortes ----------
def audio():
    """Voz tratada + trilha original por clima (abaixa sozinha quando a voz fala) + efeitos -> audio_mix.wav.
    grafismos.json: "trilha": {"clima": "curioso|tenso|epico|divertido", "volume": -16}  ou  "trilha": false"""
    import audio as AU
    narr = os.path.join(PASTA, "narracao.mp3"); out = os.path.join(PASTA, "audio_mix.wav")
    if CURTIR:
        cur = os.path.join(PASTA, "curtir.mp3")
        # games: like na voz do dono (ElevenLabs, gravado uma vez em produto/vozes/); geo: Antonio (edge-tts)
        voz_like = G.get("curtir_audio") or (os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "produto", "vozes", "curtir_gefferson.mp3")
                                             if "serie-games" in os.path.abspath(PASTA) else None)
        if not os.path.exists(cur) and voz_like and os.path.exists(voz_like):
            import shutil; shutil.copy(voz_like, cur)
        if not os.path.exists(cur):
            subprocess.run(["edge-tts", "--voice", "pt-BR-AntonioNeural", "--rate=+12%", "--text", CURTIR_FALA, "--write-media", cur], check=True)
        junto = os.path.join(PASTA, "narracao_com_like.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", narr, "-i", cur, "-filter_complex",
                        "[0]aresample=44100,apad=pad_dur=0.25[n];[1]aresample=44100,apad=pad_dur=1.2[c];[n][c]concat=n=2:v=0:a=1[a]",
                        "-map", "[a]", junto], check=True)
        narr = junto
    dur = _dur(narr)
    segs = range(1, max(x["seg"] for x in LEG) + 1)
    cortes = sorted(set(round(min(x["s"] for x in LEG if x["seg"] == s), 2) for s in segs))
    pops = [it["_a"] for it in G["rotulos"]]
    cfg = G.get("trilha", {})
    clima = (cfg or {}).get("clima") or ("curioso" if "serie-games" in os.path.abspath(PASTA) else "tenso")
    cta_ini = cortes[-1] if cortes else DUR_NARR
    fx = AU.efeitos(dur, cortes=cortes, pops=pops, impacto=CAPA_DUR if CAPA is not None else None,
                    riser_ate=cta_ini, ding=(DUR_NARR + 0.1) if CURTIR else None)
    fx_wav = os.path.join(PASTA, "efeitos.wav"); AU.salvar(fx_wav, fx * 0.3)
    inputs = ["-i", narr, "-i", fx_wav]
    fl = [f"[0]aresample=44100,{AU.VOZ_FILTRO},aformat=channel_layouts=stereo,asplit=2[v][sc]"]
    mix = "[v][1]"; n = 2
    if cfg is not False:
        mus_wav = os.path.join(PASTA, "trilha.wav")
        AU.salvar(mus_wav, AU.trilha(dur, clima, entra=CAPA_DUR if CAPA is not None else 0.0,
                                     sai=(DUR_NARR + 0.1) if CURTIR else dur, respiros=[c - 0.6 for c in cortes[1:]]))
        inputs += ["-i", mus_wav]
        fl.append(f"[2]volume={(cfg or {}).get('volume', -16)}dB[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=6:attack=25:release=350[m]")
        mix += "[m]"; n = 3
    else:
        fl.append("[sc]anullsink")
    fl.append(f"{mix}amix=inputs={n}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(fl), "-map", "[a]", "-ar", "44100", out], check=True)
    return out

# ANTI-BORDA (26/11): o Facebook acusou "seu vídeo tem uma borda" — o céu liso no topo (62 linhas da mesma cor)
# e o chão liso embaixo parecem tarjas de vídeo reaproveitado. Vinheta suave + grão fixo quebram as faixas
# uniformes de ponta a ponta. Desligar com ANTI_BORDA=0.
_VIN = None
def anti_borda(img):
    global _VIN
    if os.environ.get("ANTI_BORDA", "1") == "0":
        return img
    import numpy as np
    if _VIN is None:
        yy, xx = np.mgrid[0:H, 0:W].astype("float32")
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / math.sqrt(2)
        vin = 1.0 - 0.28 * np.clip(r, 0, 1) ** 1.8
        grao = np.random.default_rng(7).normal(0, 3.0, (H, W)).astype("float32")
        _VIN = (vin[..., None], grao[..., None])
    vin, grao = _VIN
    a = np.asarray(img.convert("RGB"), dtype="float32") * vin + grao
    out = Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGB").convert("RGBA")
    return out

# B-ROLL REAL E TRECHOS DO JOGO (decisão do dono, 29/11) — camada OPCIONAL. Só liga se existir <pasta>/broll.json
# (gerado por buscar_broll.py). Os trechos entram POR CIMA do quadro 3D e POR BAIXO de tudo o mais (anti-borda,
# legenda, pílulas, selo IA, marca). Sem broll.json nada muda. Áudio dos trechos nunca é usado.
BROLL = []
_BR_ARQ = os.path.join(PASTA, "broll.json")
if os.path.exists(_BR_ARQ) and os.environ.get("BROLL", "1") != "0":
    BROLL = json.load(open(_BR_ARQ, encoding="utf-8"))["inserts"]

class _Trecho:
    """Lê um insert quadro a quadro (vídeo via ffmpeg, foto com Ken Burns leve)."""
    def __init__(self, r):
        self.r = r; self.arq = os.path.join(PASTA, r["arquivo"]); self.proc = None; self.pos = 0; self.ult = None
        self.foto = r["tipo"] == "foto"; self.w, self.h = r.get("tam", (W, H))
        if self.foto:
            M = 1.10   # margem para o zoom/pan: a foto cobre 110 % do quadro
            im = Image.open(self.arq).convert("RGB"); s = max(W * M / im.width, H * M / im.height)
            im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
            l, t = (im.width - round(W * M)) // 2, (im.height - round(H * M)) // 2
            self.img = im.crop((l, t, l + round(W * M), t + round(H * M))); self.M = M
    def _abrir(self, i):
        if self.proc: self.proc.kill()
        vf = f"scale={self.w}:{self.h}:force_original_aspect_ratio=increase,crop={self.w}:{self.h},fps={FPS}"
        self.proc = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{i / FPS:.3f}", "-i", self.arq, "-an", "-vf", vf,
                                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                     stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.pos = i
    def quadro(self, t):
        u = min(1.0, max(0.0, (t - self.r["inicio"]) / max(0.01, self.r["fim"] - self.r["inicio"])))
        if self.foto:
            u = u * u * (3 - 2 * u); kb = self.r.get("kenburns", "in"); M = self.M
            z = 1 + 0.08 * (u if kb != "out" else 1 - u)          # zoom 1,00 -> 1,08 (leve)
            bw, bh = W * M / z, H * M / z; fw, fh = W * M, H * M
            px = {"esq": 0.65 - 0.3 * u, "dir": 0.35 + 0.3 * u}.get(kb, 0.5)
            cx = bw / 2 + (fw - bw) * px; cy = fh / 2
            return self.img.transform((W, H), Image.EXTENT, (cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2),
                                      Image.BICUBIC).convert("RGBA")
        i = int(round((t - self.r["inicio"]) * FPS))
        if self.proc is None or i < self.pos or i > self.pos + 45: self._abrir(i)
        while self.pos <= i:
            b = self.proc.stdout.read(self.w * self.h * 3)
            if len(b) < self.w * self.h * 3: break                           # acabou o arquivo: segura o último quadro
            self.ult = b; self.pos += 1
        if self.ult is None: return None
        return Image.frombytes("RGB", (self.w, self.h), self.ult).convert("RGBA")

_TRECHOS = [_Trecho(r) for r in BROLL]

def broll_aplicar(img, t):
    for tr in _TRECHOS:
        r = tr.r
        if r["inicio"] <= t < r["fim"]:
            q = tr.quadro(t)
            if q is None: return img
            tf = float(r.get("transicao", 0.12))   # fusão curta na entrada e na saída; 0 = corte seco
            a = 1.0 if tf <= 0 else min(1.0, (t - r["inicio"]) / tf, (r["fim"] - t) / tf)
            return q if a >= 1 else Image.blend(img, q, a)
    return img

# FUNDO 100 % DO JOGO (demo pedida pelo dono em 29/11) — OPCIONAL: só liga com FUNDO_JOGO=<arquivo>.json
# (relativo à pasta). O vídeo de fundo vem de montar_fundo_jogo.py; o quadro 3D do Pixel vira um cartão menor
# por cima (recorte/posição em "pixel"); legenda, pílulas, selo IA, marca e anti-borda seguem por cima de tudo.
# Nesse modo o broll.json é ignorado. Sem a variável, nada muda.
# Formato padrão dos games desde 29/11 (decisão do dono): liga SOZINHO quando existe <pasta>/fundo_jogo.json, porque o
# worker do PC chama o compor sem o "env" do pedido. FUNDO_JOGO=0 desliga; "auto": false no json (demos) também.
# Se o vídeo de "saida" não existir (broll/ fica fora do git), baixa de "url_fundo" (Picsart) antes de compor.
FUNDO = None; LAYOUT = None
_FJ = os.environ.get("FUNDO_JOGO", "")
if not _FJ and os.path.exists(os.path.join(PASTA, "fundo_jogo.json")):
    if json.load(open(os.path.join(PASTA, "fundo_jogo.json"), encoding="utf-8")).get("auto", True) is not False:
        _FJ = "fundo_jogo.json"
if _FJ and _FJ != "0":
    FUNDO = json.load(open(os.path.join(PASTA, _FJ), encoding="utf-8"))
    BROLL = []
    _arq_fundo = os.path.join(PASTA, FUNDO["saida"])
    if not os.path.exists(_arq_fundo):
        if not FUNDO.get("url_fundo"):
            sys.exit(f"FUNDO_JOGO: falta {_arq_fundo} e o {_FJ} não tem url_fundo")
        import urllib.request
        os.makedirs(os.path.dirname(_arq_fundo), exist_ok=True)
        print("FUNDO_JOGO: baixando", FUNDO["url_fundo"], "->", _arq_fundo, flush=True)
        urllib.request.urlretrieve(FUNDO["url_fundo"], _arq_fundo + ".part")
        if os.path.getsize(_arq_fundo + ".part") < 10000:
            os.remove(_arq_fundo + ".part"); sys.exit("FUNDO_JOGO: download do url_fundo veio vazio")
        os.replace(_arq_fundo + ".part", _arq_fundo)
    print("FUNDO_JOGO: fundo do jogo ligado com", _FJ, flush=True)
    _PX = FUNDO.get("pixel")
    _PX_MASK = None
    # LAYOUT "DIVIDIDA" (pedido do dono 29/11: "tela dividida"): "layout": "dividida" no fundo_jogo.json.
    # Metade de cima (1080x960) = vídeo de fundo oficial (montar_fundo_jogo.py com "tamanho": [1080, 960]);
    # metade de baixo (1080x960) = recorte da cena 3D centrado em "cena_y_centro" (px no quadro 1080x1920; por
    # trecho com "cena_y": [{"de": s, "ate": s, "y": px}]); linha fina na emenda ("linha": px, "cor_linha");
    # legenda na emenda; rótulos/pílulas no alto da metade de cima; crédito no rodapé dela; sem cartão do Pixel.
    LAYOUT = FUNDO.get("layout")
    if LAYOUT == "dividida":
        _PX = None
        _DV = {"yc": int(FUNDO.get("cena_y_centro", 1110)), "trechos": FUNDO.get("cena_y", []),
               "linha": int(FUNDO.get("linha", 3)), "cor": tuple(FUNDO.get("cor_linha", AMARELO))}
        # "proporcao_topo" (dono 07/12: imagens em ~75 % da altura, Pixel em ~25 %): HT = altura de cima, HB = de baixo.
        # Com 0,5 (padrão) tudo fica como antes. Abaixo de 0,5 de baixo, a faixa do Pixel mostra uma janela da cena
        # 3D de "cena_altura" px (padrão 1,5 × HB) reduzida para HB, com as laterais preenchidas pela própria cena
        # desfocada — cabe o Pixel inteiro e os objetos ao lado sem renderizar de novo.
        PT = float(FUNDO.get("proporcao_topo", 0.5)); HT = int(round(H * PT / 2) * 2); HB = H - HT
        _DV.update({"ht": HT, "hb": HB, "hc": int(FUNDO.get("cena_altura", HB if HT == H // 2 else round(HB * 1.5)))})
        _dv = FUNDO.get("posicoes", {}); e = HT / H
        if HT == H // 2:
            Y_LEG, Y_FONTE, Y_CRED = _dv.get("legenda", 0.5), _dv.get("fontes", 0.80), _dv.get("credito", 0.466)
        else:   # legenda, crédito e fontes logo acima da emenda: a faixa do Pixel fica livre (Pixel na metade de cima dela)
            Y_LEG, Y_FONTE, Y_CRED = _dv.get("legenda", e - 0.062), _dv.get("fontes", e - 0.011), _dv.get("credito", e - 0.03)
        Y_ROT, Y_PIL = _dv.get("rotulo", 0.086), _dv.get("pilula", 0.136)
    _FUNDO_TR = _Trecho({"arquivo": FUNDO["saida"], "tipo": "video", "inicio": 0.0, "fim": 1e9,
                         "tam": (W, _DV["ht"]) if LAYOUT == "dividida" else (W, H)})

def _cartao_pixel(q3d):
    global _PX_MASK
    x0, y0, x1, y1 = _PX["recorte"]; lw = int(_PX["largura"]); lh = round(lw * (y1 - y0) / (x1 - x0))
    im = q3d.crop((x0, y0, x1, y1)).resize((lw, lh), Image.LANCZOS)
    b, rad = 6, 30
    if _PX_MASK is None:
        m = Image.new("L", (lw + 2 * b, lh + 2 * b), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, lw + 2 * b - 1, lh + 2 * b - 1), rad + b, fill=255)
        mi = Image.new("L", (lw, lh), 0); ImageDraw.Draw(mi).rounded_rectangle((0, 0, lw - 1, lh - 1), rad, fill=255)
        _PX_MASK = (m, mi)
    m, mi = _PX_MASK
    c = Image.new("RGBA", (lw + 2 * b + 16, lh + 2 * b + 16), (0, 0, 0, 0))
    sombra = Image.new("RGBA", m.size, (0, 0, 0, 110)); c.paste(sombra, (10, 12), m)
    c.paste(Image.new("RGBA", m.size, (255, 255, 255, 240)), (0, 0), m)
    c.paste(im, (b, b), mi)
    return c

def _dividida(q3d, t):
    HT, HB, HC = _DV["ht"], _DV["hb"], _DV["hc"]
    yc = next((int(c["y"]) for c in _DV["trechos"] if c["de"] <= t < c["ate"]), _DV["yc"])
    yc = max(HC // 2, min(H - HC // 2, yc))
    base = q3d.crop((0, yc - HC // 2, W, yc - HC // 2 + HC)); out = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    if HC != HB:
        from PIL import ImageFilter
        lb = round(W * HB / HC)
        fundo = base.resize((W, HC), Image.BILINEAR).crop((0, (HC - HB) // 2, W, (HC - HB) // 2 + HB)).filter(ImageFilter.GaussianBlur(18))
        fundo = Image.blend(fundo, Image.new("RGBA", fundo.size, (0, 0, 0, 255)), 0.35)
        fundo.paste(base.resize((lb, HB), Image.LANCZOS), ((W - lb) // 2, 0)); base = fundo
    out.paste(base, (0, HT))
    topo = _FUNDO_TR.quadro(t)
    if topo is not None: out.paste(topo, (0, 0))
    lw = _DV["linha"]; ImageDraw.Draw(out).rectangle((0, HT - lw // 2, W, HT - lw // 2 + lw - 1), fill=_DV["cor"])
    return out

def fundo_aplicar(q3d, t):
    if LAYOUT == "dividida": return _dividida(q3d, t)
    base = _FUNDO_TR.quadro(t) or q3d
    if _PX:
        a = float(_PX.get("de", 0)); z = _PX.get("ate", "narracao"); z = DUR_NARR if z == "narracao" else float(z)
        if a <= t < z:
            f = min(1.0, (t - a) / 0.25, (z - t) / 0.25)
            c = _cartao_pixel(q3d)
            if f < 1: c.putalpha(c.getchannel("A").point(lambda v: int(v * f)))
            base = base.copy(); base.alpha_composite(c, (int(_PX["x"]), int(_PX["y"])))
    return base

F_CRED = fonte(28, "SemiBold")
def broll_credito(ov, t):
    """Crédito na tela (obrigatório nos trechos oficiais: "Imagem: <Editora> (trailer oficial)")."""
    for r in BROLL:
        if r["inicio"] <= t < r["fim"] and r.get("credito_tela") and r.get("credito"):
            texto_contorno(ImageDraw.Draw(ov), (W / 2, H * 0.865), r["credito"], F_CRED, (240, 240, 240), 3)

def fundo_credito(ov, t=None):
    """Crédito fixo do fundo oficial (ex.: "Imagens: Valve (CS2)"), o vídeo inteiro (no layout "dividida", fora da
    capa e do pedido de like, que passam por cima da emenda)."""
    if LAYOUT == "dividida" and t is not None and ((CAPA is not None and t < CAPA_DUR) or (CURTIR and t >= DUR_NARR + 0.1)):
        return
    if FUNDO.get("credito"):
        texto_contorno(ImageDraw.Draw(ov), (W / 2, H * Y_CRED), FUNDO["credito"], F_CRED, (240, 240, 240), 3)

if __name__ == "__main__":
    frames = sorted(x for x in os.listdir(os.path.join(PASTA, "frames")) if x.endswith(".jpg"))
    so_preview = len(sys.argv) > 3
    if so_preview:
        for t in [float(v) for v in sys.argv[3].split(",")]:
            fr = os.path.join(PASTA, "frames", "f_%04d.jpg" % (int(round(t * FPS)) + 1))
            base = Image.open(fr).convert("RGBA").resize((W, H), Image.LANCZOS) if os.path.exists(fr) else Image.new("RGBA", (W, H), (90, 150, 230, 255))
            if BROLL: base = broll_aplicar(base, t)
            if FUNDO: base = fundo_aplicar(base, t)
            base = anti_borda(base)
            base.alpha_composite(overlay(t))
            if BROLL: broll_credito(base, t)
            if FUNDO: fundo_credito(base, t)
            base.convert("RGB").save(os.path.join(PASTA, "preview", f"c_{t:06.2f}.jpg"), quality=88)
        sys.exit()
    aud = audio()
    # COMPOR_SAIDA=demo_broll.mp4 grava noutro arquivo (e a capa em demo_broll_capa.jpg), sem tocar no final.mp4
    nome_saida = os.environ.get("COMPOR_SAIDA", "final.mp4")
    out = os.path.join(PASTA, nome_saida)
    capa_jpg = "capa.jpg" if nome_saida == "final.mp4" else os.path.splitext(nome_saida)[0] + "_capa.jpg"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", aud, "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high",
                           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    dur_audio = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", aud], capture_output=True, text=True).stdout)
    # quadros podem ter sido renderizados com passo (ex.: 1 a cada 2): usa o último quadro disponível
    nums = sorted(int(x[2:6]) for x in frames)
    import bisect
    for k in range(int(dur_audio * FPS)):
        t = k / FPS
        nome = "f_%04d.jpg" % nums[max(0, bisect.bisect_right(nums, k + 1) - 1)]
        quadro = Image.open(os.path.join(PASTA, "frames", nome)).convert("RGBA").resize((W, H), Image.BICUBIC)
        if BROLL: quadro = broll_aplicar(quadro, t)
        if FUNDO: quadro = fundo_aplicar(quadro, t)
        base = anti_borda(quadro)
        base.alpha_composite(overlay(t))
        if BROLL: broll_credito(base, t)
        if FUNDO: fundo_credito(base, t)
        ff.stdin.write(base.convert("RGB").tobytes())
        if k == (0 if CAPA is not None else int(5.6 * FPS)): base.convert("RGB").save(os.path.join(PASTA, capa_jpg), quality=92)
    ff.stdin.close(); ff.wait()
    print("OK", out)
