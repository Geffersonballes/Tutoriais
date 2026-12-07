"""Gera o dados.json do painel de métricas (painel.ballestech.com.br/lay/).

Roda dentro do robô na VPS: no loop (a cada PAINEL_MINUTOS) e com `python -m robo painel`.
Fontes:
  - posts: tabela `postados` do SQLite do robô;
  - pedidos e comissão da Shopee: conversionReport da Open API (subIds = canal-formato-post);
  - membros do grupo: Evolution API (só o total; guardamos 1 número por dia na tabela `painel_membros`);
  - saúde: WhatsApp conectado, último post, planilha, erros e disco;
  - checklist: STATUS.md (sem ids de grupo, links de WhatsApp, telefones ou tags de afiliado).
O arquivo NUNCA vai para o Git (o repositório é público): fica só na VPS, ao lado da página.
Sem dado de uma fonte, o campo fica null e a página mostra "sem dado".
"""
import json
import os
import shutil
import sqlite3
import sys
import time
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

from . import config, fila, historico, relatorio, shopee, whatsapp

SAIDA = Path(os.getenv("PAINEL_SAIDA", "/app/painel_site/dados.json"))
STATUS_MD = Path(os.getenv("PAINEL_STATUS", "/app/projeto/STATUS.md"))
DIAS = 30

NOMES_FORMATO = {"padrao": "Padrão", "economia": "Economize", "atepreco": "Achadinho até R$",
                 "pergunta": "Pergunta", "relampago": "Relâmpago", "top_do_dia": "Top 5 do dia",
                 "amazon": "Amazon (link)"}

# Metas iniciais (o dono ajusta no .env).
METAS = {
    "posts_dia": float(os.getenv("META_POSTS_DIA", "12")),
    "cliques_post": float(os.getenv("META_CLIQUES_POST", "6")),
    "conversao": float(os.getenv("META_CONVERSAO", "3")),
    "membros_semana": float(os.getenv("META_MEMBROS_SEMANA", "40")),
    "comissao_mes": float(os.getenv("META_COMISSAO_MES", "400")),
}

# Do mais completo ao mais simples: se a Shopee recusar um campo, tenta a próxima consulta.
CONSULTAS_CONVERSAO = [
    "conversionId purchaseTime utmContent totalCommission orders { orderId orderStatus items { itemId itemName qty itemPrice itemTotalCommission } }",
    "purchaseTime utmContent totalCommission orders { orderId orderStatus items { itemId itemName qty itemPrice itemTotalCommission } }",
    "purchaseTime utmContent totalCommission orders { orderId orderStatus items { itemId itemName qty } }",
    "purchaseTime utmContent totalCommission",
]
CANCELADO = ("CANCEL", "INVALID", "FAILED")


def _tz():
    return ZoneInfo(config.FUSO)


def _dia(ts: float) -> str:
    return datetime.fromtimestamp(ts, _tz()).strftime("%Y-%m-%d")


def _loja(p: dict) -> str:
    pid, link, fmt = p.get("id") or "", (p.get("link") or "").lower(), p.get("formato") or ""
    if pid.startswith("shopee:"):
        return "Shopee"
    if fmt == "amazon" or "amazon" in link or "amzn" in link:
        return "Amazon"
    if "mercadoli" in link or "meli" in link:
        return "Mercado Livre"
    if "magazineluiza" in link or "magalu" in link:
        return "Magalu"
    return "Outra"


def _posts(inicio: float, fim: float) -> list[dict]:
    with sqlite3.connect(config.BANCO) as con:
        linhas = con.execute(
            "SELECT id, grupo, quando, nome, link, formato FROM postados WHERE quando>=? AND quando<? ORDER BY quando",
            (int(inicio), int(fim))).fetchall()
    vistos, out = set(), []
    for pid, grupo, quando, nome, link, fmt in linhas:
        if pid.startswith(("relatorio:", "boasvindas:")) or grupo == "dono":
            continue
        chave = (pid, _dia(quando))  # o mesmo post em vários grupos conta 1 vez
        if chave in vistos:
            continue
        vistos.add(chave)
        out.append({"id": pid, "quando": quando, "nome": nome, "link": link, "formato": fmt or "padrao"})
    return out


