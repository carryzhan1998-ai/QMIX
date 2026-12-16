# 实验 Run 15：8m 2M 标准 QMIX 基线

## 元信息

- 地图：8m
- 算法：qmix
- 种子：1
- 步数：2050000
- 评测协议：每 10000 次训练交互评测一次，每次 32 局
- 状态：PLANNED
- 改动：标准 QMIX，无算法消融
- 对照：Run 13 的 3m 2M 基线
- 目的：保持单位类型为 Marine，仅将智能体数量从 3 增加到 8

## 启动前（预测）——跑之前必须写完

我认为我们在8m地图上的实验效果会与在3m地图上的效果差不多, 实验初始阶段胜率和奖励值都会很低, 随着ε 退火的不断深入，我们的实验效果会越来越好的

## 实验命令

```bash
cd /home/cc/projects/QMIX
export SC2PATH=/home/cc/StarCraftII
export CUDA_VISIBLE_DEVICES=0

.venv/bin/python src/main.py \
  --config=qmix \
  --env-config=sc2 \
  with \
  env_args.map_name=8m \
  seed=1 \
  name=qmix_8m_2m_seed1 \
  label=baseline_8m_2m_seed1 \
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
| Sacred 状态 | |
| 训练奖励 | |
| 测试奖励 | |
| 测试胜率 | |
| 最高测试胜率 | |
| 平均死亡队友 | |
| 平均击杀敌人 | |
| `loss` | |
| TD 误差 | |
| 梯度范数 | |
| `epsilon` | |
| 最终 checkpoint | |

## 跑完后（归因）

<!-- 由实验者填写，Codex 不代写。 -->
