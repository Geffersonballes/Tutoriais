"""Ofertas das marcas da Lomadee (SHEIN, Mobly, Dyson...) pela API OFICIAL (docs.lomadee.com.br).

Como ligar (receita no MANUAL-DE-REPLICACAO.md):
1. Conta de afiliado na Lomadee (CNPJ), canal "WhatsApp" criado em Meus canais e marcas aprovadas.
2. Painel → Credenciais de API: criar chave com products:read, brands:read e shortener:write.
   A chave vai SÓ no .env da VPS (LOMADEE_API_KEY), nunca no chat nem no Git.
3. .env: LOMADEE_MARCAS=SHEIN,Mobly,Dyson  e  LOMADEE_CANAL=<nome do canal do WhatsApp>.

O robô lê o catálogo das marcas (em segundo plano, a cada LOMADEE_HORAS) e guarda em dados/lomadee.json.
Na hora de postar, gera o link curto (lmdee.link) do canal do WhatsApp para aquele produto.
"""
import json
import os
import threading
import time

import requests

from . import config

BASE = "https://api.lomadee.com.br"
ARQUIVO = os.path.join(os.path.dirname(config.BANCO) or ".", "lomadee.json")
_trava = threading.Lock()
_rodando = threading.Event()


class ErroLomadee(Exception):
    pass


def _get(caminho: str, params: dict) -> dict:
    for tentativa in range(3):
        try:
            r = requests.get(BASE + caminho, params=params, timeout=40,
                             headers={"x-api-key": config.LOMADEE_API_KEY})
        except requests.RequestException as e:
            raise ErroLomadee(type(e).__name__)
        if r.status_code == 429:  # limite de 10/min nos produtos
            time.sleep(min(int(r.headers.get("Retry-After", "10") or 10), 70))
            continue
        if r.status_code >= 400:
            raise ErroLomadee(f"HTTP {r.status_code} em {caminho}")
        return r.json()
    raise ErroLomadee("limite de requisições")


def marcas() -> dict[str, str]:
    """{organizationId: nome} das marcas pedidas em LOMADEE_MARCAS (busca pelo nome)."""
    achadas = {}
    for nome in [m.strip() for m in config.LOMADEE_MARCAS.split(",") if m.strip()]:
        for b in _get("/affiliate/brands", {"search": nome, "limit": 20}).get("data", []):
            if nome.lower() in (b.get("name") or "").lower():
                achadas[b["id"]] = b.get("name") or nome
    return achadas


def converter(p: dict, loja: str = "") -> dict | None:
    """Produto da API → oferta no formato da Shopee (preços vêm em centavos). None se faltar o essencial."""
    if not p.get("available", True):
        return None
    opcoes = [o for o in p.get("options") or [] if o.get("available", True)] or (p.get("options") or [])
    precos = [x for o in opcoes for x in (o.get("pricing") or []) if (x.get("price") or 0) > 0]
    if not precos or not p.get("url") or not p.get("name"):
        return None
    melhor = min(precos, key=lambda x: x["price"])
    por, de = melhor["price"] / 100, max(melhor.get("listPrice") or 0, melhor["price"]) / 100
    imagens = p.get("images") or [i for o in opcoes for i in (o.get("images") or [])]
    if not imagens or not imagens[0].get("url"):
        return None
    org = p.get("organizationId", "")
    return {"id": f"lomadee:{org[:8]}:{str(p.get('id'))[:50]}", "loja_id": org, "loja": loja or "Lomadee",
            "nome": p["name"].strip(), "preco": por, "preco_antigo": de,
            "desconto": round((1 - por / de) * 100) if de > por else 0,
            "imagem": imagens[0]["url"], "link": "", "link_produto": p["url"], "nota": 0, "vendas": 0,
            "comissao": 0, "fim": 0, "cupom": "", "manual": True, "precisa_link": "lomadee"}


def _atualizar() -> None:
    """Lê o catálogo das marcas (cursor, 100 por página) e grava em dados/lomadee.json."""
    try:
        todas, lista = marcas(), []
        for org, nome in todas.items():
            cursor = None
            for _ in range(config.LOMADEE_PAGINAS):
                params = {"organizationIds": org, "isAvailable": "true", "limit": 100}
                params.update({"cursor": cursor} if cursor else {"pagination": "cursor"})
                resp = _get("/affiliate/products", params)
                lista += [o for o in (converter(p, nome) for p in resp.get("data", [])) if o]
                cursor = (resp.get("meta") or {}).get("nextCursor")
                if not cursor:
                    break
                time.sleep(6.5)  # 10 por minuto
        tmp = ARQUIVO + ".tmp"
        with open(tmp, "w") as f:
            json.dump({"quando": time.time(), "marcas": todas, "ofertas": lista}, f, ensure_ascii=False)
        os.replace(tmp, ARQUIVO)
        print(f"[lomadee] catálogo atualizado: {len(lista)} produtos de {len(todas)} marca(s)")
    except (ErroLomadee, ValueError, KeyError) as e:
        print(f"[lomadee] não consegui atualizar o catálogo ({e}); uso o último guardado")
    finally:
        _rodando.clear()