def _conversoes(inicio: float, fim: float) -> tuple[list[dict] | None, str]:
    """Lista de conversões da Shopee no período, ou (None, motivo)."""
    if not (config.SHOPEE_APP_ID and config.SHOPEE_SECRET):
        return None, "sem chaves da Shopee"
    ultimo = ""
    for campos in CONSULTAS_CONVERSAO:
        nos, scroll = [], None
        try:
            for _ in range(20):  # até 20 páginas de 500
                args = f"purchaseTimeStart: {int(inicio)}, purchaseTimeEnd: {int(fim)}, limit: 500"
                if scroll:
                    args += f", scrollId: {json.dumps(scroll)}"
                d = shopee._chamar(f"{{ conversionReport({args}) {{ nodes {{ {campos} }} pageInfo {{ hasNextPage scrollId }} }} }}")
                r = d["conversionReport"]
                nos += r.get("nodes") or []
                info = r.get("pageInfo") or {}
                if not info.get("hasNextPage") or not info.get("scrollId"):
                    return nos, ""
                scroll = info["scrollId"]
            return nos, ""
        except Exception as e:  # noqa: BLE001
            ultimo = str(e)[:160]
            time.sleep(1.5)
    return None, "a Shopee recusou o relatório: " + ultimo


def _sub(utm: str) -> tuple[str, str]:
    """utmContent 'whatsapp-padrao-p2612011430' → (formato, post)."""
    partes = [p for p in (utm or "").split("-") if p]
    fmt = next((p for p in partes if p in NOMES_FORMATO), "")
    post = next((p for p in partes if p.startswith("p") and p[1:].isdigit()), "")
    return fmt, post


def _membros_hoje() -> int | None:
    try:
        grupos = whatsapp.listar_grupos()
    except Exception:  # noqa: BLE001
        return None
    total = sum(int(g.get("size") or 0) for g in grupos if g.get("id") in config.GRUPOS)
    return total or None


def _serie_membros(hoje: str, atual: int | None) -> dict:
    with sqlite3.connect(config.BANCO) as con:
        con.execute("CREATE TABLE IF NOT EXISTS painel_membros (dia TEXT PRIMARY KEY, membros INTEGER)")
        if atual is not None:
            con.execute("INSERT OR REPLACE INTO painel_membros VALUES (?, ?)", (hoje, atual))
        return dict(con.execute("SELECT dia, membros FROM painel_membros").fetchall())


def _whatsapp_ok() -> bool | None:
    try:
        r = requests.get(f"{config.EVOLUTION_URL}/instance/connectionState/{config.EVOLUTION_INSTANCIA}",
                         headers={"apikey": config.EVOLUTION_API_KEY}, timeout=15)
        estado = (r.json().get("instance") or {}).get("state", "")
        return estado == "open"
    except Exception:  # noqa: BLE001
        return None


def _fila() -> tuple[int | None, int | None]:
    if not config.FILA_CSV_URL:
        return None, None
    try:
        motivos: list = []
        itens = [o for o in fila.ler(motivos=motivos) if not historico.ja_postado(o["id"])]
        return len(itens), len([1 for _, m in motivos if m.startswith("conferido_em")])
    except Exception:  # noqa: BLE001
        return None, None


def _status() -> list:
    try:
        sys.path.insert(0, str(STATUS_MD.parent / "painel"))
        import etapas_do_status  # noqa: PLC0415
        return etapas_do_status.ler(STATUS_MD)
    except Exception:  # noqa: BLE001
        return []


