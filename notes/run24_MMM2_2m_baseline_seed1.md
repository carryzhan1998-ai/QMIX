# 实验 Run 24：MMM2 2M 标准 QMIX 基线

## 元信息

- 地图：MMM2
- 算法：qmix
- 种子：1
- 步数：2050000
- 评测协议：每 10000 次训练交互评测一次，每次 32 局
- 状态：COMPLETED
- 难度：Hard
- 改动：标准 QMIX，无算法消融
- 目的：补齐 QMIX 论文 Hard 地图基线
- 并行关系：可与 Run 23 同时运行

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
  env_args.map_name=MMM2 \
  seed=1 \
  name=qmix_MMM2_2m_seed1 \
  label=baseline_MMM2_2m_seed1 \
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
| 运行时长 | 9 小时 32 分 36 秒 |
| 最后测试步数 | 2046623 |
| 训练奖励 | 17.8361 |
| 测试奖励 | 19.3072 |
| 测试胜率 | 90.625% |
| 最高测试胜率 | 100% |
| 最后 50 个测试点平均胜率 | 77.1875% |
| 首次达到 80% 胜率 | 1444950 步 |
| 首次达到 90% 胜率 | 1685586 步 |
| 平均死亡队友 | 3.71875 / 10 |
| 平均击杀敌人 | 11.625 / 12 |
| 平均 episode 长度 | 55.6875 |
| `loss` | 0.1556 |
| TD 误差 | 0.2600 |
| 梯度范数 | 1.7349 |
| `epsilon` | 0.0500 |
| 最终 checkpoint | `results/models/qmix_MMM2_2m_seed1__2026-12-26_13-59-05/2050031` |

## 跑完后（归因）

<!-- 由实验者填写，Codex 不代写。 -->
