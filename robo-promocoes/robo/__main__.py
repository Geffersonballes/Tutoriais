"""Robô de promoções.

Uso:
  python -m robo teste            # busca na Shopee e só IMPRIME as mensagens
  python -m robo teste --exemplo  # usa produtos de exemplo (não precisa de chave)
  python -m robo formatos        # mostra todos os formatos de mensagem com um produto de exemplo
  python -m robo enviar-teste    # manda 1 mensagem de TESTE (exemplo) só para os GRUPOS do .env
  python -m robo fila            # mostra o que a fila manual (planilha) postaria hoje, sem enviar
  python -m robo postar-agora    # posta 1 oferta DE VERDADE agora (fila primeiro) nos GRUPOS
  python -m robo grupos           # lista os grupos do número do robô (para pegar os IDs)
  python -m robo painel           # atualiza agora os números do painel (painel.ballestech.com.br/lay/)
  python -m robo rodar            # modo de produção: posta nos GRUPOS em loop
"""
import argparse
import json
import random
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import requests

from . import boasvindas, config, fila, historico, mensagem, painel, relatorio, shopee, whatsapp


def log(*a):
    print(datetime.now(ZoneInfo(config.FUSO)).strftime("%d/%m %H:%M:%S"), *a, flush=True)


def motivo_filtro(o: dict) -> str:
    """'' se passa; senão, o primeiro motivo da recusa (para o log)."""
    if not (o["nome"] and o["imagem"] and (o["link_produto"] or o["link"])):
        return "sem nome/imagem/link"
    from .mineracao import PROIBIDOS_NO_PRODUTO
    if any(x in o["nome"].lower() for x in PROIBIDOS_NO_PRODUTO):
        return "produto proibido (NBCAL)"
    fav = o.get("favorita")
    caro = config.PRECO_CARO and o["preco"] >= config.PRECO_CARO
    minimo = config.DESCONTO_MINIMO
    if fav:
        minimo = min(minimo, config.LOJAS_DESCONTO_MINIMO)
    if caro:  # regra 40: no caro, 5% já é dinheiro de verdade
        minimo = min(minimo, config.DESCONTO_MINIMO_CAROS)
    if not minimo <= o["desconto"] <= config.DESCONTO_MAXIMO:
        return "desconto fora da faixa"
    if o["preco"] <= 0 or (config.PRECO_MINIMO and o["preco"] < config.PRECO_MINIMO) \
            or (config.PRECO_MAXIMO and o["preco"] > config.PRECO_MAXIMO):
        return "preço fora da faixa"
    if o["nota"] and o["nota"] < config.NOTA_MINIMA:
        return "nota baixa"
    vendas_min = config.VENDAS_MINIMAS
    if fav:
        vendas_min = min(vendas_min, config.LOJAS_VENDAS_MINIMAS)
    if caro:
        vendas_min = min(vendas_min, config.VENDAS_MINIMAS_CAROS)
    if o["vendas"] < vendas_min:
        return "poucas vendas"
    return ""


def passa_no_filtro(o: dict) -> bool:
    return motivo_filtro(o) == ""


def candidatas(exemplo: bool = False) -> list[dict]:
    if exemplo:
        ofertas = exemplos()
    else:
        from . import mineracao
        tentados, falhas = 0, []
        for nicho, palavras in mineracao.ordem_de_nichos(mineracao.ativas()):  # rodízio de nichos (regra 36)
            if tentados >= 4:
                break
            tentados += 1
            palavra = random.choice(palavras)
            loja = mineracao.lojas_favoritas().get(nicho[5:]) if nicho.startswith("loja:") else None
            log(f"Buscando na Shopee: '{palavra or nicho[5:]}' (nicho: {nicho})")
            try:
                ofertas = shopee.buscar_ofertas(palavra, pagina=random.randint(1, 2) if loja else random.randint(1, 3),
                                                shop_id=loja)
                for o in ofertas:
                    o["favorita"] = bool(loja)
            except shopee.ErroShopee as e:  # se a Shopee recusar uma palavra (erro 10000), tenta outro nicho
                log(f"Shopee recusou '{palavra}' ({str(e)[:60]}); tentando outro nicho")
                falhas.append(palavra)
                continue
            boas = filtrar_repetidos(ofertas)
            if boas:
                for o in boas:
                    o["nicho"] = nicho
                return boas
            mineracao.marcar_nicho(nicho)  # sem nada novo agora: vai para o fim da fila do rodízio
            log(f"Nada novo em '{palavra or nicho}'; tentando o próximo nicho")
        if falhas and len(falhas) == tentados:
            raise shopee.ErroShopee(f"todas as palavras falharam: {falhas}")
        return []
    return filtrar_repetidos(ofertas)


