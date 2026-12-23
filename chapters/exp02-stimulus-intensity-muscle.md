---
slug: exp02-stimulus-intensity-muscle
exp_no: 2
title: 不同的刺激强度对肌肉收缩的影响
system: nerve-muscle
book_ref: 原书第四章 · 实验二 · P.35–37
animal: 蟾蜍或蛙（两栖类）
anesthesia: 经枕骨大孔双毁髓（捣毁脑和脊髓）
key_reagents: 任氏液（NaCl 6.5g、KCl 0.14g、CaCl₂ 0.12g、NaHCO₃ 0.2g、NaH₂PO₄ 0.01g，蒸馏水至 1000ml）
instruments: 蛙板、刺蛙针、粗剪刀、手术剪、眼科剪、尖镊子、圆头镊、玻璃分针数根、锌铜弓、小烧杯、滴管、大头针、细棉线、肌槽、张力换能器、铁支架、双凹夹、D-951微机化实验教学系统
difficulty: 3
duration: 约 2 学时
summary: 在固定单次刺激与波宽 1ms 条件下，以蟾蜍或蛙坐骨神经腓肠肌标本连接肌槽、张力换能器与 D-951 系统，逐级增大刺激强度，验证骨骼肌收缩幅度由无到有、阶梯增高直至平台的规律，区分阈刺激、阈上刺激与最大刺激。
updated: 2026-12-22
---

## 实验核心导读

本实验在实验一制备的坐骨神经腓肠肌标本基础上，首次接入定量电刺激与微机记录系统，验证**刺激强度与骨骼肌收缩幅度的关系**。实验锁定“单次”刺激方式与 `1ms` 刺激波宽，将刺激强度由最小逐级调大，借助张力换能器把机械收缩转为 D-951 实时波形。通过本节精读，你将理解“单纤维全或无”与“整肌等级收缩”如何统一，并能现场应对连线松紧失当、干燥疲劳与仪器漏电三类高频故障。

![实验二 · 阶梯刻度式老式电压旋钮与银丝肌槽侧影（教学氛围插画）](assets/hero.jpg "实验二 · 阶梯刻度式老式电压旋钮与银丝肌槽侧影（教学氛围插画），非写实解剖图")

## 引言：从“能收缩”到定量测兴奋性

实验一用双金属微电流触发蛙腿抽搐，证明生物电可驱动肌肉；但要定量比较不同神经、肌肉或药物对兴奋性的影响，仅凭“动或不动”远远不够，必须借助参数精确可控的电刺激器标定临界值，掌握==阈刺激==[^1]、==阈上刺激==[^2]和==最大刺激==[^3]。这一规律亦是临床神经电诊断与运动控制的底层逻辑：肌电检查与神经传导测定时，常需逐步加大刺激强度直至诱出不再增高的最大复合波幅，方能可靠判断外周神经脱髓鞘、轴索损伤或重症肌无力；日常提轻物与搬重物的肌力微调，同样依赖运动单位募集机制。

## 一、核心生理学原理

### 1. 有效刺激三要素与控制变量

原书（P.35）指出，刺激引起可兴奋组织兴奋须使三个参数同时达到临界值：**刺激强度、刺激持续时间（波宽）以及刺激强度对时间的变化率（即强度对时间的微分）**。若电流上升过缓，组织膜钠通道失活与适应机制启动，即使强度不小也不易兴奋；若波宽过短，则需要显著提高强度才能弥补。本实验固定刺激方式为“单次”、波宽固定为 `1ms`（矩形方波前沿陡峭、变化率足够），仅单独改变刺激强度这一自变量，从而可靠测定阈强度与最大刺激强度。

### 2. 生活类比与生理机制过渡

> **直观物理类比**：把坐骨神经干想成控制数百盏独立吊灯的总闸排，每盏开关弹力松紧各不相同，但任意一盏灯一旦按下就全亮、松开即熄灭，不存在“半亮”状态。缓缓压下总闸：力气太小时一盏不亮；刚推开最灵敏的几盏时厅里泛起微光；继续加力，更多较“涩”开关陆续接通，整体亮度阶梯升高；等所有吊灯全亮后，哪怕再把推力加倍，亮度也绝不再增高。

