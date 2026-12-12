"""Fila manual de produtos (Amazon e outros), lida de uma planilha publicada como CSV.

Planilha (Google Sheets → Arquivo → Compartilhar → Publicar na Web → CSV). Colunas (1ª linha):
  loja | link | nome | preco_de | preco_por | imagem | cupom | conferido_em | ativo
- link: o link de afiliado (Amazon: da barra SiteStripe, com a tag ...-20).
- preco_de / preco_por: como na página (ex.: 129,90). preco_de pode ficar vazio.
- imagem: endereço da imagem do produto (botão direito na foto → copiar endereço da imagem).
- conferido_em: data em que o preço foi conferido (AAAA-MM-DD ou DD/MM/AAAA). Só posta se for HOJE
  (regra da Amazon: não mostrar preço desatualizado).
- ativo: vazio/"sim" = pode postar; "não" = ignora.
Cada linha é postada uma vez (o histórico do robô evita repetir).
"""
import csv
import hashlib
import io
import re
from datetime import datetime
from zoneinfo import ZoneInfo

import requests
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from . import config


def _preco(texto: str) -> float:
    t = (texto or "").replace("R$", "").replace(" ", "").strip()
    if "," in t:  # formato brasileiro: 1.299,90
        t = t.replace(".", "").replace(",", ".")
    try:
        return float(t)
    except ValueError:
        return 0.0


