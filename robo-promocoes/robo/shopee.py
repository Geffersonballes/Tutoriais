"""Cliente da Shopee Affiliate Open API (GraphQL).

Assinatura (conferida no código de clientes da API):
    Signature = sha256(AppId + Timestamp + CorpoJSON + Secret) em hex
    Authorization: SHA256 Credential=<AppId>, Timestamp=<ts>, Signature=<sig>
O corpo assinado precisa ser exatamente o texto enviado no POST.
"""
import hashlib
import json
import time

import requests

from . import config

CAMPOS_OFERTA = """
      itemId
      productName
      price
      priceMin
      priceMax
      priceDiscountRate
      imageUrl
      productLink
      offerLink
      ratingStar
      sales
      commissionRate
      shopName
"""
# Campos que podem não existir na API do Brasil: se der erro, a busca é refeita sem eles.
CAMPOS_OPCIONAIS = "      periodEndTime\n"

# sortType: 1 relevância, 2 mais vendidos, 3 maior preço, 4 menor preço, 5 maior comissão
ORDENAR_MAIS_VENDIDOS = 2


class ErroShopee(Exception):
    pass


def _chamar(query: str, variaveis: dict | None = None) -> dict:
    if not config.SHOPEE_APP_ID or not config.SHOPEE_SECRET:
        raise ErroShopee("Defina SHOPEE_APP_ID e SHOPEE_SECRET no .env")
    corpo = {"query": query}
    if variaveis:
        corpo["variables"] = variaveis
    texto = json.dumps(corpo, separators=(",", ":"), ensure_ascii=False)
    ts = str(int(time.time()))
    assinatura = hashlib.sha256(
        (config.SHOPEE_APP_ID + ts + texto + config.SHOPEE_SECRET).encode("utf-8")
    ).hexdigest()
    resp = requests.post(
        config.SHOPEE_ENDPOINT,
        data=texto.encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": (
                f"SHA256 Credential={config.SHOPEE_APP_ID}, "
                f"Timestamp={ts}, Signature={assinatura}"
            ),
        },
        timeout=20,
    )
    resp.raise_for_status()
    dados = resp.json()
    if dados.get("errors"):
        raise ErroShopee(json.dumps(dados["errors"], ensure_ascii=False))
    return dados["data"]


def buscar_ofertas(palavra: str, pagina: int = 1, limite: int = 50) -> list[dict]:
    try:
        return _buscar(palavra, pagina, limite, CAMPOS_OFERTA + CAMPOS_OPCIONAIS)
    except ErroShopee as e:
        if "periodEndTime" not in str(e):
            raise
        return _buscar(palavra, pagina, limite, CAMPOS_OFERTA)


def _args(**kw) -> str:
    """Argumentos GraphQL escritos direto na consulta (a API de afiliados lida mal com `variables`)."""
    partes = []
    for k, v in kw.items():
        if v is None:
            continue
        partes.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    return ", ".join(partes)


def _buscar(palavra: str, pagina: int, limite: int, campos: str, sort: int | None = ORDENAR_MAIS_VENDIDOS,
            shop_id: int | None = None) -> list[dict]:
    args = _args(keyword=palavra or None, shopId=shop_id, sortType=sort, page=pagina, limit=limite)
    query = f"{{ productOfferV2({args}) {{ nodes {{ {' '.join(campos.split())} }} pageInfo {{ page limit hasNextPage }} }} }}"
    dados = _chamar(query)
    return [normalizar(n) for n in dados["productOfferV2"]["nodes"]]


def link_curto(url: str, *etiquetas: str) -> str:
    """Gera o link curto. As etiquetas viram subIds (até 5) para medir canal, formato e post."""
    subs = [_limpo(x) for x in (config.SHOPEE_SUB_ID, *etiquetas) if _limpo(x)][:5]
    query = (f"mutation {{ generateShortLink(input: {{originUrl: {json.dumps(url)}, "
             f"subIds: {json.dumps(subs)}}}) {{ shortLink }} }}")
    dados = _chamar(query)
    return dados["generateShortLink"]["shortLink"]


def _limpo(texto: str) -> str:
    return "".join(c for c in str(texto) if c.isalnum())[:50]


def _f(valor, padrao=0.0) -> float:
    try:
        return float(valor)
    except (TypeError, ValueError):
        return padrao


def normalizar(n: dict) -> dict:
    """Converte o nó da API para o formato interno do robô."""
    preco = _f(n.get("priceMin") or n.get("price"))
    desconto = _f(n.get("priceDiscountRate"))
    if 0 < desconto < 1:  # caso a API devolva fração em vez de %
        desconto *= 100
    preco_antigo = round(preco / (1 - desconto / 100), 2) if 0 < desconto < 100 else preco
    return {
        "loja": "shopee",
        "id": f"shopee:{n.get('itemId')}",
        "nome": (n.get("productName") or "").strip(),
        "preco": preco,
        "preco_antigo": preco_antigo,
        "desconto": desconto,
        "imagem": n.get("imageUrl") or "",
        "link": n.get("offerLink") or n.get("productLink") or "",
        "link_produto": n.get("productLink") or "",
        "nota": _f(n.get("ratingStar")),
        "vendas": _f(n.get("sales")),
        "comissao": _f(n.get("commissionRate")),
        "fim": int(_f(n.get("periodEndTime"))),
    }


def diagnostico() -> list[tuple[str, str]]:
    """Testa a API por partes para achar o que a Shopee rejeita. Retorna (teste, resultado)."""
    testes = [
        ("mínimo (sem filtros)", "{ productOfferV2(limit: 3) { nodes { itemId productName } } }"),
        ("com palavra-chave", '{ productOfferV2(keyword: "garrafa", limit: 3) { nodes { itemId productName } } }'),
        ("com ordenação", '{ productOfferV2(keyword: "garrafa", sortType: 2, limit: 3) { nodes { itemId } } }'),
        ("com página", '{ productOfferV2(keyword: "garrafa", page: 2, limit: 3) { nodes { itemId } } }'),
        ("limite 50", '{ productOfferV2(keyword: "garrafa", limit: 50) { nodes { itemId } } }'),
        ("campos do robô", "{ productOfferV2(keyword: \"garrafa\", limit: 3) { nodes { "
         + " ".join(CAMPOS_OFERTA.split()) + " } } }"),
        ("campo periodEndTime", '{ productOfferV2(keyword: "garrafa", limit: 3) { nodes { itemId periodEndTime } } }'),
        ("campos de loja", '{ productOfferV2(keyword: "garrafa", limit: 3) { nodes { itemId shopId shopType } } }'),
        ("link curto", 'mutation { generateShortLink(input: {originUrl: "https://shopee.com.br", subIds: ["teste"]}) '
         "{ shortLink } }"),
    ]
    resultado = []
    for nome, q in testes:
        try:
            d = _chamar(q)
            resultado.append((nome, "OK " + json.dumps(d, ensure_ascii=False)[:160]))
        except Exception as e:  # noqa: BLE001
            resultado.append((nome, "FALHOU " + str(e)[:200]))
    return resultado
