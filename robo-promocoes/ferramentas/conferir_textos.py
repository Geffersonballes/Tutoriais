#!/usr/bin/env python3
"""Trava das regras de texto da marca (decididas pelo dono):
- não usar "amiga(s)" (25/11/2026: público aberto a todos);
- sem urgência ou escassez falsa (o robô não sabe se o estoque acaba);
- os textos do grupo precisam avisar que os links são de afiliado;
- se citarem a Amazon, precisam da frase de Associado (regra da Amazon, 29/11/2026).
Confere robo/frases.py (as frases que o robô sorteia) e textos-do-grupo.md (só os blocos ``` que vão para o WhatsApp).
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PROIBIDO = [
    (r"\bamig[ao]s?\b", 'não usar "amigas"'),
    (r"\bcorre que\b|\bcorra\b", "urgência falsa"),
    (r"últimas unidades|só hoje|acaba em|não dura|some rápido|pode acabar|esgota", "urgência ou escassez falsa"),
]


def blocos_md(texto: str) -> list[str]:
    return re.findall(r"```(.*?)```", texto, flags=re.S)


def conferir(textos: dict[str, str]) -> list[str]:
    erros = []
    for origem, t in textos.items():
        for padrao, motivo in PROIBIDO:
            for m in re.finditer(padrao, t, flags=re.I):
                trecho = t[max(0, m.start() - 25): m.end() + 25].replace("\n", " ")
                erros.append(f"{origem}: {motivo}: …{trecho}…")
    return erros


def main() -> int:
    sys.path.insert(0, str(RAIZ))
    from robo import frases
    textos = {f"frases.py[{i}]": f for i, f in enumerate(frases.PADRAO + frases.PERGUNTA)}
    grupo = RAIZ / "textos-do-grupo.md"
    blocos = blocos_md(grupo.read_text(encoding="utf-8")) if grupo.exists() else []
    textos.update({f"textos-do-grupo.md[bloco {i + 1}]": b for i, b in enumerate(blocos)})
    erros = conferir(textos)
    descricoes = [b for b in blocos if "Somente administradores" in b or "Regrinhas" in b]
    if descricoes and not all("afiliado" in b.lower() for b in descricoes):
        erros.append("textos-do-grupo.md: descrição do grupo sem o aviso de link de afiliado")
    amazon = [b for b in descricoes if "amazon" in b.lower()]
    if amazon and not all("associado da amazon" in b.lower() for b in amazon):
        erros.append('textos-do-grupo.md: cita a Amazon sem a frase "Como Associado da Amazon, ganho com compras qualificadas"')
    if erros:
        print("textos: FALHOU")
        for e in erros:
            print("  -", e)
        return 1
    print(f"textos: OK ({len(textos)} textos conferidos)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
