"""Monta a legenda nos formatos dos grupos de achadinhos.

Formatos (escolhidos pelo robô; cada um vai como subId no link para medir qual vende mais):
  padrao     frase / produto / de-por (-%) / nota e vendas / link        ~60%
  economia   ECONOMIZE R$ X / produto / de-por / link                     ~15%
  atepreco   ACHADINHO ATÉ R$ 10/20/30 / produto / só R$ / link            ~15% (só se couber na faixa)
  pergunta   pergunta / produto / preço / link                            ~10%
  relampago  só quando a oferta termina hoje (dado da API), nunca inventado
Além disso, um "Top 5 de hoje" por dia (ver top_do_dia).
"""
import random
import time
from datetime import datetime
from zoneinfo import ZoneInfo

from . import config, frases

AVISO = "_Promoção sujeita a alteração de preço e estoque._"
PESOS = {"padrao": 60, "economia": 15, "atepreco": 15, "pergunta": 10}
FAIXAS = [10, 20, 30]
MAX_NOME = 80


def reais(valor: float) -> str:
    texto = f"{valor:,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")


def nome_curto(nome: str, limite: int = MAX_NOME) -> str:
    nome = " ".join(nome.split())
    if len(nome) <= limite:
        return nome
    return nome[:limite].rsplit(" ", 1)[0].rstrip(" ,-|/") + "…"


def vendidos(n: float) -> str:
    n = int(n)
    if n >= 1000:
        mil = n / 1000
        texto = f"{mil:.1f}".replace(".", ",").replace(",0", "") if mil < 10 else str(int(mil))
        return f"+{texto} mil vendidos"
    return f"{n} vendidos"


def faixa(preco: float) -> int | None:
    return next((f for f in FAIXAS if preco <= f), None)


def termina_hoje(oferta: dict) -> bool:
    fim = oferta.get("fim") or 0
    if not fim or fim < time.time():
        return False
    tz = ZoneInfo(config.FUSO)
    return datetime.fromtimestamp(fim, tz).date() == datetime.now(tz).date()


def escolher_formato(oferta: dict) -> str:
    if oferta.get("sem_preco"):
        return "amazon"
    if termina_hoje(oferta):
        return "relampago"
    opcoes = dict(PESOS)
    if faixa(oferta["preco"]) is None:
        opcoes.pop("atepreco")
    if oferta["preco_antigo"] - oferta["preco"] < 20 or oferta["desconto"] < 30:
        opcoes.pop("economia")
    return random.choices(list(opcoes), weights=list(opcoes.values()))[0]


def _de_por(o: dict, compacto: bool = False) -> list[str]:
    tem_de = o["preco_antigo"] > o["preco"]
    pct = f"  (-{round(o['desconto'])}%)" if o["desconto"] >= 5 else ""
    if compacto:
        return [f"✅ de ~{reais(o['preco_antigo'])}~ por *{reais(o['preco'])}*" if tem_de
                else f"✅ por *{reais(o['preco'])}*"]
    linhas = [f"de ~{reais(o['preco_antigo'])}~"] if tem_de else []
    return linhas + [f"💥 por *{reais(o['preco'])}*{pct}"]


def _prova(o: dict) -> list[str]:
    partes = []
    if o.get("nota", 0) >= 4:
        partes.append(f"⭐ {o['nota']:.1f}".replace(".", ","))
    if o.get("vendas", 0) >= 100:
        partes.append(vendidos(o["vendas"]))
    return [" · ".join(partes)] if partes else []


def cupom_vigente(o: dict) -> str:
    """Cupom do produto (fila manual, futuramente) ou cupom geral do .env, só dentro da validade."""
    if o.get("cupom"):
        return o["cupom"]
    if config.CUPOM_TEXTO:
        hoje = datetime.now(ZoneInfo(config.FUSO)).strftime("%Y-%m-%d")
        if not config.CUPOM_VALIDADE or hoje <= config.CUPOM_VALIDADE:
            return config.CUPOM_TEXTO
    return ""


def _cupom(o: dict) -> list[str]:
    c = cupom_vigente(o)
    return [f"🎟️ Cupom: *{c}*"] if c else []


