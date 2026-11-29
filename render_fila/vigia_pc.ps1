# Vigia do renderizador no PC do dono.
# Roda a cada 10 min (tarefa agendada "PecaPorPeca - vigia do render").
# Se o renderizador (iniciar_render.bat / worker.py) nao estiver rodando, abre de novo.
$raiz = "C:\Render\Tutoriais"
$log  = Join-Path $raiz "render_fila\vigia_pc.log"
$procs = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue |
  Where-Object { $_.CommandLine -match "iniciar_render\.bat" -or $_.CommandLine -match "worker\.py" }
if (-not $procs) {
  Add-Content $log "[$(Get-Date -Format s)] renderizador parado: abrindo iniciar_render.bat"
  Start-Process -FilePath "cmd.exe" -ArgumentList "/c", "`"$raiz\render_fila\iniciar_render.bat`"" -WorkingDirectory $raiz
}
