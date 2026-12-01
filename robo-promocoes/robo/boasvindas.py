"""Boas-vindas no PRÓPRIO GRUPO quando entra gente nova (pedido do dono em 01/12/2026, pela sessão Painel).

Regras combinadas: nunca no privado; no máximo 1 vez a cada 3 h por grupo e no máximo BOASVINDAS_MAX_DIA (2) por dia
(sugestão do promo-critico, mais restritiva); só dentro do horário de postagem; lista até 3 ofertas postadas hoje (sem
Amazon, regra 31); com menos de 2, manda só as boas-vindas, sem lista.
Sem webhook: compara o tamanho do grupo (listar_grupos) com o último tamanho visto.
"""
import sqlite3
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from . import config, historico, mensagem, whatsapp

INTERVALO_MIN_S = 3 * 3600
MAX_POR_DIA = int(__import__('os').getenv('BOASVINDAS_MAX_DIA', '2'))
# Desligada até o dono aprovar a prévia (condição da conformidade, 01/12/2026). Ligar: BOASVINDAS_ATIVO=sim no .env.
ATIVO = __import__('os').getenv('BOASVINDAS_ATIVO', 'nao').strip().lower() in ('sim', 's', 'true', '1')
PREFIXOS_FORA = ("top:", "relatorio:", "boasvindas:")


def _con() -> sqlite3.Connection:
    Path(config.BANCO).parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(config.BANCO)
    con.execute("CREATE TABLE IF NOT EXISTS boasvindas_estado (grupo TEXT PRIMARY KEY, tamanho INTEGER, ultimo_envio INTEGER)")
    return con


def _itens_de_hoje(grupo: str) -> list[dict]:
    tz = ZoneInfo(config.FUSO)
    inicio = datetime.now(tz).replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
    itens = [p for p in historico.postados_desde(inicio, grupo)
             if not p["id"].startswith(PREFIXOS_FORA) and p.get("formato") != "amazon"
             and "shopee" in (p["link"] or "") and p.get("preco")]  # só Shopee até o canal do ML ser confirmado
    return list({p["id"]: p for p in itens}.values())[-3:]


def verificar() -> list[str]:
    """Chamado no loop (dentro do horário). Devolve os grupos onde a boas-vindas foi postada.
    Usa só o TOTAL de membros do grupo; nunca lê, grava ou marca quem entrou (LGPD)."""
    if not ATIVO:
        return []
    tamanhos = {g.get("id"): int(g.get("size") or 0) for g in whatsapp.listar_grupos()}
    agora = int(time.time())
    candidatos = []
    with _con() as con:
        for grupo in config.GRUPOS:
            atual = tamanhos.get(grupo)
            if atual is None:
                continue
            linha = con.execute("SELECT tamanho, ultimo_envio FROM boasvindas_estado WHERE grupo=?", (grupo,)).fetchone()
            anterior, ultimo = linha or (None, 0)
            con.execute("INSERT OR REPLACE INTO boasvindas_estado VALUES (?,?,?)", (grupo, atual, ultimo or 0))
            if anterior is not None and atual > anterior and agora - (ultimo or 0) >= INTERVALO_MIN_S:
                candidatos.append(grupo)
    con.close()
    enviados = []
    tz = ZoneInfo(config.FUSO)
    inicio = datetime.now(tz).replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
    for grupo in candidatos:
        hoje = [p for p in historico.postados_desde(inicio, grupo) if p["id"].startswith("boasvindas:")]
        if len(hoje) >= MAX_POR_DIA:
            continue
        itens = _itens_de_hoje(grupo)
        if len(itens) < 2:
            itens = []
        whatsapp.enviar_texto(grupo, mensagem.boas_vindas(itens))
        historico.registrar({"id": f"boasvindas:{datetime.now(ZoneInfo(config.FUSO)):%Y-%m-%d-%H%M}",
                             "nome": "Boas-vindas", "preco": 0, "link": ""}, grupo, "boasvindas")
        with _con() as con:
            con.execute("UPDATE boasvindas_estado SET ultimo_envio=? WHERE grupo=?", (agora, grupo))
        con.close()
        enviados.append(grupo)
    return enviados


def previa_para_dono() -> str:
    """Manda a mensagem, como sairia agora, só para o WhatsApp do dono (teste em privado, sem tocar no grupo)."""
    if not config.DONO_NUMERO:
        raise SystemExit("Defina DONO_NUMERO no .env.")
    itens = _itens_de_hoje(config.GRUPOS[0]) if config.GRUPOS else []
    texto = mensagem.boas_vindas(itens if len(itens) >= 2 else [])
    whatsapp.enviar_texto(config.DONO_NUMERO, "🧪 *PRÉVIA da boas-vindas* (só você recebeu)\n\n" + texto)
    return texto
