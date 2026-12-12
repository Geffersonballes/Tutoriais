"""Compositor genérico do formato BALLES (aprovado pelo dono 07/12). Cada vídeo só escreve um ESPEC em cena.py:

ESPEC = {
  "abas": ["Resumo", "...", ...],            # aba ativa por segmento em "aba_seg" (opcional)
  "aba_seg": {0: 0, 1: 1, ...},
  "chaves": {seg: ["palavra", ...]},         # palavras em itálico ciano na legenda
  "fontes": {seg: "Fonte: ..."},
  "subst": [("cem por cento", "100%"), ...], # grafia da legenda
  "cenas": {seg: [cartão, cartão, ...]},     # cartões empilhados de cima para baixo
  "capa": 1.2,                                # instante da capa (s)
}
Cartão = dict com "tipo" e "em" (quando entra: -1 = já no 1º quadro; "palavra" = quando a voz diz; número = s após o início do segmento).
Tipos: titulo · kpi · par (dois kpi lado a lado) · lista · travado · presta · enquete · segue · imagem
(desenho PNG que flutua: "arquivo", "titulo", "nota", "ondas", "chips" [{texto, cor, palavra}], "rodape").
Campos comuns: "h" (altura), "zoom" (1.06 = zoom de ênfase enquanto o cartão é o foco).
Uso: from compor_balles import rodar; rodar(AQUI, ESPEC)   → python3 cena.py [storyboard|capa|teste t..|final]"""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from painel import *

X0 = 56; LW = W - 112; MEIO = (LW - 24) // 2

# Área segura do Reels (dono, 11/12: "enquadre melhor o vídeo"): o quadro inteiro é reduzido e
# encaixado longe do topo (botão voltar / "Ver prévia") e da direita (curtir, comentar, enviar).
# ESPEC "seguro": False desliga.
SEG_ESC, SEG_X, SEG_Y, SEG_BORDA = 0.84, 40, 190, 36
_MASCARA = None


def area_segura(im, fundo):
    global _MASCARA
    w, h = int(W * SEG_ESC), int(H * SEG_ESC)
    if _MASCARA is None:
        from PIL import ImageFilter
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rectangle([SEG_BORDA, SEG_BORDA, w - SEG_BORDA, h - SEG_BORDA], fill=255)
        _MASCARA = m.filter(ImageFilter.GaussianBlur(SEG_BORDA / 2))
    pq = im.resize((w, h), Image.LANCZOS)
    fundo = fundo.copy(); fundo.paste(pq, (SEG_X, SEG_Y), _MASCARA)
    return fundo


