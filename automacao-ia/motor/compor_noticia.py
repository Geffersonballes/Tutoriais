"""Compositor genérico do modelo "Plantão IA" para NOTÍCIAS (3 itens + presta atenção + CTA).
Cada pasta de vídeo tem um cena.py que define ESPEC e chama rodar(AQUI, ESPEC).
Segmentos (parágrafos da narração): 0 = gancho; 1..n = itens; n+1 = "presta atenção"; último = CTA.
ESPEC = {
  "tag": "IA DO DIA #3", "titulo": ["MÚSICA DE IA", "PERDEU DINHEIRO"],
  "itens": [{"rotulo": "1/3", "titulo": "...", "chip": "...", "visual": {...}}, ...],
  "presta": {"titulo": "...", "linhas": ["...", "..."]},
  "cta": {"palavra": "SIM OU NÃO", "pergunta": ["MÚSICA DE IA", "DEVERIA GANHAR IGUAL?"]},
  "chaves": {seg: ["palavra", ...]}, "fontes": {seg: "Fonte: ..."}, "subst": [("cem por cento", "100%"), ...]}
Visuais: {"tipo": "numero", "valor": 43, "prefixo": "", "sufixo": "%", "legenda": "...", "palavra": "quarenta"}
         {"tipo": "cartoes", "itens": [("texto", "palavra_falada", cor)], "titulo": "..."}
         {"tipo": "carimbo", "texto": "PROIBIDO", "sub": "...", "palavra": "proibidos"}
         {"tipo": "versus", "esq": ("SEM IA", "recebe"), "dir": ("100% IA", "não recebe"), "palavra": "..."}"""
import os, sys, subprocess
from noticia import *


def _lista(im, t, itens, abertos, y0=640):
    d = ImageDraw.Draw(im); n = len(itens)
    d.rounded_rectangle([90, y0, W - 90, y0 + 90 + n * 96], radius=28, fill=NAVY, outline=(70, 100, 160), width=3)
    d.text((130, y0 + 28), espacado(f"{n} mudanças"), font=fonte(26, "Bold"), fill=AMARELO)
    for i in range(n):
        y = y0 + 80 + i * 96; ab = i in abertos
        d.rounded_rectangle([120, y, W - 120, y + 78], radius=16, fill=(28, 46, 90) if ab else (20, 30, 58))
        d.text((146, y + 18), str(i + 1), font=fonte(38, "Black"), fill=AMARELO)
        if ab:
            s = itens[i]["titulo"]; f = fonte(30, "Bold"); w = d.textlength(s, font=f)
            if w > W - 340: f = fonte(int(30 * (W - 340) / w), "Bold")
            d.text((200, y + 22), s, font=f, fill=BRANCO)
        else:
            for k in range(3): d.rounded_rectangle([200 + k * 150, y + 32, 330 + k * 150, y + 48], radius=8, fill=(60, 74, 110))
            cx = W - 180; d.rounded_rectangle([cx, y + 32, cx + 34, y + 60], radius=6, fill=AMARELO)
            d.arc([cx + 5, y + 16, cx + 29, y + 42], 180, 360, fill=AMARELO, width=5)


