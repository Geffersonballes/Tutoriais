#!/usr/bin/env python3
"""Trava do STATUS (regras 26 e 27, aprovadas pelo dono em 29/11/2026, inspiradas no vídeo da Amanda Moita):
- todo item pendente (👉 ⏳ ⬜) diz quem faz: "resp.:";
- cada frente (## ) tem uma linha "**Próximo passo:**";
- todo item ✅ NOVO (no diff) traz "revisão:" (nota do promo-critico, travas OK ou aprovação do dono).
Uso: python3 robo-promocoes/ferramentas/conferir_status.py [--staged | --base REF]
"""
import argparse
import subprocess
import sys
from pathlib import Path

STATUS = "robo-promocoes/STATUS.md"


def conferir_texto(texto: str) -> list[str]:
    erros, secao, tem_proximo = [], None, True
    for n, l in enumerate(texto.splitlines(), 1):
        if l.startswith("## "):
            if secao and not tem_proximo:
                erros.append(f"frente '{secao}' sem **Próximo passo:**")
            secao, tem_proximo = l[3:].strip(), False
        elif l.startswith("**Próximo passo:**"):
            tem_proximo = True
        elif l.lstrip().startswith(("- 👉", "- ⏳", "- ⬜")) and "resp.:" not in l:
            erros.append(f"linha {n}: item pendente sem 'resp.:' → {l.strip()[:70]}")
    if secao and not tem_proximo:
        erros.append(f"frente '{secao}' sem **Próximo passo:**")
    return erros


def conferir_novos(diff: str) -> list[str]:
    return [f"✅ novo sem 'revisão:' → {l[1:].strip()[:70]}" for l in diff.splitlines()
            if l.startswith("+") and not l.startswith("+++") and l[1:].lstrip().startswith("- ✅") and "revisão:" not in l]


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--staged", action="store_true")
    g.add_argument("--base")
    a = ap.parse_args()
    raiz = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip())
    erros = conferir_texto((raiz / STATUS).read_text(encoding="utf-8"))
    alvo = ["--cached"] if a.staged else ([a.base] if a.base else None)
    if alvo:
        diff = subprocess.run(["git", "diff", *alvo, "--", STATUS], capture_output=True, text=True, cwd=raiz).stdout
        erros += conferir_novos(diff)
    if erros:
        print("status: FALHOU")
        for e in erros:
            print("  -", e)
        return 1
    print("status: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
