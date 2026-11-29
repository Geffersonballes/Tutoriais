@echo off
rem Desfaz o instalar_automatico.bat (as tarefas agendadas). A energia volta ao padrao do Windows.
schtasks /delete /f /tn "PecaPorPeca - abrir render"
schtasks /delete /f /tn "PecaPorPeca - vigia do render"
powercfg /change standby-timeout-ac 30
echo Tarefas removidas.
pause
