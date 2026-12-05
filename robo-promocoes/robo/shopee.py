"""Cliente da Shopee Affiliate Open API (GraphQL).

Assinatura (conferida no código de clientes da API):
    Signature = sha256(AppId + Timestamp + CorpoJSON + Secret) em hex
    Authorization: SHA256 Credential=<AppId>, Timestamp=<ts>, Signature=<sig>
O corpo assinado precisa ser exatamente o texto enviado no POST.
"""
import hashlib
import json
import re
import threading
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


# Ritmo das chamadas (05/12): a API tem limite por hora. Os posts (thread principal) esperam no máximo ~1 s;
# a mineração (segundo plano) só chama a cada SHOPEE_INTERVALO_MINERACAO s, para nunca tomar a cota dos posts.
_TRAVA = threading.Lock()
_ULTIMA = [0.0]          # última chamada de qualquer um
_PRINCIPAL_QUER = threading.Event()  # os posts têm prioridade: a mineração espera enquanto ele estiver ligado


def _no_ritmo() -> None:
    if threading.current_thread() is threading.main_thread():
        _PRINCIPAL_QUER.set()  # posts: passam na frente; só respeitam 1 s desde a última chamada
        try:
            while True:
                with _TRAVA:
                    falta = _ULTIMA[0] + 1.0 - time.time()
                    if falta <= 0:
                        _ULTIMA[0] = time.time()
                        return
                time.sleep(falta)
        finally:
            _PRINCIPAL_QUER.clear()
    while True:  # mineração: no ritmo lento e nunca na frente dos posts
        with _TRAVA:
            falta = _ULTIMA[0] + config.SHOPEE_INTERVALO_MINERACAO - time.time()
            if falta <= 0 and not _PRINCIPAL_QUER.is_set():
                _ULTIMA[0] = time.time()
                return
        time.sleep(max(min(falta, 1.0), 0.2))


def _chamar(query: str, variaveis: dict | None = None) -> dict:
    if not config.SHOPEE_APP_ID or not config.SHOPEE_SECRET:
        raise ErroShopee("Defina SHOPEE_APP_ID e SHOPEE_SECRET no .env")
    _no_ritmo()
    corpo = {"query": query}
    if variaveis:
        corpo["variables"] = variaveis
    texto = json.dumps(corpo, separators=(",", ":"), ensure_ascii=False)
    ts = str(int(time.time()))
    assinatura = hashlib.sha256(
        (config.SHOPEE_APP_ID + ts + texto + config.SHOPEE_SECRET).encode("utf-8")
    ).hexdigest()
    try:
        resp = _post(texto, ts, assinatura)
    except requests.RequestException as e:  # 429 (limite), 5xx, timeout: vira ErroShopee para o plano B tratar
        raise ErroShopee(f"HTTP: {str(e)[:120]}") from e
    try:
        dados = resp.json()
    except ValueError as e:
        raise ErroShopee(f"resposta inválida (HTTP {resp.status_code})") from e
    if dados.get("errors"):
        raise ErroShopee(json.dumps(dados["errors"], ensure_ascii=False))
    return dados["data"]


def _post(texto: str, ts: str, assinatura: str):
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
    return resp


# Campos que tentamos pedir; só os aceitos pela API do país entram na consulta (descoberta automática).
CAMPOS_CANDIDATOS = ["itemId", "productName", "price", "priceMin", "priceMax", "priceDiscountRate", "imageUrl",
                     "productLink", "offerLink", "ratingStar", "sales", "commissionRate", "commission", "shopName",
                     "shopId", "shopType", "periodStartTime", "periodEndTime", "productCatIds"]
ORDENS_CANDIDATAS = [ORDENAR_MAIS_VENDIDOS, 1, 3, 4, 5, None]
LIMITES_CANDIDATOS = [50, 40, 30, 20, 10]
_DESCOBERTO: dict = {}


def _aceita(consulta: str) -> bool:
    for tentativa in range(2):  # o erro 10000 às vezes é passageiro: tenta de novo antes de recusar
        try:
            _chamar(consulta)
            return True
        except ErroShopee:
            time.sleep(1.5)
    return False


# Conjunto já confirmado na API do Brasil (diagnóstico de 01/12/2026). Testado inteiro numa chamada só.
CAMPOS_CONHECIDOS = ["itemId", "productName", "priceMin", "priceMax", "priceDiscountRate", "imageUrl", "offerLink",
                     "sales", "shopName", "shopType", "periodStartTime", "periodEndTime"]
ESSENCIAIS = ("priceDiscountRate", "sales", "priceMin", "imageUrl", "offerLink")