**回到标准生理学机制**：单根神经或肌纤维的兴奋严格遵循“全或无”定律——要么不发动作电位，要么产生恒定幅度的完整反应。但坐骨神经干由大量直径、髓鞘厚度及兴奋性各异的纤维捆绑而成，电刺激后叠加形成==神经干动作电位==[^4]。兴奋性最高、阈强度最低的一小群纤维最先兴奋，经==神经-肌肉接头==[^5]驱动其所支配的==运动单位==[^6]引发微缩；随强度越过阈值持续增大，更多兴奋性较低的纤维被依次“募集”，参与收缩的运动单位数目呈空间总和增多，全肌机械张力遂阶梯上升。全部运动纤维同时兴奋时全肌达最高平台，此时的**最小**强度即最大刺激；此后进入超最大刺激区，再无新纤维可募集，幅值不再升高。

### 3. 最大刺激边界与记录条件

最大刺激是引起最大收缩强度的**最小**刺激强度，读数应取曲线刚停止增高那一档，而非盲目旋大（过强易伤神经、极化电极并漏电直激肌肉）。机械记录靠==张力传感器==[^7]（原书实验二称“张力换能器”，与 P.15 同义）完成：连线过松会耗损缩短行程、漏检阈收缩；过紧则过拉肌节降低主动张力并抬高基线。每次收缩后须休息 `0.5～1 分钟`，防叠加偏离单收缩向==强直收缩==[^8]偏移及疲劳衰减。