def rodar(AQUI, E):
    V = Video(AQUI, subst=E.get("subst", []), cauda=1.4)
    INI, tw = V.ini, V.tw
    FIM = {k: (INI[k + 1] if k + 1 < V.nseg else V.dur + 1) for k in range(V.nseg)}
    PN = Painel(V, chaves=E.get("chaves", {}), data=E.get("data", "hoje"))
    ABAS = E.get("abas", ["Resumo"]); ASEG = E.get("aba_seg", {})
    modo = sys.argv[1] if len(sys.argv) > 1 else "final"

    def ate(t, t0, d=1.0): return max(0.0, min(1.0, (t - t0) / d))

    def quando(seg, c):
        em = c.get("em", 0)
        if em == -1: return -1
        if isinstance(em, str): return tw(seg, em) - 0.2
        return INI[seg] - 0.1 + em

    def palavra_t(seg, p, padrao):
        return tw(seg, p) if p else padrao

    # ---------- desenho de cada tipo ----------
    def d_titulo(im, t, seg, c, x, y, w):
        r = cartao(im, t, quando(seg, c), x, y, w, c.get("h", 190))
        if not r: return
        d, x, y = r; icone(d, x + 30, y + 34, c.get("cor", "azul"), c.get("simb", "#"), 70)
        rotulo(d, x + 124, y + 40, c.get("rotulo", ""))
        f = fonte(42, "Bold"); txt = c.get("texto", "")
        if d.textlength(txt, font=f) > w - 160: f = fonte(int(42 * (w - 160) / d.textlength(txt, font=f)), "Bold")
        d.text((x + 124, y + 84), txt, font=f, fill=BRANCO)
        if c.get("sub"): d.text((x + 124, y + 140), c["sub"], font=fonte(26, "Medium"), fill=TXT2)
        if c.get("selo") and t >= palavra_t(seg, c.get("selo_em"), -9) - 0.2:
            fs = fonte(28, "Bold"); ws = d.textlength(c["selo"], font=fs)
            bom = c.get("selo_bom", False)
            d.rounded_rectangle([x + w - ws - 70, y + 24, x + w - 30, y + 72], radius=14, fill=VERDE_BG if bom else ROSA_BG)
            d.text((x + w - ws - 50, y + 32), c["selo"], font=fs, fill=VERDE if bom else ROSA)

    def d_kpi(im, t, seg, c, x, y, w):
        h = c.get("h", 320); t0 = quando(seg, c)
        r = cartao(im, t, t0, x, y, w, h)
        if not r: return
        d, x, y = r; icone(d, x + 30, y + 30, c.get("cor", "rosa"), c.get("simb", "$")); rotulo(d, x + 108, y + 46, c.get("rotulo", ""))
        tam = c.get("tam", 64 if w < LW else 96)
        if "contador" in c:
            k = c["contador"]; tv = palavra_t(seg, k.get("palavra"), t0)
            if t < tv - 0.1: val = k.get("travado", "??")
            else:
                v = k["ate"] * (1 if k.get("sem_contagem") else ease(ate(t, tv - 0.1, 0.9))); casas = k.get("casas", 0)
                val = f"{k.get('prefixo', '')}{v:.{casas}f}{k.get('sufixo', '')}".replace(".", ",")
        else: val = c.get("valor", "")
        if c.get("selo_valor", True): wv = selo(d, x + 30, y + 112, val, bom=c.get("bom", False), tam=tam)
        else:
            d.text((x + 30, y + 108), val, font=fonte(tam + 10, "ExtraBold"), fill=BRANCO); wv = d.textlength(val, font=fonte(tam + 10, "ExtraBold"))
        if c.get("lado"):
            for i, l in enumerate(c["lado"]): d.text((x + 70 + wv, y + 130 + i * 48), l, font=fonte(38, "Bold"), fill=BRANCO)
        if c.get("sub"): d.text((x + 30, max(y + h - 96, y + 112 + tam + 52)), c["sub"], font=fonte(26, "Medium"), fill=TXT2)
        if "barra" in c:
            b = c["barra"]; tb = palavra_t(seg, b.get("palavra"), t0)
            de, at = {"rosa": (ROSA, (255, 60, 90)), "roxo": (ROXO, LILAS), "verde": ((30, 160, 110), VERDE), "ciano": ((20, 120, 160), CIANO), "laranja": (LARANJA_I, ROSA)}[b.get("cor", "rosa")]
            barra(im, x + 30, y + h - 44, w - 60, b["frac"] * ate(t, tb, 0.9), de=de, ate=at, h=14)
        if c.get("link"): link(d, x + 30, y + h - 52, c["link"])

    def d_lista(im, t, seg, c, x, y, w):
        h = c.get("h", 600); r = cartao(im, t, quando(seg, c), x, y, w, h)
        if not r: return
        d, x, y = r; titulo_secao(d, x + 34, y + 28, c.get("titulo", ""), tam=38)
        cores = {"rosa": (ROSA, ROSA_BG), "ambar": (AMBAR, (64, 50, 16)), "verde": (VERDE, VERDE_BG), "azul": (AZUL_I, (26, 34, 70)), "ciano": (CIANO, (12, 52, 60)), "roxo": (LILAS, (44, 30, 72))}
        passo = c.get("passo", 150)
        for i, it in enumerate(c["itens"]):
            ti = palavra_t(seg, it.get("palavra"), quando(seg, c) + 0.3 * i) - 0.15; q = entra(t, ti, 0.25)
            if q <= 0: continue
            fg, bg = cores[it.get("cor", "azul")]; yy = y + 110 + i * passo + int(20 * (1 - q)); hh = passo - 26
            d.rounded_rectangle([x + 30, yy, x + w - 30, yy + hh], radius=22, fill=CARD2, outline=fg if t < ti + 1.0 else BORDA, width=2)
            d.ellipse([x + 60, yy + hh / 2 - 16, x + 92, yy + hh / 2 + 16], fill=fg)
            f = fonte(40, "Bold"); txt = it["texto"]; tag = it.get("tag", "")
            ft = fonte(28, "Bold"); wt = d.textlength(tag, font=ft) if tag else 0
            livre = w - 200 - (wt + 60 if tag else 0)
            if d.textlength(txt, font=f) > livre: f = fonte(int(40 * livre / d.textlength(txt, font=f)), "Bold")
            d.text((x + 120, yy + hh / 2 - 26), txt, font=f, fill=BRANCO)
            if it.get("sub"): d.text((x + 120, yy + hh / 2 + 18), it["sub"], font=fonte(24, "Medium"), fill=TXT2)
            if tag:
                d.rounded_rectangle([x + w - 70 - wt - 40, yy + hh / 2 - 28, x + w - 70, yy + hh / 2 + 28], radius=16, fill=bg)
                d.text((x + w - 70 - wt - 20, yy + hh / 2 - 18), tag, font=ft, fill=fg)
        if c.get("link") and t >= palavra_t(seg, c.get("link_em"), 1e9) - 0.2: link(d, x + 34, y + h - 50, c["link"], tam=28)

    def d_travado(im, t, seg, c, x, y, w):
        h = c.get("h", 440); r = cartao(im, t, quando(seg, c), x, y, w, h)
        if not r: return
        d, x, y = r; titulo_secao(d, x + 34, y + 28, c.get("titulo", ""), tam=38)
        n = c.get("n", 3); tp = palavra_t(seg, c.get("pulsa"), 1e9)
        hl = int(t / 0.35) % n if t >= tp - 0.1 else -1
        for i in range(n):
            yy = y + 110 + i * 104
            d.rounded_rectangle([x + 30, yy, x + w - 30, yy + 84], radius=18, fill=CARD2, outline=CIANO if hl == i else BORDA, width=2)
            d.rounded_rectangle([x + 50, yy + 22, x + 90, yy + 62], radius=10, fill=(34, 42, 64)); d.text((x + 62, yy + 26), str(i + 1), font=fonte(28, "Bold"), fill=LILAS)
            barra(im, x + 116, yy + 36, w - 300, 0.3 + 0.5 * ((t * 0.7 + i * 0.3) % 1))
            cx = x + w - 110; d.rounded_rectangle([cx, yy + 32, cx + 30, yy + 58], radius=6, fill=TXT2); d.arc([cx + 5, yy + 16, cx + 25, yy + 40], 180, 360, fill=TXT2, width=5)

    def d_presta(im, t, seg, c, x, y, w):
        t0 = quando(seg, c)
        if t0 <= t <= t0 + 0.12: im.alpha_composite(Image.new("RGBA", (W, H), AMBAR + (int(110 * (1 - (t - t0) / 0.12)),)))
        h = c.get("h", 900); r = cartao(im, t, t0, x, y, w, h)
        if not r: return
        d, x, y = r; titulo_secao(d, x + 34, y + 34, c.get("titulo", "Presta atenção"), cor=AMBAR, tam=56)
        if c.get("sub"): d.text((x + 58, y + 120), c["sub"], font=fonte(28, "Medium"), fill=TXT2)
        for i, n in enumerate(c["notas"]):
            ti = palavra_t(seg, n.get("palavra"), t0 + 0.4 + i) - 0.2; q = entra(t, ti, 0.25)
            if q <= 0: continue
            bom = n.get("bom", True); fg, bg = (VERDE, VERDE_BG) if bom else (ROSA, ROSA_BG)
            yy = y + 200 + i * 330 + int(24 * (1 - q))
            d.rounded_rectangle([x + 30, yy, x + w - 30, yy + 290], radius=24, fill=bg, outline=fg, width=3)
            d.text((x + 64, yy + 34), ("✓ " if bom else "✗ ") + n["cab"], font=fonte(36, "ExtraBold"), fill=fg)
            f = fonte(44, "Bold"); txt = n["texto"]
            if d.textlength(txt, font=f) > w - 140: f = fonte(int(44 * (w - 140) / d.textlength(txt, font=f)), "Bold")
            d.text((x + 64, yy + 104), txt, font=f, fill=BRANCO)
            if n.get("sub"): d.text((x + 64, yy + 176), n["sub"], font=fonte(26, "Medium"), fill=TXT2)

    def d_enquete(im, t, seg, c, x, y, w):
        h = c.get("h", 760); r = cartao(im, t, quando(seg, c), x, y, w, h)
        if not r: return
        d, x, y = r; icone(d, x + 30, y + 30, "azul", "?"); rotulo(d, x + 108, y + 46, c.get("rotulo", "enquete do dia"))
        for i, s in enumerate(c["pergunta"]): d.text((x + 30, y + 120 + i * 66), s, font=fonte(54, "ExtraBold"), fill=BRANCO)
        ops = c.get("opcoes", [("SIM", "verde", "sim"), ("NÃO", "rosa", "não")]); n = len(ops); bw0 = (w - 60 - 24 * (n - 1)) // n
        for i, (lab, cor, pal) in enumerate(ops):
            fg, bg = (VERDE, VERDE_BG) if cor == "verde" else (ROSA, ROSA_BG) if cor == "rosa" else (CIANO, (12, 52, 60))
            tt = palavra_t(seg, pal, 1e9); pul = 1 + 0.06 * max(0, 1 - abs(t - tt - 0.15) / 0.3)
            bw, bh = int(bw0 * pul), int(170 * pul); cx, cy = x + 30 + i * (bw0 + 24) + bw0 // 2, y + 380
            d.rounded_rectangle([cx - bw // 2, cy - bh // 2, cx + bw // 2, cy + bh // 2], radius=28, fill=bg, outline=fg, width=4)
            f = fonte(int((90 if n <= 2 else 80) * pul), "Black"); wl = d.textlength(lab, font=f); d.text((cx - wl / 2, cy - 56 * pul), lab, font=f, fill=fg)
        d.rounded_rectangle([x + 30, y + 510, x + w - 30, y + 600], radius=18, fill=CARD2)
        d.text((x + 60, y + 538), "você · agora", font=fonte(26, "SemiBold"), fill=TXT3)
        dig = c.get("digita", ops[0][0]); k = ate(t, palavra_t(seg, c.get("digita_em", "comenta"), 1e9), 0.4)
        d.text((x + 250, y + 530), dig[:int(len(dig) * k)], font=fonte(40, "Bold"), fill=BRANCO)
        link(d, x + 34, y + 640, c.get("link", "comenta aqui embaixo ↓"), tam=30)

    def d_segue(im, t, seg, c, x, y, w):
        r = cartao(im, t, quando(seg, c), x, y, w, c.get("h", 130))
        if not r: return
        d, x, y = r
        if c.get("foto", "texto" not in c):
            from capa_dono import avatar
            im.alpha_composite(avatar(84), (x + 24, y + 23)); d.text((x + 126, y + 26), "@geffersonballes", font=fonte(24, "SemiBold"), fill=CIANO)
            d.text((x + 126, y + 60), c.get("texto", "Segue pra ver as novidades de amanhã"), font=fonte(32, "Bold"), fill=BRANCO)
        else:
            icone(d, x + 30, y + 34, "ciano", "↗"); d.text((x + 108, y + 44), c.get("texto", "Todo dia 3 novidades de IA · segue"), font=fonte(32, "Bold"), fill=BRANCO)

    def d_imagem(im, t, seg, c, x, y, w):
        """Cartão com desenho (PNG) que flutua, ondas de voz opcionais e etiquetas que entram com a fala."""
        h = c.get("h", 760); t0 = quando(seg, c); r = cartao(im, t, t0, x, y, w, h)
        if not r: return
        d, x, y = r
        if c.get("titulo"): titulo_secao(d, x + 34, y + 28, c["titulo"], tam=38)
        if c.get("nota"):
            fn = fonte(24, "SemiBold"); wn = d.textlength(c["nota"], font=fn)
            d.rounded_rectangle([x + w - wn - 70, y + 26, x + w - 30, y + 70], radius=14, fill=(64, 50, 16)); d.text((x + w - wn - 50, y + 34), c["nota"], font=fn, fill=AMBAR)
        global _IMGS
        try: _IMGS
        except NameError: _IMGS = {}
        if c["arquivo"] not in _IMGS: _IMGS[c["arquivo"]] = Image.open(c["arquivo"]).convert("RGBA")
        src = _IMGS[c["arquivo"]]; q = ease(ate(t, t0, 0.6)); esc = c.get("escala", 0.82) * (0.85 + 0.15 * q)
        img = src.resize((int(src.width * esc), int(src.height * esc)), Image.LANCZOS)
        import math
        flut = int(10 * math.sin((t - t0) * 2.2)); cx = x + w // 2; cy = y + c.get("img_y", 330) + flut
        if c.get("ondas"):
            dd = ImageDraw.Draw(im)
            for k in range(3):
                fase = ((t - t0) * 0.6 + k / 3) % 1; a = int(200 * (1 - fase) * q)
                rr = int(img.width * (0.40 + 0.12 * fase))
                for lado in (-1, 1):
                    a0, a1 = (150, 210) if lado < 0 else (-30, 30)
                    dd.arc([cx - rr, cy - rr * 0.55 - 40, cx + rr, cy + rr * 0.55 - 40], a0, a1, fill=CIANO + (a,), width=5)
        img.putalpha(img.getchannel("A").point(lambda v: int(v * q)))
        im.alpha_composite(img, (cx - img.width // 2, cy - img.height // 2))
        cores = {"rosa": (ROSA, ROSA_BG), "ambar": (AMBAR, (64, 50, 16)), "verde": (VERDE, VERDE_BG), "ciano": (CIANO, (12, 52, 60)), "roxo": (LILAS, (44, 30, 72))}
        d = ImageDraw.Draw(im)
        for i, ch in enumerate(c.get("chips", [])):
            ti = palavra_t(seg, ch.get("palavra"), t0 + 0.4 + 0.4 * i) - 0.15; qi = entra(t, ti, 0.25)
            if qi <= 0: continue
            fg, bg = cores[ch.get("cor", "ciano")]; f = fonte(34, "Bold"); tw_ = d.textlength(ch["texto"], font=f)
            col = ch.get("col", i % 2); lin = ch.get("lin", i // 2)
            bx = x + 30 if col == 0 else x + w - 30 - tw_ - 70; by = y + h - 190 + lin * 84 + int(16 * (1 - qi))
            if ch.get("centro"): bx = x + (w - tw_ - 70) // 2
            d.rounded_rectangle([bx, by, bx + tw_ + 70, by + 66], radius=20, fill=bg, outline=fg if t < ti + 1.0 else BORDA, width=2)
            d.ellipse([bx + 18, by + 25, bx + 34, by + 41], fill=fg); d.text((bx + 46, by + 12), ch["texto"], font=f, fill=BRANCO)
        if c.get("rodape"): d.text((x + 34, y + h - 40), c["rodape"], font=fonte(22, "Medium"), fill=TXT3)

    DES = {"titulo": d_titulo, "kpi": d_kpi, "lista": d_lista, "travado": d_travado, "presta": d_presta, "enquete": d_enquete, "segue": d_segue, "imagem": d_imagem}
    ALT = {"titulo": 190, "kpi": 320, "lista": 600, "travado": 440, "presta": 900, "enquete": 760, "segue": 130, "imagem": 760}

    def quadro(t):
        seg = V.seg(t); im = PN.base(t)
        y = PN.cabecalho(im, t, ABAS, ASEG.get(seg, 0)) + 20
        foco = None
        for c in E["cenas"].get(seg, []):
            if c["tipo"] == "par":
                a, b = c["itens"]; h = max(a.get("h", 320), b.get("h", 320))
                d_kpi(im, t, seg, a, X0, y, MEIO); d_kpi(im, t, seg, b, X0 + MEIO + 24, y, MEIO); cc = a
            else:
                h = c.get("h", ALT[c["tipo"]]); DES[c["tipo"]](im, t, seg, c, X0, y, LW); cc = c
            if c.get("zoom"):
                t0 = quando(seg, cc); foco = (W / 2, y + h / 2, c["zoom"], t0 + 0.3, c.get("zoom_ate", FIM[seg]) if not isinstance(c.get("zoom_ate"), str) else tw(seg, c["zoom_ate"]))
            y += h + 30
        if seg == 0 and E.get("zoom_entrada", True): im = camera(im, 1 + 0.08 * max(0, 1 - t / 0.7), W / 2, 760)
        if foco:
            fx, fy, z, a0, a1 = foco; e = envelope(t, a0, a1, 0.4)
            if e > 0: im = camera(im, 1 + (z - 1) * e, fx, fy)
        PN.legenda(im, t, y=1390)
        if seg in E.get("fontes", {}): chip_fonte(im, E["fontes"][seg])
        if E.get("seguro", True): im = area_segura(im, PN.base(t))
        return im.convert("RGB")

    if modo == "teste":
        for s in sys.argv[2:]: quadro(float(s)).save(f"{AQUI}/teste_{s}.png")
        return
    if modo == "storyboard":
        ts = [0.0, 2.0] + [(INI[k] + FIM[k]) / 2 for k in range(1, V.nseg)] + [V.dur - 0.6]
        ts = ts[:9]
        sb = Image.new("RGB", (360 * 3 + 40, 640 * 3 + 40), (0, 0, 0))
        for i, tt in enumerate(ts): sb.paste(quadro(tt).resize((360, 640)), (10 + (i % 3) * 370, 10 + (i // 3) * 650))
        sb.save(f"{AQUI}/storyboard.jpg", quality=88); print("ok storyboard"); return
    if modo == "capa":
        quadro(E.get("capa", 1.5)).save(f"{AQUI}/capa.jpg", quality=92); print("ok capa"); return
    saida = f"{AQUI}/final.mp4"
    pops = [INI[k] for k in range(1, V.nseg)]
    a = V.audio(cortes=pops, pops=pops, clima="curioso")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", a, "-vf", "noise=alls=2:allf=t+u", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for f in range(int(V.dur * FPS)): ff.stdin.write(quadro(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("ok", saida, round(V.dur, 1), "s")
