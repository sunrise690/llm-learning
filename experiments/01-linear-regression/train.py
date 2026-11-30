"""用 NumPy 理解梯度下降；含有限差分核对与独立最小二乘基线。"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np


def mse_and_gradient(design, targets, parameters):
    errors = design @ parameters - targets
    loss = float(np.mean(errors ** 2))
    gradient = 2.0 * design.T @ errors / len(targets)
    return loss, gradient


def finite_difference(design, targets, parameters, epsilon=1e-6):
    gradient = np.zeros_like(parameters)
    for index in range(len(parameters)):
        offset = np.zeros_like(parameters)
        offset[index] = epsilon
        high, _ = mse_and_gradient(design, targets, parameters + offset)
        low, _ = mse_and_gradient(design, targets, parameters - offset)
        gradient[index] = (high - low) / (2.0 * epsilon)
    return gradient


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--samples', type=int, default=240)
    parser.add_argument('--steps', type=int, default=600)
    parser.add_argument('--lr', type=float, default=0.05)
    parser.add_argument('--output', type=Path, default=Path('outputs/linear-regression'))
    args = parser.parse_args()
    if args.samples < 20 or args.steps < 1 or not np.isfinite(args.lr) or args.lr <= 0:
        parser.error('samples 至少为 20，steps 至少为 1，lr 必须为有限正数。')

    rng = np.random.default_rng(args.seed)
    inputs = rng.uniform(-2.0, 2.0, size=args.samples)
    targets = 3.0 * inputs + 2.0 + rng.normal(0.0, 0.3, size=args.samples)
    design = np.column_stack([inputs, np.ones_like(inputs)])
    permutation = rng.permutation(args.samples)
    boundary = int(0.8 * args.samples)
    train_ids, validation_ids = permutation[:boundary], permutation[boundary:]
    x_train, y_train = design[train_ids], targets[train_ids]
    x_validation, y_validation = design[validation_ids], targets[validation_ids]

    probe = np.array([-0.7, 1.2])
    _, analytic = mse_and_gradient(x_train, y_train, probe)
    numerical = finite_difference(x_train, y_train, probe)
    gradient_error = float(np.max(np.abs(analytic - numerical)))
    if not np.allclose(analytic, numerical, rtol=1e-5, atol=1e-6):
        raise SystemExit(f'梯度核对失败，最大绝对误差为 {gradient_error}。')

    parameters = np.zeros(2, dtype=np.float64)
    history = []
    for step in range(args.steps + 1):
        with np.errstate(over='ignore', invalid='ignore'):
            train_loss, gradient = mse_and_gradient(x_train, y_train, parameters)
            validation_loss, _ = mse_and_gradient(x_validation, y_validation, parameters)
        if not np.isfinite(train_loss) or not np.isfinite(validation_loss):
            raise SystemExit('损失溢出：记录当前配置，尝试降低学习率；不要把溢出当作收敛。')
        if step % 10 == 0 or step == args.steps:
            history.append({'step': step, 'train_mse': train_loss, 'validation_mse': validation_loss})
        if step < args.steps:
            parameters -= args.lr * gradient

    baseline, _, _, _ = np.linalg.lstsq(x_train, y_train, rcond=None)
    baseline_train_mse, _ = mse_and_gradient(x_train, y_train, baseline)
    baseline_validation_mse, _ = mse_and_gradient(x_validation, y_validation, baseline)
    parameter_distance = float(np.linalg.norm(parameters - baseline))
    metrics = {
        'data': {'source': 'synthetic: y = 3*x + 2 + Gaussian noise, std=0.3',
                 'seed': args.seed, 'samples': args.samples,
                 'train_samples': len(train_ids), 'validation_samples': len(validation_ids)},
        'training': {'learning_rate': args.lr, 'steps': args.steps},
        'gradient_check': {'max_absolute_error': gradient_error, 'passed': True},
        'gradient_descent': {'weight': float(parameters[0]), 'bias': float(parameters[1]),
                             'initial_train_mse': history[0]['train_mse'],
                             'train_mse': history[-1]['train_mse'],
                             'validation_mse': history[-1]['validation_mse']},
        'least_squares_baseline': {'weight': float(baseline[0]), 'bias': float(baseline[1]),
                                   'train_mse': baseline_train_mse,
                                   'validation_mse': baseline_validation_mse},
        'comparison': {'parameter_l2_distance': parameter_distance,
                       'close_to_baseline_at_1e_5': parameter_distance < 1e-5}
    }
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / 'metrics.json').write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    with (args.output / 'history.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=['step', 'train_mse', 'validation_mse'])
        writer.writeheader()
        writer.writerows(history)
    print(json.dumps(metrics, ensure_ascii=False, indent=2))
    print(f'结果已保存到 {args.output.resolve()}')


if __name__ == '__main__':
    main()