def relevancia(o: dict) -> float:
    """Regra 40: ordena pela ECONOMIA EM REAIS (com peso das vendas), não pela % de desconto.
    Uma TV R$ 2.500 → R$ 2.000 (R$ 500 a menos) passa na frente de uma presilha R$ 10 → R$ 3."""
    import math
    economia = max(o.get("preco_antigo", 0) - o.get("preco", 0), 0)
    return economia * (1 + math.log10(1 + o.get("vendas", 0))) + o.get("desconto", 0) / 100


def filtrar_repetidos(ofertas: list[dict]) -> list[dict]:
    """Tira o que não passa no filtro, o já postado (mesmo id) e o mesmo produto de outro vendedor (regra 35);
    joga para o fim o produto do mesmo tipo de um dos últimos posts, para o grupo ter variedade."""
    from collections import Counter
    ultimos = historico.recentes(config.PARECIDO_DIAS * 24)
    vistos: list[dict] = []

    def motivo(o):
        m = motivo_filtro(o)
        if m:
            return m
        if historico.ja_postado(o["id"]):
            return "já postado"
        if historico.parecido_postado(o["nome"], ultimos + vistos):
            return "parecido com post recente"
        vistos.append({"nome": o["nome"]})  # duas versões do mesmo produto na mesma busca: fica só a 1ª
        return "ok"

    ofertas = sorted(ofertas, key=relevancia, reverse=True)
    marcados = [(o, motivo(o)) for o in ofertas]
    motivos = Counter(m for _, m in marcados)
    boas = [o for o, m in marcados if m == "ok"]
    ult = ultimos[:config.VARIEDADE_POSTS]
    boas.sort(key=lambda o: any(historico.semelhanca(o["nome"], p["nome"]) >= 0.5 for p in ult))  # estável
    recusas = ", ".join(f"{m}: {n}" for m, n in motivos.most_common() if m != "ok")
    log(f"{len(ofertas)} ofertas, {len(boas)} passaram no filtro" + (f" (fora: {recusas})" if recusas else ""))
    return boas


def com_link_afiliado(o: dict, exemplo: bool, formato: str = "") -> dict:
    """Gera o link de afiliado com subIds: canal (do .env), formato e um id do post."""
    if not exemplo:
        post = "p" + datetime.now(ZoneInfo(config.FUSO)).strftime("%y%m%d%H%M")
        o["link"] = shopee.link_curto(o["link_produto"] or o["link"], formato, post)
    return o


FORMATOS = ["padrao", "economia", "atepreco", "pergunta", "relampago"]
NOMES = {"padrao": "Padrão", "economia": "Economize R$", "atepreco": "Achadinho até R$",
         "pergunta": "Pergunta", "relampago": "Relâmpago", "top_do_dia": "Top 5 de hoje"}


def exemplos() -> list[dict]:
    dados = json.loads((Path(__file__).parent / "exemplo.json").read_text(encoding="utf-8"))
    return [shopee.normalizar(n) for n in dados]


def cmd_teste(args) -> None:
    ofertas = candidatas(args.exemplo)[: args.quantidade]
    if not ofertas:
        print("Nenhuma oferta passou no filtro. Afrouxe DESCONTO_MINIMO / VENDAS_MINIMAS.")
    for o in ofertas:
        formato = mensagem.escolher_formato(o)
        o = com_link_afiliado(o, args.exemplo, formato)
        print("\n" + "=" * 50)
        print(f"[formato {formato}] [imagem] {o['imagem']}")
        print(f"[loja {o.get('loja_nome', '')} | tipo {o.get('loja_tipo')} | vendas {int(o['vendas'])} | "
              f"desconto {o['desconto']}%]")
        print("-" * 50)
        print(mensagem.montar(o, formato))
    print("\n(Modo teste: nada foi enviado ao WhatsApp.)")


IMAGEM_TESTE = "https://placehold.co/600x600/png?text=Teste+do+rob%C3%B4"


