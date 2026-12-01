"""Mineração de palavras-chave pela própria Shopee: testa uma lista grande de candidatas e ranqueia pelo que mais
VENDE entre as ofertas que passam no nosso filtro. Uso na VPS: ./robo.sh minerar  (só lê; não posta nada)."""
import json
import math
import statistics
import time
from pathlib import Path

from . import config, shopee

CANDIDATAS = {
    "cozinha": ["air fryer", "panela antiaderente", "potes herméticos", "garrafa térmica", "utensílios de silicone",
                "cafeteira", "liquidificador portátil", "jogo de panelas", "faqueiro", "porta tempero", "copo térmico",
                "marmita elétrica", "mixer", "processador de alimentos", "forma de silicone"],
    "casa": ["organizador de geladeira", "organizador de gaveta", "cabide veludo", "lençol", "toalha de banho",
             "luminária led", "tapete", "cortina blackout", "jogo de cama", "travesseiro", "edredom", "fita led",
             "porta-retrato", "vaso decorativo", "sapateira", "organizador de maquiagem", "caixa organizadora"],
    "limpeza": ["mop giratório", "escova elétrica de limpeza", "aspirador portátil", "rodo mágico", "lixeira automática"],
    "beleza": ["kit skincare", "sérum facial", "protetor solar", "escova secadora", "chapinha", "maquiagem", "perfume",
               "paleta de sombras", "base líquida", "máscara de cílios", "pincel de maquiagem", "hidratante corporal",
               "secador de cabelo", "babyliss", "esmalte", "kit unhas", "creme facial"],
    "infantil": ["brinquedo infantil", "boneca", "carrinho de controle remoto", "lego", "blocos de montar",
                 "massinha de modelar", "jogo de tabuleiro", "quebra-cabeça", "pelúcia", "brinquedo bebê", "kit slime",
                 "patinete infantil", "roupa infantil", "mochila infantil", "fantasia infantil"],
    "pet": ["cama pet", "brinquedo para cachorro", "comedouro", "arranhador gato", "coleira", "tapete higiênico"],
    "eletronicos": ["fone bluetooth", "carregador turbo", "suporte celular", "smartwatch", "caixa de som bluetooth",
                    "power bank", "cabo usb c", "mouse sem fio", "teclado sem fio", "ring light", "câmera wifi",
                    "lâmpada inteligente", "mini projetor"],
    "moda": ["bolsa feminina", "relógio", "óculos de sol", "bijuteria", "carteira masculina", "tênis feminino",
             "pijama feminino", "meia", "boné", "chinelo"],
    "fitness": ["garrafa de água", "tapete de yoga", "elástico de exercício", "halter", "corda de pular"],
    "natal": ["presente de natal", "decoração de natal", "pisca pisca", "amigo secreto", "árvore de natal",
              "enfeite de natal", "kit presente"],
    "ano novo": ["roupa branca", "vestido branco", "decoração de ano novo", "taça de champanhe", "balão metalizado",
                 "kit festa", "copo de acrílico", "agenda 2027", "planner 2027", "calendário 2027", "sandália feminina",
                 "maquiagem com glitter"],
    "carro": ["suporte celular carro", "aspirador automotivo", "organizador de carro", "capa de banco"],
}


def avaliar(palavra: str) -> dict:
    from .__main__ import motivo_filtro  # mesmo filtro do robô
    try:
        ofertas = shopee.buscar_ofertas(palavra)
    except Exception as e:  # noqa: BLE001
        return {"palavra": palavra, "erro": str(e)[:80]}
    boas = [o for o in ofertas if not motivo_filtro(o)]
    vendas = sorted((o["vendas"] for o in boas), reverse=True)
    descontos = [o["desconto"] for o in boas]
    return {
        "palavra": palavra, "ofertas": len(ofertas), "passam": len(boas),
        "vendas_top10": int(sum(vendas[:10])),
        "desconto_mediano": round(statistics.median(descontos)) if descontos else 0,
        # nota: volume de vendas das ofertas boas (log para não deixar um campeão distorcer) × quantas passam
        "nota": round(math.log10(1 + sum(vendas[:10])) * min(len(boas), 20) / 20, 2),
    }


