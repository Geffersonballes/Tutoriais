@echo off
title Renderizador Peca por Peca
cd /d C:\Render\Tutoriais
:loop
echo [%date% %time%] atualizando o repositorio...
git fetch -q origin claude/nifty-noether-jtt32a
git merge -q --no-edit FETCH_HEAD
echo [%date% %time%] ligando o renderizador...
python render_fila\worker.py
echo [%date% %time%] o renderizador parou. Reiniciando em 30 segundos (feche esta janela para desligar)...
timeout /t 30 /nobreak >nul
goto loop