def textos_de_exemplo() -> list[tuple[str, str]]:
    o = exemplos()[0]
    relampago = dict(o, fim=int(datetime.now(ZoneInfo(config.FUSO)).replace(
        hour=23, minute=0, second=0).timestamp()))
    barato = dict(exemplos()[0], nome="Organizador de Gaveta Ajustável Kit 6 Peças",
                  preco=17.9, preco_antigo=39.9, desconto=55)
    textos = [(f, mensagem.montar(relampago if f == "relampago" else barato if f == "atepreco" else o, f))
              for f in FORMATOS]
    itens = [dict(x, link=x["link"]) for x in exemplos()[:2]] + [barato]
    return textos + [("top_do_dia", mensagem.top_do_dia(itens))]


def conferir_grupos() -> None:
    """Para se o número do robô não participa de algum grupo do .env (o envio 'daria certo' mas não chegaria)."""
    ids = {g.get("id") for g in whatsapp.listar_grupos()}
    fora = [g for g in config.GRUPOS if g not in ids]
    if fora:
        sys.exit("O número do robô NÃO participa destes grupos do .env: " + ", ".join(fora)
                 + "\nAdicione o robô ao grupo (como admin) ou corrija GRUPOS. Veja: python -m robo grupos")


def cmd_formatos(args) -> None:
    for nome, texto in textos_de_exemplo():
        print("\n" + "=" * 20 + f" {nome} " + "=" * 20)
        print(texto)


def cmd_enviar_teste(args) -> None:
    if not config.GRUPOS:
        sys.exit("Defina GRUPOS no .env (use 'python -m robo grupos' para ver os IDs).")
    conferir_grupos()
    textos = textos_de_exemplo()
    if args.formato != "todos":
        textos = [t for t in textos if t[0] == args.formato]
    for grupo in config.GRUPOS:
        for nome, texto in textos:
            texto = f"🤖 *TESTE DO ROBÔ* · formato _{NOMES.get(nome, nome)}_ (exemplo, não é oferta real)\n\n" + texto
            if nome == "top_do_dia":
                whatsapp.enviar_texto(grupo, texto)
            else:
                whatsapp.enviar_imagem(grupo, IMAGEM_TESTE, texto, mimetype="image/png")
            log(f"Teste '{nome}' enviado para {grupo}")
            time.sleep(config.PAUSA_ENTRE_GRUPOS)


def cmd_fila(args) -> None:
    if not config.FILA_CSV_URL:
        sys.exit("FILA_CSV_URL não definido no .env.")
    motivos: list = []
    itens = fila.ler(motivos=motivos)
    for nome, motivo in motivos:
        print(f"ignorado: {nome[:50]}  →  {motivo}")
    print(f"{len(itens)} item(ns) válidos para hoje (preço conferido hoje):")
    for o in itens:
        formato = mensagem.escolher_formato(o)
        status = " (já postado)" if historico.ja_postado(o["id"]) else ""
        print("\n" + "=" * 50 + f"\n[{o['loja']} · formato {formato}]{status} [imagem] {o['imagem']}\n" + "-" * 50)
        print(mensagem.montar(o, formato))


def cmd_diagnostico(args) -> None:
    for nome, res in shopee.diagnostico():
        print(f"{nome:22s} {res}")
    print("\nPalavras-chave do .env (página 1):")
    for palavra in config.SHOPEE_PALAVRAS:
        try:
            ofertas = shopee.buscar_ofertas(palavra)
            ok = sum(1 for o in ofertas if passa_no_filtro(o))
            print(f"  {palavra:28s} OK  {len(ofertas):2d} ofertas, {ok:2d} passam no filtro")
        except Exception as e:  # noqa: BLE001
            print(f"  {palavra:28s} FALHOU {str(e)[:60]}")


def cmd_boasvindas_previa(args) -> None:
    print(boasvindas.previa_para_dono())
    log("Prévia da boas-vindas enviada ao dono.")


def cmd_convite(args) -> None:
    for grupo in config.GRUPOS:
        print(f"{grupo}  →  {whatsapp.convite(grupo)}")


