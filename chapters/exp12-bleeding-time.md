---
slug: exp12-bleeding-time
exp_no: 12
title: 出血时间的测定
system: blood
book_ref: 原书第五章 · 实验十二 · P.53–54
animal: 人（健康志愿者）
anesthesia: 无需麻醉（清醒配合，局部消毒针刺）
key_reagents: 75%酒精、消毒棉球
instruments: 采血针（建议一次性）、滤纸条、秒表
difficulty: 2
duration: 约 2 学时
summary: 通过消毒针刺人体耳垂或中指指端腹侧（深 2～3mm）令皮肤微血管自然出血，每隔 0.5min 用滤纸条无接触依次吸血形成衰减血迹点阵，测定出血至自行止血的时间（正常 1～4min），用以评估血管收缩与血小板主导的一期生理止血功能。
updated: 2026-12-22
---

## 实验核心导读

本实验是第五章“血液生理”的基础功能检测，讲授经典的 **Duke 法**（耳垂法）与指端法测定==出血时间==[^1]的规范流程。操作者于耳垂或中指指端腹侧标准浅刺 `2～3mm`，任血液自然流出，每隔 `0.5min` 用同一滤纸条新区无接触吸血至无迹可吸，借秒表或血点数换算止血时长。重点在于掌握无菌消毒、不挤血、不触创口三大操作底线，借肉眼可见的血迹衰减序列理解血管与血小板协同完成==生理止血==[^2]的动态机制，为紧随其后的凝血时间实验建立对照坐标。

![实验十二 · 怀表秒针、折叠吸水滤纸条与素陶钵微距（教学氛围插画）](assets/hero.jpg "实验十二 · 怀表秒针、折叠吸水滤纸条与素陶钵微距（教学氛围插画），非写实解剖图")

## 引言：从杜克耳垂试验到床旁止血初筛

`1910` 年，杜克（W. W. Duke）首创耳垂浅刺、定时滤纸吸血法，发现血小板显著减少者即使体外血液仍能凝固，皮肤针刺处却常渗血不止，由此确立了出血时间这一经典止血筛查指标。此后艾维（Ivy）进一步改良出前臂屈侧施加 `40mmHg` 血压袖带恒压并配合模板刀切口的方法，以减少切口深浅及局部血管张力差异带来的变异；而在基础生理学教学中，本书沿用的耳垂或指端滤纸法无需复杂器械、现象直观，仍适合用来体会皮肤==微循环==[^3]的早期止血动态。

纵观第五章的编排，实验十一（P.52–53）关注红细胞表面抗原—抗体反应，本实验聚焦血管壁与血小板的初始止血，紧接其后的实验十三（P.54）则测定血液离体后的凝固过程。三者串联学习，有助于建立“免疫配型—初始止血—瀑布凝血”的完整血液生理框架。

## 一、核心生理学原理

### 1. 生理止血三阶段与直观类比

> **生活类比**：把被刺破的微血管想成正在渗水的软橡皮水管。最快封漏通常分三步：① 先**捏扁破口**让水流骤减；② 用带黏性的**快干泥团糊住裂口**形成松软临时堵头；③ 再在外部**扎起钢筋网浇砂浆**固化封盖。

**回到标准生理学机制**（原书 P.53）：当皮肤小血管和毛细血管受损破裂时，生理止血依次经由三个紧密衔接的环节展开：

