# 实验 Run 20：5m_vs_6m 2M 标准 QMIX 基线

## 元信息

- 地图：5m_vs_6m
- 算法：qmix
- 种子：1
- 步数：2050000
- 评测协议：每 10000 次训练交互评测一次，每次 32 局
- 状态：COMPLETED
- 难度：Medium
- 改动：标准 QMIX，无算法消融
- 目的：开始补齐 QMIX 论文 Medium 地图基线

## 启动前（预测）——跑之前必须写完

基础实验没什么好说的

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
  env_args.map_name=5m_vs_6m \
  seed=1 \
  name=qmix_5m_vs_6m_2m_seed1 \
  label=baseline_5m_vs_6m_2m_seed1 \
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
| 运行时长 | 5 小时 56 分 20 秒 |
| 最后测试步数 | 2042406 |
| 训练奖励 | 11.0970 |
| 测试奖励 | 15.0330 |
| 测试胜率 | 50% |
| 最高测试胜率 | 65.625% |
| 最后 50 个测试点平均胜率 | 42.6875% |
| 平均死亡队友 | 3.59375 / 5 |
| 平均击杀敌人 | 5.125 / 6 |
| 平均 episode 长度 | 25.25 |
| `loss` | 0.7310 |
| TD 误差 | 0.5736 |
| 梯度范数 | 3.8800 |
| `epsilon` | 0.0500 |
| 最终 checkpoint | `results/models/qmix_5m_vs_6m_2m_seed1__2026-12-21_11-28-15/2050007` |

## 跑完后（归因）

<!-- 由实验者填写，Codex 不代写。 -->
