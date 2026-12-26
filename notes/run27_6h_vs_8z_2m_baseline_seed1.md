# 实验 Run 27：6h_vs_8z 2M 标准 QMIX 基线

## 元信息

- 地图：6h_vs_8z
- 算法：qmix
- 种子：1
- 步数：2050000
- 评测协议：每 10000 次训练交互评测一次，每次 32 局
- 状态：PLANNED
- 难度：Hard
- 改动：标准 QMIX，无算法消融
- 目的：补齐 QMIX 论文 Hard 地图基线
- 并行关系：第五个并行实验

## 启动前（预测）——跑之前必须写完

<!-- 由实验者填写，Codex 不代写。 -->

## 实验命令

```bash
cd /root/autodl-tmp/QMIX
source /root/autodl-tmp/qmix-venv/bin/activate
export SC2PATH=/root/autodl-tmp/3rdparty/StarCraftII
export CUDA_VISIBLE_DEVICES=0
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1

python src/main.py \
  --config=qmix \
  --env-config=sc2 \
  with \
  env_args.map_name=6h_vs_8z \
  seed=1 \
  name=qmix_6h_vs_8z_2m_seed1 \
  label=baseline_6h_vs_8z_2m_seed1 \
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