1. **受损血管收缩反应**：损伤即刻触发局部平滑肌肌源性痉挛及轴突反射，随即活化血小板释放 `5-羟色胺`（`5-HT`）、血栓素 `A₂`（`TXA₂`）等缩血管介质，使破口迅速缩小或闭合、局部血流减慢，减少初期失血并为血小板停留创造低剪切力微环境。
2. **血小板止血栓形成（==一期止血==[^4]核心）**：内皮受损暴露皮下胶原纤维后，血小板经血管性血友病因子（`vWF`）与膜受体（如 `GPIb`）介导**黏附**于破损处；随后发生形态改变与释放反应，释放 `ADP`、`TXA₂` 等活性物质，吸引更多游离血小板借助纤维蛋白原与 `GPIIb/IIIa` 架桥发生==血小板聚集==[^5]，堆砌成松软的白色止血栓暂堵破口。原书同时指出，部分血小板破裂释放血小板因子（现代称血小板磷脂/`PF3` 暴露），为局部凝血酶原复合物装配提供催化表面。
3. **局部血凝块形成（二期止血加固）**：凝血瀑布迅速启动，可溶性纤维蛋白原经凝血酶切割并交联转为不溶性==纤维蛋白==[^6]，编织成致密网架网罗血小板栓与血细胞，彻底封闭创口并防止再出血。

<figure class="svg-figure">
  <div class="svg-stage">
    <svg viewBox="0 0 680 240" width="680" height="240" role="img" aria-label="皮肤微血管受损后的生理止血三环节与出血时间检测窗口示意图">
      <rect x="0" y="0" width="680" height="240" rx="12" fill="var(--surface-2)"/>
      <text x="340" y="25" text-anchor="middle" font-size="13" fill="var(--text)" font-weight="700">微血管针刺损伤后的生理止血三环节与出血时间窗口</text>
      <rect x="20" y="39" width="196" height="126" rx="10" fill="var(--blue)" fill-opacity="0.08" stroke="var(--blue)" stroke-width="1.3"/>
      <text x="118" y="59" text-anchor="middle" font-size="12" fill="var(--blue)" font-weight="700">① 血管收缩反应</text>
      <path d="M 38 86 L 96 86 Q 118 98 140 86 L 198 86" fill="none" stroke="var(--red)" stroke-width="2.4"/>
      <path d="M 38 118 L 96 118 Q 118 106 140 118 L 198 118" fill="none" stroke="var(--red)" stroke-width="2.4"/>
      <line x1="118" y1="70" x2="118" y2="88" stroke="var(--text-muted)" stroke-width="1.5" stroke-dasharray="3,2"/>
      <polygon points="118,90 114,82 122,82" fill="var(--text-muted)"/>
      <text x="118" y="139" text-anchor="middle" font-size="10.5" fill="var(--text)">破口缩小、血流减慢</text>
      <text x="118" y="155" text-anchor="middle" font-size="10" fill="var(--text-muted)">肌源性痉挛 + 缩血管介质</text>
      <line x1="219" y1="102" x2="239" y2="102" stroke="var(--text-muted)" stroke-width="2" marker-end="url(#exp12Arr)"/>
      <rect x="242" y="39" width="196" height="126" rx="10" fill="var(--amber)" fill-opacity="0.1" stroke="var(--amber)" stroke-width="1.3"/>
      <text x="340" y="59" text-anchor="middle" font-size="12" fill="var(--amber)" font-weight="700">② 血小板止血栓（松软）</text>
      <line x1="260" y1="86" x2="318" y2="86" stroke="var(--red)" stroke-width="2.4"/>
      <line x1="362" y1="86" x2="420" y2="86" stroke="var(--red)" stroke-width="2.4"/>
      <line x1="260" y1="118" x2="420" y2="118" stroke="var(--red)" stroke-width="2.4"/>
      <circle cx="326" cy="88" r="7" fill="var(--amber)" fill-opacity="0.65" stroke="var(--amber)" stroke-width="1.2"/>
      <circle cx="340" cy="85" r="7.5" fill="var(--amber)" fill-opacity="0.65" stroke="var(--amber)" stroke-width="1.2"/>
      <circle cx="354" cy="88" r="7" fill="var(--amber)" fill-opacity="0.65" stroke="var(--amber)" stroke-width="1.2"/>
      <circle cx="333" cy="96" r="6.5" fill="var(--amber)" fill-opacity="0.65" stroke="var(--amber)" stroke-width="1.2"/>
      <circle cx="347" cy="96" r="6.5" fill="var(--amber)" fill-opacity="0.65" stroke="var(--amber)" stroke-width="1.2"/>
      <text x="340" y="139" text-anchor="middle" font-size="10.5" fill="var(--text)">黏附 → 释放 → 聚集堵口</text>
      <text x="340" y="155" text-anchor="middle" font-size="10" fill="var(--text-muted)">释放血小板因子（易被擦掉）</text>
      <line x1="441" y1="102" x2="461" y2="102" stroke="var(--text-muted)" stroke-width="2" marker-end="url(#exp12Arr)"/>
      <rect x="464" y="39" width="196" height="126" rx="10" fill="var(--green)" fill-opacity="0.09" stroke="var(--green)" stroke-width="1.3"/>
      <text x="562" y="59" text-anchor="middle" font-size="12" fill="var(--green)" font-weight="700">③ 纤维蛋白凝块加固</text>
      <line x1="482" y1="86" x2="540" y2="86" stroke="var(--red)" stroke-width="2.4"/>
      <line x1="584" y1="86" x2="642" y2="86" stroke="var(--red)" stroke-width="2.4"/>
      <line x1="482" y1="118" x2="642" y2="118" stroke="var(--red)" stroke-width="2.4"/>
      <rect x="537" y="77" width="50" height="28" rx="9" fill="var(--red)" fill-opacity="0.28" stroke="var(--green)" stroke-width="1.5"/>
      <path d="M 542 82 L 582 100 M 542 100 L 582 82 M 552 78 L 572 104 M 562 78 L 562 104" stroke="var(--green)" stroke-width="1.2"/>
      <text x="562" y="139" text-anchor="middle" font-size="10.5" fill="var(--text)">纤维蛋白网交联稳固封口</text>
      <text x="562" y="155" text-anchor="middle" font-size="10" fill="var(--text-muted)">二期止血（依赖凝血因子）</text>
      <path d="M 24 178 L 24 190 L 434 190 L 434 178" fill="none" stroke="var(--blue)" stroke-width="2"/>
      <text x="229" y="211" text-anchor="middle" font-size="11.5" fill="var(--blue)" font-weight="700">出血时间（BT，1～4 min）：反映血管与血小板功能</text>
      <path d="M 468 178 L 468 190 L 656 190 L 656 178" fill="none" stroke="var(--green)" stroke-width="1.8" stroke-dasharray="5,3"/>
      <text x="562" y="211" text-anchor="middle" font-size="11" fill="var(--green)" font-weight="600">凝血时间（CT，实验十三）</text>
      <text x="340" y="230" text-anchor="middle" font-size="10" fill="var(--text-muted)">注：止血终段仍依赖少量局部凝血；重度凝血因子缺乏偶可使 BT 轻度延长</text>
      <defs>
        <marker id="exp12Arr" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
          <path d="M0,1 L6,3.5 L0,6 Z" fill="var(--text-muted)"/>
        </marker>
      </defs>
    </svg>
  </div>
  <figcaption>图 12-1：微血管受损后的生理止血三环节与出血时间/凝血时间监测窗口对照（教学示意结构图，具体数值以原书实测为准）。</figcaption>