def cmd_minerar(args) -> None:
    from . import mineracao
    log("Minerando palavras-chave na Shopee (leva alguns minutos; não posta nada)...")
    r = mineracao.minerar()
    ok = [x for x in r if "erro" not in x and x["passam"] > 0]
    print(f"\n{'#':>3} {'palavra':28s} {'categoria':12s} passam  vendas(top10)  desc.med  nota")
    for i, x in enumerate(ok[:args.top], 1):
        print(f"{i:>3} {x['palavra']:28s} {mineracao.categoria_de(x['palavra']):12s} {x['passam']:6d}  "
              f"{x['vendas_top10']:13,d}  {x['desconto_mediano']:6d}%  {x['nota']:.2f}".replace(",", "."))
    ruins = [x["palavra"] for x in r if "erro" in x or x.get("passam", 0) == 0]
    print(f"\nSem resultado no filtro ou com erro ({len(ruins)}): {', '.join(ruins)}")
    sel = mineracao.selecionar(r, args.top)  # mesmas regras da mineração automática (proibidas fora, ~30% por categoria)
    melhores = ",".join(sel["palavras"])
    print("\nA mineração automática das 05h já faz esta escolha sozinha. O comando abaixo só serve para trocar a lista")
    print("reserva do .env (usada se a mineração do dia falhar).")
    print("\nPara usar as melhores no robô, cole:")
    print(f"cd /opt/tutoriais/robo-promocoes && sed -i 's/^SHOPEE_PALAVRAS=.*/SHOPEE_PALAVRAS={melhores}/' .env "
          "&& ./robo.sh atualizar")


def cmd_grupos(args) -> None:
    for g in whatsapp.listar_grupos():
        print(f"{g.get('id')}  |  {g.get('subject')}  |  {g.get('size', '?')} pessoas")


def dentro_do_horario() -> bool:
    hora = datetime.now(ZoneInfo(config.FUSO)).hour
    return config.HORA_INICIO <= hora < config.HORA_FIM


def postar_top_se_for_hora() -> None:
    if not config.HORA_TOP:
        return
    tz = ZoneInfo(config.FUSO)
    agora = datetime.now(tz)
    if agora.hour < config.HORA_TOP:
        return
    inicio = agora.replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
    for grupo in config.GRUPOS:
        hoje = historico.postados_desde(inicio, grupo)
        if any(p["id"].startswith("top:") for p in hoje):
            continue
        itens = [p for p in hoje if not p["id"].startswith(("top:", "boasvindas:", "relatorio:")) and p.get("formato") != "amazon"
                 and not (config.AMAZON_MODO == "seguro" and any(d in (p["link"] or "") for d in ("amazon", "amzn")))]
        if len(itens) < 3:
            continue
        itens = list({p["id"]: p for p in itens}.values())[-5:]
        whatsapp.enviar_texto(grupo, mensagem.top_do_dia(itens))
        historico.registrar({"id": f"top:{agora:%Y-%m-%d}", "nome": "Top do dia", "preco": 0,
                             "link": ""}, grupo, "top_do_dia")
        log(f"Top do dia postado em {grupo}")


def ofertas_rede(rede: str = "awin") -> list[dict]:
    """Ofertas de uma rede (awin ou lomadee) ainda não postadas (nem parecidas), sem proibidos; alterna as lojas."""
    from . import awin, lomadee
    from .mineracao import PROIBIDOS_NO_PRODUTO
    try:
        todas = (lomadee if rede == "lomadee" else awin).ofertas()
    except Exception as e:  # fora do ar ou mudou: segue com a Shopee
        log(f"{rede}: problema ({type(e).__name__}); sigo com a Shopee")
        return []
    # Nas redes entram lojas de todo tipo: além do NBCAL, barra erótico, fumo, arma, fogos e brinquedo de bebê.
    barrados = PROIBIDOS_NO_PRODUTO + ("erótic", "erotic", "sex shop", "sexshop", "vibrador", "lubrificante íntimo",
                                       "gel íntimo", "lingerie sensual", "fantasia sensual", "vape", "pod descartável",
                                       "cigarro", "narguilé", "arma de", "airsoft", "munição", "fogos de artifício",
                                       "brinquedo bebê", "brinquedo bebe", "mordedor")
    boas = [o for o in todas if not historico.ja_postado(o["id"]) and not historico.parecido_postado(o["nome"])
            and not any(x in o["nome"].lower() for x in barrados)
            and not (config.PRECO_MAXIMO and o["preco"] > config.PRECO_MAXIMO)  # teto de preço vale para todas as lojas
            and not awin.imagem_generica(o["imagem"])]  # foto "sem imagem" da loja
    ultima = next((p["id"].split(":")[1] for p in historico.recentes(24) if p["id"].count(":") >= 2
                   and p["id"].startswith(rede + ":")), "")
    boas.sort(key=lambda o: str(o["loja_id"]).startswith(ultima) if ultima else False)  # outra loja primeiro, para variar (sort estável)
    return boas[:20]


