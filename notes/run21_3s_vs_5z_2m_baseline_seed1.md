# 实验 Run 21：3s_vs_5z 2M 标准 QMIX 基线

## 元信息

- 地图：3s_vs_5z
- 算法：qmix
- 种子：1
- 步数：2050000
- 评测协议：每 10000 次训练交互评测一次，每次 32 局
- 状态：COMPLETED
- 难度：Medium
- 改动：标准 QMIX，无算法消融
- 目的：补齐 QMIX 论文 Medium 地图基线
- 并行关系：可与 Run 20 的 5m_vs_6m 同时运行

## 启动前（预测）——跑之前必须写完
依旧不预测

## 实验命令

```bash
cd /root/autodl-tmp/QMIX
source /root/autodl-tmp/qmix-venv/bin/activate
export SC2PATH=/root/autodl-tmp/3rdparty/StarCraftII
export CUDA_VISIBLE_DEVICES=0

python src/main.py \
  --config=qmix \
  --env-config=sc2 \
  with \
  env_args.map_name=3s_vs_5z \
  seed=1 \
  name=qmix_3s_vs_5z_2m_seed1 \
  label=baseline_3s_vs_5z_2m_seed1 \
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
| 运行时长 | 6 小时 41 分 49 秒 |
| 最后测试步数 | 2040755 |
| 训练奖励 | 19.9737 |
| 测试奖励 | 20.7893 |
| 测试胜率 | 71.875% |
| 最高测试胜率 | 90.625% |
| 最后 50 个测试点平均胜率 | 64.625% |
| 首次达到 80% 胜率 | 1757165 步 |
| 首次达到 90% 胜率 | 1949804 步 |
| 平均死亡队友 | 1.3125 / 3 |
| 平均击杀敌人 | 4.46875 / 5 |
| 平均 episode 长度 | 188.3125 |
| `loss` | 0.0245 |
| TD 误差 | 0.0932 |
| 梯度范数 | 0.6298 |
| `epsilon` | 0.0500 |
| 最终 checkpoint | `results/models/qmix_3s_vs_5z_2m_seed1__2026-12-21_11-28-30/2050014` |

## 跑完后（归因）

<!-- 由实验者填写，Codex 不代写。 -->
