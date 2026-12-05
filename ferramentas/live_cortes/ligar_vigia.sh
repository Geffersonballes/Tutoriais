#!/bin/bash
# uso: ligar_vigia.sh <pasta_de_trabalho> [canal]  → liga o vigia da live se não estiver rodando (sobrevive ao fim da conversa)
W="$1"; CH="${2:-gaules}"; mkdir -p "$W"
D="$(dirname "$(realpath "$0")")"
if pgrep -f "gaules_live.py $CH" >/dev/null; then echo "vigia já rodando"; exit 0; fi
cd "$D" && nohup setsid python3 -I gaules_live.py "$CH" "$W" >> "$W/live.log" 2>&1 < /dev/null &
sleep 3; pgrep -f "gaules_live.py $CH" >/dev/null && echo "vigia ligado" || echo "ERRO ao ligar vigia"
