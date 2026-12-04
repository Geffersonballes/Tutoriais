"""Automação 03 — Cliente marcou e não veio? O sinal por Pix (modelo "Passo a passo de tela", 2D, composto na nuvem).
Uso: python3 compor.py [previa|capa|storyboard|teste 2 13]"""
import os, sys, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from passo import *

V = Video(AQUI, subst=[("sessenta segundos", "60 segundos"), ("cento e cinquenta reais", "R$ 150*"), ("trinta por cento", "30%*"),
                       ("vinte e quatro horas", "24 horas"), ("barra sinal", "/sinal"), ("barra confirmado", "/confirmado"),
                       ("dois toques", "2 toques"), ("quinze reais", "R$ 15*"), ("às dez", "às 10h*")], cauda=1.6)
INI, tw = V.ini, V.tw
FIM = {k: (INI[k + 1] if k + 1 < V.nseg else V.dur + 1) for k in range(V.nseg)}
P = Passo(V, chaves={0: ["veio", "graça"], 1: ["sinal", "abate"], 2: ["política", "horas"], 3: ["sinal", "toques"],
                     4: ["etiquetas", "pagou"], 5: ["chato", "garantir"], 6: ["comprovante", "garantido"], 7: ["pdf", "automação"]})
MODO = sys.argv[1] if len(sys.argv) > 1 else "final"
AMARELO = (255, 205, 60)


def ap(t, t0, d=0.3):
    return max(0.0, min(1.0, entra(t, t0, d)))


def etiqueta(d, x, y, txt, cor, q=1.0):
    if q <= 0: return
    f = fonte(26, "Bold"); w = d.textlength(txt, font=f)
    d.rounded_rectangle([x, y, x + w + 36, y + 42], radius=21, fill=cor)
    d.text((x + 18, y + 7), txt, font=f, fill=(20, 20, 20))


