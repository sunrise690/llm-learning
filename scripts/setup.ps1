$ErrorActionPreference = 'Stop'
$taskRoot = Split-Path -Parent $PSScriptRoot
Push-Location -LiteralPath $taskRoot
try {
    $taskPython = Join-Path $taskRoot '.venv\Scripts\python.exe'
    if (-not (Test-Path -LiteralPath $taskPython)) {
        python -m venv .venv
        if ($LASTEXITCODE -ne 0) { throw '创建 Python 虚拟环境失败。' }
    }
    & $taskPython -m pip install -r requirements.txt -r experiments/requirements.txt
    if ($LASTEXITCODE -ne 0) { throw '安装项目依赖失败。' }
    Write-Host '环境已准备。预览：powershell -File scripts\preview.ps1'
} finally { Pop-Location }
