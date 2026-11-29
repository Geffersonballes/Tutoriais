@echo off
rem ============================================================
rem  Peca por Peca - deixa o render do PC 100% automatico.
rem  Rode UMA vez (duplo clique). Nao precisa ser administrador.
rem  1) PC nao entra mais em suspensao/hibernacao na tomada
rem     (a tela ainda apaga sozinha em 15 min).
rem  2) Abre o renderizador ao entrar no Windows.
rem  3) A cada 10 min confere se ele esta aberto; se nao, abre.
rem  Para desfazer: render_fila\desinstalar_automatico.bat
rem ============================================================
title Instalando render automatico
cd /d C:\Render\Tutoriais

echo [1/3] Energia: sem suspensao e sem hibernacao na tomada...
powercfg /change standby-timeout-ac 0
powercfg /change hibernate-timeout-ac 0
powercfg /change monitor-timeout-ac 15

echo [2/3] Tarefa: abrir o renderizador ao entrar no Windows...
schtasks /create /f /tn "PecaPorPeca - abrir render" /sc onlogon /delay 0001:00 /it ^
  /tr "powershell -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File C:\Render\Tutoriais\render_fila\vigia_pc.ps1"

echo [3/3] Tarefa: conferir a cada 10 min e reabrir se tiver fechado...
schtasks /create /f /tn "PecaPorPeca - vigia do render" /sc minute /mo 10 /it ^
  /tr "powershell -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File C:\Render\Tutoriais\render_fila\vigia_pc.ps1"

echo.
echo Pronto. Abrindo o renderizador agora...
powershell -NoProfile -ExecutionPolicy Bypass -File C:\Render\Tutoriais\render_fila\vigia_pc.ps1
echo Se ja existir um atalho do iniciar_render.bat em shell:startup, pode apagar: a tarefa faz o mesmo sem abrir duas janelas.
pause