def _guardar_conversoes(conv: list[dict]) -> None:
    """Guarda as conversões no SQLite: a Shopee só devolve uns 3 meses, o painel guarda tudo para os meses antigos."""
    with sqlite3.connect(config.BANCO) as con:
        con.execute("CREATE TABLE IF NOT EXISTS painel_conversoes (chave TEXT PRIMARY KEY, quando INTEGER, "
                    "utm TEXT, comissao REAL, pedidos INTEGER, itens TEXT)")
        for c in conv:
            quando = int(float(c.get("purchaseTime") or 0))
            ordens = c.get("orders")
            validos = [o for o in (ordens or []) if not str(o.get("orderStatus", "")).upper().startswith(CANCELADO)]
            n = 0 if ordens is not None and not validos else (len(validos) if ordens is not None else 1)
            com = float(c.get("totalCommission") or 0) if n else 0.0
            itens = [{"nome": (it.get("itemName") or "")[:70], "qtd": int(it.get("qty") or 1),
                      "comissao": it.get("itemTotalCommission")} for o in validos for it in (o.get("items") or [])]
            chave = str(c.get("conversionId") or "") or "|".join(
                [str(quando), c.get("utmContent", "")] + sorted(str(o.get("orderId")) for o in (ordens or [])))
            con.execute("INSERT OR REPLACE INTO painel_conversoes VALUES (?,?,?,?,?,?)",
                        (chave, quando, c.get("utmContent", ""), com, n, json.dumps(itens, ensure_ascii=False)))


def _conversoes_guardadas(inicio: float) -> list[tuple]:
    with sqlite3.connect(config.BANCO) as con:
        con.execute("CREATE TABLE IF NOT EXISTS painel_conversoes (chave TEXT PRIMARY KEY, quando INTEGER, "
                    "utm TEXT, comissao REAL, pedidos INTEGER, itens TEXT)")
        return con.execute("SELECT quando, utm, comissao, pedidos, itens FROM painel_conversoes "
                           "WHERE quando>=? AND pedidos>0", (int(inicio),)).fetchall()


def _primeiro_post() -> float | None:
    with sqlite3.connect(config.BANCO) as con:
        v = con.execute("SELECT MIN(quando) FROM postados WHERE id NOT LIKE 'relatorio:%'").fetchone()
    return v[0] if v and v[0] else None


