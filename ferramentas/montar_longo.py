#!/usr/bin/env python3
"""Monta um VÍDEO LONGO 16:9 (YouTube) juntando Shorts já publicados. Roda no PC do dono (worker, tipo "longo")
ou em qualquer máquina com ffmpeg + Pillow. Formato aprovado pelo dono em 25/11:
Short no centro (608x1080) sobre o próprio vídeo desfocado, painel "PEÇA N" à esquerda, título e progresso
à direita, cartões de capítulo, abertura e fecho na voz do dono, anti-borda (vinheta + grão), −14 LUFS.

Uso: python montar_longo.py <pasta>       (PREVIA=1 → 960x540, só 8 s de cada peça, para teste)
A pasta tem longo.json:
{
 "titulo_card": "A GUERRA MODERNA\\nPARTE 2", "subtitulo_card": "explicada peça por peça",
 "lado": ["COMO FUNCIONA", "A GUERRA", "MODERNA 2"],
 "pecas": [{"id": "misseis", "url": "https://static.metricool.com/...mp4", "fim": 84.9,
            "titulo": "Por que os mísseis acabam", "abertura_em": 30}],
 "abertura_ids": ["misseis", "refinaria", "bloqueio", "libia", "moldavia"],
 "intro": "intro.mp3", "outro": "outro.mp3", "crf": 24
}
Saída na pasta: final.mp4, folha.jpg, capitulos.txt.
"""
import json, os, sys, subprocess, urllib.request, shutil

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
FONTE = os.path.join(RAIZ, "tiktok-geopolitica", "assets", "fonts", "Montserrat[wght].ttf")
FF = os.environ.get("FFMPEG", "ffmpeg"); FP = os.environ.get("FFPROBE", "ffprobe")
AM = (255, 204, 0); VM = (220, 40, 40); BR = (255, 255, 255)

def ff(*a):
    r = subprocess.run([FF, "-nostdin", "-y", "-v", "error", *a], capture_output=True, text=True)
    if r.returncode: raise RuntimeError("ffmpeg: " + r.stderr[-800:])

