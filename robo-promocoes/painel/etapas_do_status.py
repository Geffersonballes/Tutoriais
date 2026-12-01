"""Lê o STATUS.md e devolve as frentes (A, A2, A3, B, C, E, F, D) para o painel.

Uso: python3 painel/etapas_do_status.py [caminho/STATUS.md]  -> imprime JSON
"""
import json
import re
import sys
from pathlib import Path

SIT = {"✅": "feito", "⏳": "aguardando", "👉": "proximo", "⬜": "a_fazer"}


# Nada de identificador de grupo, link de WhatsApp, telefone ou tag de afiliado no painel.
_SENSIVEL = [
    (re.compile(r"\s*`?\d{10,}@g\.us`?"), ""),
    (re.compile(r"\s*\(?`?(https?://)?wa\.me/\S+`?\)?"), ""),
    (re.compile(r"\(tag [^)]*\)"), ""),
    (re.compile(r"\btag [\w-]+-\d+\b"), ""),
    (re.compile(r"\+?\d[\d ().-]{9,}\d"), "[número oculto]"),
]


def _limpa(t: str) -> str:
    for rx, novo in _SENSIVEL:
        t = rx.sub(novo, t)
    t = re.sub(r"\*\*|`", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    return re.sub(r"\s{2,}", " ", t).replace(" ,", ",").strip()


def ler(caminho: Path) -> list:
    frentes, atual = [], None
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## ([A-Z]\d?)\. (.+)$", linha)
        if m:
            atual = {"id": m.group(1), "titulo": re.sub(r"\s*\(sessão [^)]*\)", "", _limpa(m.group(2).split(" — ")[0])), "proximo": "", "itens": []}
            frentes.append(atual)
            continue
        if not atual:
            continue
        if linha.startswith("**Próximo passo:**"):
            atual["proximo"] = _limpa(linha.split(":**", 1)[1])
            continue
        m = re.match(r"^- (✅|⏳|👉|⬜) (.+)$", linha)
        if m:
            texto = m.group(2)
            resp = ""
            r = re.search(r" — resp\.: (.+)$", texto)
            if r:
                resp, texto = _limpa(r.group(1)), texto[: r.start()]
            texto = re.split(r" — revisão:", texto)[0]
            atual["itens"].append({"sit": SIT[m.group(1)], "texto": _limpa(texto), "resp": resp})
    return frentes


if __name__ == "__main__":
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "STATUS.md"
    print(json.dumps(ler(base), ensure_ascii=False, indent=1))
