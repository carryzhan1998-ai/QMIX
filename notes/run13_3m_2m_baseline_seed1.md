# 实验 Run 13：3m 2M 标准 QMIX 基线

## 元信息

- 地图：3m
- 算法：qmix
- 种子：1
- 步数：2050000
- 评测协议：每 10000 次训练交互评测一次，每次 32 局
- 状态：COMPLETED
- 改动：标准 QMIX，无算法消融

## 启动前（预测）——跑之前必须写完

> 说明：当前没有实验开始前提交的 Git 记录，因此无法独立证明这段预测早于运行；以下保留原预测意图并补充可验证口径。

我的预测是：最后一次周期测试的 `test_battle_won_mean` 可以达到至少 80%。

判定口径：

- 观测点为约 2M 训练预算内的最后一次周期测试。
- 每组测试为 32 个 episode。
- 若最终周期测试胜率低于 80%，则预测失败。

## 实验命令

```bash
cd /home/cc/projects/QMIX
export SC2PATH=/home/cc/StarCraftII
export CUDA_VISIBLE_DEVICES=0

.venv/bin/python src/main.py \
  --config=qmix \
  --env-config=sc2 \
  with \
  env_args.map_name=3m \
  seed=1 \
  name=qmix_3m_2m_seed1 \
  label=baseline_3m_2m_seed1 \
  use_cuda=True \
  use_tensorboard=True \
  save_model=True \
  save_model_interval=100000 \
  buffer_size=5000 \
  batch_size=32 \
  target_update_interval=200 \
  test_nepisode=32 \
  test_interval=10000 \
  log_interval=10000 \
  runner_log_interval=10000 \
  learner_log_interval=10000 \
  t_max=2050000
```

## 实验过程关键数据

| 项目 | 数据 |
|---|---|
| Sacred 状态 | COMPLETED |
| 运行时长 | 5 小时 57 分 31 秒 |
| 最后一次训练日志步数 | 2043071 |
| 最后一次测试步数 | 2042431 |
| 训练奖励 | 19.1349 |
| 测试奖励 | 19.6250 |
| 测试胜率 | 96.875% |
| 最高测试胜率 | 100% |
| 全部测试点平均胜率 | 91.6463% |
| 平均死亡队友 | 0.6875 |
| 平均击杀敌人 | 2.96875 |
| 平均 episode 长度 | 23.4375 |
| `loss` | 0.1596 |
| TD 误差 | 0.1990 |
| 梯度范数 | 3.7190 |
| `epsilon` | 0.0500 |
| 最终 checkpoint | `results/models/qmix_3m_2m_seed1__2026-12-14_21-43-17/2050003` |

## 跑完后（归因）

本次较稳健的事实结论是：标准 QMIX 在 3m 地图、2.05M 训练预算和 32 局周期测试协议下，取得了最后一次 96.875% 的测试胜率，达到了预测。

可能有助于结果的因素包括 3m 任务相对简单、训练预算充足、ε 已退火到 0.05，以及目标网络持续更新。但本实验没有改变地图或移除这些因素，因此不能把结果单独归因于“地图简单”。

“模型十分稳定”只适用于训练后期。早期测试胜率曾多次为 0，后期才稳定在高水平。此外，本次只有一个训练 seed，仍不能据此断言跨 seed 稳定性。