def _frases_sem_desconto(sem_preco: bool = False) -> list[str]:
    """Sem desconto real, não pode falar em desconto/promoção (CDC art. 37). Sem preço na mensagem (Amazon no modo
    seguro), também não pode elogiar o preço."""
    proibidas = ["desconto", "promo", "baixou", "economiz"]
    if sem_preco:
        proibidas += ["preço", "precinho", "camarada", "valendo a pena"]
    return [f for f in frases.PADRAO if not any(p in f.lower() for p in proibidas)]


def montar(o: dict, formato: str = "padrao", frase: str | None = None) -> str:
    nome = f"🛍️ {nome_curto(o['nome'])}"
    link = o["link"]
    if formato == "economia":
        corpo = [f"💸 *ECONOMIZE {reais(o['preco_antigo'] - o['preco'])}*", "", nome,
                 *_de_por(o, compacto=True), *_cupom(o), "", f"👉 {link}"]
    elif formato == "atepreco":
        corpo = [f"🔥 *ACHADINHO ATÉ {reais(faixa(o['preco']) or o['preco']).replace(',00', '')}* 🔥",
                 "", nome, f"💥 só *{reais(o['preco'])}*", *_cupom(o), "", f"🛒 {link}"]
    elif formato == "pergunta":
        corpo = [frase or random.choice(frases.PERGUNTA), "", nome,
                 *_de_por(o, compacto=True), *_cupom(o), "", f"👉 {link}"]
    elif formato == "relampago":
        hora = datetime.fromtimestamp(o["fim"], ZoneInfo(config.FUSO)).strftime("%Hh%M").replace("h00", "h")
        corpo = [f"⚡ *OFERTA RELÂMPAGO*: acaba hoje às {hora} ⏰", "", nome,
                 *_de_por(o), *_cupom(o), "", f"👉 Compre aqui: {link}"]
    elif formato == "amazon":
        corpo = [frase or random.choice(_frases_sem_desconto(sem_preco=True)), "", nome, "",
                 "💰 Confira o preço atualizado no link 👇", *_cupom(o), "", f"👉 {link}",
                 "", "_Como Associado da Amazon, ganho com compras qualificadas._"]
        return "\n".join(corpo)
    else:
        if o.get("desconto", 0) < 5:
            frase = frase or random.choice(_frases_sem_desconto())
        corpo = [frase or random.choice(frases.PADRAO), "", nome, "", *_de_por(o), *_prova(o),
                 *_cupom(o), "", f"👉 Compre aqui: {link}"]
    return "\n".join(corpo + ["", AVISO])


def boas_vindas(itens: list[dict]) -> str:
    """Mensagem NO GRUPO quando entra gente nova. Nunca no privado. Revisada pelo promo-critico (01/12/2026):
    hora do preço em cada item, aviso de afiliado no primeiro contato, até 3 itens; sem itens, só as boas-vindas."""
    numeros = ["1️⃣", "2️⃣", "3️⃣"]
    linhas = ["👋 *Boas-vindas a quem acabou de chegar!*",
              "Aqui a Lay acha e separa ofertas pra vocês 🛍️ Os links são de afiliado: a Lay pode ganhar uma comissão, e vocês não pagam nada a mais por isso."]
    if itens:
        linhas += ["", "Alguns achadinhos postados hoje 👇"]
        for n, i in zip(numeros, itens[:3]):
            hora = datetime.fromtimestamp(i["quando"], ZoneInfo(config.FUSO)).strftime("%Hh%M").replace("h00", "h") \
                if i.get("quando") else ""
            quando = f" (preço às {hora})" if hora else ""
            linhas += [f"{n} {nome_curto(i['nome'], 45)}: {reais(i['preco'])}{quando}", f"👉 {i['link']}"]
    linhas += ["", "📌 Regrinhas na descrição do grupo. Pode silenciar à vontade 🔕", "",
               "_Preços e estoque podem mudar a qualquer momento: confira o valor no link antes de comprar._"]
    return "\n".join(linhas)


def top_do_dia(itens: list[dict]) -> str:
    numeros = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣"]
    linhas = ["🏆 *TOP 5 ACHADINHOS DE HOJE* 🏆", "Perdeu algum? Confere aqui 👇 (o preço pode ter mudado desde o post)", ""]
    for n, i in zip(numeros, itens[:5]):
        linhas += [f"{n} {nome_curto(i['nome'], 45)}: *{reais(i['preco'])}*", f"👉 {i['link']}", ""]
    return "\n".join(linhas + [AVISO])
