"""Histórico em SQLite para não repetir ofertas."""
import re
import sqlite3
import time
import unicodedata
from pathlib import Path

from . import config


def _con() -> sqlite3.Connection:
    Path(config.BANCO).parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(config.BANCO)
    con.execute("""CREATE TABLE IF NOT EXISTS postados (
        id TEXT, grupo TEXT, quando INTEGER, nome TEXT, preco REAL, link TEXT)""")
    try:
        con.execute("ALTER TABLE postados ADD COLUMN formato TEXT")
    except sqlite3.OperationalError:
        pass  # coluna já existe
    return con


def ja_postado(oferta_id: str) -> bool:
    limite = time.time() - config.NAO_REPETIR_DIAS * 86400
    with _con() as con:
        return con.execute("SELECT 1 FROM postados WHERE id=? AND quando>? LIMIT 1",
                           (oferta_id, limite)).fetchone() is not None


def registrar(oferta: dict, grupo: str, formato: str = "") -> None:
    with _con() as con:
        con.execute("INSERT INTO postados (id, grupo, quando, nome, preco, link, formato) "
                    "VALUES (?,?,?,?,?,?,?)",
                    (oferta["id"], grupo, int(time.time()), oferta["nome"],
                     oferta["preco"], oferta["link"], formato))


def postados_periodo(inicio: float, fim: float) -> list[dict]:
    with _con() as con:
        linhas = con.execute(
            "SELECT id, grupo, nome, formato FROM postados WHERE quando>=? AND quando<? ORDER BY quando",
            (int(inicio), int(fim))).fetchall()
    return [dict(zip(("id", "grupo", "nome", "formato"), l)) for l in linhas]


def postados_desde(inicio: float, grupo: str) -> list[dict]:
    with _con() as con:
        linhas = con.execute(
            "SELECT id, nome, preco, link, formato, quando FROM postados "
            "WHERE grupo=? AND quando>=? ORDER BY quando", (grupo, int(inicio))).fetchall()
    return [dict(zip(("id", "nome", "preco", "link", "formato", "quando"), l)) for l in linhas]


# --- Produto parecido (mesmo produto de outro vendedor ou anúncio) ---
_VAZIAS = set("""de da do das dos e com para pra p sem em no na nos nas o a os as um uma kit cm ml mm g kg un
unid unidades pecas peca pcs pc novo nova original promocao oferta frete gratis envio imediato pronta entrega""".split())


def palavras_do_nome(nome: str) -> set[str]:
    """Palavras que identificam o produto (sem acento, sem números, sem palavras vazias)."""
    t = unicodedata.normalize("NFKD", (nome or "").lower()).encode("ascii", "ignore").decode()
    return {w for w in re.findall(r"[a-z]{3,}", t) if w not in _VAZIAS}


def semelhanca(a: str, b: str) -> float:
    pa, pb = palavras_do_nome(a), palavras_do_nome(b)
    if not pa or not pb:
        return 0.0
    return len(pa & pb) / min(len(pa), len(pb))


def recentes(horas: float) -> list[dict]:
    limite = time.time() - horas * 3600
    with _con() as con:
        linhas = con.execute("SELECT DISTINCT id, nome, quando FROM postados WHERE quando>? "
                             "AND id NOT LIKE 'top:%' AND id NOT LIKE 'boasvindas:%' AND id NOT LIKE 'relatorio:%' "
                             "ORDER BY quando DESC",
                             (limite,)).fetchall()
    return [dict(zip(("id", "nome", "quando"), l)) for l in linhas]


def parecido_postado(nome: str, ultimos: list[dict] | None = None) -> dict | None:
    """Post dos últimos PARECIDO_DIAS com o mesmo produto (nome quase igual), mesmo que de outro vendedor."""
    if ultimos is None:
        ultimos = recentes(config.PARECIDO_DIAS * 24)
    for p in ultimos:
        if semelhanca(nome, p["nome"]) >= config.PARECIDO_LIMITE:
            return p
    return None
