# 实验 Run 25：2c_vs_64zg 2M 标准 QMIX 基线

## 元信息

- 地图：2c_vs_64zg
- 算法：qmix
- 种子：1
- 步数：2050000
- 评测协议：每 10000 次训练交互评测一次，每次 32 局
- 状态：COMPLETED
- 难度：Hard
- 改动：标准 QMIX，无算法消融
- 目的：补齐 QMIX 论文 Hard 地图基线
- 并行关系：可与 Run 23、Run 24 同时运行

## 启动前（预测）——跑之前必须写完

<!-- 由实验者填写，Codex 不代写。 -->

## 实验命令

```bash
cd /root/autodl-tmp/QMIX
source /root/autodl-tmp/qmix-venv/bin/activate
export SC2PATH=/root/autodl-tmp/3rdparty/StarCraftII
export CUDA_VISIBLE_DEVICES=0
export OMP_NUM_THREADS=2
export MKL_NUM_THREADS=2

python src/main.py \
  --config=qmix \
  --env-config=sc2 \
  with \
  env_args.map_name=2c_vs_64zg \
  seed=1 \
  name=qmix_2c_vs_64zg_2m_seed1 \
  label=baseline_2c_vs_64zg_2m_seed1 \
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
| 运行时长 | 11 小时 21 分 25 秒 |
| 最后测试步数 | 2045698 |
| 训练奖励 | 20.1815 |
| 测试奖励 | 20.3743 |
| 测试胜率 | 96.875% |
| 最高测试胜率 | 100% |
| 最后 50 个测试点平均胜率 | 96.125% |
| 首次达到 80% 胜率 | 491442 步 |
| 首次达到 90% 胜率 | 541609 步 |
| 平均死亡队友 | 0.25 / 2 |
| 平均击杀敌人 | 63.71875 / 64 |
| 平均 episode 长度 | 51.28125 |
| `loss` | 0.0060 |
| TD 误差 | 0.0488 |
| 梯度范数 | 0.5706 |
| `epsilon` | 0.0500 |
| 最终 checkpoint | `results/models/qmix_2c_vs_64zg_2m_seed1__2026-12-26_14-03-15/2050023` |

## 跑完后（归因）

<!-- 由实验者填写，Codex 不代写。 -->