def postar_uma() -> bool:
    """Posta a próxima oferta (fila manual primeiro, depois Shopee) em todos os GRUPOS."""
    from .mineracao import PROIBIDOS_NO_PRODUTO
    ofertas = [o for o in fila.ler() if not historico.ja_postado(o["id"])
               and not historico.parecido_postado(o["nome"])
               and not any(x in o["nome"].lower() for x in PROIBIDOS_NO_PRODUTO)]  # NBCAL vale também na planilha
    if ofertas:
        log(f"Fila manual: {len(ofertas)} item(ns) para hoje")
    if not ofertas and config.CUPOM_PROPORCAO and random.random() < config.CUPOM_PROPORCAO:
        from . import cupons
        c = cupons.proximo()
        if c:
            texto = cupons.mensagem(c)
            for grupo in config.GRUPOS:
                whatsapp.enviar_texto(grupo, texto, previa_link=True)
                historico.registrar(c, grupo, "cupom")
                log(f"Postado em {grupo} [cupom]: {c['nome'][:60]}")
                time.sleep(config.PAUSA_ENTRE_GRUPOS + random.uniform(0, 10))
            return True
    sorteio = random.random()
    if not ofertas and config.AWIN_FEED_URL and sorteio < config.AWIN_PROPORCAO:
        ofertas = ofertas_rede("awin")
        if ofertas:
            log(f"Awin: {len(ofertas)} oferta(s) no feed; vai a de {ofertas[0]['loja']}")
    elif not ofertas and config.LOMADEE_API_KEY and \
            config.AWIN_PROPORCAO <= sorteio < config.AWIN_PROPORCAO + config.LOMADEE_PROPORCAO:
        from . import lomadee
        for o in ofertas_rede("lomadee")[:3]:  # gera o link na hora; se falhar, tenta a próxima
            o["link"] = lomadee.gerar_link(o)
            if o["link"]:
                ofertas = [o]
                log(f"Lomadee: vai a de {o['loja']}")
                break
    if not ofertas and config.SHOPEE_APP_ID:
        ofertas = candidatas()
    if not ofertas:
        log("Nada para postar agora.")
        return False
    formato = mensagem.escolher_formato(ofertas[0])
    o = ofertas[0] if ofertas[0].get("manual") else \
        com_link_afiliado(ofertas[0], exemplo=False, formato=formato)
    texto = mensagem.montar(o, formato)
    if o.get("nicho"):
        from . import mineracao
        mineracao.marcar_nicho(o["nicho"])
    for grupo in config.GRUPOS:
        if o.get("sem_preco") or not o.get("imagem"):
            whatsapp.enviar_texto(grupo, texto, previa_link=True)
        else:
            try:
                whatsapp.enviar_imagem(grupo, o["imagem"], texto)
            except requests.HTTPError as e:  # foto do feed não existe mais (404 na loja): vai só o texto com a prévia do link
                log(f"Foto não baixou ({str(e)[:60]}); envio só o texto")
                whatsapp.enviar_texto(grupo, texto, previa_link=True)
        historico.registrar(o, grupo, formato)
        log(f"Postado em {grupo} [{formato}]" + (f" ({o['nicho']})" if o.get("nicho") else "") + f": {o['nome'][:60]}")
        time.sleep(config.PAUSA_ENTRE_GRUPOS + random.uniform(0, 10))
    return True


def cmd_postar_agora(args) -> None:
    if not config.GRUPOS:
        sys.exit("Defina GRUPOS no .env.")
    conferir_grupos()
    postar_uma()


def cmd_repetidos(args) -> None:
    """Mostra os posts das últimas 48 h que são o mesmo produto (ou quase), para conferir a regra 35."""
    posts = list(reversed(historico.recentes(48)))
    print(f"{len(posts)} posts nas últimas 48 h. Pares parecidos (o mesmo produto ou quase):")
    achou = 0
    for i, a in enumerate(posts):
        for b in posts[i + 1:]:
            sem = historico.semelhanca(a["nome"], b["nome"])
            if a["id"] == b["id"] or sem >= 0.5:
                h = lambda p: datetime.fromtimestamp(p["quando"], ZoneInfo(config.FUSO)).strftime("%d/%m %H:%M")
                tipo = "MESMO ANÚNCIO" if a["id"] == b["id"] else f"{sem:.0%} parecido"
                print(f"- {h(a)} {a['nome'][:50]}\n  {h(b)} {b['nome'][:50]}  ({tipo})")
                achou += 1
    print("Nenhum." if not achou else f"{achou} par(es). Com a regra 35 ligada, os de 70% ou mais não saem mais.")