def _visual(im, t, vis, tw_seg, y=560):
    d = ImageDraw.Draw(im); tipo = vis["tipo"]
    if tipo == "numero":
        t0 = tw_seg(vis.get("palavra", "")) - 0.1; q = max(0, min(1, (t - t0) / 0.9))
        v = vis["valor"] * (1 - (1 - q) ** 3)
        s = f'{vis.get("prefixo", "")}{int(round(v)) if isinstance(vis["valor"], int) else round(v, 1)}{vis.get("sufixo", "")}'
        f = fonte(230, "Black"); w = d.textlength(s, font=f)
        if t >= t0: d.text(((W - w) / 2, y + 60), s, font=f, fill=AMARELO, stroke_width=10, stroke_fill=(0, 0, 0))
        if t >= t0 + 0.4:
            f2 = fonte(40, "Bold"); w2 = d.textlength(vis["legenda"], font=f2)
            d.rounded_rectangle([(W - w2) / 2 - 30, y + 360, (W + w2) / 2 + 30, y + 430], radius=20, fill=NAVY)
            d.text(((W - w2) / 2, y + 372), vis["legenda"], font=f2, fill=BRANCO)
    elif tipo == "cartoes":
        if vis.get("titulo"): d.text((90, y), espacado(vis["titulo"]), font=fonte(26, "Bold"), fill=(200, 215, 240))
        for i, (s, p, cor) in enumerate(vis["itens"]):
            q = entra(t, tw_seg(p) - 0.12, 0.25)
            if q <= 0: continue
            yy = y + 60 + i * 130 + int(20 * (1 - q))
            d.rounded_rectangle([70, yy, W - 70, yy + 108], radius=22, fill=NAVY, outline=cor, width=4)
            d.ellipse([100, yy + 30, 148, yy + 78], fill=cor)
            f = fonte(40, "ExtraBold"); w = d.textlength(s, font=f)
            if w > W - 280: f = fonte(int(40 * (W - 280) / w), "ExtraBold")
            d.text((176, yy + 30), s, font=f, fill=BRANCO)
    elif tipo == "carimbo":
        t0 = tw_seg(vis.get("palavra", "")) - 0.1
        if t >= t0:
            q = min(1, (t - t0) / 0.18); s = 1.8 - 0.8 * q
            ca = Image.new("RGBA", (900, 300), (0, 0, 0, 0)); dc = ImageDraw.Draw(ca)
            dc.rounded_rectangle([20, 20, 880, 280], radius=30, outline=VERMELHO, width=16)
            f = fonte(150, "Black"); w = dc.textlength(vis["texto"], font=f); dc.text(((900 - w) / 2, 50), vis["texto"], font=f, fill=VERMELHO)
            ca = ca.rotate(-8, expand=True, resample=Image.BICUBIC)
            ca = ca.resize((int(ca.width * s), int(ca.height * s)), Image.LANCZOS)
            im.alpha_composite(ca, ((W - ca.width) // 2, y + 150 - (ca.height - 300) // 2))
            if vis.get("sub") and t >= t0 + 0.5:
                f2 = fonte(38, "Bold"); w2 = d.textlength(vis["sub"], font=f2); d.text(((W - w2) / 2, y + 560), vis["sub"], font=f2, fill=BRANCO, stroke_width=4, stroke_fill=(0, 0, 0))
    elif tipo == "versus":
        q = entra(t, tw_seg(vis.get("palavra", "")) - 0.1, 0.3)
        for k, ((a, b), cor, x0) in enumerate([(vis["esq"], VERDE_OK, 70), (vis["dir"], VERMELHO, W // 2 + 15)]):
            qq = q if k == 0 else entra(t, tw_seg(vis.get("palavra", "")) + 0.3, 0.3)
            if qq <= 0: continue
            yy = y + 40 + int(20 * (1 - qq))
            d.rounded_rectangle([x0, yy, x0 + W // 2 - 85, yy + 380], radius=26, fill=NAVY, outline=cor, width=5)
            f = fonte(54, "Black"); w = d.textlength(a, font=f); d.text((x0 + (W // 2 - 85 - w) / 2, yy + 80), a, font=f, fill=BRANCO)
            f2 = fonte(38, "Bold"); w2 = d.textlength(b, font=f2); d.text((x0 + (W // 2 - 85 - w2) / 2, yy + 220), b, font=f2, fill=cor)


def flash(im, t, t0, dd=0.12):
    if t0 <= t <= t0 + dd: im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - (t - t0) / dd)))))


def rodar(AQUI, E):
    V = Video(AQUI, subst=E.get("subst", []), cauda=1.4)
    INI, tw = V.ini, V.tw
    FIM = {k: (INI[k + 1] if k + 1 < V.nseg else V.dur + 1) for k in range(V.nseg)}
    LEG = Legenda(V, E.get("chaves", {}))
    n = len(E["itens"]); SP = n + 1; SC = n + 2
    modo = sys.argv[1] if len(sys.argv) > 1 else "final"

    def quadro(t):
        seg = V.seg(t); im = fundo_azul()
        if seg == 0:
            d = ImageDraw.Draw(im); f = fonte(92, "Black")
            for i, s in enumerate(E["titulo"]):
                fs = f; w = d.textlength(s, font=fs)
                if w > W - 100: fs = fonte(int(92 * (W - 100) / w), "Black"); w = d.textlength(s, font=fs)
                d.text(((W - w) / 2, 250 + i * 108), s, font=fs, fill=AMARELO if i == 0 else BRANCO, stroke_width=7, stroke_fill=(0, 0, 0))
            _lista(im, t, E["itens"], [])
            im = camera(im, 1 + 0.12 * max(0, 1 - t / 0.7), W / 2, 760)
        elif 1 <= seg <= n:
            it = E["itens"][seg - 1]
            _visual(im, t, it["visual"], lambda p, s=seg: tw(s, p))
            cartao_passo(im, t, INI[seg] - 0.1, it.get("rotulo", f"{seg}/{n}"), it["titulo"], chip=it.get("chip"), y=200)
            progresso(im, seg, n, y=1560)
            z = it["visual"].get("zoom")
            if z: im = camera(im, 1 + (z - 1) * envelope(t, INI[seg] + 0.8, FIM[seg] - 0.1, 0.4), W / 2, 900)
            flash(im, t, INI[seg] - 0.1)
        elif seg == SP:
            pr = E["presta"]; d = ImageDraw.Draw(im)
            cartao_passo(im, t, INI[seg] + 1.2, "presta atenção", pr["titulo"], y=200)
            for i, s in enumerate(pr.get("linhas", [])):
                q = entra(t, INI[seg] + 1.4 + i * 0.5, 0.3)
                if q <= 0: continue
                f = fonte(46, "ExtraBold"); w = d.textlength(s, font=f); yy = 640 + i * 150
                d.rounded_rectangle([(W - w) / 2 - 40, yy, (W + w) / 2 + 40, yy + 100], radius=24, fill=NAVY, outline=(70, 100, 160), width=3)
                d.text(((W - w) / 2, yy + 24), s, font=f, fill=BRANCO)
            im = presta_atencao(im, t, INI[seg] - 0.05, dur=1.3)
        else:
            cta = E["cta"]; d = ImageDraw.Draw(im)
            _lista(im, t, E["itens"], list(range(n)), y0=560)
            for i, s in enumerate(cta.get("pergunta", [])):
                f = fonte(60, "Black"); w = d.textlength(s, font=f); d.text(((W - w) / 2, 280 + i * 76), s, font=f, fill=BRANCO, stroke_width=6, stroke_fill=(0, 0, 0))
            flash(im, t, INI[seg] - 0.1)
            cta_comenta(im, t, tw(seg, "comenta") - 0.15, cta["palavra"], cta.get("sub", "sua opinião nos comentários"))
        tag_topo(im, E["tag"]); selo_ia_perfil(im)
        LEG(im, t, y=1400)
        if seg in E.get("fontes", {}): chip_fonte(im, E["fontes"][seg])
        return im.convert("RGB")

    if modo == "teste":
        for s in sys.argv[2:]: quadro(float(s)).save(f"{AQUI}/teste_{s}.png")
        return
    if modo == "storyboard":
        ts = [0.0, 2.0] + [(INI[k] + FIM[k]) / 2 for k in range(1, n + 1)] + [INI[SP] + 0.5, INI[SP] + 2.5, tw(SC, "comenta") + 0.6]
        sb = Image.new("RGB", (360 * 3 + 40, 640 * 3 + 40), (0, 0, 0))
        for i, tt in enumerate(ts[:9]): sb.paste(quadro(tt).resize((360, 640)), (10 + (i % 3) * 370, 10 + (i // 3) * 650))
        sb.save(f"{AQUI}/storyboard.jpg", quality=88); print("ok storyboard"); return
    if modo == "capa":
        quadro(0.8).save(f"{AQUI}/capa.jpg", quality=92); print("ok capa"); return
    saida = f"{AQUI}/previa.mp4" if modo == "previa" else f"{AQUI}/final.mp4"
    pops = [INI[k] for k in range(1, V.nseg)] + [tw(SC, "comenta")]
    a = V.audio(cortes=[INI[k] for k in range(1, V.nseg)], pops=pops, clima="curioso")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", a, "-vf", "noise=alls=2:allf=t+u", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for f in range(int(V.dur * FPS)): ff.stdin.write(quadro(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("ok", saida, round(V.dur, 1), "s")