<figure class="svg-figure">
  <div class="svg-stage">
    <svg viewBox="0 0 680 240" width="680" height="240" role="img" aria-label="不同刺激强度下的单次骨骼肌收缩曲线与对应电刺激方波示意图">
      <rect x="0" y="0" width="680" height="240" rx="12" fill="var(--surface-2)"/>
      <text x="14" y="42" font-size="11.5" fill="var(--text)" font-weight="600">肌张力</text>
      <text x="14" y="57" font-size="10.5" fill="var(--text-muted)">(相对幅度)</text>
      <text x="14" y="182" font-size="11.5" fill="var(--text)" font-weight="600">刺激强度</text>
      <text x="14" y="197" font-size="10.5" fill="var(--text-muted)">(电压/电流)</text>
      <line x1="68" y1="24" x2="68" y2="128" stroke="var(--text-muted)" stroke-width="1.3"/>
      <line x1="68" y1="124" x2="652" y2="124" stroke="var(--text-muted)" stroke-width="1.3"/>
      <line x1="68" y1="148" x2="68" y2="208" stroke="var(--text-muted)" stroke-width="1.3"/>
      <line x1="68" y1="206" x2="652" y2="206" stroke="var(--text-muted)" stroke-width="1.3"/>
      <line x1="68" y1="46" x2="652" y2="46" stroke="var(--green)" stroke-width="1.2" stroke-dasharray="5 4"/>
      <text x="602" y="41" font-size="10.5" fill="var(--green-text)" font-weight="600">最大平台</text>
      <path d="M 76 124 L 136 124" fill="none" stroke="var(--text-muted)" stroke-width="2"/>
      <text x="106" y="113" font-size="10.5" fill="var(--text-muted)" text-anchor="middle">无反应</text>
      <path d="M 164 124 L 180 124 Q 186 124 191 109 Q 196 105 203 116 Q 210 124 228 124" fill="none" stroke="var(--blue)" stroke-width="2.4"/>
      <text x="196" y="97" font-size="10.5" fill="var(--blue-text)" font-weight="600" text-anchor="middle">初现微收缩</text>
      <path d="M 254 124 L 270 124 Q 277 124 282 86 Q 287 79 294 102 Q 302 124 318 124" fill="none" stroke="var(--amber)" stroke-width="2.4"/>
      <text x="286" y="73" font-size="10.5" fill="var(--amber-text)" font-weight="600" text-anchor="middle">幅值增大</text>
      <path d="M 344 124 L 360 124 Q 367 124 372 64 Q 377 56 385 88 Q 394 124 410 124" fill="none" stroke="var(--amber)" stroke-width="2.4"/>
      <text x="376" y="51" font-size="10.5" fill="var(--amber-text)" font-weight="600" text-anchor="middle">继续增高</text>
      <path d="M 434 124 L 450 124 Q 457 124 462 52 Q 467 44 475 80 Q 485 124 500 124" fill="none" stroke="var(--green)" stroke-width="2.6"/>
      <text x="466" y="38" font-size="10.5" fill="var(--green-text)" font-weight="700" text-anchor="middle">首次达峰</text>
      <path d="M 524 124 L 540 124 Q 547 124 552 52 Q 557 44 565 80 Q 575 124 590 124" fill="none" stroke="var(--red)" stroke-width="2.4"/>
      <text x="556" y="38" font-size="10.5" fill="var(--red-text)" font-weight="600" text-anchor="middle">不再增高</text>
      <text x="150" y="128" font-size="11" fill="var(--text-muted)" text-anchor="middle">//</text>
      <text x="241" y="128" font-size="11" fill="var(--text-muted)" text-anchor="middle">//</text>
      <text x="331" y="128" font-size="11" fill="var(--text-muted)" text-anchor="middle">//</text>
      <text x="422" y="128" font-size="11" fill="var(--text-muted)" text-anchor="middle">//</text>
      <text x="512" y="128" font-size="11" fill="var(--text-muted)" text-anchor="middle">//</text>
      <text x="332" y="142" font-size="10.5" fill="var(--text-muted)" text-anchor="middle">每次刺激后休息约 0.5～1 分钟（防疲劳与叠加）</text>
      <path d="M 102 206 L 102 197 L 110 197 L 110 206" fill="none" stroke="var(--text-muted)" stroke-width="2"/>
      <path d="M 192 206 L 192 189 L 200 189 L 200 206" fill="none" stroke="var(--blue)" stroke-width="2.2"/>
      <path d="M 282 206 L 282 179 L 290 179 L 290 206" fill="none" stroke="var(--amber)" stroke-width="2.2"/>
      <path d="M 372 206 L 372 169 L 380 169 L 380 206" fill="none" stroke="var(--amber)" stroke-width="2.2"/>
      <path d="M 462 206 L 462 160 L 470 160 L 470 206" fill="none" stroke="var(--green)" stroke-width="2.4"/>
      <path d="M 552 206 L 552 150 L 560 150 L 560 206" fill="none" stroke="var(--red)" stroke-width="2.2"/>
      <text x="625" y="177" font-size="10.5" fill="var(--text-muted)" text-anchor="middle">波宽 1ms</text>
      <text x="625" y="192" font-size="10.5" fill="var(--text-muted)" text-anchor="middle">方式: 单次</text>
      <text x="106" y="224" font-size="11" fill="var(--text-muted)" text-anchor="middle">阈下</text>
      <text x="196" y="224" font-size="11" fill="var(--blue-text)" font-weight="600" text-anchor="middle">阈刺激</text>
      <text x="286" y="224" font-size="11" fill="var(--amber-text)" font-weight="600" text-anchor="middle">阈上①</text>
      <text x="376" y="224" font-size="11" fill="var(--amber-text)" font-weight="600" text-anchor="middle">阈上②</text>
      <text x="466" y="224" font-size="11" fill="var(--green-text)" font-weight="700" text-anchor="middle">最大刺激</text>
      <text x="556" y="224" font-size="11" fill="var(--red-text)" font-weight="600" text-anchor="middle">超最大</text>
    </svg>
  </div>
  <figcaption>图 2-1：波宽 1ms、“单次”模式下刺激强度递增与骨骼肌收缩幅度关系（教学示意曲线/结构图，具体幅值与时间轴以原书实测为准）。</figcaption>
</figure>

## 二、实验前准备：器材、溶液与 D-951 参数

