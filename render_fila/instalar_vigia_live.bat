@echo off
rem ============================================================
rem  Peca por Peca - vigia da live do Gaules no PC (dono, 05/12).
rem  Rode UMA vez (duplo clique). Ele:
rem  1) instala o streamlink (grava a live da Kick);
rem  2) cria um clone proprio em C:\Render\vigia_live (para nao
rem     brigar com o renderizador no git);
rem  3) abre o vigia ao entrar no Windows e confere a cada 10 min.
rem  Para desfazer: render_fila\desinstalar_vigia_live.bat
rem ============================================================
title Instalando vigia da live
echo [1/4] Instalando o streamlink...
python -m pip install -q --upgrade streamlink numpy
echo [2/4] Clone proprio do repositorio em C:\Render\vigia_live...
if not exist C:\Render\vigia_live\Tutoriais (
  mkdir C:\Render\vigia_live
  git clone -q --depth 20 -b claude/nifty-noether-jtt32a https://github.com/Geffersonballes/Tutoriais.git C:\Render\vigia_live\Tutoriais
)
echo [3/4] Tarefa: abrir o vigia ao entrar no Windows...
schtasks /create /f /tn "PecaPorPeca - abrir vigia da live" /sc onlogon /delay 0002:00 /it ^
  /tr "powershell -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File C:\Render\vigia_live\Tutoriais\render_fila\vigia_live_pc.ps1"
echo [4/4] Tarefa: conferir a cada 10 min e reabrir se tiver fechado...
schtasks /create /f /tn "PecaPorPeca - conferir vigia da live" /sc minute /mo 10 /it ^
  /tr "powershell -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File C:\Render\vigia_live\Tutoriais\render_fila\vigia_live_pc.ps1"
echo.
echo Pronto. Abrindo o vigia agora...
powershell -NoProfile -ExecutionPolicy Bypass -File C:\Render\vigia_live\Tutoriais\render_fila\vigia_live_pc.ps1
pause