</figure>

### 2. 出血时间与凝血时间的本质差异

出血时间不同于==凝血时间==[^7]：前者在**活体破损微血管**处完成，血液能否及时停流主要取决于血管收缩特性、血小板数量及其黏附聚集功能，因此对血小板减少、血小板质量异常（如血小板无力症，或服用阿司匹林不可逆抑制环氧化酶导致的 `TXA₂` 合成障碍，效应可持续 `7～10` 天）以及毛细血管本身缺陷最为敏感；后者则反映离体血液接触带负电荷表面后内源性凝血因子激活并形成凝块的整体能力。

此外，血液流变学表明，微血管内的==红细胞比容==[^8]也会间接影响出血时间：正常层流中红细胞倾向轴心集中，产生的“边流效应”将血小板持续推向管壁边缘，显著提升其碰撞受损内皮的概率；重度贫血时红细胞比容下降，血小板边流减少，即便血小板计数正常，出血时间亦可能轻度延长。另需与实验十一（P.52–53）明确区分的是，血小板止血栓依靠膜受体活化与纤维蛋白原架桥聚集，本质上不同于抗原—抗体介导的==红细胞凝集==[^9]。

## 二、实验前准备：器材与消毒参数

对照原书 P.53 清点器材与药品，保持桌面干燥洁净，严格区分“洁净准备区”与“锐器污染处置区”：