def cmd_redes(args) -> None:
    """Regra 41: lista as lojas da Awin vistas no feed e libera/bloqueia (nenhuma posta sem o dono liberar)."""
    from . import awin
    try:
        awin.ofertas()  # lê o feed antes, para achar o nome completo da loja ("Carraro" → "Carraro BR")
    except Exception as e:  # noqa: BLE001
        print(f"(não consegui ler o feed agora: {type(e).__name__})")
    if args.acao in ("liberar", "bloquear"):
        if not args.nomes:
            sys.exit("Diga o nome da loja: ./robo.sh redes liberar Clovis")
        for n in awin.decidir(args.nomes, args.acao == "liberar"):
            print(("✓ liberada: " if args.acao == "liberar" else "✗ bloqueada: ") + n)
    d = awin.lojas_decididas()
    if d["contagem"]:
        print(f"\nAwin — lojas no feed (produtos em estoque | com {config.AWIN_DESCONTO_MINIMO}%+ de desconto real | situação):")
        for loja, (tot, bons) in sorted(d["contagem"].items(), key=lambda x: -x[1][1]):
            print(f"   {loja[:28]:28} {tot:6} | {bons:5} | {awin.situacao(loja)}")
    print("\nAwin — liberadas:", ", ".join(d["liberadas"]) or "nenhuma")
    print("Awin — bloqueadas:", ", ".join(d["bloqueadas"]) or "nenhuma")
    print("Awin — esperando sua decisão:", ", ".join(awin.lojas_pendentes()) or "nenhuma")
    if config.AWIN_API_TOKEN:
        novas = awin.checar_aprovacoes()
        print("Awin — aprovaram você (API):", ", ".join(awin.lojas_decididas()["aprovadas_awin"]) or "nenhuma")
        if novas:
            print("   novas desde a última checagem:", ", ".join(novas))
    print("Lomadee — marcas em uso (LOMADEE_MARCAS):", config.LOMADEE_MARCAS or "nenhuma")
    if config.LOMADEE_API_KEY:
        from . import lomadee
        ms = lomadee.todas_marcas()
        print(f"Lomadee — marcas que a conta enxerga: {len(ms)} (links delas na planilha viram link de afiliado)")
        print("   " + ", ".join(sorted(m["nome"] for m in ms))[:1500])
        lomadee.mostrar_catalogo()


def cmd_cupons(args) -> None:
    """Mostra os cupons que as redes oferecem agora e como o post sairia (não envia nada)."""
    from . import cupons
    lista = cupons.todos()
    print(f"{len(lista)} cupom(ns) vigente(s) das lojas liberadas (Awin) e das marcas de CUPOM_LOMADEE_MARCAS (Lomadee):")
    for c in lista:
        status = " (já postado)" if historico.ja_postado(c["id"]) else ""
        print(f"  - {c['loja']}: {c['codigo']} | {c['titulo'][:70]}" + (f" | até {cupons.validade(c['fim'])}" if c["fim"] else "") + status)
    from . import awin
    if cupons.AWIN_VISTOS:
        print("\nAwin: lojas que te aprovaram e têm cupom agora (só as liberadas vão para o grupo):")
        for loja, n in sorted(cupons.AWIN_VISTOS.items(), key=lambda x: -x[1]):
            print(f"  {loja:28} {n:3} cupom(ns) | {awin.situacao(loja)}")
        for loja, motivos in cupons.AWIN_FORA.items():
            print(f"  -> {loja} (liberada) ficou de fora: " + ", ".join(f"{n} {m}" for m, n in motivos.items()))
    elif config.AWIN_API_TOKEN:
        print("\nAwin: a API não devolveu nenhum cupom com código das lojas que te aprovaram.")
    if lista:
        print("\nExemplo do post:\n" + "-" * 50 + "\n" + cupons.mensagem(lista[0]))
    if config.LOMADEE_API_KEY:
        from . import lomadee
        try:
            j = lomadee._get("/affiliate/campaigns", {"types": "GenericCoupon", "status": "onTime", "page": 1, "limit": 20})
            total = (j.get("meta") or {}).get("total", "?")
            marcas = {m["id"]: m["nome"] for m in lomadee.todas_marcas()}
            nomes = sorted({marcas.get(x.get("organizationId", ""), "?") for x in j.get("data") or []})
            print(f"\nLomadee: {total} cupom(ns) vigente(s) no total. Marcas na 1ª página: {', '.join(nomes)}")
            print("Para liberar cupons de uma marca da Lomadee, o dono põe o nome em CUPOM_LOMADEE_MARCAS no .env.")
        except Exception as e:  # noqa: BLE001
            print(f"\nLomadee: não consegui listar cupons ({type(e).__name__}: {str(e)[:80]})")


