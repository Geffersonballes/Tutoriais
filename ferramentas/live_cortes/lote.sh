#!/bin/bash
# uso: lote.sh <pasta_de_trabalho>  → revisa de uma vez todos os cortes ainda não vistos (análise em lote, dono 05/12)
# depois de decidir cada um:  touch <pasta>/raw/<nome>.visto
W="$1"; D="$(dirname "$(realpath "$0")")"; n=0
(cd "$D/../.." && git fetch -q origin claude/nifty-noether-jtt32a && git merge -q --no-edit FETCH_HEAD) || echo "aviso: git fetch falhou"
python3 -I "$D/baixar_cortes_pc.py" "$W"
for f in "$W"/raw/*.mp4; do
  b="${f%.mp4}"; [ -e "$b.visto" ] && continue; n=$((n+1))
  echo "=== $(basename "$f")  $(python3 -c "import json;m=json.load(open('$b.meta.json'));print('risadas',m['score'])")"
  bash "$D/review.sh" "$f" 2>&1 | tail -n +2
done
echo "pendentes: $n  | descartados pela PGL: $(ls "$W"/raw/pgl/*.mp4 2>/dev/null | wc -l)"
