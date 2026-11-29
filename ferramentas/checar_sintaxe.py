#!/usr/bin/env python3
"""Checa a sintaxe de um .py logo depois de Edit/Write (hook PostToolUse). Só AVISA, nunca bloqueia.

Usa compile() (não grava __pycache__). Não checa `bpy` nem imports: só a sintaxe. Protege a fila do PC:
um worker.py com erro de sintaxe derrubaria o renderizador em loop.
"""
import json, sys


def main():
    try:
        dados = json.load(sys.stdin)
        caminho = str((dados.get("tool_input") or {}).get("file_path", ""))
        if not caminho.endswith(".py"):
            return 0
        with open(caminho, "rb") as f:
            fonte = f.read()
        compile(fonte, caminho, "exec")
        return 0
    except SyntaxError as e:
        msg = (f"ERRO DE SINTAXE em {e.filename}, linha {e.lineno}: {e.msg}. Corrija antes do commit "
               f"(um worker.py/compor.py/cena quebrado só aparece no PC, depois da fila).")
        print(json.dumps({"systemMessage": msg,
                          "hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": msg}},
                         ensure_ascii=False))
        return 0
    except Exception:
        return 0


if __name__ == "__main__":
    sys.exit(main())
