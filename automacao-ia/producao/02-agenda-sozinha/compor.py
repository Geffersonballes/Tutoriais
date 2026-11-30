"""Automação 02 — A agenda que se preenche sozinha (modelo "Passo a passo de tela", 2D, composto na nuvem).
Uso:
  python3 compor.py            -> final.mp4 (1080x1920)
  python3 compor.py previa     -> previa.mp4 (mesmo vídeo; nome de prévia para aprovação)
  python3 compor.py capa       -> capa.jpg
  python3 compor.py teste 2 13 -> teste_<s>.png"""
import os, sys, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "motor"))
from passo import *

V = Video(AQUI, subst=[("sessenta segundos", "60 segundos"), ("barra agenda", "/agenda"), ("dois toques", "2 toques")], cauda=1.6)
INI, tw = V.ini, V.tw
FIM = {k: (INI[k + 1] if k + 1 < V.nseg else V.dur + 1) for k in range(V.nseg)}
P = Passo(V, chaves={0: ["graça", "horário"], 1: ["agendamento", "grátis"], 2: ["duração", "intervalo"],
                     3: ["formulário", "link"], 4: ["saudação", "agenda"], 5: ["ausência", "aberta"],
                     6: ["rápida", "toques"], 7: ["agenda"], 8: ["pdf", "automação"]})
MODO = sys.argv[1] if len(sys.argv) > 1 else "final"
POPS = []  # instantes de "clique" de interface


def ap(t, t0, d=0.3):
    return max(0.0, min(1.0, entra(t, t0, d)))


def item(d, x, y, txt, q, f, cor=BRANCO, icone=None):
    if q <= 0: return
    d.text((x + int(20 * (1 - q)), y), txt, font=f, fill=tuple(int(c * q + 30 * (1 - q)) for c in cor))


