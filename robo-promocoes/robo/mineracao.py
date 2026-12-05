"""Mineração de palavras-chave pela própria Shopee: testa uma lista grande de candidatas e ranqueia pelo que mais
VENDE entre as ofertas que passam no nosso filtro. Uso na VPS: ./robo.sh minerar  (só lê; não posta nada)."""
import json
import random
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
    "carro": ["suporte celular carro", "aspirador automotivo", "organizador de carro", "capa de banco",
              "câmera de ré", "carregador veicular", "aromatizador de carro", "kit limpeza automotiva"],
    # Nichos novos (04/12, pedido do dono: "mais nichos no grupo")
    # Bebê: tudo o que é permitido (04/12). Fora: mamadeira, chupeta, bico, protetor de mamilo e fórmula infantil
    # (Lei 11.265/2006, NBCAL, proíbe promover) e brinquedo de bebê/mordedor (certificação Inmetro: só pela planilha).
    "bebe": ["bolsa maternidade", "mochila maternidade", "toalha de bebê", "body bebê", "macacão bebê",
             "kit enxoval bebê", "saída de maternidade", "manta bebê", "cobertor bebê", "sapatinho bebê",
             "meia antiderrapante bebê", "touca bebê", "trocador portátil", "kit higiene bebê", "banheira bebê",
             "termômetro de banho bebê", "cortador de unha bebê", "escova de cabelo bebê", "lenço umedecido",
             "fralda descartável", "fralda de pano", "babador", "prato de silicone bebê", "cadeira de alimentação",
             "almofada de amamentação", "babá eletrônica", "carrinho de bebê", "cadeirinha para carro",
             "canguru bebê", "organizador de fraldas", "protetor de tomada", "trava de segurança infantil",
             "kit berço", "mosquiteiro berço"],
    "banheiro": ["organizador de banheiro", "tapete de banheiro", "chuveiro", "porta escova de dente",
                 "kit banheiro", "cortina de box", "dispenser de sabonete"],
    "papelaria": ["caneta colorida", "caderno inteligente", "estojo escolar", "marca texto", "mochila escolar",
                  "material escolar", "post it", "lancheira"],
    "ferramentas": ["parafusadeira", "furadeira", "jogo de chaves", "kit ferramentas", "trena digital",
                    "lanterna recarregável", "fita isolante", "alicate"],
    "jardim": ["vaso de planta", "regador", "kit jardinagem", "planta artificial", "luminária solar",
               "mangueira jardim"],
    "masculino": ["barbeador elétrico", "máquina de cortar cabelo", "carteira couro", "camiseta masculina",
                  "cueca", "perfume masculino", "kit barba"],
    "viagem": ["mala de bordo", "organizador de mala", "nécessaire", "travesseiro de pescoço", "garrafa dobrável",
               "mochila de viagem"],
    "festa": ["balões", "kit festa aniversário", "vela de aniversário", "forminha de doce", "painel de festa",
              "lembrancinha"],
    "games": ["controle bluetooth", "headset gamer", "mouse gamer", "teclado gamer", "cadeira gamer",
              "suporte de controle", "mousepad gamer"],
    "bem-estar": ["massageador elétrico", "almofada massageadora", "difusor de aromas", "umidificador de ar",
                  "bolsa térmica", "escova de massagem"],
    # Mais nichos das categorias da Shopee (04/12, aprovados pelo dono)
    "moda feminina": ["vestido feminino", "blusa feminina", "calça feminina", "conjunto feminino", "saia midi",
                      "cropped", "short feminino", "macacão feminino"],
    "moda praia": ["biquíni", "maiô", "saída de praia", "sunga", "bermuda de praia", "chapéu de praia",
                   "bolsa de praia", "toalha de praia"],
    "calcados masculinos": ["tênis masculino", "sapatênis", "chinelo masculino", "sapato social masculino",
                            "bota masculina", "sandália masculina"],
    "celular e informatica": ["capinha de celular", "película de celular", "cartão de memória", "pen drive",
                              "ssd", "hub usb", "suporte para notebook", "webcam"],
    # 04/12 (pedido do dono): geek, moda masculina, moda infantil por gênero e calçados para todos
    "geek": ["action figure", "funko pop", "boneco colecionável", "miniatura anime", "caneca geek",
             "luminária geek", "chaveiro anime", "camiseta geek", "pelúcia anime", "cubo mágico",
             "decoração gamer", "card game"],
    "moda masculina": ["camisa polo", "bermuda masculina", "calça jeans masculina", "camisa social masculina",
                       "moletom masculino", "regata masculina", "kit camiseta básica", "jaqueta masculina"],
    "moda menino": ["conjunto infantil menino", "camiseta infantil menino", "bermuda infantil", "pijama infantil menino",
                    "roupa de bebê menino", "jaqueta infantil menino"],
    "moda menina": ["vestido infantil", "conjunto infantil menina", "pijama infantil menina", "saia infantil",
                    "roupa de bebê menina", "laço de cabelo infantil"],
    "calcados femininos": ["sandália feminina rasteira", "tênis feminino casual", "sapatilha", "salto alto",
                           "papete feminina", "bota feminina", "mule feminino", "chinelo feminino"],
    "calcados infantis": ["tênis infantil", "sandália infantil", "chinelo infantil", "tênis de led infantil",
                          "sapato infantil", "crocs infantil"],
    # 05/12 (regra 40): produtos de alto valor que o público procura (PS5, iPhone, TV...); vez dobrada no rodízio
    "alto valor": ["ps5", "playstation 5", "xbox series", "nintendo switch", "iphone", "samsung galaxy",
                   "xiaomi redmi", "smart tv", "notebook", "macbook", "ipad", "tablet samsung", "airpods",
                   "apple watch", "jbl", "robô aspirador", "air fryer mondial", "fritadeira philips walita",
                   "monitor gamer", "kindle", "câmera gopro", "cafeteira dolce gusto", "geladeira", "máquina de lavar"],
    # 04/12 (pedido do dono): cabelo, utilitários, móveis, eletrodomésticos, cama-mesa-banho, brinquedos
    "acessorios de cabelo": ["presilha de cabelo", "piranha de cabelo", "tiara", "scrunchie", "kit xuxinha",
                             "laço de cabelo", "presilha infantil", "tiara infantil", "faixa de cabelo",
                             "kit acessórios cabelo infantil", "pente de cabelo", "touca de cetim"],
    "utilidades do dia a dia": ["utilidades domésticas", "organizador multiuso", "dispenser automático",
                                "porta objetos", "gancho adesivo", "suporte adesivo", "cabide organizador",
                                "organizador de cabos", "lixeira de pia", "escorredor de louça",
                                "organizador de quarto", "prateleira de banheiro"],
    "utilidades tecnologicas": ["gadget", "lâmpada com sensor de presença", "tomada inteligente",
                                "mini ventilador portátil", "luz noturna led", "balança digital",
                                "termômetro digital cozinha", "carregador por indução", "localizador bluetooth",
                                "escova de dente elétrica"],
    "piscina e verao": ["boia de piscina", "boia infantil", "piscina inflável", "colchão inflável",
                        "óculos de natação", "bomba de ar elétrica", "cooler", "guarda-sol", "cadeira de praia",
                        "ventilador de mesa"],
    "moveis": ["mesa de cabeceira", "escrivaninha", "rack para tv", "estante", "banqueta", "cadeira de escritório",
               "penteadeira", "sapateira de madeira", "nicho decorativo", "mesa dobrável"],
    "eletrodomesticos": ["sanduicheira", "chaleira elétrica", "panela elétrica de arroz", "grill elétrico",
                         "ferro de passar a vapor", "aspirador vertical", "ventilador", "climatizador",
                         "pipoqueira elétrica", "batedeira", "espremedor de frutas", "cafeteira expresso"],
    "cama mesa e banho": ["jogo de cama casal", "colcha", "manta de sofá", "protetor de colchão",
                          "jogo de toalhas", "toalha de rosto", "roupão", "toalha de mesa", "jogo americano",
                          "capa de almofada", "tapete de cozinha", "kit cama infantil",
                          "almofada de leitura", "encosto de leitura", "almofada encosto cama"],
    "brinquedos educativos": ["brinquedo educativo", "brinquedo montessori", "quebra-cabeça infantil de madeira",
                              "jogo da memória", "alfabeto móvel", "kit ciência infantil", "lousa mágica",
                              "brinquedo de encaixe", "livro infantil interativo", "tablet educativo infantil"],
    "hobbies e jogos": ["quebra-cabeça 1000 peças", "lego technic", "fidget toy", "jogo de cartas",
                        "pintura por números", "kit bordado", "drone com câmera", "carrinho de controle remoto 4x4",
                        "jogo de tabuleiro estratégia", "kit de mágica"],
    "coreanos": ["skincare coreano", "cosmético coreano", "máscara facial coreana", "protetor solar coreano",
                 "sérum coreano", "tônico facial coreano", "essência de snail", "cleansing oil", "lip tint",
                 "bb cream coreano", "patch de espinha", "creme coreano"],
    "motos": ["capacete", "baú para moto", "capa de chuva motoqueiro", "luva motociclista",
              "suporte celular moto", "jaqueta motociclista"],
}


