# LLM 学习笔记与实验

从 Python 基础出发，依次学习机器学习、PyTorch、神经网络、Transformer、大模型训练与论文复现。网站用于整理理解与结果，Git 保存代码和修改历史。

这是一份学习起点：课程路线、记录模板与参考实验已准备；个人学习进度尚待自己完成和填写。

## 第一次使用

```powershell
Set-Location D:\CodexProjects\llm-learning
powershell -File scripts\setup.ps1
powershell -File scripts\preview.ps1
```

打开预览终端显示的地址，默认 `http://127.0.0.1:8000/`。克隆到其他目录时，进入自己的仓库目录即可。

## 从哪里开始

- [第一周任务](docs/weekly/week-01.md)：NumPy 线性回归、梯度核对与学习率实验。
- [完整路线与前八周安排](docs/roadmap.md)：按每周 10–15 小时规划，依照实际完成情况调整。
- [第一个实验讲义](docs/experiments/linear-regression.md)：推导、运行、独立基线与验收。
- [网站使用与 GitHub 发布](docs/getting-started.md)：本地预览、Git 提交与 Pages 配置。

## 运行参考实验

```powershell
.\.venv\Scripts\python.exe experiments\01-linear-regression\train.py
```

使用合成数据。结果写入 `outputs/linear-regression/metrics.json` 和 `history.csv`，默认不上传。个人复现时，将真实结果与解释整理到笔记里。

## 项目结构

```text
docs/                         网站笔记
  roadmap.md                  学习路线
  weekly/                     每周记录
  experiments/                实验讲义与分析
  note-templates/                  三种笔记模板
experiments/                  可运行实验代码
scripts/                      环境准备、预览与检查
deployment-templates/         可选的 Actions 工作流模板
mkdocs.yml                    Zensical 兼容配置
```

## 日常保存

阅读课程、自己推导、实现代码、核对结果，最后记录仍不理解的问题。每周留下至少一份笔记和一个可以重跑的实验。

```powershell
git status
git diff
git add docs/weekly/week-01.md
git commit -m "记录本周推导和实验观察"
powershell -File scripts\publish.ps1
```

## 技术选择

笔记使用 Markdown，站点使用 Zensical，实验首阶段只依赖 NumPy。文档构建依赖和实验依赖分开；后续 PyTorch 建议使用独立实验环境。站点构建不会运行模型训练。

执行 `powershell -File scripts\check.ps1` 检查构建与站内链接。发布脚本先检查网站，再推送源码到 `main`、网页到 `gh-pages`；GitHub Pages 随后发布网页。`git push` 单独执行时只同步源码，不重新生成网页。

当前采用分支发布，不要求 GitHub 登录额外具备 `workflow` 权限。`deployment-templates/` 中的 Actions 文件仅作日后参考，不会自动运行。