def descobrir(forcar: bool = False) -> dict:
    """Descobre (1x por execução) os campos, a ordenação e o limite que a API aceita.
    Primeiro tenta o conjunto já conhecido numa chamada só (o erro 10000 passageiro fazia campos bons serem recusados)."""
    if _DESCOBERTO and not forcar:
        return _DESCOBERTO
    for _ in range(3):
        if _aceita(f'{{ productOfferV2(keyword: "garrafa", sortType: {ORDENAR_MAIS_VENDIDOS}, limit: 40) '
                   f'{{ nodes {{ {" ".join(CAMPOS_CONHECIDOS)} }} }} }}'):
            _DESCOBERTO.update({"campos": list(CAMPOS_CONHECIDOS), "ordem": ORDENAR_MAIS_VENDIDOS, "limite": 40})
            return _DESCOBERTO
    base = 'productOfferV2(keyword: "garrafa", limit: 1)'
    campos = [c for c in CAMPOS_CANDIDATOS if c == "itemId" or _aceita(f"{{ {base} {{ nodes {{ itemId {c} }} }} }}")]
    ordem = next((o for o in ORDENS_CANDIDATAS if o is None
                  or _aceita(f'{{ productOfferV2(keyword: "garrafa", sortType: {o}, limit: 1) {{ nodes {{ itemId }} }} }}')), None)
    limite = next((n for n in LIMITES_CANDIDATOS
                   if _aceita(f'{{ productOfferV2(keyword: "garrafa", limit: {n}) {{ nodes {{ itemId }} }} }}')), 10)
    for c in ESSENCIAIS:  # nunca descarta um campo essencial por falha passageira
        if c not in campos and c in CAMPOS_CONHECIDOS:
            campos.append(c)
    _DESCOBERTO.update({"campos": campos, "ordem": ordem, "limite": limite})
    return _DESCOBERTO


def buscar_ofertas(palavra: str, pagina: int = 1, limite: int = 50, shop_id: int | None = None,
                   rapido: bool = False) -> list[dict]:
    """Busca com plano B: se a Shopee responder 10000, tenta de novo com combinações mais simples."""
    d = descobrir()
    campos = " ".join(d["campos"])
    lim = min(limite, d["limite"])
    # Sem ordenação a API devolveu ofertas sem desconto/vendas ("20 ofertas, 0 passam"): o plano B mantém a ordenação.
    tentativas = [(pagina, lim, d["ordem"]), (pagina, lim, d["ordem"]), (1, lim, d["ordem"]),
                  (1, 20, d["ordem"]), (1, 10, d["ordem"])]
    if rapido:  # mineração: 2 tentativas só (são centenas de palavras; o plano B inteiro levaria horas)
        tentativas = tentativas[:2]
    ultimo = None
    for pg, li, ordem in tentativas:
        try:
            return _buscar(palavra, pg, li, campos, sort=ordem, shop_id=shop_id)
        except ErroShopee as e:
            ultimo = e
            time.sleep(2)
    raise ultimo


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


def achar_lojas(nome: str, limite: int = 10) -> list[dict]:
    """Lojas pelo nome (shopOfferV2). Devolve [{id, nome, tipo}] — tipo 1 costuma ser loja oficial (Mall)."""
    for campos in ("shopId shopName shopType", "shopId shopName"):
        try:
            dados = _chamar(f"{{ shopOfferV2({_args(keyword=nome, page=1, limit=limite)}) "
                            f"{{ nodes {{ {campos} }} }} }}")
            return [{"id": int(n["shopId"]), "nome": n.get("shopName") or "", "tipo": n.get("shopType") or []}
                    for n in dados["shopOfferV2"]["nodes"] if n.get("shopId")]
        except (ErroShopee, KeyError, TypeError, ValueError):
            continue
    return []


def loja_do_link(link: str) -> int | None:
    """shopId a partir de um link de produto (…-i.<shopId>.<itemId> ou /product/<shopId>/<itemId>; resolve link curto)."""
    url = link.strip()
    if "s.shopee" in url or "shope.ee" in url:
        try:
            url = requests.get(url, allow_redirects=True, timeout=15).url
        except requests.RequestException:
            return None
    m = re.search(r"i\.(\d+)\.(\d+)", url) or re.search(r"/product/(\d+)/(\d+)", url)
    return int(m.group(1)) if m else None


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
        "loja_nome": n.get("shopName") or "",
        "loja_tipo": n.get("shopType") or [],  # lista de códigos de tipo de loja (ex.: loja oficial/Mall)
    }


def diagnostico() -> list[tuple[str, str]]:
    """Mostra o que a API aceita: cada campo, a ordenação, o limite, o link curto e uma busca completa."""
    res = []
    d = descobrir(forcar=True)
    recusados = [c for c in CAMPOS_CANDIDATOS if c not in d["campos"]]
    res.append(("campos aceitos", ", ".join(d["campos"])))
    res.append(("campos recusados", ", ".join(recusados) or "nenhum"))
    res.append(("ordenação", str(d["ordem"]) + " (2 = mais vendidos; None = sem ordenação)"))
    res.append(("limite por página", str(d["limite"])))
    try:
        ofertas = buscar_ofertas("garrafa térmica")
        o = ofertas[0] if ofertas else {}
        res.append(("busca completa", f"OK, {len(ofertas)} ofertas; 1ª: {o.get('nome', '')[:40]} | "
                    f"R$ {o.get('preco')} | desconto {o.get('desconto')}% | nota {o.get('nota')} | vendas {o.get('vendas')}"))
    except Exception as e:  # noqa: BLE001
        res.append(("busca completa", "FALHOU " + str(e)[:200]))
    try:
        res.append(("link curto", "OK " + link_curto("https://shopee.com.br", "teste")))
    except Exception as e:  # noqa: BLE001
        res.append(("link curto", "FALHOU " + str(e)[:200]))
    return res
