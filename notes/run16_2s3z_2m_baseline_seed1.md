# 实验 Run 16：2s3z 2M 标准 QMIX 基线

## 元信息

- 地图：2s3z
- 算法：qmix
- 种子：1
- 步数：2050000
- 评测协议：每 10000 次训练交互评测一次，每次 32 局
- 状态：COMPLETED
- 改动：标准 QMIX，无算法消融
- 对照：Run 13 的 3m 和 Run 15 的 8m 基线
- 目的：从同质 Marine 地图扩展到 Stalker 与 Zealot 的异构单位组合

## 启动前（预测）——跑之前必须写完

没什么好说的，这都只是基线，并且都是前人已经实现过的实验

## 实验命令

```bash
cd /home/cc/projects/QMIX
export SC2PATH=/home/cc/StarCraftII
export CUDA_VISIBLE_DEVICES=0

.venv/bin/python src/main.py \
  --config=qmix \
  --env-config=sc2 \
  with \
  env_args.map_name=2s3z \
  seed=1 \
  name=qmix_2s3z_2m_seed1 \
  label=baseline_2s3z_2m_seed1 \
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
| 运行时长 | 7 小时 33 分 48 秒 |
| 最后一次训练日志步数 | 2046912 |
| 最后一次测试步数 | 2045509 |
| 训练奖励 | 19.2080 |
| 测试奖励 | 19.5562 |
| 测试胜率 | 90.625% |
| 最高测试胜率 | 100% |
| 全部测试点平均胜率 | 85.9451% |
| 最后 50 个测试点平均胜率 | 95.8125% |
| 首次达到 80% 胜率 | 300932 步 |
| 首次达到 90% 胜率 | 371131 步 |
| 平均死亡队友 | 2.21875 / 5 |
| 平均击杀敌人 | 4.84375 / 5 |
| 平均 episode 长度 | 49.15625 |
| 最后 50 个测试点平均测试奖励 | 19.7717 |
| `loss` | 0.0302 |
| TD 误差 | 0.1043 |
| 梯度范数 | 0.8867 |
| `epsilon` | 0.0500 |
| 最终 checkpoint | `results/models/qmix_2s3z_2m_seed1__2026-12-17_12-21-09/2050023` |

## 跑完后（归因）

<!-- 由实验者填写，Codex 不代写。 -->