| 分类 | 原书指定器材 / 试剂 | 关键参数与规范 |
| --- | --- | --- |
| 对象 | 蟾蜍或蛙 | 双毁髓后制备坐骨神经腓肠肌标本 |
| 手术器械 | 蛙板、刺蛙针、粗剪刀、手术剪、眼科剪、尖镊子、圆头镊、大头针、细棉线、小烧杯、滴管 | 粗剪断骨，眼科剪剪神经分支；全程备水清洗 |
| 保护验活 | ==玻璃分针==[^9]数根、==锌铜弓==[^10] | 神经暴露后仅用玻璃分针；锌铜弓沾湿验活 |
| 生理溶液 | ==任氏液==[^11]（蒸馏水至 `1000ml`） | `NaCl 6.5g`、`KCl 0.14g`、`CaCl₂ 0.12g`、`NaHCO₃ 0.2g`、`NaH₂PO₄ 0.01g` |
| 固定部件 | 肌槽、铁支架、双凹夹 | 股骨下 `1/3` 插小孔，神经搭刺激电极 |
| 换能器 | 张力换能器（P.15 张力传感器） | 预热 `10min`，满量程预压 `2` 次、按 `1/5` 等重标定；过负荷 `≤20%`，严禁进液 |
| 记录系统 | D-951 微机化实验教学系统 | “单次”、波宽 `1ms`、初值最小、间隔 `0.5～1min`；可靠接地 |

任氏液配制须在其他基础液混合稀释后，边搅拌边逐滴加入 `CaCl₂` 溶液，以免产生钙盐沉淀（原书 P.23）。使用张力传感器前应先将固定杆安装于铁支架并保持敏感梁水平，通电预热 `10min`，正式标定前先用满量程砝码预压 `2` 次，再按满量程 `1/5` 等重逐级加载检查线性度，调零电位器切勿用力过猛（原书 P.15）。另外，原书实验二（P.36–37）与总论表 2-1 均未单列本实验的 D-951 具体采样周期、增益与起始刺激电压数值区间，待核对原书；现场实测须由最小档缓慢上调并如实记录本机台读数。