def gancho(t):
    if t < tw(0, "três") - 0.1:  # agenda de sábado: Ana não veio
        c, d = P.novo_cartao(claro=True)
        texto_centro(d, 50, "Sábado", fonte(46, "Bold"), TINTA, x=CW // 2)
        for i, (h, nome) in enumerate([("9h", "Bruna*"), ("10h", "Ana*"), ("11h", "Carla*"), ("14h", "Day*")]):
            y = 140 + i * 130
            falta = i == 1 and t >= tw(0, "não") - 0.05
            d.rounded_rectangle([60, y, CW - 60, y + 104], radius=18, fill=(255, 230, 228) if falta else (255, 255, 255),
                                outline=VERM if falta else (220, 214, 200), width=4 if falta else 2)
            d.text((90, y + 30), h, font=fonte(38, "Black"), fill=TINTA)
            d.text((220, y + 32), nome, font=fonte(36, "SemiBold"), fill=TINTA)
            if falta:
                q = ap(t, tw(0, "não"), 0.25)
                d.text((CW - 300, y + 32), "não veio", font=fonte(36, "Black"), fill=tuple(int(c2 * q + 255 * (1 - q)) for c2 in VERM))
        if t >= tw(0, "nem") - 0.05: nota_mao(d, CW // 2, 680, "e nem avisou", ap(t, tw(0, "nem"), 0.5))
        return c
    if t < tw(0, "em") - 0.1:  # o dinheiro indo embora
        c, d = P.novo_cartao(claro=False)
        d.text((40, 70), "Faltas da semana", font=fonte(40, "Bold"), fill=BRANCO)
        for i in range(3):
            q = ap(t, tw(0, "três") + i * 0.35, 0.25)
            if q <= 0: continue
            x = 60 + i * 250
            d.rounded_rectangle([x, 160, x + 220, 330], radius=20, fill=ESCURO2, outline=VERM, width=3)
            texto_centro(d, 190, "falta", fonte(32, "SemiBold"), CINZA, x=x + 110)
            texto_centro(d, 240, "- R$ 50*", fonte(44, "Black"), VERM, x=x + 110)
        q = ap(t, tw(0, "cento") - 0.1, 0.4)
        if q > 0:
            texto_centro(d, 400, f"- R$ {int(150 * q)}*", fonte(130, "Black"), VERM, x=CW // 2)
            texto_centro(d, 560, "por semana", fonte(40, "SemiBold"), CINZA, x=CW // 2)
        d.text((40, CH - 60), "* exemplo: corte a R$ 50", font=fonte(26, "Medium"), fill=CINZA2)
        return c
    c, d = P.novo_cartao(claro=False)  # 60 s, de graça
    k = ap(t, tw(0, "em"), 0.4); cx, cy, r = CW // 2, 330, 190
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(60, 64, 74), width=18)
    d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * k, fill=LARANJA, width=18)
    texto_centro(d, cy - 85, "60", fonte(150, "Black"), BRANCO, x=cx)
    texto_centro(d, cy + 70, "segundos", fonte(40, "SemiBold"), CINZA, x=cx)
    q = ap(t, tw(0, "graça") - 0.1, 0.3)
    if q > 0:
        f = serif(110); w = d.textlength("de graça", font=f)
        d.text((cx - w / 2, 580 + int(20 * (1 - q))), "de graça", font=f, fill=(int(235 * q), int(242 * q), int(255 * q)))
    return c


def passo1(t):
    c, d = P.novo_cartao(claro=True)
    texto_centro(d, 50, "Sinal só nos horários disputados", fonte(38, "Bold"), TINTA, x=CW // 2)
    for i, dia in enumerate(["seg", "ter", "qua", "qui", "sex", "sáb"]):
        x = 50 + i * 125; disp = i >= 4
        on = disp and t >= tw(1, "sexta") - 0.1 + (i - 4) * 0.2
        d.rounded_rectangle([x, 140, x + 105, 300], radius=16, fill=(255, 240, 200) if on else (255, 255, 255),
                            outline=(230, 170, 30) if on else (220, 214, 200), width=4 if on else 2)
        texto_centro(d, 160, dia, fonte(32, "Bold"), TINTA, x=x + 52)
        if on: texto_centro(d, 220, "$", fonte(44, "Black"), (200, 140, 0), x=x + 52)
    q = ap(t, tw(1, "trinta") - 0.1, 0.3)
    if q > 0:
        d.rounded_rectangle([CW // 2 - 220, 360, CW // 2 + 220, 500], radius=30, fill=TINTA)
        texto_centro(d, 378, "sinal de 30%*", fonte(60, "Black"), AMARELO, x=CW // 2)
    nota_mao(d, CW // 2, 560, "abate no valor do serviço", ap(t, tw(1, "abate") - 0.1, 0.6))
    return c


def passo2(t):
    c, d = P.novo_cartao(claro=False)
    d.text((40, 70), "Perfil comercial  ›  Descrição", font=fonte(34, "Bold"), fill=BRANCO)
    d.ellipse([CW // 2 - 70, 140, CW // 2 + 70, 280], fill=(90, 70, 120)); texto_centro(d, 180, "SA", fonte(56, "Black"), BRANCO, x=CW // 2)
    texto_centro(d, 300, "Salão da Ana*", fonte(38, "Bold"), BRANCO, x=CW // 2)
    txt = "Sexta e sábado: horário com sinal de 30%, que abate no valor. Desmarcou com 24 h? O sinal vale para outro dia."
    t0 = tw(2, "escreva"); n = max(0, min(len(txt), int((t - t0) * 32)))
    d.rounded_rectangle([40, 380, CW - 40, 640], radius=20, fill=ESCURO2)
    linhas, cur = [], ""
    for w in txt[:n].split(" "):
        if d.textlength((cur + " " + w).strip(), font=fonte(32, "Medium")) > CW - 140: linhas.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    linhas.append(cur)
    for i, l in enumerate(linhas[:5]): d.text((70, 405 + i * 44), l, font=fonte(32, "Medium"), fill=BRANCO)
    return c


def passo3(t):
    c, d = P.novo_cartao(claro=False)
    d.text((40, 70), "Respostas rápidas", font=fonte(40, "Bold"), fill=BRANCO)
    alvo = "/sinal"; t0 = tw(3, "barra") - 0.1; n = max(0, min(len(alvo), int((t - t0) / 0.09)))
    d.rounded_rectangle([40, CH - 150, CW - 40, CH - 60], radius=45, fill=ESCURO2)
    d.text((80, CH - 128), alvo[:n] + ("|" if int(t * 3) % 2 and n < len(alvo) else ""), font=fonte(40, "Bold"), fill=BRANCO)
    if t >= tw(3, "valor") - 0.1:
        balao(d, CW - 60, 160, "Pra garantir seu horário: sinal de R$ 15* no Pix. Chave: salaodaana@email.com*", fonte(34, "Medium"), larg_max=640)
    q = ap(t, tw(3, "dois"), 0.3)
    if q > 0:
        for i in range(2):
            qq = ap(t, tw(3, "dois") + i * 0.25, 0.25); cx = CW // 2 - 70 + i * 140
            d.ellipse([cx - 40 * qq, 430 - 40 * qq, cx + 40 * qq, 430 + 40 * qq], outline=LARANJA, width=6)
        texto_centro(d, 490, "2 toques", fonte(40, "Bold"), LARANJA, x=CW // 2)
    return c


def passo4(t):
    c, d = P.novo_cartao(claro=False)
    d.text((40, 70), "Conversas", font=fonte(40, "Bold"), fill=BRANCO)
    linhas = [("Ana*", "sex 10h", "aguardando sinal", AMARELO, "aguardando"), ("Bruna*", "sáb 9h", "confirmado", VERDE_W, "confirmado"),
              ("Carla*", "sáb 11h", "aguardando sinal", AMARELO, "aguardando"), ("Day*", "sex 16h", "confirmado", VERDE_W, "confirmado")]
    for i, (n, h, et, cor, pal) in enumerate(linhas):
        y = 150 + i * 120
        d.ellipse([40, y, 104, y + 64], fill=(70 + i * 25, 90, 130))
        d.text((122, y + 2), n, font=fonte(32, "Bold"), fill=BRANCO)
        d.text((122, y + 38), h, font=fonte(26, "Medium"), fill=CINZA)
        etiqueta(d, CW - 330, y + 12, et, cor, ap(t, tw(4, pal) - 0.1 + i * 0.12, 0.25))
    if t >= tw(4, "bateu") - 0.1: nota_mao(d, CW // 2 - 60, 650, "bateu o olho, sabe quem pagou", ap(t, tw(4, "bateu"), 0.5), tam=46)
    return c


def passo5(t):
    c, d = P.novo_cartao(claro=False)
    d.text((40, 70), "Ana*", font=fonte(40, "Bold"), fill=BRANCO)
    balao(d, 60, 150, "Oi! Tem horário sexta de manhã?", fonte(34, "Medium"), larg_max=560, cor=ESCURO2, dir=False)
    q = ap(t, tw(5, "separei") - 0.1, 0.3)
    if q > 0:
        balao(d, CW - 60, 270 + int(20 * (1 - q)), "Separei seu horário! Pra garantir, é só o sinal de R$ 15*, que já abate no valor.",
              fonte(34, "Medium"), larg_max=640)
    if t >= tw(5, "não") - 0.1 and t < tw(5, "separei") - 0.2:
        texto_centro(d, 520, "sem parecer chato?", fonte(48, "Black"), AMARELO, x=CW // 2)
    if t >= tw(5, "abate") - 0.1: nota_mao(d, CW // 2, 620, "cobrança vira cuidado", ap(t, tw(5, "abate"), 0.5))
    return c


def passo6(t):
    c, d = P.novo_cartao(claro=False)
    d.text((40, 70), "Ana*", font=fonte(40, "Bold"), fill=BRANCO)
    q = ap(t, tw(6, "chegou") - 0.1, 0.3)
    if q > 0:
        d.rounded_rectangle([60, 150, 420, 400], radius=18, fill=(245, 245, 245))
        texto_centro(d, 175, "Comprovante Pix", fonte(28, "Bold"), TINTA, x=240)
        texto_centro(d, 240, "R$ 15,00*", fonte(52, "Black"), (30, 140, 80), x=240)
        texto_centro(d, 320, "pago ✓", fonte(30, "Bold"), (30, 140, 80), x=240)
    etiqueta(d, CW - 300, 70, "confirmado", VERDE_W, ap(t, tw(6, "etiqueta") - 0.1, 0.25))
    if t >= tw(6, "barra") - 0.1:
        balao(d, CW - 60, 440, "Horário confirmado! Sexta, 10h*. Te espero!", fonte(34, "Medium"), larg_max=600)
    if t >= tw(6, "garantido") - 0.2:
        texto_centro(d, 620, "horário garantido", fonte(48, "Black"), VERDE_W, x=CW // 2)
    return c


def cta(t):
    c, d = P.novo_cartao(claro=False)
    d.text((40, 70), "Comentários", font=fonte(40, "Bold"), fill=BRANCO)
    for i in range(2):
        y = 160 + i * 110
        d.ellipse([40, y, 110, y + 70], fill=(70 + i * 40, 80, 110))
        d.rounded_rectangle([130, y + 12, 330 + i * 80, y + 58], radius=20, fill=ESCURO2)
    alvo = "AUTOMAÇÃO"; t0 = tw(7, "comenta"); n = max(0, min(len(alvo), int((t - t0) / 0.08)))
    d.rounded_rectangle([40, 440, CW - 40, 540], radius=50, fill=ESCURO2, outline=LARANJA if n else LINHA, width=3)
    d.text((80, 466), alvo[:n] if n else "Adicione um comentário...", font=fonte(42, "Bold") if n else fonte(34, "Medium"), fill=BRANCO if n else CINZA2)
    if n == len(alvo):
        d.rounded_rectangle([CW - 260, 560, CW - 40, 620], radius=30, fill=AZUL); texto_centro(d, 569, "Publicar", fonte(32, "Bold"), BRANCO, x=CW - 150)
    q = ap(t, tw(7, "pdf") - 0.1, 0.3)
    if q > 0:
        y = 590 + int(20 * (1 - q))
        d.rounded_rectangle([40, y, 120, y + 100], radius=10, fill=(235, 70, 60)); texto_centro(d, y + 34, "PDF", fonte(28, "Black"), BRANCO, x=80)
        d.text((140, y + 8), "Kit do Sinal", font=fonte(34, "Bold"), fill=BRANCO)
        d.text((140, y + 54), "política + mensagens prontas", font=fonte(28, "Medium"), fill=CINZA)
    return c


CENAS = [gancho, passo1, passo2, passo3, passo4, passo5, passo6, cta]
SELOS = {1: "Passo 1/6 · a regra", 2: "Passo 2/6 · a política", 3: "Passo 3/6 · resposta /sinal",
         4: "Passo 4/6 · etiquetas", 5: "Passo 5/6 · sem parecer chato", 6: "Passo 6/6 · /confirmado",
         7: "Bônus · PDF Kit do Sinal"}
FONTES = {4: "Fonte: Canaltech e Tecnoblog (etiquetas e respostas rápidas do WhatsApp Business)",
          3: "Fonte: Canaltech e Tecnoblog (etiquetas e respostas rápidas do WhatsApp Business)"}


def quadro(t):
    seg = V.seg(t); im = P.base(t)
    P.topo(im)
    if seg == 0:
        d = ImageDraw.Draw(im)
        texto_centro(d, 300, "MARCOU E", fonte(56, "Black"), BRANCO)
        texto_centro(d, 366, "NÃO VEIO?", fonte(56, "Black"), AMARELO)
        P.colar_cartao(im, CENAS[0](t), t, -1, FIM[0] - 0.15)
    else:
        P.selo(im, t, SELOS[seg], INI[seg] - 0.15)
        P.colar_cartao(im, CENAS[seg](t), t, INI[seg] - 0.15, FIM[seg] - 0.15 if seg < V.nseg - 1 else V.dur + 5)
    P.perfil_tag(im)
    P.legenda(im, t)
    if seg in FONTES: chip_fonte(im, FONTES[seg])
    return im.convert("RGB")


if __name__ == "__main__":
    if MODO == "teste":
        for s in sys.argv[2:]: quadro(float(s)).save(f"{AQUI}/teste_{s}.png")
        sys.exit(0)
    if MODO == "storyboard":  # regra 27: quadros parados das cenas para o dono aprovar
        ts = [3.0, 8.0, FIM[1] - 0.5, FIM[2] - 0.5, FIM[3] - 0.5, FIM[4] - 0.5, FIM[5] - 0.5, FIM[6] - 0.5, V.dur - 0.5]
        ims = [quadro(t).resize((360, 640)) for t in ts]
        sb = Image.new("RGB", (360 * 3 + 40, 640 * 3 + 40), (0, 0, 0))
        for i, q in enumerate(ims): sb.paste(q, (10 + (i % 3) * 370, 10 + (i // 3) * 650))
        sb.save(f"{AQUI}/storyboard.jpg", quality=88); print("ok storyboard.jpg"); sys.exit(0)
    if MODO == "capa":
        quadro(2.6).save(f"{AQUI}/capa.jpg", quality=92); print("ok capa"); sys.exit(0)
    saida = f"{AQUI}/previa.mp4" if MODO == "previa" else f"{AQUI}/final.mp4"
    pops = [tw(0, "não"), tw(0, "três"), tw(1, "sexta"), tw(1, "trinta"), tw(3, "barra"), tw(4, "aguardando"), tw(4, "confirmado"),
            tw(5, "separei"), tw(6, "chegou"), tw(6, "etiqueta"), tw(6, "barra")]
    a = V.audio(cortes=[INI[k] for k in range(1, V.nseg)], pops=pops, clima="curioso")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", a, "-vf", "noise=alls=2:allf=t+u", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for f in range(int(V.dur * FPS)): ff.stdin.write(quadro(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("ok", saida, round(V.dur, 1), "s")
