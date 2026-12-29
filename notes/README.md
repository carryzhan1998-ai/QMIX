# 实验笔记索引

| 实验 | 文件 | 状态 |
|---|---|---|
| 基础地图计划 | [BASELINE_PLAN.md](BASELINE_PLAN.md) | 进行中 |
| Run 9：3m 100k 训练 | [run09_3m_100k_seed1.md](run09_3m_100k_seed1.md) | COMPLETED |
| Run 10：3m checkpoint 评估 | [run10_3m_100k_checkpoint_seed1.md](run10_3m_100k_checkpoint_seed1.md) | COMPLETED |
| Run 11：3m 最终 checkpoint 多种子评估 | [run11_3m_100k_checkpoint_seed_sweep.md](run11_3m_100k_checkpoint_seed_sweep.md) | COMPLETED |
| Run 13：3m 2M 标准 QMIX 基线 | [run13_3m_2m_baseline_seed1.md](run13_3m_2m_baseline_seed1.md) | COMPLETED |
| Run 15：8m 2M 标准 QMIX 基线 | [run15_8m_2m_baseline_seed1.md](run15_8m_2m_baseline_seed1.md) | COMPLETED |
| Run 16：2s3z 2M 标准 QMIX 基线 | [run16_2s3z_2m_baseline_seed1.md](run16_2s3z_2m_baseline_seed1.md) | COMPLETED |
| Run 17：3s5z 2M 标准 QMIX 基线 | [run17_3s5z_2m_baseline_seed1.md](run17_3s5z_2m_baseline_seed1.md) | COMPLETED |
| Run 18：1c3s5z 2M 标准 QMIX 基线 | [run18_1c3s5z_2m_baseline_seed1.md](run18_1c3s5z_2m_baseline_seed1.md) | COMPLETED |
| Run 20：5m_vs_6m 2M 标准 QMIX 基线 | [run20_5m_vs_6m_2m_baseline_seed1.md](run20_5m_vs_6m_2m_baseline_seed1.md) | COMPLETED |
| Run 21：3s_vs_5z 2M 标准 QMIX 基线 | [run21_3s_vs_5z_2m_baseline_seed1.md](run21_3s_vs_5z_2m_baseline_seed1.md) | COMPLETED |
| Run 22：8m_vs_9m 2M 标准 QMIX 基线 | [run22_8m_vs_9m_2m_baseline_seed1.md](run22_8m_vs_9m_2m_baseline_seed1.md) | COMPLETED |
| Run 23：3s5z_vs_3s6z 2M 标准 QMIX 基线 | [run23_3s5z_vs_3s6z_2m_baseline_seed1.md](run23_3s5z_vs_3s6z_2m_baseline_seed1.md) | COMPLETED |
| Run 24：MMM2 2M 标准 QMIX 基线 | [run24_MMM2_2m_baseline_seed1.md](run24_MMM2_2m_baseline_seed1.md) | COMPLETED |
| Run 25：2c_vs_64zg 2M 标准 QMIX 基线 | [run25_2c_vs_64zg_2m_baseline_seed1.md](run25_2c_vs_64zg_2m_baseline_seed1.md) | COMPLETED |
| Run 26：10m_vs_11m 2M 标准 QMIX 基线 | [run26_10m_vs_11m_2m_baseline_seed1.md](run26_10m_vs_11m_2m_baseline_seed1.md) | COMPLETED |
| Run 27：6h_vs_8z 2M 标准 QMIX 基线 | [run27_6h_vs_8z_2m_baseline_seed1.md](run27_6h_vs_8z_2m_baseline_seed1.md) | COMPLETED |
| Run 28：27m_vs_30m 2M 标准 QMIX 基线 | [run28_27m_vs_30m_2m_baseline_seed1.md](run28_27m_vs_30m_2m_baseline_seed1.md) | COMPLETED |
| 新实验模板 | [TEMPLATE.md](TEMPLATE.md) | 模板 |

## 命名规则

```text
run<编号>_<地图>_<主要变量>_seed<种子>.md
exp<编号>_<消融变量>_<地图>_seed<种子>.md
```

## 新实验检查清单

- [ ] 实验者在开跑前亲自填写预测、依据和反例条件
- [ ] Codex 记录完整启动命令
- [ ] Codex 记录代码改动文件和行号
- [ ] Codex 记录 Sacred、TensorBoard 和 checkpoint 路径
- [ ] Codex 记录胜率、奖励、损失、TD 误差等关键数据
- [ ] 实验者在跑完后亲自填写差异归因

“启动前（预测）”和“跑完后（归因）”不得由 Codex 代写。
