#!/usr/bin/env python3
"""Trava do mural: mudança de processo sem entrada nova no mural de mudanças → falha.

Confere o que mudou desde a base (padrão: o ramo remoto, via merge-base), mais o que está
staged, não staged e não rastreado. Se algum arquivo de processo mudou e o
docs/mural-de-mudancas.md não ganhou uma linha nova começando com "## ", sai com código 1.

Uso:
  python3 ferramentas/conferir_mural.py                 # base = origin/claude/nifty-noether-jtt32a
  python3 ferramentas/conferir_mural.py --base HEAD~3   # outra base
  python3 ferramentas/conferir_mural.py HEAD~1          # idem, base como 1º argumento
Se a base não existir (ex.: sem o ramo remoto), usa HEAD~1.
"""
import subprocess, sys, os

RAMO = "origin/claude/nifty-noether-jtt32a"
MURAL = "docs/mural-de-mudancas.md"
# Arquivos de processo (docs do fluxo das séries desta sessão + regras + agentes + skills + travas)
VIGIADOS_EXATOS = {"CLAUDE.md", "docs/processos.md", "automacao-ia/LEIA.md", "empreendedorismo/LEIA.md",
                   "empreendedorismo/COMO_AGENDAR.md", "empreendedorismo/BANCOS_DE_MIDIA.md",
                   "empreendedorismo/PROXIMA_SESSAO.md",
                   # Parte 2 (games e guerra): docs do fluxo de render e do Kwai
                   "render_fila/LEIA.md", "kwai/LEIA.md",
                   # hooks (travas automáticas) do Claude Code
                   ".claude/settings.json"}
VIGIADOS_PASTAS = (".claude/agents/", ".claude/skills/", "ferramentas/")

def git(*a):
    r = subprocess.run(["git", *a], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""

def vigiado(p):
    return p in VIGIADOS_EXATOS or p.startswith(VIGIADOS_PASTAS)

def main():
    args = sys.argv[1:]
    if "--base" in args:
        base = args[args.index("--base") + 1]
    elif args and not args[0].startswith("-"):
        base = args[0]
    else:
        base = RAMO
    os.chdir(git("rev-parse", "--show-toplevel").strip() or ".")
    if not git("rev-parse", "--verify", "--quiet", base + "^{commit}").strip():
        print(f"aviso: base '{base}' não existe; usando HEAD~1")
        base = "HEAD~1"
    mb = git("merge-base", base, "HEAD").strip() or base
    mudados = set(git("diff", "--name-only", mb).split())            # commits + staged + não staged
    novos = set(git("ls-files", "--others", "--exclude-standard").split())
    mudados |= novos
    processo = sorted(p for p in mudados if vigiado(p))
    if not processo:
        print("ok: nenhuma mudança de processo"); return 0
    if MURAL in novos:
        linhas = open(MURAL, encoding="utf-8").read().splitlines()
        entradas = [l for l in linhas if l.startswith("## ")]
    else:
        entradas = [l[1:] for l in git("diff", mb, "--", MURAL).splitlines() if l.startswith("+## ")]
    if entradas:
        print(f"ok: {len(processo)} arquivo(s) de processo mudaram e o mural tem {len(entradas)} entrada(s) nova(s):")
        for e in entradas: print("   ", e)
        return 0
    print("FALHA: mudança de processo sem entrada nova no mural.")
    for p in processo: print("   mudou:", p)
    print(f"Escreva '## AAAA-MM-DD — título' em {MURAL} (o que é, no que ajuda, o que muda para cada pessoa).")
    return 1

if __name__ == "__main__":
    sys.exit(main())