def avaliar(palavra: str) -> dict:
    from .__main__ import motivo_filtro  # mesmo filtro do robô
    try:
        ofertas = shopee.buscar_ofertas(palavra, rapido=True)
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
    resultado, seguidos, pausas = [], 0, 0
    for p in palavras:
        r = avaliar(p)
        resultado.append(r)
        seguidos = seguidos + 1 if "erro" in r else 0
        if seguidos >= 15:  # disjuntor: a Shopee está recusando tudo; espera e, se continuar, para
            pausas += 1
            if pausas > 3:
                _log("Mineração interrompida: a Shopee recusou 15 buscas seguidas 4 vezes. Uso o que já deu.")
                break
            _log(f"Shopee recusando buscas em sequência; pausa de 2 min ({pausas}/3).")
            time.sleep(120)
            seguidos = 0
        time.sleep(pausa)
    falhas = [i for i, r in enumerate(resultado) if "erro" in r]
    if len(falhas) <= 60 and pausas <= 3:  # 2ª chance só para poucas falhas (o erro 10000 costuma ser passageiro)
        for i in falhas:
            time.sleep(pausa * 2)
            resultado[i] = avaliar(resultado[i]["palavra"])
    resultado.sort(key=lambda r: r.get("nota", -1), reverse=True)
    destino = Path(config.BANCO).parent / "palavras_ranking.json"
    _gravar(destino, {"gerado_em": time.strftime("%Y-%m-%d %H:%M"), "ranking": resultado})
    return resultado


