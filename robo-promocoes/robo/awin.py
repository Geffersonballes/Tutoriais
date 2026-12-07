"""Ofertas das lojas da Awin (SHEIN BR, C&A, Renner, Nike, KaBuM...) pelo feed OFICIAL de produtos.

Como ligar (receita no MANUAL-DE-REPLICACAO.md):
1. Conta de publisher na Awin + entrar nos programas das lojas (cada loja aprova).
2. Awin → Ferramentas → Create-a-Feed: escolha as lojas aprovadas, formato CSV, compressão gzip,
   e marque as colunas abaixo. Copie o "link de download" (tem uma chave: vai SÓ no .env da VPS).
3. .env: AWIN_FEED_URL=<link>  (e, se quiser, AWIN_PROPORCAO, AWIN_DESCONTO_MINIMO).

O feed já traz o link com comissão (aw_deep_link), então não precisa de outra API para gerar o link.
O arquivo é baixado de AWIN_FEED_HORAS em AWIN_FEED_HORAS horas e guardado em dados/awin_feed.csv.gz.
"""
import csv
import gzip
import io
import os
import time

import requests

from . import config

COLUNAS = ("aw_product_id", "merchant_id", "product_name", "aw_deep_link", "merchant_name", "search_price", "rrp_price",
           "product_price_old", "store_price", "merchant_image_url", "aw_image_url", "in_stock", "stock_status")
ARQUIVO = os.path.join(os.path.dirname(config.BANCO) or ".", "awin_feed.csv.gz")


def _num(t) -> float:
    t = (t or "").replace("R$", "").replace(" ", "").strip()
    if "," in t and "." in t:
        t = t.replace(".", "").replace(",", ".")
    elif "," in t:
        t = t.replace(",", ".")
    try:
        return float(t)
    except ValueError:
        return 0.0


def _baixar() -> bytes | None:
    """Baixa o feed se o arquivo guardado for velho. Devolve os bytes (gzip ou CSV puro)."""
    velho = not os.path.exists(ARQUIVO) or time.time() - os.path.getmtime(ARQUIVO) > config.AWIN_FEED_HORAS * 3600
    if velho and config.AWIN_FEED_URL:
        try:
            r = requests.get(config.AWIN_FEED_URL, timeout=120)
            r.raise_for_status()
            tmp = ARQUIVO + ".tmp"
            with open(tmp, "wb") as f:
                f.write(r.content)
            os.replace(tmp, ARQUIVO)
        except requests.RequestException as e:
            print(f"[awin] não consegui baixar o feed ({type(e).__name__}); uso o último guardado, se houver")
    if not os.path.exists(ARQUIVO):
        return None
    with open(ARQUIVO, "rb") as f:
        return f.read()


def _texto(dados: bytes) -> str:
    if dados[:2] == b"\x1f\x8b":
        dados = gzip.decompress(dados)
    return dados.decode("utf-8-sig", errors="replace")


def converter(l: dict) -> dict | None:
    """Uma linha do feed → oferta no mesmo formato da Shopee. None se faltar o essencial."""
    nome, link = (l.get("product_name") or "").strip(), (l.get("aw_deep_link") or "").strip()
    imagem = (l.get("merchant_image_url") or l.get("aw_image_url") or "").strip()
    por = _num(l.get("search_price") or l.get("store_price"))
    de = max(_num(l.get("rrp_price")), _num(l.get("product_price_old")))
    if not (nome and link and imagem and por > 0):
        return None
    estoque = (l.get("in_stock") or l.get("stock_status") or "1").strip().lower()
    if estoque in ("0", "no", "false", "out of stock", "fora de estoque"):
        return None
    de = de if de > por else por
    loja = (l.get("merchant_id") or "0").strip()
    return {"id": f"awin:{loja}:" + (l.get("aw_product_id") or link)[:60], "loja_id": loja,
            "loja": (l.get("merchant_name") or "awin").strip(),
            "nome": nome, "preco": por, "preco_antigo": de,
            "desconto": round((1 - por / de) * 100) if de > por else 0,
            "imagem": imagem, "link": link, "link_produto": "", "nota": 0, "vendas": 0, "comissao": 0,
            "fim": 0, "cupom": "", "manual": True}


def ofertas(texto_csv: str | None = None) -> list[dict]:
    """Ofertas do feed que passam no filtro (desconto real mínimo e máximo), mais relevantes primeiro."""
    if texto_csv is None:
        dados = _baixar()
        if not dados:
            return []
        texto_csv = _texto(dados)
    saida = []
    for l in csv.DictReader(io.StringIO(texto_csv)):
        o = converter({(k or "").strip().lower(): v for k, v in l.items()})
        if o and config.AWIN_DESCONTO_MINIMO <= o["desconto"] <= config.DESCONTO_MAXIMO:
            saida.append(o)
    # Mesma ideia da regra 40: economia em reais primeiro (sem vendas no feed).
    saida.sort(key=lambda o: o["preco_antigo"] - o["preco"], reverse=True)
    return saida