<figure class="svg-figure">
  <div class="svg-stage">
    <svg viewBox="0 0 680 200" width="680" height="200" role="img" aria-label="肌槽固定与 D-951 信号链路示意图">
      <rect x="0" y="0" width="680" height="200" rx="12" fill="var(--surface-2)"/>
      <defs>
        <marker id="e2Blue" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
          <path d="M0,0.5 L6.5,3.5 L0,6.5 Z" fill="var(--blue)"/>
        </marker>
        <marker id="e2Green" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
          <path d="M0,0.5 L6.5,3.5 L0,6.5 Z" fill="var(--green)"/>
        </marker>
        <marker id="e2Red" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
          <path d="M0,0.5 L6.5,3.5 L0,6.5 Z" fill="var(--red)"/>
        </marker>
        <marker id="e2Amber" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
          <path d="M0,0.5 L6.5,3.5 L0,6.5 Z" fill="var(--amber)"/>
        </marker>
      </defs>
      <rect x="18" y="54" width="114" height="68" rx="8" fill="none" stroke="var(--blue)" stroke-width="1.8"/>
      <text x="75" y="79" font-size="11.5" fill="var(--blue-text)" font-weight="700" text-anchor="middle">D-951 系统</text>
      <text x="75" y="96" font-size="10.5" fill="var(--text)" text-anchor="middle">刺激输出孔</text>
      <text x="75" y="111" font-size="9.5" fill="var(--text-muted)" text-anchor="middle">单次 · 1ms · 渐增</text>
      <line x1="132" y1="88" x2="178" y2="88" stroke="var(--blue)" stroke-width="2" marker-end="url(#e2Blue)"/>
      <text x="155" y="79" font-size="9.5" fill="var(--blue-text)" text-anchor="middle">电刺激</text>
      <rect x="182" y="34" width="206" height="114" rx="10" fill="none" stroke="var(--text-muted)" stroke-width="1.4" stroke-dasharray="5 3"/>
      <text x="285" y="50" font-size="11" fill="var(--text-muted)" font-weight="600" text-anchor="middle">肌槽（内滴任氏液保湿）</text>
      <line x1="202" y1="76" x2="202" y2="118" stroke="var(--blue)" stroke-width="3" stroke-linecap="round"/>
      <line x1="222" y1="76" x2="222" y2="118" stroke="var(--blue)" stroke-width="3" stroke-linecap="round"/>
      <text x="212" y="132" font-size="9.5" fill="var(--blue-text)" text-anchor="middle">刺激电极</text>
      <rect x="193" y="81" width="90" height="11" rx="5" fill="#e8d39a" stroke="#7c6332" stroke-width="1.3"/>
      <text x="242" y="74" font-size="10" fill="var(--text)" font-weight="600" text-anchor="middle">坐骨神经</text>
      <line x1="234" y1="99" x2="274" y2="99" stroke="var(--red)" stroke-width="1.8" marker-end="url(#e2Red)"/>
      <text x="254" y="112" font-size="9" fill="var(--red-text)" text-anchor="middle">兴奋传导</text>
      <rect x="278" y="96" width="12" height="30" rx="3" fill="#e4dfd5" stroke="#5e5a52" stroke-width="1.3"/>
      <rect x="270" y="119" width="28" height="9" rx="2" fill="none" stroke="var(--text-muted)" stroke-width="1.3"/>
      <text x="284" y="140" font-size="9.5" fill="var(--text-muted)" text-anchor="middle">股骨下1/3小孔</text>
      <ellipse cx="332" cy="86" rx="44" ry="20" fill="#d9a59b" stroke="#7c3f34" stroke-width="1.5"/>
      <text x="332" y="90" font-size="11.5" fill="#3a1c17" font-weight="700" text-anchor="middle">腓肠肌</text>
      <line x1="376" y1="86" x2="430" y2="86" stroke="var(--amber)" stroke-width="2.4" marker-end="url(#e2Amber)"/>
      <text x="403" y="76" font-size="9.5" fill="var(--amber-text)" font-weight="600" text-anchor="middle">细棉线</text>
      <text x="403" y="102" font-size="9.5" fill="var(--text-muted)" text-anchor="middle">不紧不松</text>
      <line x1="433" y1="86" x2="448" y2="86" stroke="var(--text)" stroke-width="3.5" stroke-linecap="round"/>
      <rect x="448" y="54" width="90" height="68" rx="8" fill="none" stroke="var(--amber)" stroke-width="1.8"/>
      <text x="493" y="79" font-size="11" fill="var(--amber-text)" font-weight="700" text-anchor="middle">张力换能器</text>
      <text x="493" y="96" font-size="10" fill="var(--text)" text-anchor="middle">弹簧片应变</text>
      <text x="493" y="111" font-size="9" fill="var(--text-muted)" text-anchor="middle">支架固定防进液</text>
      <line x1="538" y1="88" x2="570" y2="88" stroke="var(--green)" stroke-width="2" marker-end="url(#e2Green)"/>
      <rect x="574" y="54" width="90" height="68" rx="8" fill="none" stroke="var(--green)" stroke-width="1.8"/>
      <text x="619" y="79" font-size="11.5" fill="var(--green-text)" font-weight="700" text-anchor="middle">D-951 系统</text>
      <text x="619" y="96" font-size="10.5" fill="var(--text)" text-anchor="middle">信号输入端</text>
      <text x="619" y="111" font-size="9.5" fill="var(--text-muted)" text-anchor="middle">曲线显示记录</text>
      <line x1="75" y1="122" x2="75" y2="174" stroke="var(--text-muted)" stroke-width="1.2" stroke-dasharray="3 3"/>
      <line x1="619" y1="122" x2="619" y2="174" stroke="var(--text-muted)" stroke-width="1.2" stroke-dasharray="3 3"/>
      <line x1="75" y1="174" x2="619" y2="174" stroke="var(--text-muted)" stroke-width="1.2" stroke-dasharray="3 3"/>
      <rect x="200" y="162" width="280" height="22" rx="11" fill="var(--surface-2)" stroke="var(--red)" stroke-width="1.1"/>
      <text x="340" y="177" font-size="10.5" fill="var(--red-text)" font-weight="600" text-anchor="middle">仪器接地良好 · 防漏电诱发未刺激挛缩</text>
    </svg>
  </div>
  <figcaption>图 2-2：实验二肌槽固定、张力换能器耦合与 D-951 信号链路（教学示意曲线/结构图，依据原书 P.15、P.36–37 整理）。</figcaption>
