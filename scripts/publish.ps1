$ErrorActionPreference = 'Stop'
$taskRoot = Split-Path -Parent $PSScriptRoot
$taskPython = Join-Path $taskRoot '.venv\Scripts\python.exe'
$taskGitArgs = @('-c', 'credential.helper=', '-c', 'credential.helper=!gh auth git-credential')
Push-Location -LiteralPath $taskRoot
try {
    $taskBranch = git branch --show-current
    if ($LASTEXITCODE -ne 0 -or $taskBranch -ne 'main') { throw '请切换到 main 分支后发布。' }
    $taskChanges = git status --porcelain
    if ($LASTEXITCODE -ne 0) { throw '无法读取 Git 状态。' }
    if ($taskChanges) { throw '请先查看差异，并提交本次笔记和代码，再运行发布脚本。' }
    & $taskPython -m zensical build --clean
    if ($LASTEXITCODE -ne 0) { throw '网站构建失败，尚未发布。' }
    & $taskPython scripts/check_site.py
    if ($LASTEXITCODE -ne 0) { throw '站内链接检查失败，尚未发布。' }
    & git @taskGitArgs push -u origin main
    if ($LASTEXITCODE -ne 0) { throw '源码推送失败。请检查 GitHub 登录和远程仓库。' }
    $taskRemotePages = & git @taskGitArgs ls-remote --heads origin gh-pages
    if ($LASTEXITCODE -ne 0) { throw '无法检查远程发布分支。' }
    if ($taskRemotePages) {
        & git @taskGitArgs fetch origin gh-pages
        if ($LASTEXITCODE -ne 0) { throw '获取发布分支失败。' }
        git update-ref refs/heads/gh-pages FETCH_HEAD
        if ($LASTEXITCODE -ne 0) { throw '同步本地发布分支失败。' }
    }
    & $taskPython -m ghp_import -n -b gh-pages -m '发布学习笔记网站' site
    if ($LASTEXITCODE -ne 0) { throw '生成网站发布提交失败。' }
    & git @taskGitArgs push origin gh-pages
    if ($LASTEXITCODE -ne 0) { throw '网页推送失败。请检查网络后重新运行。' }
    Write-Host '源码与网页均已推送；等待 GitHub Pages 完成部署。'
    Write-Host '网站地址：https://sunrise690.github.io/llm-learning/'
} finally { Pop-Location }
