@echo off
title Claude Code - Remote Control (Render)
cd /d C:\Render\Tutoriais
:loop
call claude.cmd remote-control
echo [%date% %time%] o Claude parou. Reiniciando em 30 segundos (feche esta janela para desligar)...
timeout /t 30 /nobreak >nul
goto loop
