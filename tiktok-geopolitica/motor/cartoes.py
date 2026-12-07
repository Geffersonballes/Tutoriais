"""Cartões de motion graphics 2D por cima do vídeo (pedido do dono 07/12: "mais elementos como este", referência de
vídeo com janelas de app, checklist, barras, fluxo numerado e contador). Só a ESTRUTURA da referência: desenho,
cores e textos são nossos (marca PEÇA POR PEÇA).

Liga no grafismos.json com "cartoes": [ ... ]. Cada cartão tem "tipo", "de" e "ate" (segundos ou [seg, "palavra"]),
"titulo" opcional e, opcional, "y" (centro, fração da altura; padrão 0.32) e "larg" (fração da largura; padrão 0.86).
Tipos:
  janela   {"linhas": ["…", "…"]}                       janela de app; as linhas entram uma a uma (efeito digitando)
  lista    {"itens": [{"texto": "…", "de": t}, …]}       checklist; o ✓ marca no tempo de cada item
  barras   {"itens": [{"rotulo": "Steam", "valor": 30, "max": 100, "texto": "30%", "cor": "vermelho"}, …]}
  fluxo    {"passos": ["…", "…", "…", "…"]}              nós numerados ligados por linha, um a um
  contador {"de_valor": 0, "para_valor": 350, "prefixo": "R$ ", "sufixo": "", "decimais": 0, "legenda": "…"}
Enquanto um cartão aparece, não use pílula no mesmo trecho (os dois ficam no alto).
"""
import math
from PIL import Image, ImageDraw

CORES = {"amarelo": (255, 214, 10), "vermelho": (235, 64, 52), "azul": (52, 140, 255), "verde": (52, 199, 89),
         "laranja": (255, 149, 0), "roxo": (175, 82, 222), "branco": (240, 240, 245)}
FUNDO, BORDA, TXT, TXT2 = (18, 20, 28, 236), (255, 255, 255, 46), (245, 245, 250), (150, 155, 170)


def _mix(cor, a):
    """Cor opaca misturada ao fundo do cartão (desenhar com alfa no RGBA abriria um furo no cartão)."""
    a = max(0.0, min(1.0, a)); return tuple(int(FUNDO[i] + (cor[i] - FUNDO[i]) * a) for i in range(3))


def _ease(u):
    u = max(0.0, min(1.0, u)); return 1 - (1 - u) ** 3


