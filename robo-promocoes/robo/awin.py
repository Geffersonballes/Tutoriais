"""Ofertas das lojas da Awin (SHEIN BR, C&A, Renner, Nike, KaBuM...) pelo feed OFICIAL de produtos.

Como ligar (receita no MANUAL-DE-REPLICACAO.md):
1. Conta de publisher na Awin + entrar nos programas das lojas (cada loja aprova).
2. Awin → Ferramentas → Create-a-Feed: escolha as lojas aprovadas, formato CSV, compressão gzip,
   e marque as colunas abaixo. Copie o "link de download" (tem uma chave: vai SÓ no .env da VPS).
3. .env: AWIN_FEED_URL=<link>  (e, se quiser, AWIN_PROPORCAO, AWIN_DESCONTO_MINIMO).

O feed já traz o link com comissão (aw_deep_link), então não precisa de outra API para gerar o link.
Regra 41 (dono, 08/12/2026): nenhuma loja posta sem o dono liberar (`./robo.sh redes liberar <loja>`); lojas
novas no feed aparecem no relatório diário como "esperando decisão".
O arquivo é baixado de AWIN_FEED_HORAS em AWIN_FEED_HORAS horas e guardado em dados/awin_feed.csv.gz.
"""
import csv
import gzip
import io
import json
import os
import re
from collections import Counter
import time

import requests

from . import config

COLUNAS = ("aw_product_id", "merchant_id", "product_name", "aw_deep_link", "merchant_name", "search_price", "rrp_price",
           "product_price_old", "store_price", "merchant_image_url", "aw_image_url", "in_stock", "stock_status")
ARQUIVO = os.path.join(os.path.dirname(config.BANCO) or ".", "awin_feed.csv.gz")


def _num(t) -> float:
    t = re.sub(r"[^0-9.,]", "", t or "")  # "344.07 BRL", "R$ 1.299,90"
    if "," in t and "." in t:  # o separador que vem por último é o dos centavos
        t = t.replace(".", "").replace(",", ".") if t.rfind(",") > t.rfind(".") else t.replace(",", "")
    elif "," in t:
        t = t.replace(",", ".")
    try:
        return float(t)
    except ValueError:
        return 0.0


def _links() -> list[str]:
    """AWIN_FEED_URL aceita vários links separados por espaço (um por formato de feed: Awin e Google).
    Os links da Awin têm vírgulas por dentro (lista de feeds e de colunas), então a vírgula só separa
    quando vem logo antes de outro "http"."""
    return [u.rstrip(",") for u in re.split(r"\s+|,(?=https?://)", config.AWIN_FEED_URL) if u.startswith("http")]


def _baixar() -> list[bytes]:
    """Baixa cada feed se o arquivo guardado for velho. Devolve os bytes de cada um (gzip ou CSV puro)."""
    saida = []
    for i, url in enumerate(_links()):
        arq = ARQUIVO if i == 0 else ARQUIVO.replace(".csv.gz", f"_{i + 1}.csv.gz")
        if not os.path.exists(arq) or time.time() - os.path.getmtime(arq) > config.AWIN_FEED_HORAS * 3600:
            try:
                r = requests.get(url, timeout=120)
                r.raise_for_status()
                with open(arq + ".tmp", "wb") as f:
                    f.write(r.content)
                os.replace(arq + ".tmp", arq)
            except requests.RequestException as e:
                print(f"[awin] não consegui baixar o feed {i + 1} ({type(e).__name__}); uso o último guardado, se houver")
        if os.path.exists(arq):
            with open(arq, "rb") as f:
                saida.append(f.read())
    return saida


def _texto(dados: bytes) -> str:
    if dados[:2] == b"\x1f\x8b":
        dados = gzip.decompress(dados)
    return dados.decode("utf-8-sig", errors="replace")


# Pedaços de endereço das fotos "sem imagem" que as lojas põem no lugar da foto do produto.
_SEM_FOTO = ("noimage", "no-image", "no_image", "no+image", "semimagem", "sem-imagem", "sem_imagem", "sem-foto",
             "semfoto", "placeholder", "image-not-found", "imagenotfound", "notfound", "not-found", "indisponivel",
             "default-image", "default_image", "imagem-padrao", "nophoto", "no-photo", "no_photo")
IMAGEM_REPETIDA = 5  # a mesma foto em 5 ou mais produtos da loja = foto genérica


