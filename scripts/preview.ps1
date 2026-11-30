param([int]$Port = 8000)
$ErrorActionPreference = 'Stop'
$taskRoot = Split-Path -Parent $PSScriptRoot
$taskPython = Join-Path $taskRoot '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $taskPython)) { throw '请先运行 powershell -File scripts\setup.ps1。' }
Push-Location -LiteralPath $taskRoot
try {
    & $taskPython -m zensical serve --dev-addr "127.0.0.1:$Port"
    if ($LASTEXITCODE -ne 0) { throw '预览服务退出。请检查报错或换用其他端口。' }
} finally { Pop-Location }
