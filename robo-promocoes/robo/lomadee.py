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
        if r.status_code in (502, 503, 504) and tentativa < 2:  # servidor da Lomadee demorou: tenta de novo
            time.sleep(5 * (tentativa + 1))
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


def _centavos(v) -> int:
    """Preço da API em centavos. Quase sempre vem número; alguns produtos mandam texto ("12990" ou "129.90")."""
    if isinstance(v, bool) or v is None:
        return 0
    if isinstance(v, (int, float)):
        return int(v)
    t = str(v).strip().replace("R$", "").replace(" ", "")
    if not t:
        return 0
    try:
        if "," in t or "." in t:  # texto com decimais = reais
            if "," in t:
                t = t.replace(".", "").replace(",", ".")
            return round(float(t) * 100)
        return int(t)
    except ValueError:
        return 0


def converter(p: dict, loja: str = "") -> dict | None:
    """Produto da API → oferta no formato da Shopee (preços vêm em centavos). None se faltar o essencial."""
    try:
        return _converter(p, loja)
    except Exception:  # um produto esquisito não pode derrubar a leitura do catálogo
        return None


def _converter(p: dict, loja: str = "") -> dict | None:
    if not p.get("available", True):
        return None
    opcoes = [o for o in p.get("options") or [] if o.get("available", True)] or (p.get("options") or [])
    precos = [(_centavos(x.get("price")), _centavos(x.get("listPrice")))
              for o in opcoes for x in (o.get("pricing") or [])]
    precos = [x for x in precos if x[0] > 0]
    if not precos or not p.get("url") or not p.get("name"):
        return None
    preco, lista = min(precos)
    por, de = preco / 100, max(lista, preco) / 100
    imagens = p.get("images") or [i for o in opcoes for i in (o.get("images") or [])]
    if not imagens or not imagens[0].get("url"):
        return None
    org = p.get("organizationId", "")
    return {"id": f"lomadee:{org[:8]}:{str(p.get('id'))[:50]}", "loja_id": org, "loja": loja or "Lomadee",
            "nome": p["name"].strip(), "preco": por, "preco_antigo": de,
            "desconto": round((1 - por / de) * 100) if de > por else 0,
            "imagem": imagens[0]["url"], "link": "", "link_produto": p["url"], "nota": 0, "vendas": 0,
            "comissao": 0, "fim": 0, "cupom": "", "manual": True, "precisa_link": "lomadee"}


def _gravar_catalogo(todas: dict, ofertas: list, completo: bool) -> None:
    tmp = ARQUIVO + ".tmp"
    with open(tmp, "w") as f:
        # "quando" só avança no fim: se o robô reiniciar no meio, a leitura recomeça, mas o que já veio fica guardado
        json.dump({"quando": time.time() if completo else _guardado().get("quando", 0), "marcas": todas,
                   "ofertas": ofertas}, f, ensure_ascii=False)
    os.replace(tmp, ARQUIVO)


def _atualizar() -> None:
    """Lê o catálogo das marcas (cursor, 100 por página) e grava em dados/lomadee.json, marca por marca.
    Uma marca com erro não derruba as outras; o que já foi lido fica guardado mesmo se o robô reiniciar."""
    try:
        todas = marcas()
        lista = [o for o in _guardado().get("ofertas", []) if o.get("loja_id") in todas]
        falhas = []
        for org, nome in todas.items():
            da_marca, cursor = [], None
            try:
                for _ in range(config.LOMADEE_PAGINAS):
                    params = {"organizationIds": org, "isAvailable": "true", "limit": 100}
                    params.update({"cursor": cursor} if cursor else {"pagination": "cursor"})
                    resp = _get("/affiliate/products", params)
                    da_marca += [o for o in (converter(p, nome) for p in resp.get("data", [])) if o]
                    cursor = (resp.get("meta") or {}).get("nextCursor")
                    if not cursor:
                        break
                    time.sleep(6.5)  # 10 por minuto
            except ErroLomadee as e:
                falhas.append(f"{nome}: {e}")
                if not da_marca:
                    continue  # mantém as ofertas antigas dessa marca
            lista = [o for o in lista if o.get("loja_id") != org] + da_marca
            _gravar_catalogo(todas, lista, completo=False)
            time.sleep(6.5)
        _gravar_catalogo(todas, lista, completo=True)
        print(f"[lomadee] catálogo atualizado: {len(lista)} produtos de {len(todas)} marca(s)"
              + (f"; falharam: {'; '.join(falhas)[:200]}" if falhas else ""))
    except Exception as e:  # noqa: BLE001  nunca deixa a leitura morrer calada
        print(f"[lomadee] não consegui atualizar o catálogo ({type(e).__name__}: {str(e)[:120]}); uso o último guardado")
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