</figure>

## 三、手术与操作全流程拆解

- [ ] **双毁髓**：洗净蟾蜍，左手压头前俯避开耳后腺（原书 P.36 印为“小指与无名指夹住双后肢，无名指与中指夹住双前肢”），刺蛙针自枕骨大孔垂直进针到达椎管，先向前斜刺入颅腔左右搅动捣毁脑组织，退针再向后斜刺入椎管捻动捣毁脊髓，直至下颌呼吸消失、四肢松软、无自主活动。
- [ ] **去头胸内脏与剥皮**：颅骨后方剪断脊柱，避开坐骨神经剪开腹壁，拇指压住骶骨使头与内脏下垂并剪除头胸与全部内脏；环剪肛周皮肤，圆头镊夹脊柱（金属镊勿触神经）向下剥皮，置入任氏液。
- [ ] **清洗与分腿**：用清水彻底洗净用过的全部器械、蛙板与双手，清除皮肤分泌物以防毒害神经肌标本；避开神经剪去向上突出的骶骨，沿正中线剪开脊柱及耻骨联合分离双腿，泡入任氏液待用。
- [ ] **游离神经与截骨**：玻璃分针沿脊柱及股二头肌与半膜肌间游离至腘窝腓胫分叉（原书 P.36 印“窝腓胫神经分叉处”，待核对原书），眼科剪断分支；勤滴任氏液，两针紧贴股骨纵向分离股骨肌群（原书 P.36 印“纵向分离股”，待核对原书），刮净股骨并留远端 `1/3` 供固定，神经近端保留 `3～4` 节椎骨作夹持手柄。
- [ ] **扎跟腱与验活**：细棉线扎腓肠肌跟腱并在下方剪断，游离至膝关节处剪断小腿余部；入任氏液待用，可沾湿锌铜弓轻触验活。
- [ ] **固定肌槽与连换能器**：股骨下端插肌槽小孔，坐骨神经置于刺激电极；铁支架水平夹持换能器（测力朝弹簧片引出口大间隙侧且垂直敏感梁），跟腱线系于弹簧片调至**不紧不松**。
- [ ] **接 D-951 与查接地**：电极接刺激输出孔，换能器接输入端；确认外壳接地良好、基线平稳无抽搐。
- [ ] **测阈强度**：置“单次”、波宽 `1ms`、强度最小；逐档细调至刚见微弱收缩，读出**阈强度**。
- [ ] **测最大刺激与保湿**：继续逐级调大至曲线不再升高，读出**最大刺激强度**；每次收缩后休息 `0.5～1 分钟`，勤滴任氏液。

> [!SAFETY] 安全、伦理与避坑红线（原书 P.15、P.36–37）
> 抓握避开耳后腺防毒液入眼，双毁髓须彻底以消除痛觉。未刺激即挛缩多系仪器漏电，应立即查接地。严禁任氏液渗入换能器或超 `20%` 过载；全程勤保湿、严守 `0.5～1 分钟` 间歇。

## 四、观察项目、预期曲线与机制逐项解读

