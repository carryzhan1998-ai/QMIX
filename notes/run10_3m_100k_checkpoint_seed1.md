# 实验 Run 10：3m 100k 最终 checkpoint 评估

## 元信息

- 地图：3m
- 算法：qmix
- 模型种子：1
- 加载步数：100017
- 评估局数：50
- 运行时间：2026-12-14 12:04:03 至 12:05:07
- 命令：

```bash
cd /home/cc/projects/QMIX
export SC2PATH=/home/cc/StarCraftII
export CUDA_VISIBLE_DEVICES=0

.venv/bin/python src/main.py \
  --config=qmix \
  --env-config=sc2 \
  with \
  env_args.map_name=3m \
  seed=1 \
  name=qmix_3m_100k_eval50 \
  label=eval_3m_100k_seed1_50ep \
  checkpoint_path=results/models/qmix_3m_100k__2026-12-14_11-27-25 \
  load_step=100017 \
  evaluate=True \
  test_nepisode=50 \
  use_cuda=True \
  use_tensorboard=False \
  save_model=False
```

- Sacred 日志：`results/sacred/10/`
- checkpoint：`results/models/qmix_3m_100k__2026-12-14_11-27-25/100017/`
- 算法改动：无。
- 评测改动：使用 `evaluate=True`，不进行训练更新。

## 启动前（预测）——跑之前必须写完

> 说明：以下内容根据实验前的原始想法事后整理。该预测没有在评估启动前保存，因此只能作为复盘材料，不能当作严格意义上的预注册预测。

**本次要回答的问题**

Run 9 的最终 checkpoint 单独加载后，能否复现训练后期的测试表现？这 50 局究竟代表 50 个独立初始局面，还是同一个环境 seed 下的重复评估？

**我的预测**

- 最终 checkpoint 仍应保持较高胜率，至少不应明显低于 Run 9 训练后期的水平。
- 如果评估始终使用同一个固定环境 seed，50 局可能得到完全相同的回报，而不是接近 75% 的混合胜率。
- 因此 `test_battle_won_mean` 可能只会是 0 或 1，不能仅凭局数增加获得更平滑的胜率估计。

**预测依据**

- Run 9 的最后一次周期测试胜率为 75%，最终 checkpoint 比该测试点更晚。
- 当前评估使用 `evaluate=True`、`test_greedy=True` 和固定 `seed=1`。
- 如果模型和环境都没有随机变化，重复 reset 可能得到同一个确定性问题实例。

**如何量化验证**

- 检查 50 局的胜率、测试回报和回报标准差。
- 若回报标准差为 0，说明重复局没有提供独立的跨 seed 信息。
- 还应检查平均击杀数、死亡队友数和 episode 长度是否也完全一致。

**什么结果会推翻预测**

- 50 局之间出现明显不同的回报和胜负结果。
- 回报标准差大于 0，并且胜负频率接近 Run 9 的 75%。
- 最终 checkpoint 的胜率明显低于 Run 9 的后期水平，且不是因为随机波动。


## 实验过程关键数据

| 项目 | 数据 |
|---|---:|
| 加载 checkpoint | 100017 |
| Sacred 状态 | COMPLETED |
| 评估局数 | 50 |
| 测试胜率 | 1.0000 |
| 测试回报 | 20.0000 |
| 测试回报标准差 | 0.0000 |
| 平均死亡队友 | 2.0000 |
| 平均击杀敌人 | 3.0000 |
| 平均 episode 长度 | 24.0000 |
| `epsilon` | 0.0000 |

## 跑完后（归因）

### 实际观察

- 50 局测试全部获胜，`test_battle_won_mean=1.0`。
- 测试回报全部为 20，`test_return_std=0`。
- 每局平均击杀 3 个敌人、死亡 2 个队友，episode 长度均值为 24。

### 与预测的关系

预测成立。固定环境 seed 的重复评估得到同一个确定性问题实例，因此 50 局表现为 100% 胜率且回报标准差为 0。

### 与 Run 9 的 75% 为什么不矛盾

主要不是“50 局噪音太大”造成的，而至少有三种竞争解释：

1. **评估分布不同。** Run 10 使用同一个固定环境 seed 重复评估；Run 9 的周期测试产生了不同的胜负结果。
2. **模型时间点不同。** Run 9 最后一次周期测试约为 95138 步，Run 10 加载的是 100017 步最终 checkpoint。
3. **样本分辨率不同。** Run 9 的 75% 等于 12/16，只有 16 局；Run 10 的 100% 虽然重复 50 次，但实际只有一个独立初始局面。

“测试局数少”解释了 Run 9 的 75% 为什么不够精确，但不能解释 Run 10 的 50/50 全胜，因为 Run 10 的局间方差为零，重复局并非独立样本。

### 证据边界

本次评估只能说明最终 checkpoint 能解决 seed 1 对应的确定性问题实例，不能说明它在整个 3m 地图分布上的真实胜率。要估计泛化表现，需要在不同环境 seed 上分别评估同一 checkpoint。