class Cartoes:
    def __init__(self, G, W, H, fonte, resolver):
        self.W, self.H, self.f, self.res = W, H, fonte, resolver
        self.lista = G.get("cartoes", [])
        for c in self.lista:
            c["_a"], c["_b"] = resolver(c["de"]), resolver(c["ate"])
            for it in c.get("itens", []):
                if "de" in it: it["_t"] = resolver(it["de"])
        self.F_TIT = fonte(36, "Bold"); self.F_TXT = fonte(46, "SemiBold"); self.F_BIG = fonte(150, "Black")
        self.F_NUM = fonte(36, "Black"); self.F_PEQ = fonte(30, "SemiBold")

    def ativo(self, t):
        return any(c["_a"] <= t < c["_b"] for c in self.lista)

    def desenhar(self, ov, t):
        for c in self.lista:
            if c["_a"] <= t < c["_b"]:
                self._um(ov, c, t)

    # ---------- base: janela escura com barra de título ----------
    def _janela(self, w, h, titulo):
        im = Image.new("RGBA", (w + 24, h + 28), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((12, 20, w + 12, h + 20), 34, fill=(0, 0, 0, 110))            # sombra
        d.rounded_rectangle((12, 12, w + 12, h + 12), 34, fill=FUNDO, outline=BORDA, width=2)
        for k, cor in enumerate(((255, 95, 87), (254, 188, 46), (40, 200, 64))):
            d.ellipse((40 + k * 30, 36, 58 + k * 30, 54), fill=cor)
        if titulo:
            d.text((140, 45), titulo, font=self.F_TIT, fill=TXT2, anchor="lm")
        d.line((12, 78, w + 12, 78), fill=BORDA, width=2)
        return im, d

    def _um(self, ov, c, t):
        W, H = self.W, self.H
        a, b = c["_a"], c["_b"]; u = t - a
        w = int(W * c.get("larg", 0.86)); tipo = c["tipo"]
        alt = {"janela": 110 + 62 * len(c.get("linhas", [])), "lista": 110 + 70 * len(c.get("itens", [])),
               "barras": 110 + 92 * len(c.get("itens", [])), "fluxo": 470, "contador": 330}[tipo]
        im, d = self._janela(w, alt, c.get("titulo", ""))
        x0, y0 = 50, 104
        if tipo == "janela":
            for k, ln in enumerate(c["linhas"]):
                tk = u - 0.35 - 0.45 * k
                if tk <= 0: break
                n = min(len(ln), int(tk * 45)); txt = ln[:n]
                d.text((x0, y0 + 62 * k), txt, font=self.F_TXT, fill=TXT)
                if n < len(ln) or (int(t * 2) % 2 == 0 and k == len(c["linhas"]) - 1):
                    bx = x0 + d.textlength(txt, font=self.F_TXT) + 6
                    d.rectangle((bx, y0 + 62 * k + 6, bx + 16, y0 + 62 * k + 46), fill=CORES["amarelo"])
        elif tipo == "lista":
            for k, it in enumerate(c["itens"]):
                tk = it.get("_t", a + 0.4 + 0.5 * k)
                yy = y0 + 70 * k + 4
                vis = _ease((t - (tk - 0.3)) / 0.25)
                if vis <= 0: continue
                cor = _mix(TXT, vis)
                d.rounded_rectangle((x0, yy, x0 + 44, yy + 44), 12, outline=_mix(TXT2, vis), width=3)
                if t >= tk:
                    p = _ease((t - tk) / 0.2)
                    d.rounded_rectangle((x0, yy, x0 + 44, yy + 44), 12, fill=_mix(CORES["verde"], p))
                    pts = [(x0 + 10, yy + 23), (x0 + 19, yy + 32), (x0 + 35, yy + 13)]
                    d.line(pts, fill=_mix((255, 255, 255), p), width=6, joint="curve")
                d.text((x0 + 70, yy + 22), it["texto"], font=self.F_TXT, fill=cor, anchor="lm")
        elif tipo == "barras":
            mx = max(it.get("max", it["valor"]) for it in c["itens"])
            for k, it in enumerate(c["itens"]):
                yy = y0 + 92 * k; p = _ease((u - 0.3 - 0.35 * k) / 0.7)
                d.text((x0, yy + 2), it["rotulo"], font=self.F_PEQ, fill=TXT2)
                bw = w - 2 * x0 - 150; by = yy + 44
                d.rounded_rectangle((x0, by, x0 + bw, by + 30), 15, fill=_mix((255, 255, 255), 0.12))
                fw = int(bw * it["valor"] / mx * p)
                if fw > 30: d.rounded_rectangle((x0, by, x0 + fw, by + 30), 15, fill=CORES.get(it.get("cor", "amarelo")))
                if p > 0.05:
                    d.text((x0 + bw + 24, by + 15), it.get("texto", str(it["valor"])), font=self.F_NUM, fill=TXT, anchor="lm")
        elif tipo == "fluxo":
            ps = c["passos"]; n = len(ps); cols = 3
            pos = []
            for k in range(n):
                lin, col = divmod(k, cols); col = col if lin % 2 == 0 else cols - 1 - col     # zigue-zague
                pos.append((x0 + 70 + col * (w - 2 * x0 - 140) / (cols - 1), y0 + 70 + lin * 170))
            passo = max(0.35, (b - a - 0.8) / max(1, n))
            for k in range(n):
                tk = a + 0.3 + passo * k
                if t < tk: break
                if k:
                    p = _ease((t - tk) / 0.3); (xa, ya), (xb, yb) = pos[k - 1], pos[k]
                    d.line((xa, ya, xa + (xb - xa) * p, ya + (yb - ya) * p), fill=TXT2, width=5)
            for k in range(n):
                tk = a + 0.3 + passo * k + (0.25 if k else 0)
                if t < tk: break
                p = _ease((t - tk) / 0.25); r = int(34 * (0.6 + 0.4 * p)); x, y = pos[k]
                ult = k == n - 1 or t < a + 0.3 + passo * (k + 1)
                d.ellipse((x - r, y - r, x + r, y + r), fill=CORES["amarelo"] if ult else (245, 245, 250), outline=(0, 0, 0), width=3)
                d.text((x, y), str(k + 1), font=self.F_NUM, fill=(20, 20, 25), anchor="mm")
                d.text((x, y + 62), ps[k], font=self.F_PEQ, fill=_mix(TXT, p), anchor="mm")
        elif tipo == "contador":
            p = _ease((u - 0.25) / max(0.6, min(1.6, (b - a) * 0.5)))
            v = c.get("de_valor", 0) + (c["para_valor"] - c.get("de_valor", 0)) * p
            dec = c.get("decimais", 0)
            s = f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
            d.text((w / 2 + 12, y0 + 105), c.get("prefixo", "") + s + c.get("sufixo", ""), font=self.F_BIG,
                   fill=CORES.get(c.get("cor", "amarelo")), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
            if c.get("legenda"):
                d.text((w / 2 + 12, y0 + 215), c["legenda"], font=self.F_TXT, fill=TXT2, anchor="mm")
        # entrada: sobe 50 px + fade + escala 0,94→1; saída: fade 0,2 s
        e = _ease(u / 0.35); f = min(e, max(0.0, (b - t) / 0.2))
        if f < 1: im.putalpha(im.getchannel("A").point(lambda v: int(v * f)))
        s = 0.94 + 0.06 * e
        if s != 1: im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        cy = H * c.get("y", 0.32) + 50 * (1 - e)
        ov.alpha_composite(im, (int(W / 2 - im.width / 2), int(cy - im.height / 2)))