| 刺激阶段与操作 | 预期指标与曲线变化 | 底层生理机制 |
| --- | --- | --- |
| 阈下刺激（最小档缓增） | 基线平直，无收缩波 | 未使最易兴奋神经纤维去极化达阈电位 |
| 阈刺激（“单次” `1ms` 刚达阈） | 初现微弱单收缩波并回落 | 激活兴奋性最高少数纤维与极少运动单位 |
| 阈上刺激（继续逐级上调） | 收缩幅值呈阶梯式增高 | 更多中低兴奋性纤维陆续被募集（空间总和） |
| 最大刺激（刚达最高点） | 达最大幅值，记此临界值 | 神经干内全部纤维同时兴奋、全肌参与收缩 |
| 超最大刺激（继续加大） | 幅度维持平台不再上升 | 无剩余未兴奋纤维可募集，张力趋于饱和 |
| 未休息连击对照 | 衰减失真或反应叠加抬高 | 钙回收耗能致疲劳或落入前次舒张期复合 |

> [!EXPECTED] 正常验证结果标准
> 锁定“单次”、`1ms` 与 `0.5～1 分钟` 间歇时，可清晰记录“平直基线 → 微弱单收缩 → 阶梯增高 → 最大平台”的完整序列；标本湿润且未疲劳时，从最大刺激逐级回降复测，阈强度与最大刺激强度应具有良好的可重复性。

读图时建议同时标注每一级刺激的面板输出读数与对应峰值高度，以区分刚进入平台的临界档（最大刺激）与随后仅用于验证饱和的更高档（超最大刺激）；若两次连续读数波动明显，优先排查休息时间不足或神经表面液膜变干。

## 五、常见实验失败现象与排错对照

| 异常现象 | 常见原因 | 现场补救与预防 |
| --- | --- | --- |
| 调至最大仍无波形 | 神经夹伤干涸、未接通或接触不良 | 查连线、滴任氏液，用锌铜弓验神经与直刺肌肉，必要时重制 |
| 起始即高幅或跳变 | 波宽过大、误选“连续”或漏扫阈下段 | 调回“单次”与 `1ms`，退回最小档重扫 |
| 肉眼微缩但无曲线 | 棉线过松滑脱、装反或通道选错 | 拉直棉线至不紧不松，查受力方向与通道 |
| 强度增高曲线反降 | 干燥失活或未休息致疲劳 | 滴新鲜任氏液，暂停静置数分钟再复测 |
| 未刺激自发挛缩 | 仪器漏电或异种金属碰触 | 停机查接地；清除肌槽碎屑并冲洗 |
| 标本随收缩晃动 | 股骨留短未卡牢或牵拉偏斜 | 重固定股骨下 `1/3`，调棉线垂直敏感梁 |

## 六、原书思考题与主动回忆自测

原书实验二（P.35–37）在撰稿人署名后**未单列思考题**（实验一思考题见 P.35），以下结合核心原理与常见失误设计 `4` 道自测题：

:::recall 自测题 1：单纤维遵循“全或无”，为何整块腓肠肌收缩幅度能随刺激强度逐级增大？
提示：区分单根纤维与复合神经干的兴奋性分布差异及“空间募集”机制。
---
**解析与推理链**：单根神经和肌纤维仍遵循“全或无”定律，但坐骨神经干由大量直径、髓鞘和兴奋性各异的纤维组成。刺激刚达最低阈值时仅激活少数最低阈纤维与极少运动单位；强度超过阈值继续增大后，更多高阈纤维被陆续募集，参与收缩的运动单位数增多，总张力遂阶梯上升直至全部纤维同时兴奋而达到平台。
:::

:::recall 自测题 2：为何不能把远高于平台的任意大电流读数记为“最大刺激”？
提示：回扣原书定义关键词“最小”与过强电流对神经和记录的副作用。
---
**解析与推理链**：原书 P.35 明确定义最大刺激为“引起肌肉出现最大收缩强度的**最小**刺激强度”，因此必须读取曲线刚不再升高那一档的临界值。更高读数处于超最大刺激区，并非临界点；且过大电流会加速电极极化、损伤局部神经膜，甚至漏电直接刺激肌纤维而失真。
:::