def cmd_lomadee(args) -> None:
    from . import lomadee
    if args.acao == "varrer":
        print("Varrendo o catálogo da Lomadee (10 páginas por minuto; pode levar até ~35 min)...")
        lomadee._varrendo.set()
        lomadee.varrer_catalogo()
        lomadee.mostrar_catalogo()
    else:
        lomadee.diagnostico()


def cmd_lojas(args) -> None:
    """Cadastra lojas favoritas (regra 37) por nome ou por link de um produto da loja; sem nada, lista as cadastradas."""
    from . import mineracao
    for nome in args.remover:
        print(f"✓ {nome} saiu das favoritas" if mineracao.remover_loja(nome) else f"✗ {nome} não estava cadastrada")
    for alvo in args.alvos:
        if "shopee" in alvo or "shope.ee" in alvo:
            sid = shopee.loja_do_link(alvo)
            if not sid:
                print(f"✗ Não achei a loja no link: {alvo}")
                continue
            nome = args.nome or f"loja{sid}"
            mineracao.salvar_loja(nome, sid)
            print(f"✓ {nome} = {sid} (pelo link)")
            continue
        achadas = shopee.achar_lojas(alvo)
        if not achadas:
            print(f"✗ '{alvo}': a Shopee não devolveu lojas. Mande um link de produto da loja: "
                  f"./robo.sh lojas --nome {alvo.replace(' ', '')} <link>")
            continue
        termo = alvo.lower().replace(" ", "")
        parecidas = [l for l in achadas if termo in l["nome"].lower().replace(" ", "")] or achadas
        melhor = sorted(parecidas, key=lambda l: (1 not in (l["tipo"] or []), len(l["nome"])))[0]
        mineracao.salvar_loja(alvo, melhor["id"])
        outras = ", ".join(f"{l['nome']} ({l['id']})" for l in achadas if l is not melhor)[:300]
        print(f"✓ {alvo} = {melhor['nome']} ({melhor['id']}, tipo {melhor['tipo']})" +
              (f"\n   outras com esse nome: {outras}" if outras else ""))
    lojas = mineracao.lojas_favoritas()
    print("\nLojas favoritas:", ", ".join(f"{n} ({i})" for n, i in lojas.items()) or "nenhuma")
    for n, i in lojas.items():
        try:
            ofs = shopee.buscar_ofertas("", limite=20, shop_id=i)
            for o in ofs:
                o["favorita"] = True
            print(f"  {n}: {len(ofs)} produtos, {sum(1 for o in ofs if passa_no_filtro(o))} passam no filtro")
        except shopee.ErroShopee as e:
            print(f"  {n}: erro na Shopee ({str(e)[:60]})")


def cmd_relatorio(args) -> None:
    if not config.DONO_NUMERO:
        sys.exit("Defina DONO_NUMERO no .env (55 + DDD + número, só dígitos).")
    print(relatorio.montar())
    relatorio.enviar(forcar=True)
    log("Relatório enviado ao dono.")


def cmd_painel(args) -> None:
    d = painel.gerar()
    log(f"Painel atualizado: {painel.SAIDA} ({sum(x['posts'] for x in d['diario'])} posts em 30 dias; "
        f"Shopee: {d['fontes']['shopee']})")


