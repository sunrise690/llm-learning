$ErrorActionPreference = 'Stop'
$taskRoot = Split-Path -Parent $PSScriptRoot
$taskPython = Join-Path $taskRoot '.venv\Scripts\python.exe'
Push-Location -LiteralPath $taskRoot
try {
    & $taskPython -m zensical build --clean
    if ($LASTEXITCODE -ne 0) { throw '网站构建失败。' }
    & $taskPython scripts/check_site.py
    if ($LASTEXITCODE -ne 0) { throw '站内链接检查失败。' }
} finally { Pop-Location }
