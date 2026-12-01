"""Lê o STATUS.md e devolve as frentes (A, A2, A3, B, C, E, F, D) para o painel.

Uso: python3 painel/etapas_do_status.py [caminho/STATUS.md]  -> imprime JSON
"""
import json
import re
import sys
from pathlib import Path

SIT = {"✅": "feito", "⏳": "aguardando", "👉": "proximo", "⬜": "a_fazer"}


def _limpa(t: str) -> str:
    t = re.sub(r"\*\*|`", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    return t.strip()


def ler(caminho: Path) -> list:
    frentes, atual = [], None
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## ([A-Z]\d?)\. (.+)$", linha)
        if m:
            atual = {"id": m.group(1), "titulo": _limpa(m.group(2).split(" — ")[0]), "proximo": "", "itens": []}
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