| 分类 | 原书器材 / 药品 | 规格要点与教学补充 |
| --- | --- | --- |
| 实验对象 | 人（健康志愿者） | 术前询问出血史、用药史（尤其阿司匹林）与晕针史 |
| 穿刺器械 | 采血针 | 原书建议最好一次性使用；标准刺入深度 `2～3mm` |
| 吸血耗材 | 滤纸条 | 原书未规定具体尺寸，常用宽 `1.5～2.5cm`、长 `10～15cm` 定性滤纸 |
| 计时工具 | 秒表 | 分辨率须达到 `0.5s` 以上，便于准确卡点每 `0.5min`（`30s`） |
| 消毒用品 | `75%` 酒精、消毒棉球 | 消毒力优于过高浓度（免表层蛋白迅速凝固）；须静置**自然挥发干燥** |

**可选穿刺部位对比（原书 P.53–54）**：

| 部位 | 优点 | 局限与操作提示 |
| --- | --- | --- |
| **耳垂下缘**（Duke 位） | 角质层薄、痛觉较轻、毛细血管丰富、血滴易垂落 | 须搭档协同操作，提前挽发避开耳饰与衣领污染 |
| **中指指端腹侧** | 便于自测观察及事后按压止血 | 角质较厚易刺浅不出圆滴；指端末梢密，痛觉较敏 |

> [!SAFETY] 生物安全、伦理与禁忌红线
> 严格执行“一人一针、一用一弃”，操作他人血液时应佩戴一次性手套防血源感染，用毕采血针即刻投入防刺**锐器盒**。凡有明确出血性疾病史（如血友病、血小板减少性紫癜）、近期服用阿司匹林等抗血小板药或抗凝药、局部皮肤感染及既往严重晕针者，均**禁做教学针刺**。原书给出正常值为 `1～4min`，未明文设定强制止血时限；按现代教学安全规范，若持续出血超 **`10min`**（临床亦常以 `10～15min` 封顶），必须立即放弃等待并予无菌棉球持续压迫止血，记录“大于测定上限”并建议就医排查。

## 三、手术与操作全流程拆解

据原书 P.53–54 拆解为 `8` 个原子步骤，完成一项勾选一项：

- [ ] **筛查与体位准备**：确认志愿者无出血史、抗血小板用药及晕针史，取舒适坐位稳托前臂（耳垂法头微向对侧偏斜），备齐无菌采血针、锐器盒、干棉球与已清零秒表。
- [ ] **预设滤纸分区**：将干燥吸水性滤纸条平置洁净桌面，以铅笔在边缘轻标 `0.5`、`1.0`、`1.5`、`2.0`、`2.5`、`3.0`…间距区，确保每次吸拭落于空白新区、互不重叠。
- [ ] **局部按摩充血**：轻柔按摩耳垂或中指指端腹侧约 `15～30s`，使皮肤微红发热、毛细血管充血良好；切忌粗暴揉搓导致皮下瘀血。
- [ ] **酒精规范消毒**：以 `75%` 酒精棉球由内向外螺旋擦拭穿刺区，**静置待酒精自然完全挥发干燥**再进针，避免用嘴吹干或残液稀释血滴、诱发红细胞==溶血==[^10]。
- [ ] **标准浅刺并即刻计时**：绷紧皮肤，持无菌一次性采血针垂直刺入 `2～3mm` 深后利落拔针并弃入锐器盒；任血液自然涌出，**切勿用手挤血**，自血液开始流出瞬间按秒表（记 `t = 0`）。
- [ ] **每隔 `0.5min` 无接触吸血**：自 `t = 0.5min` 起，每半分钟移至同一滤纸条的新区，用纸边轻触血滴顶端吸去血液，动作轻快，确保纸面绝不碰触皮肤伤口与初生血栓。
- [ ] **终点判定与压迫止血**：当连续一次（如 `3.0min`）吸不到血液时停表，以此前最后一次可见血迹时刻为准，即刻用干消毒棉球轻压伤口 `1～2min` 至无渗血。
- [ ] **核对结果与废物处置**：水平展开滤纸条核验首滴直径（原书正常约 `1～2cm`），以 `血点数 × 0.5min` 与秒表读数互校；染血滤纸与棉球投入医疗废物袋，洗手消毒。