def dur(p):
    return float(subprocess.run([FP, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout.strip())

def fo(t, w=b"Black"):
    from PIL import ImageFont
    f = ImageFont.truetype(FONTE, t)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f

def quebra(s):
    w = s.split()
    if len(s) < 14 or len(w) < 2: return s
    b = min(range(1, len(w)), key=lambda h: abs(len(" ".join(w[:h])) - len(" ".join(w[h:]))))
    return " ".join(w[:b]) + "\n" + " ".join(w[b:])

def gerar_pngs(cfg, tmp):
    from PIL import Image, ImageDraw
    W, H = 1920, 1080; vx0 = (W - 608) // 2; N = len(cfg["pecas"]); lado = cfg["lado"]
    for i, p in enumerate(cfg["pecas"]):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx = vx0 // 2
        d.rounded_rectangle((cx - 150, 380, cx + 150, 450), 20, fill=VM)
        d.text((cx, 415), f"PEÇA {i + 1}", font=fo(44), fill=BR, anchor="mm")
        y = 520
        for ln in quebra(p["titulo"]).split("\n"):
            d.text((cx, y), ln, font=fo(54), fill=BR, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0)); y += 70
        rx = vx0 + 608 + cx
        d.text((rx, 420), lado[0], font=fo(40, b"ExtraBold"), fill=BR, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
        d.text((rx, 480), lado[1], font=fo(60), fill=AM, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
        d.text((rx, 550), lado[2], font=fo(60), fill=AM, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
        for k in range(N):
            x = rx - (N - 1) * 20 + k * 40
            d.ellipse((x - 12, 628, x + 12, 652), fill=AM if k <= i else (90, 90, 90))
        d.text((rx, 940), "PEÇA POR PEÇA", font=fo(34, b"ExtraBold"), fill=BR, anchor="mm")
        d.text((W - 40, 1040), "Conteúdo gerado com IA", font=fo(24, b"SemiBold"), fill=(220, 220, 220), anchor="rm")
        im.save(os.path.join(tmp, f"lat{i}.png"))
        if p.get("formato") == "169":   # clipe 16:9: tarja de baixo com a peça e o crédito do streamer
            im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            t = f"PEÇA {i + 1} · {p['titulo']}"; f = fo(34)
            w = d.textlength(t, font=f); d.rounded_rectangle((40, 980, 40 + w + 40, 1040), 16, fill=VM); d.text((60, 1010), t, font=f, fill=BR, anchor="lm")
            cr = p.get("credito", ""); f2 = fo(28, b"ExtraBold"); w2 = d.textlength(cr, font=f2)
            if cr: d.rounded_rectangle((W - 60 - w2 - 30, 985, W - 40, 1035), 14, fill=(0, 0, 0, 170)); d.text((W - 55, 1010), cr, font=f2, fill=BR, anchor="rm")
            d.rounded_rectangle((W - 330, 30, W - 40, 80), 14, fill=(0, 0, 0, 150)); d.text((W - 185, 55), "PEÇA POR PEÇA", font=fo(30, b"ExtraBold"), fill=AM, anchor="mm")
            d.text((W - 40, 1065), "Edição com IA", font=fo(18, b"SemiBold"), fill=(220, 220, 220), anchor="rm")
            im.save(os.path.join(tmp, f"lat{i}.png"))

    def card(nome, topo, grande, peq=None, explica=None):
        im = Image.new("RGB", (W, H), (14, 16, 22)); d = ImageDraw.Draw(im)
        for k in range(0, W, 6): d.line((k, 0, k - 300, H), fill=(18, 20, 28))
        if topo:
            d.rounded_rectangle((W // 2 - 170, 330, W // 2 + 170, 410), 22, fill=VM)
            d.text((W // 2, 370), topo, font=fo(52), fill=BR, anchor="mm")
        yy = 520
        for ln in grande.split("\n"):
            t = 120
            while fo(t).getbbox(ln, stroke_width=6)[2] > 1680: t -= 6
            d.text((W // 2, yy), ln, font=fo(t), fill=BR if topo else AM, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0)); yy += 140
        if peq: d.text((W // 2, yy + 20), peq, font=fo(46, b"ExtraBold"), fill=BR, anchor="mm")
        if explica:
            import textwrap
            for k, ln in enumerate(textwrap.wrap(explica, 52)[:3]):
                d.text((W // 2, yy + 10 + k * 56), ln, font=fo(42, b"Bold"), fill=AM, anchor="mm")
        d.text((W - 40, 1040), "Conteúdo gerado com IA", font=fo(24, b"SemiBold"), fill=(200, 200, 200), anchor="rm")
        im.save(os.path.join(tmp, nome))
    for i, p in enumerate(cfg["pecas"]): card(f"card{i}.png", f"PEÇA {i + 1}", p["titulo"].upper(), None, p.get("explica"))
    card("titulo.png", None, cfg["titulo_card"], cfg.get("subtitulo_card", "explicada peça por peça"))
    card("fim.png", None, "SE INSCREVE\nPARA A PRÓXIMA PEÇA", "PEÇA POR PEÇA")

def main(pasta):
    pasta = os.path.abspath(pasta); cfg = json.load(open(os.path.join(pasta, "longo.json"), encoding="utf-8"))
    previa = os.environ.get("PREVIA") == "1"
    tmp = os.path.join(pasta, "_tmp"); src = os.path.join(pasta, "_src"); os.makedirs(tmp, exist_ok=True); os.makedirs(src, exist_ok=True)
    for p in cfg["pecas"]:
        dst = os.path.join(src, p["id"] + ".mp4")
        if os.path.exists(dst): continue
        if ".m3u8" in p["url"]: ff("-i", p["url"], "-c", "copy", dst)      # clipe da Kick (HLS)
        else: urllib.request.urlretrieve(p["url"], dst)
    gerar_pngs(cfg, tmp)
    T = lambda n: os.path.join(tmp, n)
    crf = str(cfg.get("crf", 24)); esc = "scale=960:540," if previa else ""
    ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", crf, "-pix_fmt", "yuv420p", "-r", "30",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
    AB = "vignette=a=PI/4.5,noise=alls=4:allf=u"
    FR169 = "[0:v]fps=30,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2[m];[m][1:v]overlay=0:0," + esc + AB
    FR = ("[0:v]fps=30,split[a][b];[a]scale=1920:-2,crop=1920:1080,boxblur=25:2,eq=brightness=-0.28:saturation=0.7[bg];"
          "[b]scale=608:1080[fg];[bg][fg]overlay=656:0[m];[m][1:v]overlay=0:0," + esc + AB)
    def card(png, d, out):
        ff("-loop", "1", "-t", str(d), "-i", png, "-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=stereo",
           "-filter_complex", f"[0:v]scale=1920:1080,zoompan=z='1+0.0008*on':d=1:s=1920x1080:fps=30,fade=in:0:8,"
           f"fade=out:st={d - 0.3:.2f}:d=0.3,{esc}{AB}[v]", "-map", "[v]", "-map", "1:a", *ENC, "-shortest", out)
    ids = [p["id"] for p in cfg["pecas"]]
    # abertura: 5 trechos sem som + voz do dono
    di = dur(os.path.join(pasta, cfg["intro"])); ab = cfg.get("abertura_ids", ids[:5]); fatia = di / len(ab)
    lst = []
    for k, pid in enumerate(ab):
        p = cfg["pecas"][ids.index(pid)]; o = T(f"i{k}.mp4"); lst.append(o)
        ff("-ss", str(p.get("abertura_em", 30)), "-t", f"{fatia:.3f}", "-i", os.path.join(src, pid + ".mp4"), "-i", T(f"lat{ids.index(pid)}.png"),
           "-f", "lavfi", "-t", f"{fatia:.3f}", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", (FR169 if p.get("formato") == "169" else FR) + "[v]",
           "-map", "[v]", "-map", "2:a", *ENC, o)
    def concat(arqs, out, copiar=True):
        with open(out + ".txt", "w") as f: f.writelines(f"file '{a}'\n" for a in arqs)
        ff("-f", "concat", "-safe", "0", "-i", out + ".txt", *(["-c", "copy"] if copiar else ENC), out)
    concat(lst, T("introv.mp4"))
    ff("-i", T("introv.mp4"), "-i", os.path.join(pasta, cfg["intro"]), "-filter_complex", "[1:a]loudnorm=I=-14:TP=-1.5,aresample=48000,apad[a]",
       "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", T("s00.mp4"))
    # V36: o 1º clipe entra até ~15 s → "titulo_card_s" encurta (0 = sem cartão de título) e cada peça aceita "card_s"
    tc = float(cfg.get("titulo_card_s", 2.5)); partes = [T("s00.mp4")]
    if tc > 0: card(T("titulo.png"), tc, T("s01.mp4")); partes.append(T("s01.mp4"))
    caps = ["00:00 Abertura"]; t = sum(dur(x) for x in partes)
    for i, p in enumerate(cfg["pecas"]):
        card(T(f"card{i}.png"), float(p.get("card_s", 4.5 if p.get("explica") else 2.2)), T(f"c{i}.mp4"))
        caps.append(f"{int(t // 60):02d}:{int(t % 60):02d} Peça {i + 1} — {p['titulo']}")
        fim = min(p["fim"], p.get("inicio", 0) + 8.0) if previa else p["fim"]
        ff("-ss", str(p.get("inicio", 0)), "-t", str(fim - p.get("inicio", 0)), "-i", os.path.join(src, p["id"] + ".mp4"), "-i", T(f"lat{i}.png"),
           "-filter_complex", (FR169 if p.get("formato") == "169" else FR) + "[v];[0:a]loudnorm=I=-14:TP=-1.5,aresample=48000[a]", "-map", "[v]", "-map", "[a]", *ENC, T(f"p{i}.mp4"))
        partes += [T(f"c{i}.mp4"), T(f"p{i}.mp4")]; t += dur(T(f"c{i}.mp4")) + dur(T(f"p{i}.mp4"))
    do = dur(os.path.join(pasta, cfg["outro"])) + 1.4
    ff("-loop", "1", "-t", f"{do:.2f}", "-i", T("fim.png"), "-i", os.path.join(pasta, cfg["outro"]),
       "-filter_complex", f"[0:v]scale=1920:1080,fps=30,fade=in:0:8,{esc}{AB}[v];[1:a]loudnorm=I=-14:TP=-1.5,aresample=48000,apad[a]",
       "-map", "[v]", "-map", "[a]", *ENC, "-t", f"{do:.2f}", T("s99.mp4"))
    caps.append(f"{int(t // 60):02d}:{int(t % 60):02d} A próxima peça"); partes.append(T("s99.mp4"))
    final = os.path.join(pasta, "final.mp4"); concat(partes, final)
    ff("-i", final, "-vf", f"fps=1/{max(1, int(dur(final) / 16))},scale=480:-1,tile=4x4", "-frames:v", "1", os.path.join(pasta, "folha.jpg"))
    open(os.path.join(pasta, "capitulos.txt"), "w", encoding="utf-8").write("\n".join(caps) + "\n")
    shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps({"final": final, "duracao": round(dur(final), 1), "capitulos": caps}, ensure_ascii=False))

if __name__ == "__main__":
    main(sys.argv[1])
