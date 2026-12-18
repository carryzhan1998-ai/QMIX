# 实验 Run 17：3s5z 2M 标准 QMIX 基线

## 元信息

- 地图：3s5z
- 算法：qmix
- 种子：1
- 步数：2050000
- 评测协议：每 10000 次训练交互评测一次，每次 32 局
- 状态：COMPLETED
- 改动：标准 QMIX，无算法消融
- 对照：Run 13 的 3m、Run 15 的 8m、Run 16 的 2s3z
- 目的：在 8 个异构单位组合上检验 QMIX 的协同学习能力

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
  env_args.map_name=3s5z \
  seed=1 \
  name=qmix_3s5z_2m_seed1 \
  label=baseline_3s5z_2m_seed1 \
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
| 运行时长 | 8 小时 54 分 35 秒 |
| 最后一次训练日志步数 | 2048165 |
| 最后一次测试步数 | 2046182 |
| 训练奖励 | 19.4860 |
| 测试奖励 | 20.0099 |
| 测试胜率 | 100% |
| 最高测试胜率 | 100% |
| 全部测试点平均胜率 | 82.0732% |
| 最后 50 个测试点平均胜率 | 95.6875% |
| 平均死亡队友 | 3.09375 / 8 |
| 平均击杀敌人 | 8 / 8 |
| 平均 episode 长度 | 50.84375 |
| `loss` | 0.0197 |
| TD 误差 | 0.0989 |
| 梯度范数 | 1.3735 |
| `epsilon` | 0.0500 |
| 最终 checkpoint | `results/models/qmix_3s5z_2m_seed1__2026-12-17_22-04-56/2050027` |

## 跑完后（归因）

<!-- 由实验者填写，Codex 不代写。 -->