def imagem_generica(url: str) -> bool:
    return any(x in url.lower().replace("%20", "") for x in _SEM_FOTO)


def converter(l: dict) -> dict | None:
    """Uma linha do feed → oferta no mesmo formato da Shopee. None se faltar o essencial.
    Aceita o formato Awin (product_name, search_price, rrp_price...) e o formato Google (title, price, sale_price...)."""
    if (l.get("adult") or "").strip().lower() in ("yes", "true", "1", "sim"):
        return None
    nome = (l.get("product_name") or l.get("title") or "").strip()
    link = (l.get("aw_deep_link") or "").strip()
    # Todas as fotos que a linha traz: se a da loja for a genérica "sem imagem", usa a próxima.
    imagens = [u for u in dict.fromkeys((l.get(c) or "").strip() for c in
               ("merchant_image_url", "aw_image_url", "large_image", "image_link", "additional_image_link",
                "alternate_image", "merchant_thumb_url", "aw_thumb_url")) if u.startswith("http")]
    imagem = next((u for u in imagens if not imagem_generica(u)), imagens[0] if imagens else "")
    if l.get("sale_price"):  # formato Google: price = preço cheio, sale_price = promoção
        por, de = _num(l.get("sale_price")), _num(l.get("price"))
    else:
        por = _num(l.get("search_price") or l.get("store_price") or l.get("price"))
        de = max(_num(l.get("rrp_price")), _num(l.get("product_price_old")))
    if not (nome and link and imagem and por > 0):
        return None
    estoque = (l.get("in_stock") or l.get("stock_status") or l.get("availability") or "1").strip().lower()
    if estoque in ("0", "no", "false", "out of stock", "out_of_stock", "fora de estoque", "discontinued"):
        return None
    de = de if de > por else por
    loja = (l.get("merchant_id") or l.get("advertiser_id") or "0").strip()
    return {"id": f"awin:{loja}:" + (l.get("aw_product_id") or l.get("id") or link)[:60], "loja_id": loja,
            "loja": (l.get("merchant_name") or l.get("advertiser_name") or "awin").strip(),
            "nome": nome, "preco": por, "preco_antigo": de,
            "desconto": round((1 - por / de) * 100) if de > por else 0,
            "imagem": imagem, "imagens": imagens, "link": link, "link_produto": "", "nota": 0, "vendas": 0, "comissao": 0,
            "fim": 0, "cupom": "", "manual": True}


ARQ_LOJAS = os.path.join(os.path.dirname(config.BANCO) or ".", "awin_lojas.json")


def lojas_decididas() -> dict:
    """{"liberadas": [nomes], "bloqueadas": [nomes], "vistas": {nome: 1ª vez}} (regra 41: só posta loja liberada)."""
    try:
        with open(ARQ_LOJAS) as f:
            d = json.load(f)
    except (OSError, ValueError):
        d = {}
    return {"liberadas": d.get("liberadas", []), "bloqueadas": d.get("bloqueadas", []), "vistas": d.get("vistas", {}),
            "aprovadas_awin": d.get("aprovadas_awin", []), "contagem": d.get("contagem", {})}


def _gravar_lojas(d: dict) -> None:
    tmp = ARQ_LOJAS + ".tmp"
    with open(tmp, "w") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    os.replace(tmp, ARQ_LOJAS)


def decidir(nomes: list[str], liberar: bool) -> list[str]:
    """Libera ou bloqueia lojas pelo nome (ou parte dele, entre as já vistas no feed). Devolve os nomes afetados."""
    d = lojas_decididas()
    feitas = []
    for n in nomes:
        alvos = [v for v in d["vistas"] if n.lower() in v.lower()] or [n]
        for a in alvos:
            for lista in ("liberadas", "bloqueadas"):
                if a in d[lista]:
                    d[lista].remove(a)
            d["liberadas" if liberar else "bloqueadas"].append(a)
            feitas.append(a)
    _gravar_lojas(d)
    return feitas


def _na_lista(loja: str, lista: list[str]) -> bool:
    """'Carraro' liberada vale para 'Carraro BR' (o dono digita só parte do nome)."""
    return any(n.lower() in loja.lower() for n in lista if n)


def situacao(loja: str) -> str:
    d = lojas_decididas()
    if _na_lista(loja, d["bloqueadas"]):  # bloqueio vence
        return "bloqueada"
    return "liberada" if _na_lista(loja, d["liberadas"]) else "pendente"