ARQ_MARCAS = os.path.join(os.path.dirname(config.BANCO) or ".", "lomadee_marcas.json")
ARQ_LINKS = os.path.join(os.path.dirname(config.BANCO) or ".", "lomadee_links.json")
ARQ_CATALOGO = os.path.join(os.path.dirname(config.BANCO) or ".", "lomadee_catalogo.json")
_PREFIXOS = ("www.", "m.", "br.", "loja.", "store.", "shop.")
_SEM_LOMADEE = ("shopee", "shope.ee", "amazon.", "amzn.", "magazineluiza", "magalu", "awin", "lmdee.link",
                "mercadolivre", "mercadolibre")


def _ler(arq: str) -> dict:
    try:
        with open(arq) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _gravar(arq: str, dados: dict) -> None:
    with open(arq + ".tmp", "w") as f:
        json.dump(dados, f, ensure_ascii=False)
    os.replace(arq + ".tmp", arq)


def _dominio(url: str) -> str:
    from urllib.parse import urlsplit
    host = urlsplit(url if "//" in url else "https://" + url).netloc.lower().split(":")[0]
    while host.startswith(_PREFIXOS):
        host = host.split(".", 1)[1]
    return host


def todas_marcas(forcar: bool = False) -> list[dict]:
    """Todas as marcas que a conta enxerga na Lomadee (nome e site), guardadas por 24 h em dados/lomadee_marcas.json."""
    guardado = _ler(ARQ_MARCAS)
    if not forcar and time.time() - guardado.get("quando", 0) < 24 * 3600:
        return guardado.get("marcas", [])
    if not config.LOMADEE_API_KEY:
        return []
    lista, pagina = [], 1
    try:
        while pagina <= 100:
            resp = _get("/affiliate/brands", {"page": pagina, "limit": 20})
            for b in resp.get("data", []):
                lista.append({"id": b.get("id", ""), "nome": (b.get("name") or "").strip(),
                              "site": b.get("site") or "", "dominio": _dominio(b.get("site") or "")})
            if pagina >= int((resp.get("pagination") or {}).get("totalPages") or 1):
                break
            pagina += 1
            time.sleep(1.1)  # 60 por minuto
    except ErroLomadee as e:
        print(f"[lomadee] não consegui listar as marcas ({e}); uso a lista guardada")
        return guardado.get("marcas", [])
    _gravar(ARQ_MARCAS, {"quando": time.time(), "marcas": lista})
    return lista


def marca_do_link(url: str) -> dict | None:
    """Marca da Lomadee dona do link (pelo site da marca), ou None. Ignora Shopee, Amazon, Magalu e Awin,
    que já têm o próprio caminho de afiliado."""
    d = _dominio(url or "")
    if not d or not config.LOMADEE_API_KEY or any(x in d for x in _SEM_LOMADEE):
        return None
    base = d.split(".")[0]
    for m in todas_marcas():
        md = m.get("dominio") or ""
        if md and (d == md or d.endswith("." + md) or md.split(".")[0] == base):
            return m
    return None


def link_de_produto(url: str) -> str:
    """Link normal de um produto de QUALQUER marca da Lomadee → link do canal do WhatsApp (guardado, para não
    gerar de novo a cada leitura da planilha). Vazio se a marca não for da Lomadee ou se não te aprovou."""
    if not url or not config.LOMADEE_API_KEY:
        return ""
    url = "https://" + url.split("://", 1)[1] if url.startswith("http://") else url
    links = _ler(ARQ_LINKS)
    if url in links:
        return links[url]
    m = marca_do_link(url)
    novo = gerar_link({"loja_id": m["id"], "link_produto": url}) if m else ""
    if novo:
        links[url] = novo
        _gravar(ARQ_LINKS, links)
    return novo


