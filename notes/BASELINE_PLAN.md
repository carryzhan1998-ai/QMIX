# QMIX 基础地图实验计划

目标：先完成 QMIX 论文基础地图集的单 seed 基线，再开始模块消融。

统一设置：

- 算法：标准 QMIX
- 训练预算：2050000 个环境步
- 种子：第一轮统一使用 seed 1
- 评测：每 10000 步测试一次，每次 32 局
- 模型保存间隔：100000 步

## 已完成

| 难度 | 地图 | 状态 |
|---|---|---|
| Easy | 3m | COMPLETED |
| Easy | 8m | COMPLETED |
| Easy | 2s3z | COMPLETED |
| Easy | 3s5z | COMPLETED |
| Easy | 1c3s5z | COMPLETED |

## 待完成

| 难度 | 地图 | 状态 |
|---|---|---|
| Medium | 5m_vs_6m | COMPLETED |
| Medium | 3s_vs_5z | COMPLETED |
| Medium | 8m_vs_9m | COMPLETED |
| Hard/Super Hard | 3s5z_vs_3s6z | COMPLETED |
| Hard/Super Hard | MMM2 | COMPLETED |
| Hard/Super Hard | 2c_vs_64zg | COMPLETED |
| Hard/Super Hard | 10m_vs_11m | COMPLETED |
| Hard/Super Hard | 6h_vs_8z | COMPLETED |
| Hard/Super Hard | 27m_vs_30m | READY TO RUN（单独运行） |

## 执行顺序

1. 三张 Medium 地图已完成。
2. 按顺序完成六张 Hard/Super Hard 地图。
3. 所有地图使用相同预算、评测协议和 seed。
4. 基础地图完成后，从 1c3s5z 的 no-abs 消融开始模块实验。
