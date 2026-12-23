# 《生理学实验指导》深度学习网站

基于 **刘少金、胡祁生 主编《生理学实验指导》（武汉大学出版社，2001 年 9 月第 1 版，ISBN 7-307-03305-4/Q·72）** 构建的纯静态、零构建依赖、护眼舒适型深度学习网站。

## 核心特性
- **全书 100% 覆盖**：完整收录第四章至第十四章全部 **68 个实验**（实验一～实验六十八），按 8 大生理系统分类映射，每页强绑定原书章节与页码溯源（单篇正文 `3509～5153` 汉字，均长 `3966` 字，共标注 **`79`** 处 `待核对原书` 显式核验点与 **`379`** 条互链术语词卡）。
- **原书总论速查库**：收录第二章至第三章常用的生理盐溶液配方（任氏液、乐氏液、台氏液、生理盐水及基础液）、抗凝剂肝素用量、常用麻醉药剂量表、实验动物生理正常值表及 D-951 微机化实验教学系统记录参数表。
- **护眼舒适阅读系统**：
  - 三套配色主题：`温润纸感（默认护眼米白）` / `清爽纯白` / `深夜暖灰暗色`
  - 三档正文字号：`16px` / `18px` / `20px`
  - 跨主站与全部 68 个子站通过 `localStorage` 自动同步主题、字号、阅读进度与实验步骤勾选状态。
- **主动回忆与沉浸精读**：
  - 左侧 `260px` 吸顶目录 + 当前章节高亮 + 一键「专注模式」
  - 交互式预习步骤 Checklist + 红色安全与避坑红线提示
  - 底部悬浮术语快查抽屉（`#term-drawer`）+ 主站 3 列可折叠术语/试剂/仪器 Little Card 词典
  - 折叠式主动回忆思考题卡 + 图片点击放大灯箱（`#fig-lightbox`）+ `@media print` 清晰打印实验预习单
- **双轨视觉系统**：每篇配备 1 张 16:9 温润学院派暖光水粉手绘专属主图（当前已入库 `6/68` 张 AI 原画：`exp01`、`exp02`、`exp03`、`exp04`、`exp06`、`exp07`，两两最大余弦相似度 `0.4947`；其余 `62` 张 Prompt 见 [missing-image-prompts.md](missing-image-prompts.md) 待补绘放入对应 `assets/hero.jpg`），关键生理波形均配高对比教学示意 SVG。

## 目录结构
```text
.
├── index.html                  # 主站学习总览控制台
├── styles.css                  # 主站样式与三套护眼 :root 设计变量（单点真源）
├── subsite.css                 # 实验精读子站样式（复用 styles.css 变量）
├── app.js                      # 主站交互逻辑（原生 JS + localStorage）
├── subsite.js                  # 子站交互逻辑（目录高亮/清单/抽屉/灯箱/专注模式）
├── data.js                     # 编译生成的实验元数据、术语库与总论速查数据
├── build_study_site.py         # 纯 Python 标准库零依赖静态构建器
├── verify_site.py              # 全量 DoD 终验与视觉相似度审计脚本
├── chapters/<slug>.md          # 68 篇带 YAML Frontmatter 的结构化精读源码
├── experiments/<slug>/         # 自动编译的独立精读页及专属主图 assets/hero.jpg
├── EXPERIMENTS.md              # 全书 68 实验清单与分类映射表
├── style-guide.md              # 护眼 UI 与视觉设计规范
├── illustration-prompts.json   # 全书 68 场景去重提示词矩阵
├── .nojekyll                   # GitHub Pages 静态托管标记
└── .gitignore
```

## 本地使用与重新构建
1. **直接离线阅读**：双击打开根目录下的 `index.html` 即可在浏览器中丝滑离线运行（无需启动服务器）。
2. **修改章节后重新编译**（仅需 Python 3 标准库，零第三方依赖）：
   ```bash
   python3 build_study_site.py
   ```
3. **运行全量终验脚本**（若需运行图像相似度与拼图检测，需预装 Pillow/NumPy）：
   ```bash
   python3 verify_site.py
   ```

## 部署至 GitHub Pages
将本目录推送至 GitHub 仓库的 `main` 分支，在仓库 **Settings → Pages → Deploy from a branch** 中选择 `main` 与 `/ (root)` 保存即可（已包含 `.nojekyll`）。

## 权威性与存疑标注说明
本站严格对照《生理学实验指导》2001 年第 1 版原书原文整理；凡原书印刷疑点、扫描局部模糊或原文未给出的具体数值，均显式标注 <span style="background:#fce8e6;color:#b3261e;padding:0 4px;border-radius:4px;">待核对原书</span>，绝不凭通识脑补覆盖原书。仅供医学教育与个人实验预习参考；开展真实动物实验前须遵守所在机构伦理审查与实验室安全规程。
