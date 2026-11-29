#!/usr/bin/env python3
"""Trava do mural antes do `git push` (V23, hook PreToolUse em Bash).

Se o comando tem `git push`, roda ferramentas/conferir_mural.py. Se ele falhar (mudança de processo
sem entrada nova no mural), BLOQUEIA o push (exit 2) e mostra o motivo. Qualquer outro comando passa.
Os pushes do worker do PC não passam pelo Claude e não são afetados.
"""
import json, os, re, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PUSH = re.compile(r"(^|[\s;&|(])git(\s+-[-\w]+(=\S+)?|\s+-C\s+\S+|\s+-c\s+\S+)*\s+push(\s|$)")


def main():
    try:
        dados = json.load(sys.stdin)
        cmd = str((dados.get("tool_input") or {}).get("command", ""))
    except Exception:
        return 0
    if not PUSH.search(cmd):
        return 0
    raiz = os.path.dirname(AQUI)
    try:
        r = subprocess.run([sys.executable, os.path.join(AQUI, "conferir_mural.py")], cwd=raiz,
                           capture_output=True, text=True, timeout=60)
    except Exception as e:
        print(f"aviso (antes_do_push): não consegui rodar o conferir_mural.py ({e!r}); deixei passar.", file=sys.stderr)
        return 0
    if r.returncode == 0:
        return 0
    print("BLOQUEADO: o push mexe em processo sem entrada nova no mural (ferramentas/conferir_mural.py, V23).",
          file=sys.stderr)
    print((r.stdout + r.stderr).strip(), file=sys.stderr)
    print("Escreva a entrada '## AAAA-MM-DD — título' em docs/mural-de-mudancas.md, faça o commit e repita o push.",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
