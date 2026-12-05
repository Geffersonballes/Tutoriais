@echo off
schtasks /delete /f /tn "PecaPorPeca - abrir vigia da live"
schtasks /delete /f /tn "PecaPorPeca - conferir vigia da live"
echo Tarefas removidas. Feche a janela "Vigia da live do Gaules" para desligar agora.
pause
