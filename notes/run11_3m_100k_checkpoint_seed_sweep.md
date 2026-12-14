# 实验 Run 11：3m 100k 最终 checkpoint 多种子评估

## 元信息

- 地图：3m
- 算法：qmix
- 模型训练 seed：1
- 加载步数：100017
- 评估环境 seed：101–110
- 每个环境 seed 评估局数：1
- 总评估次数：10
- 状态：PLANNED
- 日志：每个环境 seed 对应一个独立 Sacred run
- 改动：无；只评估 Run 9 最终 checkpoint，不更新模型。
- checkpoint：`results/models/qmix_3m_100k__2026-12-14_11-27-25/100017/`

## 启动前（预测）——跑之前必须写完

<!-- 由实验者填写，Codex 不代写。 -->

## 实验命令

```bash
cd /home/cc/projects/QMIX
export SC2PATH=/home/cc/StarCraftII
export CUDA_VISIBLE_DEVICES=0

for eval_seed in 101 102 103 104 105 106 107 108 109 110; do
  .venv/bin/python src/main.py \
    --config=qmix \
    --env-config=sc2 \
    with \
    env_args.map_name=3m \
    seed="$eval_seed" \
    name="qmix_3m_100k_eval_seed${eval_seed}" \
    label="eval_3m_100k_checkpoint100017_envseed${eval_seed}" \
    checkpoint_path=results/models/qmix_3m_100k__2026-12-14_11-27-25 \
    load_step=100017 \
    evaluate=True \
    test_nepisode=1 \
    use_cuda=True \
    use_tensorboard=False \
    save_model=False
done
```

## 实验过程关键数据

| 环境 seed | 测试胜率 | 测试回报 | 死亡队友 | 击杀敌人 | Episode 长度 | Sacred run |
|---:|---:|---:|---:|---:|---:|---|
| 101 | | | | | | |
| 102 | | | | | | |
| 103 | | | | | | |
| 104 | | | | | | |
| 105 | | | | | | |
| 106 | | | | | | |
| 107 | | | | | | |
| 108 | | | | | | |
| 109 | | | | | | |
| 110 | | | | | | |
| 汇总 | | | | | | |

## 跑完后（归因）

<!-- 由实验者填写，Codex 不代写。 -->