def gerar() -> dict:
    tz = _tz()
    agora = datetime.now(tz)
    hoje0 = agora.replace(hour=0, minute=0, second=0, microsecond=0)
    # Histórico completo (para o menu de meses), no mínimo 30 dias e no máximo ~2 anos.
    primeiro = _primeiro_post()
    inicio = hoje0 - timedelta(days=DIAS - 1)
    if primeiro:
        p0 = datetime.fromtimestamp(primeiro, tz).replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        inicio = max(min(inicio, p0), hoje0 - timedelta(days=730))
    ndias = (hoje0 - inicio).days + 1
    dias = [(inicio + timedelta(days=i)).strftime("%Y-%m-%d") for i in range(ndias)]

    posts = _posts(inicio.timestamp(), agora.timestamp() + 60)
    # A Shopee devolve no máximo uns 3 meses: busca os últimos 89 dias e guarda; o resto vem do SQLite.
    conv, motivo_shopee = _conversoes(max(inicio.timestamp(), (hoje0 - timedelta(days=89)).timestamp()),
                                      agora.timestamp())
    if conv:
        _guardar_conversoes(conv)
    guardadas = _conversoes_guardadas(inicio.timestamp())
    tem_shopee = conv is not None or bool(guardadas)

    d = {k: {"data": k, "posts": 0, "cliques": None, "pedidos": 0 if tem_shopee else None,
             "comissao": 0.0 if tem_shopee else None, "membros": None, "seguidores_ig": None,
             "alcance_ig": None, "visitas_landing": None, "cliques_botao": None} for k in dias}
    # detalhe por dia, loja e formato: a página soma o período escolhido no menu
    det = defaultdict(lambda: [0, 0, 0.0])  # (dia, loja, formato) -> posts, pedidos, comissão
    vendas = []  # [dia, produto, loja, formato, quantidade, comissão]

    for p in posts:
        k = _dia(p["quando"])
        if k not in d:
            continue
        if not p["id"].startswith("top:"):
            d[k]["posts"] += 1
        det[(k, _loja(p), NOMES_FORMATO.get(p["formato"], p["formato"]))][0] += 1

    for quando, utm, com, n, itens_json in guardadas:
        k = _dia(quando)
        if k not in d:
            continue
        fmt = NOMES_FORMATO.get(_sub(utm)[0], "Sem formato")
        d[k]["pedidos"] += n
        d[k]["comissao"] += com
        det[(k, "Shopee", fmt)][1] += n
        det[(k, "Shopee", fmt)][2] += com
        itens = json.loads(itens_json or "[]")
        for it in itens:
            c = float(it["comissao"]) if it.get("comissao") not in (None, "") else com / len(itens)
            vendas.append([k, it["nome"], "Shopee", fmt, it["qtd"], round(c, 2)])

    hoje = agora.strftime("%Y-%m-%d")
    membros = _serie_membros(hoje, _membros_hoje())
    for k in dias:
        d[k]["membros"] = membros.get(k)
        if d[k]["comissao"] is not None:
            d[k]["comissao"] = round(d[k]["comissao"], 2)

    ultimo = max((p["quando"] for p in posts), default=None)
    fila_hoje, fila_velha = _fila()
    try:
        uso = shutil.disk_usage(Path(config.BANCO).parent)
        disco = round(uso.used / uso.total * 100)
    except Exception:  # noqa: BLE001
        disco = None

    dados = {
        "exemplo": False,
        "atualizado_em": agora.isoformat(timespec="seconds"),
        "fontes": {
            "robo": "posts: tabela postados do robô (SQLite na VPS)",
            "shopee": "pedidos e comissão: relatório de conversões da Shopee (Open API), guardado mês a mês"
                      if conv is not None else f"Shopee: {motivo_shopee}",
            "cliques": "cliques: a Open API da Shopee não informa cliques; ver no painel de afiliado",
            "instagram": "Instagram: fora do painel (sem API do Metricool, decisão do dono em 01/12)",
            "manual": "Amazon e Mercado Livre: sem relatório automático de vendas (só os posts)",
        },
        "metas": METAS,
        "lojas": {"Shopee": "automático" if tem_shopee else "sem relatório ainda",
                  "Amazon": "sem relatório automático", "Mercado Livre": "sem relatório automático"},
        "diario": [d[k] for k in dias],
        "detalhe": [[k, lj, fm, v[0], v[1] if lj == "Shopee" and tem_shopee else None,
                     round(v[2], 2) if lj == "Shopee" and tem_shopee else None]
                    for (k, lj, fm), v in sorted(det.items())],
        "vendas": vendas,
        "saude": {"robo_ligado": True, "whatsapp_conectado": _whatsapp_ok(),
                  "ultimo_post": datetime.fromtimestamp(ultimo, tz).isoformat(timespec="seconds") if ultimo else None,
                  "fila_hoje": fila_hoje, "fila_data_velha": fila_velha,
                  "erros_24h": len(relatorio.ERROS), "disco_pct": disco},
        "status": _status(),
    }
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    tmp = SAIDA.with_suffix(".tmp")
    tmp.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(SAIDA)  # troca atômica: a página nunca lê um arquivo pela metade
    return dados


_ULTIMA = [0.0]


def gerar_se_for_hora() -> bool:
    minutos = float(os.getenv("PAINEL_MINUTOS", "30"))
    if minutos <= 0 or time.time() - _ULTIMA[0] < minutos * 60:
        return False
    _ULTIMA[0] = time.time()
    gerar()
    return True