def varrer_catalogo() -> None:
    """Varre o catálogo geral da API (todas as marcas) e conta produtos por marca. Grava em
    dados/lomadee_catalogo.json com as marcas NOVAS desde a varredura anterior (para o relatório)."""
    try:
        nomes = {m["id"]: m["nome"] for m in todas_marcas()}
        contagem, com_desconto, cursor = {}, {}, None
        for _ in range(config.LOMADEE_VARREDURA_PAGINAS):
            params = {"isAvailable": "true", "limit": 100}
            params.update({"cursor": cursor} if cursor else {"pagination": "cursor"})
            resp = _get("/affiliate/products", params)
            for p in resp.get("data", []):
                nome = nomes.get(p.get("organizationId", ""), (p.get("organizationId") or "?")[:8])
                contagem[nome] = contagem.get(nome, 0) + 1
                o = converter(p, nome)
                if o and config.LOMADEE_DESCONTO_MINIMO <= o["desconto"] <= config.DESCONTO_MAXIMO:
                    com_desconto[nome] = com_desconto.get(nome, 0) + 1
            cursor = (resp.get("meta") or {}).get("nextCursor")
            if not cursor:
                break
            time.sleep(6.5)  # 10 por minuto
        antes = _ler(ARQ_CATALOGO)
        novas = sorted(set(contagem) - set(antes.get("marcas", {})))
        completa = not cursor
        _gravar(ARQ_CATALOGO, {"quando": time.time(), "marcas": contagem, "com_desconto": com_desconto,
                               "completa": completa, "novas": novas, "avisado": False})
        print(f"[lomadee] varredura do catálogo: {sum(contagem.values())} produtos de {len(contagem)} marca(s)"
              + ("" if completa else f" (parou no limite de {config.LOMADEE_VARREDURA_PAGINAS} páginas)"))
    except (ErroLomadee, ValueError, KeyError) as e:
        print(f"[lomadee] varredura do catálogo falhou ({e}); tento de novo amanhã")
        antes = _ler(ARQ_CATALOGO)
        antes["quando"] = time.time() - (config.LOMADEE_VARREDURA_DIAS - 1) * 86400
        _gravar(ARQ_CATALOGO, antes)
    finally:
        _varrendo.clear()


_varrendo = threading.Event()


def varrer_se_for_hora() -> None:
    """Uma vez a cada LOMADEE_VARREDURA_DIAS, em segundo plano (não segura os posts)."""
    if not config.LOMADEE_API_KEY or _varrendo.is_set():
        return
    if time.time() - _ler(ARQ_CATALOGO).get("quando", 0) < config.LOMADEE_VARREDURA_DIAS * 86400:
        return
    _varrendo.set()
    threading.Thread(target=varrer_catalogo, daemon=True, name="lomadee-varredura").start()


def novidades_do_catalogo() -> list[str]:
    """Marcas que passaram a ter produtos na última varredura e ainda não foram avisadas (marca como avisadas)."""
    c = _ler(ARQ_CATALOGO)
    if c.get("avisado", True) or not c.get("novas"):
        return []
    c["avisado"] = True
    _gravar(ARQ_CATALOGO, c)
    return [f"{n} ({c['marcas'].get(n, 0)}, {c.get('com_desconto', {}).get(n, 0)} com desconto)" for n in c["novas"]]


def mostrar_catalogo() -> None:
    """Imprime a última varredura: marca | produtos | com desconto na faixa."""
    c = _ler(ARQ_CATALOGO)
    if not c.get("quando"):
        print("Lomadee — catálogo: ainda sem varredura (roda sozinha; ou ./robo.sh lomadee varrer)"); return
    quando = time.strftime("%d/%m %H:%M", time.localtime(c["quando"]))
    print(f"Lomadee — marcas com produtos na API (varredura de {quando}"
          + ("" if c.get("completa", True) else ", INCOMPLETA: parou no limite de páginas") + "):")
    print(f"   {'marca':28} produtos | com {config.LOMADEE_DESCONTO_MINIMO}%+ de desconto | em uso")
    usadas = [m.strip().lower() for m in config.LOMADEE_MARCAS.split(",") if m.strip()]
    for n, q in sorted(c.get("marcas", {}).items(), key=lambda x: -x[1]):
        uso = "sim" if any(u in n.lower() for u in usadas) else "não"
        print(f"   {n[:28]:28} {q:8} | {c.get('com_desconto', {}).get(n, 0):8} | {uso}")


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
    meu = next((c for c in canais if alvo in (c.get("name") or "").lower()), None)
    if meu and not meu.get("shortUrls") and meu.get("message"):
        print(f"[lomadee] a marca não gerou link no canal '{config.LOMADEE_CANAL}': {meu['message'][:120]}")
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