def minerar(extras: list[str] | None = None, pausa: float = 1.0) -> list[dict]:
    palavras = []
    for lista in CANDIDATAS.values():
        palavras += lista
    for p in (extras or []) + list(config.SHOPEE_PALAVRAS):
        if p not in palavras:
            palavras.append(p)
    resultado = []
    for p in palavras:
        resultado.append(avaliar(p))
        time.sleep(pausa)
    for i, r in enumerate(resultado):  # 2ª chance para quem falhou (o erro 10000 costuma ser passageiro)
        if "erro" in r or r.get("passam", 0) == 0:
            time.sleep(pausa * 2)
            resultado[i] = avaliar(r["palavra"])
    resultado.sort(key=lambda r: r.get("nota", -1), reverse=True)
    destino = Path(config.BANCO).parent / "palavras_ranking.json"
    destino.write_text(json.dumps({"gerado_em": time.strftime("%Y-%m-%d %H:%M"), "ranking": resultado},
                                  ensure_ascii=False, indent=1), encoding="utf-8")
    return resultado


# Nunca entram na lista automática (regras da marca e da conformidade). Brinquedo de bebê: só pela planilha (INMETRO).
PROIBIDAS = ("remédio", "remedio", "suplemento", "emagrec", "sexual", "adulto", "vape", "cigarro", "arma",
             "brinquedo bebê", "brinquedo bebe", "fogos", "rojão", "bombinha")
ARQ_ATIVAS = "palavras_ativas.json"


def selecionar(ranking: list[dict], qtd: int | None = None) -> dict:
    """Escolhe a lista do dia: fixas + campeãs, máximo de ~30% por categoria, sem proibidas nem palavras sem resultado."""
    qtd = qtd or config.MINERACAO_QTD
    teto = max(1, int(qtd * 0.3))
    boas = [r for r in ranking if "erro" not in r and r.get("passam", 0) > 0
            and not any(p in r["palavra"].lower() for p in PROIBIDAS)]
    escolhidas = [p for p in config.PALAVRAS_FIXAS if not any(x in p.lower() for x in PROIBIDAS)]
    por_cat: dict = {}
    for r in boas:
        if len(escolhidas) >= qtd:
            break
        c = categoria_de(r["palavra"])
        if r["palavra"] in escolhidas or por_cat.get(c, 0) >= teto:
            continue
        escolhidas.append(r["palavra"])
        por_cat[c] = por_cat.get(c, 0) + 1
    sairam = [r["palavra"] for r in ranking if r["palavra"] in config.SHOPEE_PALAVRAS and r["palavra"] not in escolhidas]
    return {"palavras": escolhidas, "top5": [r["palavra"] for r in boas[:5]], "sairam": sairam}


def _arq() -> Path:
    return Path(config.BANCO).parent / ARQ_ATIVAS


def ativas() -> list[str]:
    """Lista em uso: a da mineração de hoje ou de ontem; senão, a do .env (reserva)."""
    try:
        d = json.loads(_arq().read_text(encoding="utf-8"))
        idade = time.time() - d.get("ts", 0)
        if d.get("palavras") and idade < 2 * 86400:
            return d["palavras"]
    except (OSError, ValueError):
        pass
    return list(config.SHOPEE_PALAVRAS)


def resumo_de_hoje() -> dict | None:
    try:
        d = json.loads(_arq().read_text(encoding="utf-8"))
        return d if d.get("data") == time.strftime("%Y-%m-%d") else None
    except (OSError, ValueError):
        return None


def rodar_se_for_hora() -> dict | None:
    """Chamado no loop do robô: roda 1x por dia, a partir de HORA_MINERACAO."""
    from datetime import datetime
    from zoneinfo import ZoneInfo
    if not config.MINERACAO_AUTO or not config.SHOPEE_APP_ID:
        return None
    agora = datetime.now(ZoneInfo(config.FUSO))
    if agora.hour < config.HORA_MINERACAO:
        return None
    try:
        feito = json.loads(_arq().read_text(encoding="utf-8")).get("data") == agora.strftime("%Y-%m-%d")
    except (OSError, ValueError):
        feito = False
    if feito:
        return None
    escolha = selecionar(minerar())
    if len(escolha["palavras"]) < 10:  # mineração ruim (API fora?): mantém a lista anterior
        return None
    escolha.update({"data": agora.strftime("%Y-%m-%d"), "ts": time.time()})
    _arq().write_text(json.dumps(escolha, ensure_ascii=False, indent=1), encoding="utf-8")
    return escolha


def categoria_de(palavra: str) -> str:
    return next((c for c, l in CANDIDATAS.items() if palavra in l), "atual")