# Nunca entram na lista automática (regras da marca e da conformidade). Brinquedo de bebê: só pela planilha (INMETRO).
# Proibidos no NOME DO PRODUTO (vale para qualquer nicho e loja): NBCAL (Lei 11.265/2006) e itens de risco.
PROIBIDOS_NO_PRODUTO = ("mamadeira", "chupeta", "bico de silicone", "bico ortodôntico", "protetor de mamilo",
                        "fórmula infantil", "formula infantil", "leite em pó", "composto lácteo", "andador infantil")
PROIBIDAS = ("remédio", "remedio", "suplemento", "emagrec", "sexual", "adulto", "vape", "cigarro", "arma",
             "mamadeira", "chupeta",
             "brinquedo bebê", "brinquedo bebe", "fogos", "rojão", "bombinha")
ARQ_ATIVAS = "palavras_ativas.json"


def selecionar(ranking: list[dict], qtd: int | None = None) -> dict:
    """Escolhe a lista do dia (regra 36): fixas + as 2 melhores de CADA nicho que tem oferta boa (variedade),
    depois as campeãs gerais até completar, com no máximo ~20% por nicho; sem proibidas nem palavras sem resultado."""
    qtd = max(qtd or config.MINERACAO_QTD, 2 * len(CANDIDATAS) + 5)
    teto = max(3, int(qtd * 0.2))
    boas = [r for r in ranking if "erro" not in r and r.get("passam", 0) > 0
            and not any(p in r["palavra"].lower() for p in PROIBIDAS)]
    escolhidas = [p for p in config.PALAVRAS_FIXAS if not any(x in p.lower() for x in PROIBIDAS)]
    por_cat: dict = {}

    def pegar(r) -> None:
        c = categoria_de(r["palavra"])
        if len(escolhidas) < qtd and r["palavra"] not in escolhidas and por_cat.get(c, 0) < teto:
            escolhidas.append(r["palavra"])
            por_cat[c] = por_cat.get(c, 0) + 1

    destaque = nichos_em_destaque()
    for c in CANDIDATAS:  # 1º: piso de 2 palavras por nicho (4 nos nichos em destaque), as que mais vendem nele
        for r in [r for r in boas if categoria_de(r["palavra"]) == c][:4 if c in destaque else 2]:
            pegar(r)
    for r in boas:  # 2º: completa com as campeãs gerais
        pegar(r)
    sairam = [r["palavra"] for r in ranking if r["palavra"] in config.SHOPEE_PALAVRAS and r["palavra"] not in escolhidas]
    return {"palavras": escolhidas, "top5": [r["palavra"] for r in boas[:5]], "sairam": sairam,
            "nichos": sorted(por_cat)}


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