def _data(texto: str) -> str:
    t = (texto or "").strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y"):
        try:
            return datetime.strptime(t, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return ""


def com_tag_amazon(link: str, tag: str | None = None) -> str:
    """Põe a tag de Associado num link amazon.com.br (troca a de outra pessoa e tira rastros da busca).
    Links curtos (link.amazon, amzn.to) e de outras lojas voltam iguais."""
    tag = config.AMAZON_TAG if tag is None else tag
    partes = urlsplit(link or "")
    if not tag or not partes.netloc.lower().endswith("amazon.com.br"):
        return link
    m = re.search(r"/(?:dp|gp/product)/([A-Z0-9]{10})", partes.path)
    if m:  # link limpo: https://www.amazon.com.br/dp/ASIN?tag=...
        return f"https://www.amazon.com.br/dp/{m.group(1)}?tag={tag}"
    q = [(k, v) for k, v in parse_qsl(partes.query) if k != "tag"] + [("tag", tag)]
    return urlunsplit((partes.scheme or "https", partes.netloc, partes.path, urlencode(q), ""))


def com_codigos_magalu(link: str, parceiro: str | None = None, divulgador: str | None = None) -> str:
    """Põe partner_id e promoter_id (os seus) num link magazineluiza.com.br, como o Gerador de link do painel faz.
    Troca códigos de outra pessoa. Links de outras lojas, ou sem códigos configurados, voltam iguais."""
    parceiro = config.MAGALU_PARTNER_ID if parceiro is None else parceiro
    divulgador = config.MAGALU_PROMOTER_ID if divulgador is None else divulgador
    partes = urlsplit(link or "")
    if not (parceiro and divulgador) or not partes.netloc.lower().endswith("magazineluiza.com.br"):
        return link
    fora = {"partner_id", "promoter_id", "utm_campaign", "utm_source", "utm_medium", "seller_id"}
    q = [(k, v) for k, v in parse_qsl(partes.query) if k not in fora]
    seller = dict(parse_qsl(partes.query)).get("seller_id", "magazineluiza")
    q += [("seller_id", seller), ("partner_id", parceiro), ("promoter_id", divulgador),
          ("utm_campaign", "divulgacao_influencer"), ("utm_source", "whatsapp"), ("utm_medium", "grupo")]
    return urlunsplit(("https", "www.magazineluiza.com.br", partes.path, urlencode(q), ""))


def ler(texto_csv: str | None = None, motivos: list | None = None) -> list[dict]:
    """Lê a fila. Se `motivos` for uma lista, recebe (nome, motivo) de cada linha ignorada."""
    if texto_csv is None:
        if not config.FILA_CSV_URL:
            return []
        resp = requests.get(config.FILA_CSV_URL, timeout=30)
        resp.raise_for_status()
        resp.encoding = "utf-8"
        texto_csv = resp.text
    hoje = datetime.now(ZoneInfo(config.FUSO)).strftime("%Y-%m-%d")
    itens = []
    def pula(l, motivo):
        if motivos is not None:
            motivos.append((l.get("nome") or l.get("link") or "(linha vazia)", motivo))

    for l in csv.DictReader(io.StringIO(texto_csv)):
        l = {(k or "").strip().lower(): (v or "").strip() for k, v in l.items()}
        if not any(l.values()):
            continue
        if l.get("ativo", "").lower() in ("não", "nao", "n", "0"):
            pula(l, "ativo = não"); continue
        loja = (l.get("loja") or "manual").lower()
        original = l.get("link", "")
        if loja == "amazon" or "amazon.com.br" in l.get("link", ""):
            l["link"] = com_tag_amazon(l.get("link", ""))
        if loja == "magalu" or "magazineluiza.com.br" in l.get("link", ""):
            l["link"] = com_codigos_magalu(l.get("link", ""))
        from . import lomadee  # link normal de loja da Lomadee → link do canal do WhatsApp
        marca = lomadee.marca_do_link(original)
        if marca or "shein.com" in original or loja in ("shein", "mobly", "dyson"):
            novo = lomadee.link_de_produto(original)
            if not novo:
                nome_marca = f" ({marca['nome']})" if marca else ""
                pula(l, f"não consegui gerar o link de afiliado na Lomadee{nome_marca}: a marca te aprovou? "
                        "(sem comissão, não posto)"); continue
            l["link"] = novo
        sem_preco = loja == "amazon" and config.AMAZON_MODO == "seguro"
        if sem_preco:  # Amazon no modo seguro: só nome + link (sem preço, sem imagem, sem data)
            if not l.get("link") or not l.get("nome"):
                pula(l, "falta link ou nome"); continue
            itens.append({"loja": loja, "id": "fila:" + hashlib.sha1(l["link"].encode()).hexdigest()[:16],
                          "nome": l["nome"], "preco": 0, "preco_antigo": 0, "desconto": 0, "imagem": "",
                          "link": l["link"], "link_produto": "", "nota": 0, "vendas": 0, "comissao": 0,
                          "fim": 0, "cupom": l.get("cupom", ""), "manual": True, "sem_preco": True})
            continue
        if not l.get("link") or not l.get("nome") or not l.get("imagem"):
            pula(l, "falta link, nome ou imagem"); continue
        data = _data(l.get("conferido_em", ""))
        if data != hoje:
            pula(l, f"conferido_em {'vazio' if not data else data} (precisa ser hoje, {hoje})"); continue
        por, de = _preco(l.get("preco_por")), _preco(l.get("preco_de"))
        if por <= 0:
            pula(l, "preco_por vazio ou inválido"); continue
        if config.PRECO_MAXIMO and por > config.PRECO_MAXIMO:
            pula(l, f"preço acima do teto de R$ {config.PRECO_MAXIMO:.0f} (PRECO_MAXIMO)"); continue
        de = de if de > por else por
        itens.append({
            "loja": loja,
            "id": "fila:" + hashlib.sha1((original if "lmdee" in l["link"] else l["link"]).encode()).hexdigest()[:16],
            "nome": l["nome"], "preco": por, "preco_antigo": de,
            "desconto": round((1 - por / de) * 100) if de > por else 0,
            "imagem": l["imagem"], "link": l["link"], "link_produto": "",
            "nota": 0, "vendas": 0, "comissao": 0, "fim": 0, "cupom": l.get("cupom", ""),
            "manual": True,
        })
    return itens
