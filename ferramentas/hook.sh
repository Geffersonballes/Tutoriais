#!/bin/sh
# Wrapper portátil das travas (hooks do .claude/settings.json).
# Uso: sh "$CLAUDE_PROJECT_DIR/ferramentas/hook.sh" <script.py>
# Acha UM Python 3 que funcione (python3 na nuvem; python no Windows, onde "python3" pode ser o atalho
# falso da Microsoft Store) e roda o script UMA vez só, repassando a entrada padrão (o JSON do hook)
# e o código de saída (2 = bloqueia de propósito; não tenta de novo com outro Python).
# Sem Python nenhum: avisa e deixa passar (exit 0) para não travar a sessão.
D=$(dirname "$0")
for P in python3 python py; do
  if "$P" -c "import sys; sys.exit(0 if sys.version_info[0] == 3 else 1)" </dev/null >/dev/null 2>&1; then
    exec "$P" "$D/$1"
  fi
done
echo "aviso: Python 3 não encontrado; a trava $1 não rodou" >&2
exit 0
