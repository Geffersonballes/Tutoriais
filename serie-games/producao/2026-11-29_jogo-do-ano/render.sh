#!/bin/bash
# Plano B (nuvem): render completo em 2 metades dentro da trava de CPU (PASSO=2, 8 amostras). Retomada: rode de novo.
cd /home/user/Tutoriais
P=serie-games/producao/2026-11-29_jogo-do-ano
C=tiktok-geopolitica/motor/cena_jogo_do_ano.py
echo NA_FILA $(date) >> $P/render_estado.txt
flock /tmp/render.lock bash -c "echo INICIO \$(date) >> $P/render_estado.txt; PASSO=2 AMOSTRAS=8 blender -b --factory-startup -P $C -- $P range 1,955 > $P/render_a.log 2>&1 & PASSO=2 AMOSTRAS=8 blender -b --factory-startup -P $C -- $P range 957,1913 > $P/render_b.log 2>&1 & wait; echo FIM \$(date) >> $P/render_estado.txt"