_THREAD = None
ARQ_TENTATIVA = "mineracao_tentativa.json"


def _log(msg: str) -> None:
    from datetime import datetime
    from zoneinfo import ZoneInfo
    print(datetime.now(ZoneInfo(config.FUSO)).strftime("%d/%m %H:%M:%S"), msg, flush=True)


def _gravar(arq: Path, dados: dict) -> None:
    """Grava de forma atômica (o loop de posts lê o arquivo enquanto a mineração roda em paralelo)."""
    tmp = arq.with_suffix(".tmp")
    tmp.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(arq)


def _minerar_e_salvar(dia: str) -> None:
    inicio = time.time()
    try:
        escolha = selecionar(minerar())
        if len(escolha["palavras"]) < 10:  # mineração ruim (API fora?): mantém a lista anterior
            _log(f"Mineração terminou com só {len(escolha['palavras'])} palavras boas: mantive a lista anterior "
                 f"(tento de novo em {config.MINERACAO_REPETIR_HORAS} h).")
            return
        escolha.update({"data": dia, "ts": time.time(), "candidatas": sum(len(v) for v in CANDIDATAS.values())})
        _gravar(_arq(), escolha)
        _log(f"Mineração do dia: {len(escolha['palavras'])} palavras em {int((time.time() - inicio) / 60)} min; "
             f"top 5: {', '.join(escolha['top5'])}")
    except Exception as e:  # noqa: BLE001 - a mineração nunca para o robô
        _log(f"ERRO na mineração: {e}")


def rodar_se_for_hora() -> None:
    """Chamado no loop do robô. Roda 1x por dia (a partir de HORA_MINERACAO) EM SEGUNDO PLANO: os posts continuam
    com a lista anterior enquanto ela roda. Se falhar, só tenta de novo depois de MINERACAO_REPETIR_HORAS."""
    global _THREAD
    import threading
    from datetime import datetime
    from zoneinfo import ZoneInfo
    if not config.MINERACAO_AUTO or not config.SHOPEE_APP_ID:
        return None
    if _THREAD is not None and _THREAD.is_alive():
        return None
    agora = datetime.now(ZoneInfo(config.FUSO))
    if agora.hour < config.HORA_MINERACAO:
        return None
    dia = agora.strftime("%Y-%m-%d")
    try:
        d = json.loads(_arq().read_text(encoding="utf-8"))
        total = sum(len(v) for v in CANDIDATAS.values())
        # refaz se a lista de hoje é de antes de mudarem as candidatas (nichos novos entram no mesmo dia)
        feito = d.get("data") == dia and d.get("candidatas") == total
    except (OSError, ValueError):
        feito = False
    if feito:
        return None
    arq_t = Path(config.BANCO).parent / ARQ_TENTATIVA
    try:
        ultima = json.loads(arq_t.read_text(encoding="utf-8")).get("ts", 0)
    except (OSError, ValueError):
        ultima = 0
    if time.time() - ultima < config.MINERACAO_REPETIR_HORAS * 3600:
        return None
    _gravar(arq_t, {"ts": time.time()})
    _log(f"Mineração começou em segundo plano ({sum(len(v) for v in CANDIDATAS.values())} palavras); "
         f"os posts continuam com a lista atual.")
    _THREAD = threading.Thread(target=_minerar_e_salvar, args=(dia,), daemon=True)
    _THREAD.start()
    return None