> [!SAFETY] 三大高频“雷区”（原书 P.54）
> 1. **酒精未干**：灼痛易诱发晕针，且稀释血滴并致溶血。
> 2. **挤压出血**：挤出组织液加速外源凝血并扭曲压力；过浅须换新针重刺。
> 3. **滤纸擦伤**：揭落松软血小板栓导致反复再出血，严重假性延长。

## 四、观察项目、预期曲线与机制逐项解读

对照原书图 5-2，正常衰减与异常延长系列血迹示意如下：

<figure class="svg-figure">
  <div class="svg-stage">
    <svg viewBox="0 0 680 240" width="680" height="240" role="img" aria-label="滤纸条上的系列血迹衰减示意与正常异常对照图">
      <rect x="0" y="0" width="680" height="240" rx="12" fill="var(--surface-2)"/>
      <text x="340" y="24" text-anchor="middle" font-size="13" fill="var(--text)" font-weight="700">滤纸条系列血迹衰减规律（对照原书图 5-2）与正常/异常示意</text>
      <text x="22" y="65" font-size="12" fill="var(--green)" font-weight="700">正常衰减</text>
      <text x="22" y="81" font-size="10.5" fill="var(--text-muted)">示例 5 点</text>
      <rect x="104" y="41" width="466" height="58" rx="6" fill="var(--surface)" stroke="var(--text-muted)" stroke-width="1.2"/>
      <circle cx="148" cy="70" r="20" fill="var(--red)" fill-opacity="0.88"/>
      <circle cx="222" cy="70" r="14.5" fill="var(--red)" fill-opacity="0.8"/>
      <circle cx="294" cy="70" r="10.5" fill="var(--red)" fill-opacity="0.72"/>
      <circle cx="366" cy="70" r="6.8" fill="var(--red)" fill-opacity="0.62"/>
      <circle cx="438" cy="70" r="3.4" fill="var(--red)" fill-opacity="0.52"/>
      <circle cx="510" cy="70" r="8" fill="none" stroke="var(--green)" stroke-width="1.4" stroke-dasharray="3,2"/>
      <text x="510" y="74" text-anchor="middle" font-size="9.5" fill="var(--green)" font-weight="700">无</text>
      <text x="148" y="114" text-anchor="middle" font-size="10.5" fill="var(--text)">0.5</text>
      <text x="222" y="114" text-anchor="middle" font-size="10.5" fill="var(--text)">1.0</text>
      <text x="294" y="114" text-anchor="middle" font-size="10.5" fill="var(--text)">1.5</text>
      <text x="366" y="114" text-anchor="middle" font-size="10.5" fill="var(--text)">2.0</text>
      <text x="438" y="114" text-anchor="middle" font-size="10.5" fill="var(--text)">2.5</text>
      <text x="510" y="114" text-anchor="middle" font-size="10.5" fill="var(--green)" font-weight="600">3.0 min</text>
      <rect x="580" y="50" width="88" height="40" rx="8" fill="var(--green)" fill-opacity="0.14" stroke="var(--green)" stroke-width="1.2"/>
      <text x="624" y="67" text-anchor="middle" font-size="10.5" fill="var(--green)" font-weight="700">BT = 2.5 min</text>
      <text x="624" y="82" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">5 × 0.5 min</text>
      <text x="22" y="155" font-size="12" fill="var(--red)" font-weight="700">明显延长</text>
      <text x="22" y="171" font-size="10.5" fill="var(--text-muted)">示意 &gt;4 min</text>
      <rect x="104" y="131" width="466" height="58" rx="6" fill="var(--surface)" stroke="var(--text-muted)" stroke-width="1.2"/>
      <circle cx="140" cy="160" r="18" fill="var(--red)" fill-opacity="0.88"/>
      <circle cx="194" cy="160" r="17" fill="var(--red)" fill-opacity="0.84"/>
      <circle cx="248" cy="160" r="16" fill="var(--red)" fill-opacity="0.8"/>
      <circle cx="302" cy="160" r="15" fill="var(--red)" fill-opacity="0.78"/>
      <circle cx="356" cy="160" r="14" fill="var(--red)" fill-opacity="0.74"/>
      <circle cx="410" cy="160" r="13.5" fill="var(--red)" fill-opacity="0.7"/>
      <circle cx="464" cy="160" r="13" fill="var(--red)" fill-opacity="0.66"/>
      <circle cx="518" cy="160" r="12.5" fill="var(--red)" fill-opacity="0.62"/>
      <line x1="538" y1="160" x2="560" y2="160" stroke="var(--red)" stroke-width="2" stroke-dasharray="3,2"/>
      <text x="140" y="204" text-anchor="middle" font-size="10" fill="var(--text)">0.5</text>
      <text x="194" y="204" text-anchor="middle" font-size="10" fill="var(--text)">1.0</text>
      <text x="248" y="204" text-anchor="middle" font-size="10" fill="var(--text)">1.5</text>
      <text x="302" y="204" text-anchor="middle" font-size="10" fill="var(--text)">2.0</text>
      <text x="356" y="204" text-anchor="middle" font-size="10" fill="var(--text)">2.5</text>
      <text x="410" y="204" text-anchor="middle" font-size="10" fill="var(--text)">3.0</text>
      <text x="464" y="204" text-anchor="middle" font-size="10" fill="var(--text)">3.5</text>
      <text x="518" y="204" text-anchor="middle" font-size="10" fill="var(--red)" font-weight="600">4.0 min…</text>
      <rect x="580" y="140" width="88" height="40" rx="8" fill="var(--red)" fill-opacity="0.14" stroke="var(--red)" stroke-width="1.2"/>
      <text x="624" y="157" text-anchor="middle" font-size="10.5" fill="var(--red)" font-weight="700">BT &gt; 4 min</text>
      <text x="624" y="172" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">待排查病因</text>
      <text x="340" y="227" text-anchor="middle" font-size="10" fill="var(--text-muted)">t = 0 出血起计时，t = 0.5 min 吸首点（原书首滴参考 1～2 cm）；10 min 未止须压迫止血</text>
    </svg>
  </div>
  <figcaption>图 12-2：滤纸条系列血迹衰减与出血时间计点换算示意（教学示意曲线，具体幅值与直径以原书实测为准）。</figcaption>