:::recall 自测题 3：跟腱连线“过松”与“过紧”分别怎样扭曲曲线？
提示：从缩短耗损、阈刺激漏检、肌小节长度与换能器量程四个维度分析。
---
**解析与推理链**：连线过松时，肌肉早期缩短须先耗费行程拉直棉线才牵拉弹簧片，潜伏期假性延长、幅度偏小且易漏检微弱阈收缩而高估阈强度；连线过紧则初始前负荷过大，基线异常上移并逼近 `20%` 过负荷红线（损害线性响应），且肌小节被过度拉长、粗细肌丝重叠减少，主动张力反而下降。
:::

:::recall 自测题 4：未刺激即挛缩与最大平台变矮分别如何优先排查？
提示：对应原书 P.37 注意事项第 1～3 条给出第一处置动作。
---
**解析与推理链**：若未给电刺激即自发挛缩，应优先排查 D-951 及相关电源外壳漏电，立即停机检查接地是否良好，并清除肌槽内异种金属碰触干扰；若平台明显变矮，最常见原因一是标本干燥失活，二是未留足 `0.5～1 分钟` 休息时间导致疲劳，应立刻滴加新鲜任氏液并暂停静置数分钟后复测。
:::

## 注释

[^1]: **阈刺激**：固定刺激时间与变化率时，刚能引发兴奋性较高纤维兴奋收缩的最小强度。[阈刺激词卡](../../index.html#term-threshold-stimulus) · P.35。
[^2]: **阈上刺激**：超过阈值的刺激，可募集更多纤维增大收缩。[阈上刺激词卡](../../index.html#term-suprathreshold-stimulus) · P.35。
[^3]: **最大刺激**：使全部神经纤维兴奋、产生最大收缩的最小强度。[最大刺激词卡](../../index.html#term-maximal-stimulus) · P.35。
[^4]: **神经干动作电位**：混合神经干受刺激后多纤维电位叠加波形。[神经干动作电位词卡](../../index.html#term-compound-ap) · P.44。
[^5]: **神经-肌肉接头**：运动神经末梢与肌终板膜间的化学突触。[神经-肌肉接头词卡](../../index.html#term-nmj) · P.39。
[^6]: **运动单位**：单个运动神经元及其支配的全部骨骼肌纤维集合。[术语表](../../index.html#glossary-section)。
[^7]: **张力传感器**：弹簧片应变式测力器件，实验二称“张力换能器”，预热 `10min`、过载 `≤20%`、防进液。[张力传感器词卡](../../index.html#term-tension-transducer) · P.15。
[^8]: **强直收缩**：高频连续刺激下收缩叠加形成的持久收缩。[强直收缩词卡](../../index.html#term-tetanus) · P.37–38。
[^9]: **玻璃分针**：绝缘圆钝细玻璃棒，专用于无创分离神经。[玻璃分针词卡](../../index.html#term-glass-dissecting-needle) · P.20。
[^10]: **锌铜弓**：Zn/Cu 焊接原电池电极，用于沾湿验活神经标本。[锌铜弓词卡](../../index.html#term-zinc-copper-arc) · P.21–22。
[^11]: **任氏液**：两栖类等渗缓冲液（含 NaCl `6.5g/L` 等）。[任氏液词卡](../../index.html#term-ringer-solution) · P.22–23。

## 参考来源

- 刘少金、胡祁生 主编：《生理学实验指导》，武汉大学出版社，2001 年 9 月第 1 版第 1 次印刷：第四章 实验二《不同的刺激强度对肌肉收缩的影响》（P.35–37，撰稿：杨青）。
- 关联章节：第二章《张力传感器》（P.15）、《常用器械》（P.20–22）、《生理盐溶液》（P.22–23）；实验一（P.33–35）。
- **原书核对备注（待核对原书）**：① 原书 P.36 6① 印为“窝腓胫神经分叉处”（疑漏印“腘”字）；② 原书 P.36 6② 印为“纵向分离股”（疑漏印“骨肌群”等字）；③ 原书实验二未列出 D-951 系统的具体采样周期、增益与起始刺激电压数值区间，本站均未编造数字，留待现场核对机台参数。
