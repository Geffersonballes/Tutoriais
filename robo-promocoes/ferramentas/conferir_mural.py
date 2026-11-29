#!/usr/bin/env python3
"""Trava do mural: toda mudança de PROCESSO precisa de uma entrada nova no mural de mudanças.

Falha (código 1) se o diff mexer em CLAUDE.md, no PLANO, no registro de processos, em .claude/agents/,
.claude/skills/ ou em robo-promocoes/ferramentas/ sem adicionar uma linha "## " nova em
robo-promocoes/docs/mural-de-mudancas.md.

Uso:
  python3 robo-promocoes/ferramentas/conferir_mural.py --staged        # antes do commit (o que está no git add)
  python3 robo-promocoes/ferramentas/conferir_mural.py --base origin/x  # tudo desde uma referência
"""
import argparse
import subprocess
import sys

MURAL = "robo-promocoes/docs/mural-de-mudancas.md"
VIGIADOS = ("CLAUDE.md", "robo-promocoes/PLANO.md", "robo-promocoes/docs/processos.md",
            ".claude/agents/", ".claude/skills/", "robo-promocoes/ferramentas/")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--staged", action="store_true")
    g.add_argument("--base")
    a = ap.parse_args()
    alvo = ["--cached"] if a.staged or not a.base else [a.base]
    arquivos = [f for f in git("diff", "--name-only", *alvo).splitlines() if f]
    mexidos = [f for f in arquivos if f != MURAL and (f in VIGIADOS or f.startswith(VIGIADOS))]
    if not mexidos:
        print("mural: OK (nenhuma mudança de processo)")
        return 0
    novas = [l for l in git("diff", *alvo, "--", MURAL).splitlines()
             if l.startswith("+## ") and not l.startswith("+++")]
    if novas:
        print(f"mural: OK ({len(novas)} entrada(s) nova(s) para {len(mexidos)} arquivo(s) de processo)")
        return 0
    print("mural: FALHOU. Você mexeu em processo sem escrever no mural:")
    for f in mexidos:
        print("  -", f)
    print(f"Adicione uma entrada '## AAAA-MM-DD — título' em {MURAL} (o que é, no que ajuda, o que muda para cada um).")
    return 1


if __name__ == "__main__":
    sys.exit(main())
