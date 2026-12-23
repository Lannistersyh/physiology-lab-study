# 主图补齐与复检记录（68 / 68 全部就绪）

全部 **68 / 68** 张实验专属 16:9 主图（`experiments/<slug>/assets/hero.jpg`）均已入库并通过 `verify_site.py` 全量 **9 / 9 DoD PASS**：
- 两两 `32×18` 中心化 RGB 余弦相似度最大值：**`0.6572`**（阈值 `< 0.68`，`high_pairs_count: 0`）。
- 已完成 **`exp57-cerebellectomy`**（由原误画草本叶片重绘为拱窗柔光下的平衡木杆与黄铜摆锤）和 **`exp68-stereotaxic-surgery`**（升级为窗边光影中的经典三维黄铜立体定向仪框架）两张重绘替换。
- 若后续有配额还想微调 `exp60-hippocampal-field-potential`（注：居中圆皿俯视构图易与 `exp32`/`exp64` 撞脸，建议采用极低侧视偏左非对称构图），可按 [illustration-prompts.json](illustration-prompts.json) 替换后重跑 `verify_site.py`。