# ---------------- cenas (desenham dentro do cartão) ----------------
def gancho(t):
    c, d = P.novo_cartao(claro=False)
    if t < tw(0, "tem", 1) - 0.1:
        d.text((40, 70), "Mensagens", font=fonte(40, "Bold"), fill=BRANCO)  # mensagens se acumulando
        n = min(6, int((t + 0.2) / 0.38) + 1)
        nomes = ["Ana", "Bruna", "Carla", "Day", "Edu", "Fê"]
        for i in range(n):
            y = 140 + i * 98; q = ap(t, i * 0.38 - 0.2, 0.2)
            d.ellipse([40, y, 104, y + 64], fill=(60 + i * 20, 90, 130))
            d.text((122, y + 2), nomes[i], font=fonte(32, "Bold"), fill=BRANCO)
            d.text((122, y + 36), "Tem horário amanhã?", font=fonte(28, "Medium"), fill=CINZA)
            d.ellipse([CW - 92, y + 16, CW - 52, y + 56], fill=VERDE_W)
            texto_centro(d, y + 21, str(i + 1), fonte(24, "Bold"), (0, 0, 0), x=CW - 72)
        contador(d, CW - 150, 74, n, 6, LARANJA)
    elif t < tw(0, "me") - 0.1:  # assinatura mensal
        c, d = P.novo_cartao(claro=True)
        texto_centro(d, 70, "Aplicativo de agenda", fonte(46, "Bold"), TINTA, x=CW // 2)
        for i, mes in enumerate(["jan", "fev", "mar", "abr", "mai", "jun"]):
            q = ap(t, tw(0, "pagando") + i * 0.18, 0.2)
            if q <= 0: continue
            x = 70 + (i % 3) * 245; y = 190 + (i // 3) * 190
            d.rounded_rectangle([x, y, x + 210, y + 150], radius=20, fill=(255, 255, 255), outline=(220, 214, 200), width=3)
            texto_centro(d, y + 22, mes, fonte(36, "Bold"), TINTA2, x=x + 105)
            texto_centro(d, y + 76, "cobrado", fonte(30, "SemiBold"), VERM, x=x + 105)
        nota_mao(d, CW // 2, 600, "todo mês, pra sempre", ap(t, tw(0, "todo", 1), 0.6))
    else:  # 60 segundos, de graça
        d.text((40, 70), "", font=fonte(10))
        k = ap(t, tw(0, "me"), 0.4); cx, cy, r = CW // 2, 330, 190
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
    d.rounded_rectangle([40, 40, CW - 40, 110], radius=18, fill=(255, 255, 255), outline=(220, 214, 200), width=2)
    d.text((70, 56), "Agenda  ·  no computador", font=fonte(32, "Bold"), fill=TINTA)
    bq = ap(t, tw(1, "criar") - 0.2, 0.25)
    d.rounded_rectangle([60, 150, 300, 230], radius=40, fill=(255, 255, 255), outline=(200, 194, 180), width=3)
    d.text((100, 168), "+  Criar", font=fonte(38, "Bold"), fill=TINTA)
    if bq > 0:
        opc = ["Evento", "Tarefa", "Agendamento de horários"]
        for i, o in enumerate(opc):
            y = 260 + i * 92
            sel = i == 2 and t >= tw(1, "agendamento") - 0.05
            d.rounded_rectangle([60, y, 640, y + 76], radius=16, fill=(232, 240, 254) if sel else (255, 255, 255),
                                outline=AZUL if sel else (220, 214, 200), width=3)
            d.text((90, y + 18), o, font=fonte(34, "Bold" if sel else "Medium"), fill=TINTA)
    # cursor: vai ao Criar, depois à opção
    t1, t2 = tw(1, "criar") - 0.5, tw(1, "agendamento") - 0.3
    if t < t1: x, y = 520, 500
    elif t < t2: k = ap(t, t1, 0.4); x, y = 520 + (190 - 520) * k, 500 + (200 - 500) * k
    else: k = ap(t, t2, 0.35); x, y = 190 + (600 - 190) * k, 200 + (470 - 200) * k
    cursor(d, x, y, 1.2)
    nota_mao(d, CW // 2, 620, "1 página grátis", ap(t, tw(1, "conta") - 0.1, 0.8))
    return c


def passo2(t):
    c, d = P.novo_cartao(claro=False)
    d.text((40, 70), "Disponibilidade", font=fonte(40, "Bold"), fill=BRANCO)
    marcos = [tw(2, "dias"), tw(2, "duração"), tw(2, "intervalo")]
    n = sum(t >= m for m in marcos); contador(d, CW - 130, 72, n, 3, VERDE if n == 3 else CINZA)
    dias = ["S", "T", "Q", "Q", "S", "S", "D"]
    for i, s in enumerate(dias):
        on = i < 6 and t >= marcos[0] + i * 0.12
        x = 52 + i * 106
        d.ellipse([x, 160, x + 84, 244], fill=VERDE_W if on else ESCURO2)
        texto_centro(d, 178, s, fonte(38, "Bold"), (0, 0, 0) if on else CINZA, x=x + 42)
    linhas = [("Horário", "9h às 19h*"), ("Duração de cada cliente", "40 min*"), ("Intervalo entre clientes", "10 min*")]
    for i, (a, b) in enumerate(linhas):
        q = ap(t, marcos[i] + (0.5 if i == 0 else 0), 0.3)
        if q <= 0: continue
        y = 300 + i * 130
        d.rounded_rectangle([40, y, CW - 40, y + 104], radius=20, fill=ESCURO2)
        item(d, 70, y + 32, a, q, fonte(34, "SemiBold"))
        w = d.textlength(b, font=fonte(38, "Bold")); item(d, CW - 70 - w, y + 30, b, q, fonte(38, "Bold"), AMBAR)
    d.text((40, CH - 60), "* exemplo", font=fonte(26, "Medium"), fill=CINZA2)
    return c


def passo3(t):
    c, d = P.novo_cartao(claro=True)
    texto_centro(d, 50, "Formulário de reserva", fonte(44, "Bold"), TINTA, x=CW // 2)
    campos = [("Nome", tw(3, "nome")), ("Telefone", tw(3, "telefone")), ("Serviço", tw(3, "serviço"))]
    for i, (s, t0) in enumerate(campos):
        q = ap(t, t0 - 0.1, 0.25)
        if q <= 0: continue
        y = 140 + i * 120 + int(16 * (1 - q))
        d.text((70, y), s, font=fonte(28, "SemiBold"), fill=TINTA2)
        d.rounded_rectangle([60, y + 38, CW - 60, y + 100], radius=14, fill=(255, 255, 255), outline=(210, 204, 190), width=3)
    if t >= tw(3, "salve") - 0.1:
        d.rounded_rectangle([60, 540, 380, 620], radius=40, fill=AZUL); texto_centro(d, 558, "Salvar", fonte(36, "Bold"), BRANCO, x=220)
        d.rounded_rectangle([420, 540, CW - 60, 620], radius=40, fill=(255, 255, 255), outline=AZUL, width=3)
        texto_centro(d, 558, "Copiar link", fonte(36, "Bold"), AZUL, x=(420 + CW - 60) // 2)
        t1 = tw(3, "copie") - 0.2; k = ap(t, t1, 0.35)
        cursor(d, 230 + (600 - 230) * k, 600, 1.2)
    q = ap(t, tw(3, "link"), 0.25)
    if q > 0:
        d.rounded_rectangle([CW // 2 - 190, 660, CW // 2 + 190, 724], radius=32, fill=(30, 140, 80))
        texto_centro(d, 672, "✓ link copiado", fonte(34, "Bold"), BRANCO, x=CW // 2)
    return c


def tela_zap(t, titulo, seg, palavra_on, txt_balao, palavra_balao, noite=False):
    c, d = P.novo_cartao(claro=False)
    d.text((40, 70), "Ferramentas  ›  " + titulo, font=fonte(34, "Bold"), fill=BRANCO)
    if noite:
        d.ellipse([CW - 150, 140, CW - 60, 230], fill=(240, 226, 170)); d.ellipse([CW - 125, 128, CW - 45, 208], fill=ESCURO)
        d.text((40, 150), "22:40*", font=fonte(64, "Black"), fill=CINZA)
    y0 = 270 if noite else 160
    d.rounded_rectangle([40, y0, CW - 40, y0 + 100], radius=20, fill=ESCURO2)
    d.text((70, y0 + 30), "Enviar " + titulo.lower(), font=fonte(34, "SemiBold"), fill=BRANCO)
    on = t >= tw(seg, palavra_on); chave_onoff(d, CW - 150, y0 + 29, on, ap(t, tw(seg, palavra_on), 0.25))
    q = ap(t, tw(seg, palavra_balao) - 0.1, 0.3)
    if q > 0:
        balao(d, CW - 60, y0 + 150 + int(20 * (1 - q)), txt_balao, fonte(34, "Medium"), larg_max=640)
    return c


def passo4(t):
    return tela_zap(t, "Mensagem de saudação", 4, "ative", "Olá! Agende seu horário por aqui: agenda.link/salao*", "cole")


def passo5(t):
    return tela_zap(t, "Mensagem de ausência", 5, "ative", "Estamos fechados agora, mas a agenda está aberta: agenda.link/salao*", "mesmo", noite=True)


def passo6(t):
    c, d = P.novo_cartao(claro=False)
    d.text((40, 70), "Respostas rápidas", font=fonte(40, "Bold"), fill=BRANCO)
    alvo = "/agenda"; t0 = tw(6, "barra") - 0.1; n = max(0, min(len(alvo), int((t - t0) / 0.09)))
    d.rounded_rectangle([40, CH - 150, CW - 40, CH - 60], radius=45, fill=ESCURO2)
    d.text((80, CH - 128), alvo[:n] + ("|" if int(t * 3) % 2 and n < len(alvo) else ""), font=fonte(40, "Bold"), fill=BRANCO)
    if t >= tw(6, "mandar") - 0.1:
        balao(d, CW - 60, 170, "Oi! Pra marcar seu horário é só escolher aqui: agenda.link/salao*", fonte(34, "Medium"), larg_max=640)
    q = ap(t, tw(6, "dois"), 0.3)
    if q > 0:
        for i in range(2):
            qq = ap(t, tw(6, "dois") + i * 0.25, 0.25); cx = CW // 2 - 70 + i * 140
            d.ellipse([cx - 40 * qq, 430 - 40 * qq, cx + 40 * qq, 430 + 40 * qq], outline=LARANJA, width=6)
        texto_centro(d, 490, "2 toques", fonte(40, "Bold"), LARANJA, x=CW // 2)
    return c


def fluxo(t):
    c, d = P.novo_cartao(claro=True)
    texto_centro(d, 40, "O fluxo completo", fonte(44, "Bold"), TINTA, x=CW // 2)
    caixas = [("Cliente chama", "chama"), ("Recebe o link", "recebe"), ("Escolhe o horário", "escolhe"), ("Aparece na sua agenda", "aparece")]
    pos = [(60, 130), (440, 130), (440, 360), (60, 360)]
    for i, ((s, p), (x, y)) in enumerate(zip(caixas, pos)):
        on = t >= tw(7, p) - 0.1
        d.rounded_rectangle([x, y, x + 340, y + 150], radius=22, fill=(255, 255, 255),
                            outline=(30, 140, 80) if on else (210, 204, 190), width=5 if on else 3)
        f = fonte(32, "Bold"); w = d.textlength(s, font=f)
        if w > 300: f = fonte(28, "Bold")
        texto_centro(d, y + 55, s, f, TINTA if on else TINTA2, x=x + 170)
    for (a, b), p in zip([((400, 205), (440, 205)), ((610, 280), (610, 360)), ((440, 435), (400, 435))], ["recebe", "escolhe", "aparece"]):
        if t >= tw(7, p) - 0.1: d.line([a, b], fill=(30, 140, 80), width=6)
    n = 0 if t < tw(7, "aparece") else min(9, 1 + int((t - tw(7, "aparece")) / 0.35))
    d.rounded_rectangle([CW // 2 - 230, 580, CW // 2 + 230, 650], radius=35, fill=TINTA)
    texto_centro(d, 595, f"horários marcados: {n}", fonte(32, "Bold"), BRANCO, x=CW // 2)
    nota_mao(d, CW // 2, 670, "configura uma vez", ap(t, tw(7, "aparece"), 0.6), tam=50)
    return c


def cta(t):
    c, d = P.novo_cartao(claro=False)
    d.text((40, 70), "Comentários", font=fonte(40, "Bold"), fill=BRANCO)
    for i in range(2):
        y = 160 + i * 110
        d.ellipse([40, y, 110, y + 70], fill=(70 + i * 40, 80, 110))
        d.rounded_rectangle([130, y + 12, 330 + i * 80, y + 58], radius=20, fill=ESCURO2)
    alvo = "AUTOMAÇÃO"; t0 = tw(8, "comenta"); n = max(0, min(len(alvo), int((t - t0) / 0.08)))
    d.rounded_rectangle([40, 440, CW - 40, 540], radius=50, fill=ESCURO2, outline=LARANJA if n else LINHA, width=3)
    d.text((80, 466), alvo[:n] if n else "Adicione um comentário...", font=fonte(42, "Bold") if n else fonte(34, "Medium"), fill=BRANCO if n else CINZA2)
    if n == len(alvo):
        d.rounded_rectangle([CW - 260, 560, CW - 40, 620], radius=30, fill=AZUL); texto_centro(d, 569, "Publicar", fonte(32, "Bold"), BRANCO, x=CW - 150)
    q = ap(t, tw(8, "pdf") - 0.1, 0.3)
    if q > 0:  # o PDF que a pessoa recebe
        y = 590 + int(20 * (1 - q))
        d.rounded_rectangle([40, y, 120, y + 100], radius=10, fill=(235, 70, 60)); texto_centro(d, y + 34, "PDF", fonte(28, "Black"), BRANCO, x=80)
        d.text((140, y + 8), "Kit da Agenda", font=fonte(34, "Bold"), fill=BRANCO)
        d.text((140, y + 54), "passo a passo + textos prontos", font=fonte(28, "Medium"), fill=CINZA)
    return c


CENAS = [gancho, passo1, passo2, passo3, passo4, passo5, passo6, fluxo, cta]
SELOS = {1: "Passo 1/6 · criar a página", 2: "Passo 2/6 · seus horários", 3: "Passo 3/6 · formulário e link",
         4: "Passo 4/6 · mensagem de saudação", 5: "Passo 5/6 · mensagem de ausência", 6: "Passo 6/6 · resposta rápida",
         7: "Tudo junto · o fluxo", 8: "Bônus · PDF passo a passo"}
FONTES = {1: "Fonte: Ajuda do Google Agenda e Google Workspace (agendamento de horários)",
          4: "Fonte: Tecnoblog e Canaltech (mensagens automáticas do WhatsApp Business)"}


def quadro(t):
    seg = V.seg(t); im = P.base(t)
    P.topo(im)
    if seg == 0:  # título do gancho já no 1º quadro (miniatura)
        d = ImageDraw.Draw(im)
        texto_centro(d, 300, "A AGENDA QUE SE", fonte(56, "Black"), BRANCO)
        texto_centro(d, 366, "PREENCHE SOZINHA", fonte(56, "Black"), BRANCO)
    else:
        P.selo(im, t, SELOS[seg], INI[seg] - 0.15)
    t0 = 0 if seg == 0 else INI[seg] - 0.15
    if seg == 0:  # o gancho troca de cartão por dentro: sem animação de entrada no quadro 0
        P.colar_cartao(im, CENAS[0](t), t, -1, FIM[0] - 0.15)
    else:
        P.colar_cartao(im, CENAS[seg](t), t, t0, FIM[seg] - 0.15 if seg < V.nseg - 1 else V.dur + 5)
    P.perfil_tag(im)
    P.legenda(im, t)
    if seg in FONTES: chip_fonte(im, FONTES[seg])
    return im.convert("RGB")


if __name__ == "__main__":
    if MODO == "teste":
        for s in sys.argv[2:]: quadro(float(s)).save(f"{AQUI}/teste_{s}.png")
        sys.exit(0)
    if MODO == "capa":
        quadro(1.3).save(f"{AQUI}/capa.jpg", quality=92); print("ok capa"); sys.exit(0)
    saida = f"{AQUI}/previa.mp4" if MODO == "previa" else f"{AQUI}/final.mp4"
    pops = [tw(2, "dias"), tw(2, "duração"), tw(2, "intervalo"), tw(3, "nome"), tw(3, "telefone"), tw(3, "serviço"),
            tw(3, "link"), tw(4, "ative"), tw(5, "ative"), tw(7, "chama"), tw(7, "recebe"), tw(7, "escolhe"), tw(7, "aparece")]
    a = V.audio(cortes=[INI[k] for k in range(1, V.nseg)], pops=pops, clima="curioso")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", a, "-vf", "noise=alls=2:allf=t+u", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for f in range(int(V.dur * FPS)): ff.stdin.write(quadro(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("ok", saida, round(V.dur, 1), "s")