</figure>

1. **标准浅刺自然出血 → 首滴饱满（原书参考直径约 `1～2cm`），随后逐点平滑缩小至 `1～4min` 内归零 → 生理止血链条完整**：血管收缩与血小板聚集有序堵口，因采样间隔为 `0.5min`，结果分辨率为 `±0.5min`。
2. **首点采样时点 → 从 `t = 0` 出血计时、`t = 0.5min` 首次吸拭 → `血点数 n × 0.5min` 恰与秒表吻合**：若误在 `t = 0` 刚出血时也吸了一点，则 `n` 个点实际仅对应 `(n - 1) × 0.5min`。
3. **刺入过浅（`< 2mm`）或用力挤压 → 首滴血点明显偏小、骤减停血 → 假性缩短**：未刺及富毛细血管层，或外压带出大量组织液加速局部外源凝血并改变血管张力，结果失真。
4. **滤纸反复触碰创口 → 血点已缩小却突然再度放大 → 假性延长**：外力机械性擦脱尚未经纤维蛋白网加固的松软血小板止血栓，人为引发反复再出血。
5. **血小板减少/质量异常或血管缺陷 → 血迹长时间维持较大直径而不衰减（`> 4min`） → 真性一期止血障碍**。相比之下，常规剂量的==肝素==[^11]通过增强抗凝血酶活性抑制凝血酶与纤维蛋白生成，主要显著延长凝血时间而非出血时间，仅在大剂量抗凝或合并血小板减少时影响止血。