def categoria_de(palavra: str) -> str:
    return next((c for c, l in CANDIDATAS.items() if palavra in l), "atual")


# --- Rodízio de nichos (regra 36): cada post vem do nicho que está há mais tempo sem aparecer no grupo ---
ARQ_RODIZIO = "rodizio_nichos.json"


def _rodizio() -> dict:
    try:
        return json.loads((Path(config.BANCO).parent / ARQ_RODIZIO).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


# Nichos da época com vez dobrada no rodízio. NICHOS_DESTAQUE no .env substitui o calendário ("nenhum" desliga).
CALENDARIO_DESTAQUE = {11: ["natal"], 12: ["natal", "ano novo"], 1: ["papelaria"], 2: ["papelaria"],
                       5: ["beleza"], 6: ["festa"], 8: ["masculino"], 10: ["infantil"]}


def nichos_em_destaque() -> list[str]:
    import os
    v = os.getenv("NICHOS_DESTAQUE", "").strip()
    if v:
        return [] if v.lower() == "nenhum" else [x.strip() for x in v.split(",") if x.strip()]
    from datetime import datetime
    from zoneinfo import ZoneInfo
    return ["alto valor"] + CALENDARIO_DESTAQUE.get(datetime.now(ZoneInfo(config.FUSO)).month, [])  # regra 40


def ordem_de_nichos(palavras: list[str]) -> list[tuple[str, list[str]]]:
    """Agrupa as palavras ativas por nicho e põe primeiro o nicho postado há mais tempo (nunca postado = primeiro)."""
    grupos: dict = {}
    for p in palavras:
        grupos.setdefault(categoria_de(p), []).append(p)
    for nome in lojas_favoritas():  # cada loja favorita tem a sua vez no rodízio
        grupos["loja:" + nome] = [""]
    ultimo, agora, destaque = _rodizio(), time.time(), nichos_em_destaque()
    def vez(c):  # nicho em destaque "envelhece" 2x mais rápido = aparece cerca de 2x mais
        u = ultimo.get(c, 0)
        return (2 * u - agora if c in destaque and u else u, random.random())
    ordem = sorted(grupos, key=vez)
    return [(c, grupos[c]) for c in ordem]


def marcar_nicho(nicho: str) -> None:
    d = _rodizio()
    d[nicho] = time.time()
    try:
        arq = Path(config.BANCO).parent / ARQ_RODIZIO
        arq.parent.mkdir(parents=True, exist_ok=True)
        _gravar(arq, d)
    except OSError:
        pass


# --- Lojas favoritas (regra 37): cada loja é um "nicho" do rodízio, buscado pelo shopId ---
ARQ_LOJAS = "lojas_favoritas.json"


def lojas_favoritas() -> dict:
    """{nome: shopId}: as do .env (LOJAS_FAVORITAS) + as cadastradas com ./robo.sh lojas."""
    lojas = {}
    try:
        lojas.update({k: int(v) for k, v in json.loads(
            (Path(config.BANCO).parent / ARQ_LOJAS).read_text(encoding="utf-8")).items()})
    except (OSError, ValueError):
        pass
    for par in config.LOJAS_FAVORITAS.split(","):
        if "=" in par:
            nome, _, sid = par.partition("=")
            if sid.strip().isdigit():
                lojas[nome.strip()] = int(sid)
    return lojas


def salvar_loja(nome: str, shop_id: int) -> None:
    arq = Path(config.BANCO).parent / ARQ_LOJAS
    try:
        d = json.loads(arq.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        d = {}
    d[nome] = int(shop_id)
    arq.parent.mkdir(parents=True, exist_ok=True)
    arq.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def remover_loja(nome: str) -> bool:
    arq = Path(config.BANCO).parent / ARQ_LOJAS
    try:
        d = json.loads(arq.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    if nome not in d:
        return False
    del d[nome]
    arq.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    return True
