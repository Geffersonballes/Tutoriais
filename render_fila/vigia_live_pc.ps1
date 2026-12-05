# Confere a cada 10 min (tarefa "PecaPorPeca - conferir vigia da live") se o vigia da live esta rodando; se nao, abre.
$raiz = "C:\Render\vigia_live\Tutoriais"
$procs = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue |
  Where-Object { $_.CommandLine -match "iniciar_vigia_live\.bat" -or $_.CommandLine -match "gaules_live\.py" }
if (-not $procs) {
  Add-Content "C:\Render\vigia_live\vigia_live_pc.log" "[$(Get-Date -Format s)] vigia parado: abrindo iniciar_vigia_live.bat"
  Start-Process -FilePath "cmd.exe" -ArgumentList "/c", "`"$raiz\render_fila\iniciar_vigia_live.bat`"" -WorkingDirectory $raiz -WindowStyle Minimized
}
