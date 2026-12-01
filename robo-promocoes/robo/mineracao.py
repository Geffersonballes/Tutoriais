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
    resultado.sort(key=lambda r: r.get("nota", -1), reverse=True)
    destino = Path(config.BANCO).parent / "palavras_ranking.json"
    destino.write_text(json.dumps({"gerado_em": time.strftime("%Y-%m-%d %H:%M"), "ranking": resultado},
                                  ensure_ascii=False, indent=1), encoding="utf-8")
    return resultado


def categoria_de(palavra: str) -> str:
    return next((c for c, l in CANDIDATAS.items() if palavra in l), "atual")