def cmd_rodar(args) -> None:
    if not config.GRUPOS:
        sys.exit("Defina GRUPOS no .env (use 'python -m robo grupos' para ver os IDs).")
    conferir_grupos()
    log(f"Robô ligado. Grupos: {len(config.GRUPOS)}. Intervalo: {config.INTERVALO_MINUTOS} min.")
    while True:
        espera = config.INTERVALO_MINUTOS * 60
        try:
            if relatorio.enviar():
                log("Relatório diário enviado ao dono.")
        except Exception as e:  # noqa: BLE001
            log(f"ERRO no relatório: {e}")
        try:
            if painel.gerar_se_for_hora():
                log("Painel de métricas atualizado.")
        except Exception as e:  # noqa: BLE001 - o painel nunca para o robô
            log(f"ERRO no painel: {e}")
        try:
            from . import lomadee
            lomadee.varrer_se_for_hora()  # semanal, em segundo plano
        except Exception as e:  # noqa: BLE001
            log(f"ERRO na varredura da Lomadee: {e}")
        try:
            from . import mineracao
            mineracao.rodar_se_for_hora()  # em segundo plano: não segura os posts
        except Exception as e:  # noqa: BLE001 - a mineração nunca para o robô
            log(f"ERRO na mineração: {e}")
        if not dentro_do_horario():
            log("Fora do horário de postagem; aguardando.")
            time.sleep(600)
            continue
        try:
            for g in boasvindas.verificar():
                log(f"Boas-vindas postada em {g}")
        except Exception as e:  # noqa: BLE001 - a boas-vindas nunca para o robô
            log(f"ERRO na boas-vindas: {e}")
        try:
            postar_top_se_for_hora()
            if not postar_uma():
                # com Shopee: tenta outra palavra logo; só com a fila: confere a planilha a cada 10 min
                espera = 120 if config.SHOPEE_APP_ID else 600
        except Exception as e:  # noqa: BLE001 - o robô não pode parar por um erro
            log(f"ERRO: {e}")
            relatorio.ERROS.append(str(e))
            espera = 300
        # variação aleatória para não postar em ritmo de máquina
        time.sleep(espera + random.uniform(-60, 120))


def main() -> None:
    p = argparse.ArgumentParser(prog="robo")
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("teste", help="mostra as mensagens sem enviar")
    t.add_argument("--exemplo", action="store_true", help="usa produtos de exemplo")
    t.add_argument("--quantidade", type=int, default=5)
    t.set_defaults(func=cmd_teste)
    sub.add_parser("diagnostico-shopee", help="testa a API da Shopee por partes").set_defaults(func=cmd_diagnostico)
    sub.add_parser("boasvindas-previa", help="manda a boas-vindas só para o dono").set_defaults(func=cmd_boasvindas_previa)
    sub.add_parser("convite", help="mostra o link de convite atual dos GRUPOS").set_defaults(func=cmd_convite)
    mi = sub.add_parser("minerar", help="ranqueia palavras-chave pelo que mais vende (não posta)")
    mi.add_argument("--top", type=int, default=40)
    mi.set_defaults(func=cmd_minerar)
    lj = sub.add_parser("lojas", help="cadastra lojas favoritas (nome ou link de produto) e testa")
    lj.add_argument("alvos", nargs="*")
    lj.add_argument("--nome", default="")
    lj.add_argument("--remover", action="append", default=[], metavar="NOME")
    lj.set_defaults(func=cmd_lojas)
    rd = sub.add_parser("redes", help="lojas da Awin: lista, libera ou bloqueia (regra 41)")
    rd.add_argument("acao", nargs="?", default="listar", choices=["listar", "liberar", "bloquear"])
    rd.add_argument("nomes", nargs="*")
    rd.set_defaults(func=cmd_redes)
    sub.add_parser("cupons", help="mostra os cupons das redes e o exemplo do post (não envia)").set_defaults(func=cmd_cupons)
    pl = sub.add_parser("lomadee", help="diagnóstico da Lomadee; 'varrer' = varre o catálogo agora e mostra a tabela")
    pl.add_argument("acao", nargs="?", default="diagnostico", choices=["diagnostico", "varrer"])
    pl.set_defaults(func=cmd_lomadee)
    sub.add_parser("repetidos", help="mostra posts repetidos/parecidos das últimas 48 h").set_defaults(func=cmd_repetidos)
    sub.add_parser("fila", help="mostra a fila manual de hoje").set_defaults(func=cmd_fila)
    sub.add_parser("relatorio", help="manda o relatório diário ao dono agora").set_defaults(func=cmd_relatorio)
    sub.add_parser("painel", help="atualiza agora o dados.json do painel de métricas").set_defaults(func=cmd_painel)
    sub.add_parser("postar-agora", help="posta 1 oferta de verdade agora").set_defaults(func=cmd_postar_agora)
    sub.add_parser("formatos", help="mostra todos os formatos").set_defaults(func=cmd_formatos)
    e = sub.add_parser("enviar-teste", help="envia mensagem(ns) de teste aos GRUPOS")
    e.add_argument("--formato", default="padrao", choices=FORMATOS + ["top_do_dia", "todos"])
    e.set_defaults(func=cmd_enviar_teste)
    sub.add_parser("grupos", help="lista os grupos do WhatsApp").set_defaults(func=cmd_grupos)
    sub.add_parser("rodar", help="posta em loop").set_defaults(func=cmd_rodar)
    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
