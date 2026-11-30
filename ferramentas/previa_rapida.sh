#!/bin/bash
# Prévia relâmpago (P8, aprovada pelo dono em 30/11) para a Parte 1 (Negócio e Automação), na nuvem.
# 360x640, 4 amostras, 1 quadro a cada 3, 2 processos do Blender em paralelo, e depois compor.py previa.
# Serve para o dono aprovar ritmo e textos no mesmo dia. A prévia boa (540x960, 8 amostras, passo 2) só se ele pedir.
# Uso: bash ferramentas/previa_rapida.sh <pasta da produção>
set -e
P=$(cd "$1" && pwd); cd "$P"
N=$(blender -b -P cena.py -- quadros 2>/dev/null | awk '/^FRAMES/{print $2}')
[ -n "$N" ] || { echo "a cena não informou FRAMES (modo 'quadros' no cena.py)"; exit 1; }
M=$(( (N / 2) / 3 * 3 + 1 ))   # início da 2ª metade, no mesmo passo (1, 4, 7, ...)
# nada é apagado: a prévia anterior (quadros e vídeo) fica guardada com sufixo _anterior
if [ -d frames_previa ]; then rm -rf frames_previa_anterior; mv frames_previa frames_previa_anterior; fi
[ -f previa.mp4 ] && mv -f previa.mp4 previa_anterior.mp4
mkdir -p frames_previa
PREVIA=1 RES=360x640 AMOSTRAS=4 blender -b -P cena.py -- render 1 $((M - 3)) 3 > previa_rapida_a.log 2>&1 &
PREVIA=1 RES=360x640 AMOSTRAS=4 blender -b -P cena.py -- render $M "$N" 3 > previa_rapida_b.log 2>&1 &
wait
echo "quadros: $(ls frames_previa | wc -l) de ~$(( N / 3 ))"
python3 compor.py previa | tail -1
mv -f previa.mp4 previa_rapida.mp4 && [ -f previa_anterior.mp4 ] && mv -f previa_anterior.mp4 previa.mp4
echo "ok: $P/previa_rapida.mp4"