def _guardado() -> dict:
    try:
        with open(ARQUIVO) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def ofertas() -> list[dict]:
    """Ofertas guardadas com desconto real na faixa; se o catálogo estiver velho, atualiza em segundo plano."""
    dados = _guardado()
    velho = time.time() - dados.get("quando", 0) > config.LOMADEE_HORAS * 3600
    with _trava:
        if velho and config.LOMADEE_API_KEY and not _rodando.is_set():
            _rodando.set()
            threading.Thread(target=_atualizar, daemon=True, name="lomadee").start()
    boas = [o for o in dados.get("ofertas", [])
            if config.LOMADEE_DESCONTO_MINIMO <= o["desconto"] <= config.DESCONTO_MAXIMO]
    boas.sort(key=lambda o: o["preco_antigo"] - o["preco"], reverse=True)
    return boas


_ORG_CACHE: dict[str, str] = {}


def link_de_produto(url: str) -> str:
    """Converte o link de um produto de uma marca da Lomadee (ex.: SHEIN) no link do canal do WhatsApp.
    Usado pela planilha: cola-se o link normal da loja e o robô troca pelo de afiliado. Vazio se não conseguir."""
    from urllib.parse import urlsplit
    dominio = urlsplit(url).netloc.lower()
    if not config.LOMADEE_API_KEY or not dominio:
        return ""
    if not _ORG_CACHE:
        try:
            for org, nome in marcas().items():
                _ORG_CACHE[nome.lower()] = org
        except ErroLomadee:
            return ""
    org = next((o for nome, o in _ORG_CACHE.items() if nome.split()[0] in dominio), "")
    return gerar_link({"loja_id": org, "link_produto": url}) if org else ""


def gerar_link(o: dict) -> str:
    """Link curto do canal do WhatsApp (LOMADEE_CANAL) para o produto. Vazio se a Lomadee bloquear."""
    try:
        r = requests.post(BASE + "/affiliate/shortener/url", timeout=30,
                          headers={"x-api-key": config.LOMADEE_API_KEY, "Content-Type": "application/json"},
                          json={"organizationId": o["loja_id"], "type": "Custom", "url": o["link_produto"]})
        r.raise_for_status()
        canais = r.json()
    except (requests.RequestException, ValueError) as e:
        print(f"[lomadee] link não gerado ({type(e).__name__})")
        return ""
    alvo = config.LOMADEE_CANAL.lower()
    canais.sort(key=lambda c: alvo not in (c.get("name") or "").lower())  # o canal do WhatsApp primeiro
    for c in canais:
        if c.get("shortUrls"):
            if alvo and alvo not in (c.get("name") or "").lower():
                print(f"[lomadee] canal '{config.LOMADEE_CANAL}' sem link; não posto com o link de outro canal")
                return ""
            return c["shortUrls"][0]
    return ""


def diagnostico() -> None:
    """Mostra, por marca, quantos produtos e campanhas (ofertas/cupons) a API devolve, e os campos de exemplo.
    Não mostra a chave. Serve para decidir de onde tirar as ofertas de cada marca."""
    if not config.LOMADEE_API_KEY:
        print("LOMADEE_API_KEY vazio no .env"); return
    try:
        todas = marcas()
    except ErroLomadee as e:
        print(f"Erro ao buscar marcas: {e}"); return
    print(f"Marcas achadas: {todas or 'nenhuma'}")
    try:  # quais marcas (de toda a sua conta) têm catálogo de produtos na API
        geral = _get("/affiliate/products", {"limit": 100, "isAvailable": "true"}).get("data", [])
        orgs = {}
        for p in geral:
            orgs[p.get("organizationId", "?")] = orgs.get(p.get("organizationId", "?"), 0) + 1
        print(f"Catálogo geral (1ª página, sem filtro): {len(geral)} produtos de {len(orgs)} marca(s): "
              + ", ".join(f"{o[:8]}… ({n}) ex.: {next(x['name'][:35] for x in geral if x.get('organizationId') == o)}"
                          for o, n in list(orgs.items())[:8]))
        time.sleep(6.5)
    except ErroLomadee as e:
        print(f"Catálogo geral: erro {e}")
    for org, nome in todas.items():
        print(f"\n=== {nome} ({org})")
        try:
            prods = _get("/affiliate/products", {"organizationIds": org, "limit": 5}).get("data", [])
            print(f"  produtos (1ª página): {len(prods)}")
            if prods:
                o = converter(prods[0], nome)
                print(f"  exemplo: {prods[0].get('name', '')[:60]} | convertido: {bool(o)}"
                      + (f" | R$ {o['preco']} (de {o['preco_antigo']}, {o['desconto']}%)" if o else ""))
        except ErroLomadee as e:
            print(f"  produtos: erro {e}")
        try:
            resp = _get("/affiliate/campaigns", {"organizationId": org, "limit": 20, "status": "onTime"})
            camps = resp.get("data", [])
            tipos = {}
            for c in camps:
                tipos[c.get("type", "?")] = tipos.get(c.get("type", "?"), 0) + 1
            print(f"  campanhas no ar: {(resp.get('meta') or {}).get('total', len(camps))} {tipos}")
            for c in camps[:3]:
                print("  - " + str({k: (str(v)[:50]) for k, v in c.items() if k not in ("description",)})[:400])
        except ErroLomadee as e:
            print(f"  campanhas: erro {e}")
        time.sleep(6.5)
