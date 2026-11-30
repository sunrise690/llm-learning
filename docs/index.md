# 从第一个实验开始

<div class="learning-intro" markdown>

这里用于记录从机器学习基础到大语言模型研究的学习过程。起点是能写简单 Python 程序，学习目标是理解模型、实现训练流程，并逐步完成论文复现。

当前安排：从 **NumPy 线性回归** 开始。计划、模板与参考实验已经准备；个人学习记录由每次实际学习后填写。

</div>

<div class="learning-steps" markdown>

<div class="learning-step" markdown>

<p class="step-number">01</p>

### 看本周任务

本周练习矩阵形状、损失函数和梯度下降，每项任务都有可以检查的产出。

[打开第 1 周计划](weekly/week-01.md)

</div>

<div class="learning-step" markdown>

<p class="step-number">02</p>

### 跑第一个实验

用 NumPy 拟合一条直线，核对解析梯度、有限差分与最小二乘基线。

[打开实验讲义](experiments/linear-regression.md)

</div>

<div class="learning-step" markdown>

<p class="step-number">03</p>

### 留下自己的解释

写下推导、运行命令、观察结果和仍不理解的地方，再保存一次 Git 提交。

[打开学习工作流](workflow.md)

</div>

</div>

## 学习路线

| 阶段 | 需要获得的能力 | 留下的作品 |
| --- | --- | --- |
| 机器学习与 PyTorch | 数据划分、梯度、训练、验证与调试 | 一个能复现的基础实验 |
| 神经网络与语言建模 | 反向传播、张量运算、自回归预测 | micrograd 与字符级语言模型 |
| Transformer | 因果注意力、位置编码、训练目标 | 自己实现的小型 GPT |
| 大模型训练 | 分词、优化器、数据处理与评估 | CS336 基础作业与训练记录 |
| 研究练习 | 基线、对照、消融与证据 | 小规模论文复现报告 |

[查看完整路线与前八周计划](roadmap.md)

## 这个仓库怎么用

网站呈现 `docs/` 中的笔记；实验代码放在 `experiments/`；每周记录放在 `docs/weekly/`。GitHub 保存这些文件及修改历史，GitHub Pages 将笔记展示成可访问的网站。

[安装、预览与发布步骤](getting-started.md)

## 现在就开始

第一次学习只需完成一件事：打开实验讲义，写出均方误差对权重和偏置的导数，再运行代码核对。不会的部分记进本周记录，下一次继续。
