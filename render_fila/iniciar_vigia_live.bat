@echo off
title Vigia da live do Gaules - Peca por Peca
cd /d C:\Render\vigia_live\Tutoriais
:loop
echo [%date% %time%] atualizando o repositorio...
git pull -q --rebase origin claude/nifty-noether-jtt32a
echo [%date% %time%] ligando o vigia (grava a live e manda os cortes para a nuvem)...
python ferramentas\live_cortes\gaules_live.py gaules C:\Render\live_gaules --enviar C:\Render\vigia_live\Tutoriais >> C:\Render\live_gaules.log 2>&1
echo [%date% %time%] o vigia parou. Reiniciando em 30 segundos (feche esta janela para desligar)...
timeout /t 30 /nobreak >nul
goto loop
