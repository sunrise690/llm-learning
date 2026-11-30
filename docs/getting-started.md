# 网站使用与发布

## 网站和 GitHub 的关系

这个项目同时保存学习资料和代码：GitHub 仓库记录文件及历史，GitHub Pages 展示由 Markdown 生成的网站。你只需编辑笔记，网站布局和搜索由 Zensical 处理。

仓库名为 `llm-learning`，所属账号为 `sunrise690`。仓库保存学习源码；网站的发布状态以 GitHub Pages 实际部署结果为准。

## 本地开始

Windows 打开 PowerShell，进入本机项目目录：

```powershell
Set-Location D:\CodexProjects\llm-learning
powershell -File scripts\setup.ps1
powershell -File scripts\preview.ps1
```

打开终端显示的本地地址，默认是 `http://127.0.0.1:8000/`。预览运行期间，修改 Markdown 后会自动更新。按 `Ctrl+C` 停止；端口占用时运行 `powershell -File scripts\preview.ps1 -Port 8001`。

安装脚本只向项目的 `.venv` 安装依赖，不需要激活虚拟环境。若系统阻止运行 `.ps1`，可直接运行：

```powershell
.\.venv\Scripts\python.exe -m zensical serve --dev-addr 127.0.0.1:8000
```

## 哪个文件写什么

| 路径 | 用途 |
| --- | --- |
| `docs/roadmap.md` | 学习路线与前八周计划 |
| `docs/weekly/week-01.md` | 本周任务和实际学习记录 |
| `docs/note-templates/` | 课程、论文、实验记录模板 |
| `docs/experiments/` | 实验讲义与个人分析 |
| `experiments/` | 自己写的实验代码 |
| `outputs/` | 运行结果，默认不上传 |
| `mkdocs.yml` | 站名、导航与展示配置 |

新笔记可以先放进对应目录，再将路径加入 `mkdocs.yml` 的 `nav`，让侧边栏出现入口。内部链接采用相对文件路径，例如 `[实验](experiments/linear-regression.md)`。

## 每次学习后保存

```powershell
git status
git diff
git add docs/weekly/week-01.md
git commit -m "记录线性回归梯度推导与实验观察"
powershell -File scripts\publish.ps1
```

先阅读差异，确认提交的是本次学习内容。只暂存本次修改的文件。发布脚本会先构建并检查链接，再同步 `main` 源码与 `gh-pages` 网页；GitHub 随后部署网页。单独执行 `git push` 只更新源码，不重新生成网站。

## 连接 GitHub

本机可以使用已经登录的 GitHub CLI。确认准备上传后，在项目根目录创建私有仓库并推送：

```powershell
gh repo create llm-learning --private --source . --remote origin --push
```

如果仓库已存在，不要再次创建，先用 `git remote -v` 检查连接。

## 发布为网站

GitHub Free 的 GitHub Pages 需要公开仓库。私有笔记与公开学习网站需要先作选择；发布后，网站内容可以被互联网用户访问。[GitHub 官方说明](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)

准备公开后，确认要发布的内容，在 GitHub 将仓库可见性设为 Public，并运行 `scripts/publish.ps1` 生成 `gh-pages` 分支，然后：

1. 打开仓库 `Settings → Pages`。
2. 将 `Build and deployment → Source` 设为 `Deploy from a branch`。
3. 选择 `gh-pages` 分支与 `/(root)` 目录，保存。
4. 等待部署成功，在 `Settings → Pages` 中查看真实网站地址。

项目站点地址是 `https://sunrise690.github.io/llm-learning/`；只有部署成功后，这个地址才是可用网站。之后每次修改、提交笔记后运行 `powershell -File scripts\publish.ps1`，即可检查并同步源码和网页。请只在 `main` 编辑内容，`gh-pages` 完全由构建产物生成。

发布使用 GitHub CLI 的现有登录，不需要把个人访问令牌写进仓库。API 密钥放在本地环境变量或 `.env`，代码仓库已经忽略 `.env`、模型权重和原始数据目录。可选 Actions 模板保存在 `deployment-templates/`，当前不启用。

## 提交前检查

```powershell
powershell -File scripts\check.ps1
```

检查会生成网站并核对站内资源和页面链接。公式使用 MathJax，首次渲染需要能访问 jsDelivr；笔记、代码块与导航不依赖该公式脚本。

## 使用的官方资料

- [Zensical 安装](https://zensical.org/docs/get-started/)
- [Zensical 发布](https://zensical.org/docs/publish-your-site/)
- [GitHub Pages 自定义工作流](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
