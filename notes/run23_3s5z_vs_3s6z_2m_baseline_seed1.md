# 实验 Run 23：3s5z_vs_3s6z 2M 标准 QMIX 基线

## 元信息

- 地图：3s5z_vs_3s6z
- 算法：qmix
- 种子：1
- 步数：2050000
- 评测协议：每 10000 次训练交互评测一次，每次 32 局
- 状态：COMPLETED
- 难度：Hard
- 改动：标准 QMIX，无算法消融
- 目的：开始补齐 QMIX 论文 Hard/Super Hard 地图基线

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
  env_args.map_name=3s5z_vs_3s6z \
  seed=1 \
  name=qmix_3s5z_vs_3s6z_2m_seed1 \
  label=baseline_3s5z_vs_3s6z_2m_seed1 \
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
| 运行时长 | 8 小时 35 分 53 秒 |
| 最后测试步数 | 2049068 |
| 训练奖励 | 13.1877 |
| 测试奖励 | 14.8966 |
| 测试胜率 | 0% |
| 最高测试胜率 | 3.125% |
| 最后 50 个测试点平均胜率 | 0.125% |
| 平均死亡队友 | 5.5 / 8 |
| 平均击杀敌人 | 5.25 / 9 |
| 平均 episode 长度 | 146.3125 |
| `loss` | 0.0440 |
| TD 误差 | 0.1365 |
| 梯度范数 | 0.4202 |
| `epsilon` | 0.0500 |
| 最终 checkpoint | `results/models/qmix_3s5z_vs_3s6z_2m_seed1__2026-12-26_13-48-21/2050024` |

## 跑完后（归因）

<!-- 由实验者填写，Codex 不代写。 -->