def lojas_pendentes() -> list[str]:
    """Lojas que já aparecem no feed e o dono ainda não liberou nem bloqueou."""
    return sorted(n for n in lojas_decididas()["vistas"] if situacao(n) == "pendente")


def _teto_de_preco(loja: str) -> float:
    """Preço máximo da loja (AWIN_PRECO_MAXIMO_LOJA="Loja do Mecanico=10000,..."); 0 = sem teto."""
    for item in config.AWIN_PRECO_MAXIMO_LOJA.split(","):
        nome, _, valor = item.partition("=")
        if nome.strip() and valor.strip() and nome.strip().lower() in loja.lower():
            return _num(valor)
    return 0


def ofertas(texto_csv: str | None = None) -> list[dict]:
    """Ofertas do feed que passam no filtro (desconto real mínimo e máximo), mais relevantes primeiro."""
    textos = [texto_csv] if texto_csv is not None else [_texto(x) for x in _baixar()]
    saida, d, vistas_novas = [], lojas_decididas(), False
    contagem: dict[str, list[int]] = {}  # loja -> [produtos em estoque, com desconto na faixa]
    linhas = (l for t in textos for l in csv.DictReader(io.StringIO(t)))
    todas = [o for l in linhas if (o := converter({(k or "").strip().lower(): v for k, v in l.items()}))]
    # A mesma foto em muitos produtos da loja é a foto "sem imagem" da loja, não a do produto.
    repetidas = Counter((o["loja"], u) for o in todas for u in o["imagens"])
    for o in todas:
        o["imagem"] = next((u for u in o["imagens"] if repetidas[(o["loja"], u)] < IMAGEM_REPETIDA
                            and not imagem_generica(u)), o["imagem"])
    for o in todas:
        c = contagem.setdefault(o["loja"], [0, 0])
        c[0] += 1
        teto = min([t for t in (_teto_de_preco(o["loja"]), config.PRECO_MAXIMO) if t] or [0])
        na_faixa = (config.AWIN_DESCONTO_MINIMO <= o["desconto"] <= config.DESCONTO_MAXIMO
                    and not (teto and o["preco"] > teto)
                    and repetidas[(o["loja"], o["imagem"])] < IMAGEM_REPETIDA
                    and not imagem_generica(o["imagem"]))
        c[1] += na_faixa
        if o["loja"] not in d["vistas"]:  # loja nova no feed: fica esperando o dono (regra 41)
            d["vistas"][o["loja"]] = time.strftime("%Y-%m-%d")
            vistas_novas = True
        if situacao(o["loja"]) == "liberada" and na_faixa:
            saida.append(o)
    if texto_csv is None and contagem:  # guarda o retrato do feed para o ./robo.sh redes
        d["contagem"] = contagem
        vistas_novas = True
    if vistas_novas:
        _gravar_lojas(d)
    # Mesma ideia da regra 40: economia em reais primeiro (sem vendas no feed).
    saida.sort(key=lambda o: o["preco_antigo"] - o["preco"], reverse=True)
    return saida


def checar_aprovacoes() -> list[str]:
    """Pergunta à API oficial da Awin quais lojas aprovaram a conta (relationship=joined) e devolve as NOVAS
    desde a última checagem. Precisa de AWIN_API_TOKEN (página API Credentials da Awin) e AWIN_PUBLISHER_ID."""
    if not (config.AWIN_API_TOKEN and config.AWIN_PUBLISHER_ID):
        return []
    try:
        r = requests.get(f"https://api.awin.com/publishers/{config.AWIN_PUBLISHER_ID}/programmes",
                         params={"relationship": "joined", "countryCode": "BR"}, timeout=40,
                         headers={"Authorization": f"Bearer {config.AWIN_API_TOKEN}"})
        r.raise_for_status()
        progs = r.json()
    except (requests.RequestException, ValueError) as e:
        print(f"[awin] não consegui checar as aprovações ({type(e).__name__})")
        return []
    nomes = sorted({(p.get("name") or "").strip() for p in progs if p.get("name")})
    d = lojas_decididas()
    conhecidas = set(d.get("aprovadas_awin", []))
    novas = [n for n in nomes if n not in conhecidas]
    d["aprovadas_awin"] = nomes
    _gravar_lojas(d)
    return novas if conhecidas else []  # 1ª checagem: só registra, não avisa tudo de uma vez
