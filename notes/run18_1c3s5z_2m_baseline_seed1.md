# 实验 Run 18：1c3s5z 2M 标准 QMIX 基线

## 元信息

- 地图：1c3s5z
- 算法：qmix
- 种子：1
- 步数：2050000
- 评测协议：每 10000 次训练交互评测一次，每次 32 局
- 状态：COMPLETED
- 改动：标准 QMIX，无算法消融
- 对照：Run 13 的 3m、Run 15 的 8m、Run 16 的 2s3z、Run 17 的 3s5z
- 目的：在 Colossus、Stalker、Zealot 三类异构单位上检验 QMIX 的协同学习能力

## 启动前（预测）——跑之前必须写完

<!-- 由实验者填写，Codex 不代写。 -->

## 实验命令

```bash
cd /home/cc/projects/QMIX
export SC2PATH=/home/cc/StarCraftII
export CUDA_VISIBLE_DEVICES=0

.venv/bin/python src/main.py \
  --config=qmix \
  --env-config=sc2 \
  with \
  env_args.map_name=1c3s5z \
  seed=1 \
  name=qmix_1c3s5z_2m_seed1 \
  label=baseline_1c3s5z_2m_seed1 \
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
| 运行时长 | 8 小时 41 分 17 秒 |
| 最后测试步数 | 2046069 |
| 训练奖励 | 19.9345 |
| 测试奖励 | 19.9105 |
| 测试胜率 | 96.875% |
| 最高测试胜率 | 100% |
| 最后 50 个测试点平均胜率 | 98.25% |
| 首次达到 80% 胜率 | 150579 步 |
| 首次达到 90% 胜率 | 190688 步 |
| 平均死亡队友 | 1.75 / 9 |
| 平均击杀敌人 | 8.90625 / 9 |
| 平均 episode 长度 | 42.5625 |
| `loss` | 0.0140 |
| TD 误差 | 0.0862 |
| 梯度范数 | 1.7680 |
| `epsilon` | 0.0500 |
| 最终 checkpoint | `results/models/qmix_1c3s5z_2m_seed1__2026-12-18_14-06-31/2050033` |

## 跑完后（归因）

<!-- 由实验者填写，Codex 不代写。 -->
