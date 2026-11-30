# 实验 01：用 NumPy 理解梯度下降

目标是解释模型怎样学习，并用三条独立路径核对自己的理解：解析推导、有限差分、最小二乘基线。此页提供参考实现，个人完成情况写入[第 1 周记录](../weekly/week-01.md)。

## 先写推导

使用合成数据，真实关系为 $y = 3x + 2 + \epsilon$，其中噪声 $\epsilon$ 的标准差为 0.3。模型为 $\hat y = wx + b$。

训练集的均方误差为

$$
L(w,b) = \frac{1}{n}\sum_{i=1}^{n}(wx_i+b-y_i)^2.
$$

令 $e_i = wx_i+b-y_i$，对每一项使用链式法则，可得

$$
\frac{\partial L}{\partial w} = \frac{2}{n}\sum_i e_i x_i,
\qquad
\frac{\partial L}{\partial b} = \frac{2}{n}\sum_i e_i.
$$

梯度下降分别执行 $w \leftarrow w - \eta\,\partial L/\partial w$ 与 $b \leftarrow b - \eta\,\partial L/\partial b$。

现在把所有 $x_i$ 与一列 1 组成形状为 $(n,2)$ 的设计矩阵 $X$，参数 $\theta=(w,b)^\top$，将上面的梯度写成矩阵形式，并说明 $X\theta$、残差和梯度的形状。

## 运行参考实现

在仓库根目录运行，默认使用 240 条合成样本、80% 训练集和 20% 验证集：

```powershell
.\.venv\Scripts\python.exe experiments\01-linear-regression\train.py
```

脚本同时完成：

- 用中心有限差分核对解析梯度；
- 在训练集上更新参数，在验证集上记录误差；
- 用 `numpy.linalg.lstsq` 直接求训练集的最小二乘解，作为独立基线。

输出在 `outputs/linear-regression/`：`metrics.json` 记录配置、参数与误差；`history.csv` 记录训练和验证损失。它们默认被 Git 忽略；将需要展示的小型结果与分析整理进自己的笔记再提交。

## 自己动手改一次

只改变学习率，使用独立输出目录保留每次结果：

```powershell
.\.venv\Scripts\python.exe experiments\01-linear-regression\train.py --lr 0.005 --output outputs\lr-0005
.\.venv\Scripts\python.exe experiments\01-linear-regression\train.py --lr 0.05 --output outputs\lr-005
.\.venv\Scripts\python.exe experiments\01-linear-regression\train.py --lr 0.5 --output outputs\lr-05
```

回答这些问题时引用自己实际运行的数值：

- 哪种配置收敛更快？最终损失和基线的差距是多少？
- 把步数改成 20，会发生什么？
- 参数为什么通常不会恰好等于 3 和 2？
- 验证集有没有参与梯度计算？如果参与了，会影响什么判断？
- 换一个随机种子，哪些结果会变化，哪些数学关系不会变化？

## 验收

- 不看参考代码，写出均方误差的两个偏导数。
- 解释有限差分为什么只能作为数值核对，以及步长过大或过小的影响。
- 解释梯度下降与最小二乘解的关系。
- 独立重写核心训练循环，保存命令、配置和结果。

最后用[实验记录模板](../note-templates/experiment.md)写一页记录。参考实现能运行，与自己掌握推导和实现，是两项分别需要核对的事情。