| 维度 | 正常参考（P.53–54） | 操作干扰（须重测） | 真性异常（须评估） |
| --- | --- | --- | --- |
| 出血时间 | `1～4min` | `< 1min` 或忽停忽流 | 复测仍 `> 4min` |
| 首滴直径 | 约 `1～2cm` | 过小稀淡或水晕扩散 | 饱满偏大涌出不止 |
| 衰减规律 | 单调均匀递减 | 跳变或相邻洇融 | 多点等大无收敛 |

> [!EXPECTED] 正常预期（原书 P.53–54）
> 针刺 `2～3mm` 自然出血后，首滴血迹约 `1～2cm`（随部位与针具略有差异），其后每 `0.5min` 平滑递减，总时间 **`1～4min`**（约 `2～8` 点），轻压即止。

## 五、常见实验失败现象与排错对照

| 异常现象 | 常见原因 | 补救与预防 |
| --- | --- | --- |
| 仅微量渗血 | 刺深 `< 2mm` 或末梢发冷 | 禁挤压；保暖轻揉后换新针重刺 `2～3mm` |
| 血迹呈稀淡扩散 | `75%` 酒精未挥发干 | 弃用记录，待干后换对侧部位重测 |
| 先缩后突增 | 滤纸触碰或刮脱血栓 | 稳托腕部，纸尖仅轻触血滴顶端 |
| 相邻血点洇融 | 分区间距过小或倾斜 | 预设 `2.5～3cm` 分区并水平放置 |
| 计点差 `0.5min` | `t = 0` 误多吸首点 | 统一 `t = 0.5min` 首吸，双人核表 |
| 面色苍白头晕 | 晕针或血管迷走反应 | 即刻停测压迫止血，平卧抬腿并报教师 |
| 超 `10min` 不止 | 潜在止血缺陷或服药史 | 强制压迫止血，终止重刺并建议就诊 |

## 六、原书思考题与主动回忆自测

:::recall 原书思考题 1：血小板减少时，对出血有何影响？
提示：沿“白色止血栓 → 血小板因子与凝血加速 → 血块回缩 → 临床表现与 BT/CT”完整回答。
---
**解析与推理链**：当血小板显著减少（临床上常指 `< 100×10⁹/L`，尤其 `< 50×10⁹/L` 时自发出血风险明显升高）时，破损微血管虽仍能发生初始收缩，却难以及时黏附聚集形成松软的白色止血栓，**一期止血发生障碍**；同时血小板释放的缩血管介质（`5-HT`、`TXA₂`）和血小板因子（磷脂/`PF3`）减少，削弱血管持续收缩、凝血加速以及后期**血块回缩**（血块松软易破）。因此表现为**出血时间显著延长**，微小创伤后渗血不易自止，皮肤黏膜易现瘀点、紫癜；但常规体外凝血时间多仍基本正常。
:::

:::recall 延伸自测 2：为何严禁用力挤压局部，也不得用滤纸触碰伤口？
提示：分别比较二者引起的“假缩短”与“假延长”机制。
---
**解析与推理链**：用力挤压一方面人为改变微血管局部压力与血流状态，另一方面将创周含组织凝血活酶（Ⅲ 因子）的组织液大量挤入伤口，既稀释血滴又加速外源凝血，导致**假性缩短**或点径失真；滤纸触碰则会直接擦拭粘脱脆弱的初生血小板止血栓，反复重启出血，导致**假性延长**。
:::

:::recall 延伸自测 3：出血时间显著延长但凝血时间（实验十三，P.54）基本正常，提示何处异常？
提示：对照图 12-1 中 BT 与 CT 分别监测的生理窗口。
---
**解析与推理链**：典型提示**一期止血障碍（血小板或微血管壁缺陷）**，而内源性凝血因子通路总体尚可。常见于免疫性血小板减少性紫癜、血小板无力症、服用阿司匹林或氯吡格雷等抗血小板药物，以及 `vWF` 异常（血管性血友病）或遗传性毛细血管扩张症；典型血友病（缺乏 Ⅷ/Ⅸ 因子）则相反，呈凝血时间显著延长而出血时间多正常。
:::

:::recall 延伸自测 4：若在 t = 0 立刻吸首点，此后每 0.5min 吸一次共得 6 点，直接算 3.0min 准确吗？
提示：数清 6 个采样时刻之间一共有几个 0.5min 的时间间隔。
---
**解析与推理链**：不准确，这会产生 **`0.5min` 的高估误差**。`6` 个采样点依次发生在 `t = 0`、`0.5`、`1.0`、`1.5`、`2.0`、`2.5min`，总计仅含 **`5` 个 `0.5min` 间隔**，最后一次见到血迹的时刻应为 `2.5min`。原书“血点数 × `0.5`”公式成立的前提，是从出血开始计时但不立即吸拭，**等到 `t = 0.5min` 才吸取第一点**。
:::

## 注释

[^1]: **出血时间**：微血管标准针刺后血液自然流出至自止的时间（正常 `1～4min`），反映血管与血小板功能。[主站词卡](../../index.html#term-bleeding-time) · P.53–54。
[^2]: **生理止血**：血管收缩、血小板栓形成与血液凝固协同完成的自限性止血过程。[主站词卡](../../index.html#glossary-section) · P.53。
[^3]: **微循环**：微动脉、毛细血管与微静脉间的血流循环，是针刺出血发生部位。[主站词卡](../../index.html#term-microcirculation) · P.53。
[^4]: **一期止血**：借血管收缩与血小板黏附聚集形成松软白色栓的初始止血阶段。[主站词卡](../../index.html#glossary-section) · P.53。
[^5]: **血小板聚集**：活化血小板经表面受体与纤维蛋白原架桥结合成团的过程。[主站词卡](../../index.html#glossary-section) · P.53。
[^6]: **纤维蛋白**：凝血终末阶段由纤维蛋白原转化交联形成的不溶性网状蛋白。[主站词卡](../../index.html#term-fibrin) · P.54。
[^7]: **凝血时间**：血液离体接触异物至凝固的时间（玻片法 `2～8min`），反映内源性凝血因子。[主站词卡](../../index.html#term-clotting-time) · P.54。
[^8]: **红细胞比容**：红细胞占全血容积的百分比，其边流效应促血小板靠壁。[主站词卡](../../index.html#term-hematocrit) · 第五章关联。
[^9]: **红细胞凝集**：抗原与抗体介导的红细胞簇聚，机制异于血小板聚集。[主站词卡](../../index.html#term-agglutination) · P.52–53。
[^10]: **溶血**：红细胞膜破裂释放血红蛋白；未干酒精可诱发局部溶血。[主站词卡](../../index.html#term-hemolysis) · 第五章关联。
[^11]: **肝素**：增强抗凝血酶活性以抑制凝血酶的抗凝剂，主要延长凝血时间。[主站词卡](../../index.html#term-heparin) · 抗凝对照。

## 参考来源

- 刘少金、胡祁生 主编：《生理学实验指导》，武汉大学出版社，2001 年 9 月第 1 版第 1 次印刷：第五章 实验十二（P.53–54，撰稿：严晓红、刘少金）。
- 关联实验：实验十一《血型鉴定与交叉配血》（P.52–53，杨芳）、实验十三《凝血时间的测定》（P.54）。
- 核校说明：OCR 误识的“买验对象”“实验材和药品”“图-2”“严晓紅”已据 P.53–54 扫描原图逐字校回；原书正文清晰完整，无模糊或印刷笔误，另已补注教学所需的滤纸尺寸与 `10min` 止血上限。
