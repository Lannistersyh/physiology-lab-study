---
slug: exp07-nerve-conduction-velocity
exp_no: 7
title: 神经干兴奋传导速度的测定
system: nerve-muscle
book_ref: 原书第四章 · 实验七 · P.46–47
animal: 蟾蜍或蛙（两栖类）
anesthesia: 俯位经枕骨大孔捣毁脑脊髓（双毁髓，同实验六）
key_reagents: 任氏液（NaCl 6.5g、KCl 0.14g、CaCl₂ 0.12g、NaHCO₃ 0.2g、NaH₂PO₄ 0.01g，水至 1000ml；可加葡萄糖 2.0g）
instruments: 蛙类手术器械一套、神经标本盒（屏蔽盒）、电子刺激器、D-951 微机化实验教学系统、培养皿、玻璃分针（另需实验六所涉刺蛙针、蛙板、大头针、烧杯、结扎线、棉球、滤纸片及测距用直尺或游标卡尺，原书未单列）
difficulty: 3
duration: 约 2 学时
summary: 制备蟾蜍或蛙坐骨神经干并搭于双对引导电极屏蔽盒内，用 D-951 系统同步记录 1、2 通道刺激伪迹后的双相复合动作电位，测对应点时差 Δt 与电极距 Δs 计算兴奋传导速度并分析误差来源。
updated: 2026-12-22
---

## 实验核心导读

本实验在实验六的基础上，定量测定离体坐骨神经干的**兴奋传导速度**。核心操作是将完整无损的蟾蜍或蛙坐骨神经干平搭于神经标本屏蔽盒内刺激电极 `s₁、s′₁` 与两对引导电极 `r₁、r′₁`、`r₂、r′₂` 上，经 D-951 微机化实验教学系统 `1、2 通道` 同步触发采样，获取刺激伪迹后依次出现的清晰双相复合动作电位。随后移动光标锁定两道波形对应点测出时差 `Δt`，输入电极间距 `Δs` 并依 `v = Δs / Δt` 自动算出传导速度，进而掌握排除起点延迟误差与比较对应点的电生理定量方法。

![实验七 · 平行双对银电极与象牙游标卡尺测距构图（教学氛围插画）](assets/hero.jpg "实验七 · 平行双对银电极与象牙游标卡尺测距构图（教学氛围插画），非写实解剖图")

## 引言：从双通道时差到临床神经传导检查

1850 年，德国生理学家赫尔姆霍茨（Helmholtz）在蛙坐骨神经腓肠肌标本上先后刺激近、远两点并比较收缩潜伏期差，首次证明神经传导速度有限且远慢于导线电流，开创定量神经电生理学。示波器问世后，双通道同步记录复合电位取代机械肌动计，可在毫秒尺度精准追踪兴奋推进。

这一范式演化为临床**神经传导速度检查（NCS）**：疑诊腕管综合征、糖尿病周围神经病变或吉兰-巴雷综合征时，医生在神经两点刺激并测诱发电位时差。脱髓鞘病变多见传导减慢与潜伏期延长，轴索损伤以幅值降低为主。本实验测定的==兴奋传导速度==[^1]，正是其经典教学模型。

## 一、核心生理学原理

### 1. 不衰减传导与影响传导速度的因素

> **生活类比**：无髓纤维传导像“全员并排递火炬”，须逐一交接，速度较慢；有髓纤维则像“跨站接力的特快列车”，大部分轴突包裹绝缘层，仅在郎飞结快速续能，推进速度大幅跃升。

**回到标准生理学机制**：原书 P.46 指出，神经纤维兴奋的客观标志是产生==神经干动作电位==[^2]，它能以**不衰减的形式**沿轴突远传。无髓纤维借兴奋区与邻近未兴奋区之间的**局部电流**逐段去极化达阈；有髓纤维因髓鞘高阻低容，局部电流被迫仅在**郎飞结**跨膜激发，呈**跳跃传导**，大幅减少离子交换耗时。兴奋过后膜钠通道失活并进入==有效不应期==[^6]，保障神经冲动的有序单向传播。

原书 P.46 明确列出影响传导速度的五大因素：**神经纤维直径**（越粗轴浆电阻越小，局部电流扩布越远、传导越快）、**内阻**（阻力越大衰减越快、耗时越长）、**有无髓鞘**（有髓远快于同径无髓纤维）、**温度**（蛙与蟾蜍属变温动物，温度升高加快通道开闭动力学，低温则明显减慢）以及**纤维种类**（坐骨神经干为混合神经，其动作电位系不同阈值、速度与峰电位纤维的总合，即复合动作电位）。

### 2. 双对引导电极与区间测速

> **物理类比**：如同高速公路“区间测速门架”——若从收费站起点掐表，驾驶员反应与加速延迟都会混入总时间并拉低均速；改用先后两道固定门架分别记下 `t₁`、`t₂`，再用间距 `Δs` 除以 `t₂ − t₁`，即可彻底剔除起点干扰误差。

**回到标准生理学机制**：神经干表面薄层==任氏液==[^3]构成微型==容积导体==[^5]。刺激电极 `s₁、s′₁` 放电瞬间，刺激电流经电场与分布电容近乎光速地耦合至两通道，在荧光屏同一时刻留下尖锐的==刺激伪迹==[^4]。随后复合动作电位以有限生物速度先后扫过 `r₁、r′₁` 与 `r₂、r′₂`，分别于 `1 通道` 与 `2 通道` 描记双相波形。设两波对应点时刻为 `t₁`、`t₂`，两对电极对应针距为 `Δs`，即有 `v = Δs / Δt = Δs / (t₂ − t₁)`。

刺激强度亦须落在合理范围：低于==阈刺激==[^7]无反应；处于==阈上刺激==[^8]区间时纤维陆续募集、幅值渐增；调至接近==最大刺激==[^9]可获清晰稳定的高信噪比复合电位，但忌盲目过强，以免伪迹展宽掩盖第一相或令阴极附近有效兴奋起点前移引入测距误差。

<figure class="svg-figure">
  <div class="svg-stage">
    <svg viewBox="0 0 680 240" width="680" height="240" role="img" aria-label="神经标本屏蔽盒双对引导电极接线图与间距 Δs 标注示意图">
      <rect x="0" y="0" width="680" height="240" rx="12" fill="var(--surface-2)"/>
      <text x="340" y="23" text-anchor="middle" font-size="12.5" fill="var(--text)" font-weight="700">屏蔽盒双对引导电极接线拓扑（据原书图 4-14 绘制，非比例示意）</text>
      <line x1="295" y1="45" x2="295" y2="70" stroke="var(--red)" stroke-width="1.2" stroke-dasharray="3,2"/>
      <line x1="445" y1="45" x2="445" y2="70" stroke="var(--red)" stroke-width="1.2" stroke-dasharray="3,2"/>
      <line x1="299" y1="48" x2="441" y2="48" stroke="var(--red)" stroke-width="1.8" marker-start="url(#e7ArrRedL)" marker-end="url(#e7ArrRedR)"/>
      <rect x="332" y="34" width="76" height="17" rx="4" fill="var(--surface-2)"/>
      <text x="370" y="47" text-anchor="middle" font-size="11" fill="var(--red)" font-weight="700">Δs（r₁→r₂）</text>
      <rect x="50" y="64" width="526" height="100" rx="8" fill="var(--surface)" stroke="var(--text)" stroke-width="1.6"/>
      <line x1="576" y1="78" x2="596" y2="78" stroke="var(--text)" stroke-width="1.2"/>
      <text x="602" y="82" font-size="11.5" fill="var(--text)" font-weight="600">屏蔽盒</text>
      <rect x="64" y="96" width="498" height="10" rx="3" fill="var(--surface-2)" stroke="var(--text-muted)" stroke-width="1"/>
      <text x="115" y="87" text-anchor="middle" font-size="11.5" fill="var(--amber)" font-weight="700">s₁</text>
      <text x="155" y="87" text-anchor="middle" font-size="11.5" fill="var(--amber)" font-weight="700">s′₁</text>
      <text x="225" y="87" text-anchor="middle" font-size="10.5" fill="var(--text-muted)" font-weight="600">地</text>
      <text x="295" y="87" text-anchor="middle" font-size="11.5" fill="var(--blue)" font-weight="700">r₁</text>
      <text x="335" y="87" text-anchor="middle" font-size="11.5" fill="var(--blue)" font-weight="700">r′₁</text>
      <text x="445" y="87" text-anchor="middle" font-size="11.5" fill="var(--green)" font-weight="700">r₂</text>
      <text x="485" y="87" text-anchor="middle" font-size="11.5" fill="var(--green)" font-weight="700">r′₂</text>
      <line x1="115" y1="90" x2="115" y2="122" stroke="var(--amber)" stroke-width="3" stroke-linecap="round"/>
      <line x1="155" y1="90" x2="155" y2="122" stroke="var(--amber)" stroke-width="3" stroke-linecap="round"/>
      <line x1="225" y1="90" x2="225" y2="122" stroke="var(--text-muted)" stroke-width="3" stroke-linecap="round"/>
      <line x1="295" y1="90" x2="295" y2="122" stroke="var(--blue)" stroke-width="3" stroke-linecap="round"/>
      <line x1="335" y1="90" x2="335" y2="122" stroke="var(--blue)" stroke-width="3" stroke-linecap="round"/>
      <line x1="445" y1="90" x2="445" y2="122" stroke="var(--green)" stroke-width="3" stroke-linecap="round"/>
      <line x1="485" y1="90" x2="485" y2="122" stroke="var(--green)" stroke-width="3" stroke-linecap="round"/>
      <rect x="74" y="122" width="474" height="16" rx="8" fill="var(--amber)" fill-opacity="0.28" stroke="var(--amber)" stroke-width="1.6"/>
      <line x1="548" y1="130" x2="596" y2="130" stroke="var(--amber)" stroke-width="1.2"/>
      <text x="602" y="134" font-size="11.5" fill="var(--text)" font-weight="600">神经干</text>
      <line x1="172" y1="114" x2="208" y2="114" stroke="var(--text)" stroke-width="1.6" marker-end="url(#e7ArrText)"/>
      <text x="190" y="110" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">传导</text>
      <path d="M 115 138 L 115 182 L 155 182 L 155 138" fill="none" stroke="var(--amber)" stroke-width="1.8"/>
      <line x1="135" y1="182" x2="135" y2="196" stroke="var(--amber)" stroke-width="1.8"/>
      <text x="135" y="213" text-anchor="middle" font-size="11" fill="var(--amber)" font-weight="700">接刺激输出</text>
      <line x1="225" y1="138" x2="225" y2="188" stroke="var(--text-muted)" stroke-width="1.8"/>
      <line x1="213" y1="188" x2="237" y2="188" stroke="var(--text-muted)" stroke-width="1.8"/>
      <line x1="217" y1="193" x2="233" y2="193" stroke="var(--text-muted)" stroke-width="1.6"/>
      <line x1="221" y1="198" x2="229" y2="198" stroke="var(--text-muted)" stroke-width="1.4"/>
      <text x="225" y="213" text-anchor="middle" font-size="11" fill="var(--text-muted)" font-weight="600">接地</text>
      <path d="M 295 138 L 295 182 L 335 182 L 335 138" fill="none" stroke="var(--blue)" stroke-width="1.8"/>
      <line x1="315" y1="182" x2="315" y2="196" stroke="var(--blue)" stroke-width="1.8"/>
      <text x="315" y="213" text-anchor="middle" font-size="11" fill="var(--blue)" font-weight="700">接第 1 通道</text>
      <path d="M 445 138 L 445 182 L 485 182 L 485 138" fill="none" stroke="var(--green)" stroke-width="1.8"/>
      <line x1="465" y1="182" x2="465" y2="196" stroke="var(--green)" stroke-width="1.8"/>
      <text x="465" y="213" text-anchor="middle" font-size="11" fill="var(--green)" font-weight="700">接第 2 通道</text>
      <text x="340" y="232" text-anchor="middle" font-size="10" fill="var(--text-muted)">注：原书图 4-14 未标 s₁、s′₁ 极性；Δs 取两对引导电极对应针距</text>
      <defs>
        <marker id="e7ArrRedL" markerWidth="6" markerHeight="6" refX="1" refY="3" orient="auto">
          <path d="M6,0 L0,3 L6,6 Z" fill="var(--red)"/>
        </marker>
        <marker id="e7ArrRedR" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">
          <path d="M0,0 L6,3 L0,6 Z" fill="var(--red)"/>
        </marker>
        <marker id="e7ArrText" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">
          <path d="M0,1 L5,3 L0,5 Z" fill="var(--text)"/>
        </marker>
      </defs>
    </svg>
  </div>
  <figcaption>图 7-1：屏蔽盒双对引导电极接线与间距 Δs 示意（据原书 P.46 图 4-14 重绘；教学示意结构图）。</figcaption>
</figure>

### 3. 速度离散与“对应点”要求

兴奋波向前推进时，快纤维领先、慢纤维滞后，称为**速度离散**，故 `2 道` 波形常较 `1 道` **略宽、略低**。取**起点差**反映最快粗有髓纤维速度；取**波峰差**反映优势纤维群众数速度。原书 P.46 注意事项 1 强调用光标测量“对应点（峰值点或起点等）”，以防错位误差。

<figure class="svg-figure">
  <div class="svg-stage">
    <svg viewBox="0 0 680 240" width="680" height="240" role="img" aria-label="双通道复合动作电位波形对齐与时间差 Δt 测量示意图">
      <rect x="0" y="0" width="680" height="240" rx="12" fill="var(--surface-2)"/>
      <rect x="18" y="14" width="644" height="212" rx="10" fill="var(--surface)" stroke="var(--text-muted)" stroke-opacity="0.3" stroke-width="1"/>
      <text x="58" y="75" text-anchor="middle" font-size="11.5" fill="var(--blue)" font-weight="700">1 通道</text>
      <text x="58" y="90" text-anchor="middle" font-size="10" fill="var(--text-muted)">(r₁、r′₁)</text>
      <text x="58" y="155" text-anchor="middle" font-size="11.5" fill="var(--green)" font-weight="700">2 通道</text>
      <text x="58" y="170" text-anchor="middle" font-size="10" fill="var(--text-muted)">(r₂、r′₂)</text>
      <line x1="94" y1="80" x2="626" y2="80" stroke="var(--text-muted)" stroke-width="1" stroke-dasharray="4,3"/>
      <line x1="94" y1="158" x2="626" y2="158" stroke="var(--text-muted)" stroke-width="1" stroke-dasharray="4,3"/>
      <line x1="126" y1="36" x2="126" y2="188" stroke="var(--amber)" stroke-width="1.2" stroke-dasharray="3,3"/>
      <text x="126" y="30" text-anchor="middle" font-size="10.5" fill="var(--amber)" font-weight="700">刺激伪迹对齐</text>
      <line x1="232" y1="40" x2="232" y2="196" stroke="var(--blue)" stroke-width="1.2" stroke-dasharray="3,3"/>
      <line x1="398" y1="124" x2="398" y2="196" stroke="var(--green)" stroke-width="1.2" stroke-dasharray="3,3"/>
      <path d="M 94 80 L 122 80 L 126 52 L 130 96 L 134 80 L 182 80 C 198 80 212 40 232 40 C 252 40 262 68 276 80 C 292 94 304 106 322 106 C 340 106 356 84 378 80 L 624 80" fill="none" stroke="var(--blue)" stroke-width="2.4" stroke-linecap="round"/>
      <path d="M 94 158 L 122 158 L 126 135 L 130 172 L 134 158 L 328 158 C 350 158 370 124 398 124 C 424 124 438 148 456 158 C 476 170 492 179 514 179 C 538 179 558 162 586 158 L 624 158" fill="none" stroke="var(--green)" stroke-width="2.4" stroke-linecap="round"/>
      <circle cx="232" cy="40" r="4" fill="var(--blue)"/>
      <text x="232" y="31" text-anchor="middle" font-size="11" fill="var(--blue)" font-weight="700">峰 t₁</text>
      <circle cx="182" cy="80" r="3" fill="var(--surface)" stroke="var(--blue)" stroke-width="1.6"/>
      <text x="182" y="96" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">起点</text>
      <circle cx="398" cy="124" r="4" fill="var(--green)"/>
      <text x="398" y="115" text-anchor="middle" font-size="11" fill="var(--green)" font-weight="700">峰 t₂</text>
      <circle cx="328" cy="158" r="3" fill="var(--surface)" stroke="var(--green)" stroke-width="1.6"/>
      <text x="328" y="174" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">起点</text>
      <line x1="236" y1="194" x2="394" y2="194" stroke="var(--red)" stroke-width="1.8" marker-start="url(#e7TimeL)" marker-end="url(#e7TimeR)"/>
      <text x="315" y="212" text-anchor="middle" font-size="11" fill="var(--red)" font-weight="700">Δt = t₂ − t₁（对应波峰时差）</text>
      <rect x="466" y="26" width="174" height="44" rx="8" fill="var(--surface-2)" stroke="var(--red)" stroke-width="1.2"/>
      <text x="553" y="46" text-anchor="middle" font-size="12.5" fill="var(--red)" font-weight="700">v = Δs / Δt</text>
      <text x="553" y="62" text-anchor="middle" font-size="9.8" fill="var(--text-muted)">亦可选两波形起点差计算</text>
      <text x="634" y="212" text-anchor="end" font-size="10.5" fill="var(--text-muted)">时间 (ms) →</text>
      <defs>
        <marker id="e7TimeL" markerWidth="6" markerHeight="6" refX="1" refY="3" orient="auto">
          <path d="M6,0 L0,3 L6,6 Z" fill="var(--red)"/>
        </marker>
        <marker id="e7TimeR" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">
          <path d="M0,0 L6,3 L0,6 Z" fill="var(--red)"/>
        </marker>
      </defs>
    </svg>
  </div>
  <figcaption>图 7-2：双通道双相复合动作电位与 Δt 测距示意（教学示意曲线，具体幅值与时间轴以原书实测为准）。</figcaption>
</figure>

## 二、实验前准备：器材、溶液与 D-951 参数

原书 P.46 沿用实验六（P.44–45）的制备与参数。以下汇总器材与设定（表 2-1、2-2 见 P.11–13、P.22–23）：

| 类别 | 原书器材与试剂 | 用途与核对要点 |
| --- | --- | --- |
| 对象 | 蟾蜍或蛙 | 健康活跃，抓握避开耳后腺 |
| 解剖 | 蛙类手术器械一套、==玻璃分针==[^10]（辅以刺蛙针、蛙板、大头针、结扎线） | 双毁髓与钝性分离；禁用金属夹持神经 |
| 仪器 | 神经标本盒（屏蔽盒）、电子刺激器、D-951 系统 | 电极多配成对低极化==氯化银电极==[^11]（原书未注材质） |
| 耗材 | 任氏液、培养皿（另备棉球、滤纸片及直尺/卡尺） | P.46 未单列测距工具与棉球滤纸（待核对原书） |

| 参数项 | 实验七引用实验六（P.45） | 表 2-1（P.11–13） | 备注 |
| --- | --- | --- | --- |
| 接线 | `s₁、s′₁` → 刺激；`r₁、r′₁` → `1 道`；`r₂、r′₂` → `2 道` | 配对电极须同金属 | 中间针良好接地 |
| 模块 | `“神经干 AP 记”`（待核对原书） | — | 按双通道模块进入 |
| 增益 / 滤波 | `200` / `10kHz` | `200` / `10kHz` | 两处一致 |
| 时间常数 | `0.05s` | `0.001s`（待核对原书） | 以现场默认核定 |
| 采样率/周期 | `20 000～50 000`（未印单位，待核对原书） | `0.03ms`（≈`33.3kHz`） | 常规单位 `Hz` |
| 热键 | `t` 触发、`Enter` 扫描、`空格` 退出、`V` 算速 | — | 测量/打印键符未载（待核对原书） |

**任氏液与准备**：按原书表 2-2（P.22–23），每 `1000ml` 蒸馏水含 `NaCl 6.5g`、`KCl 0.14g`、`CaCl₂ 0.12g`、`NaHCO₃ 0.2g`、`NaH₂PO₄ 0.01g`（可加葡萄糖 `2.0g` 临用现配）。基础液稀释时 `CaCl₂` 须最后搅拌逐滴加入防沉淀。另备室温计并量准两对电极对应针距，确认软件输入 `Δs` 的单位（待核对原书）。

## 三、手术与操作全流程拆解

综合实验六（P.44–45）与实验七（P.46），拆解 9 项微步骤：

- [ ] **俯位双毁髓（同实验六，P.44）**：左手持蛙使腹面朝掌心、食指压鼻尖使头前屈；刺蛙针经枕骨大孔入颅左右搅毁脑组织，退回孔口不拔出、针尖转 `180°` 插入椎管（有逐格推进感）捣毁脊髓，至四肢肌紧张完全消失（常伴尿失禁）。
- [ ] **截干剥皮与分半**：在骶髂关节水平以上 `0.5～1cm` 粗剪断脊柱，护住腹侧坐骨神经剔除内脏与头脑部；环剪肛周皮肤并脱套剥去全部后肢皮肤，沿耻骨联合正中剪为两半浸入任氏液烧杯，**彻底洗净器械与双手**。
- [ ] **游离神经干（图 4-13，P.45）**：腹侧向上用玻璃分针分离脊柱旁神经干，靠脊柱处穿线结扎并剪断；翻至背侧划开梨状肌及结缔组织，循股二头肌与半膜肌间坐骨神经沟轻钩神经干，执线剪净分支至腘窝。**因测速需跨接刺激与两对引导电极，建议按 P.45 提示继续分离腓神经或胫神经并于靠足部结扎**。
- [ ] **浸泡平衡与搭电极**：将标本浸入任氏液数分钟待兴奋性稳定；用浸有任氏液的棉球轻轻擦拭屏蔽盒内全部电极，将神经干平搭压实 `s₁、s′₁`、接地针、`r₁、r′₁` 与 `r₂、r′₂`，再用滤纸片（P.45 注意事项亦写作棉球）吸去表面多余任氏液，保持微润不积水。
- [ ] **查线合盖（图 4-14，P.46）**：按刺激电极接刺激输出、中间针接地、`r₁、r′₁` 接 `1 通道`、`r₂、r′₂` 接 `2 通道`逐根查线，合严屏蔽盒盖。
- [ ] **测距与预设参数**：用直尺或游标卡尺量准 `r₁` 与 `r₂`（对应记录针中心线）间直线距离 `Δs` 并记录室温；程控参数按实验六设增益 `200`、滤波 `10kHz`、时间常数 `0.05s` 及适宜采样频率。
- [ ] **触发采样与调波**：按 `“t”` 键进入等待状态，再按 `“Enter”` 键发出刺激并同步扫描；调节刺激参数，使荧光屏 `1 道` 和 `2 道` 伪迹后数毫秒内均现清晰稳定的双相复合动作电位。
- [ ] **测时差与自动算速**：按`空格键`退出触发扫描，按`测量键`用光标分别锁定两道波形的**严格对应点**（同取波峰点或同取起点）读出 `Δt`；再按 `“V”` 键输入实测电极距 `Δs`，系统自动计算并显示传导速度。
- [ ] **打印保存与复测**：按`打印键`输出图形；可更换对应点对比波峰法与起点法差异，或换用对侧标本重复验证，间隔期间注意滴加任氏液保湿。

> [!SAFETY] 安全、伦理与避坑红线（原书 P.44–46）
> 1. **伦理防毒**：彻底双毁髓；避开耳后腺，剥皮后洗手洗械防毒液入眼或污染神经。
> 2. **无创防短**：全程只用玻璃分针，严禁拉扯夹捏；既要保湿又须吸除积水防液膜短路漏电。
> 3. **测速禁区**：禁“起点减波峰”混搭；采样率勿过低（丢峰）或过高（截断 `2 道`）；`Δs` 沿直线实测防松弛误差。

## 四、观察项目、预期曲线与机制逐项解读

| 操作干预 | 预期变化 | 底层机制 |
| --- | --- | --- |
| 1. `t` → `Enter` 触发 | 两道左端同刻现尖锐伪迹 | 电场与分布电容瞬时耦合 |
| 2. 调适中刺激强度 | `1 道` 先、`2 道` 后现双相复合电位 | 冲动有限速度扫过 `r₁`、`r₂` |
| 3. 对比两道波形 | `2 道` 右移，常略展宽、略低 | 快慢纤维速度离散随距累积 |
| 4. 测峰差并按 `V` 输距 | 输出神经干传导速度 `v` | 消除刺激点至 `r₁` 利用时误差 |
| 5. 起点法对比波峰法 | 起点法速度常略高于波峰法 | 起点反映最快纤维，波峰反映优势群 |

> [!EXPECTED] 合格曲线与数据记录
> 基线平直少毛刺，刺激伪迹对齐且不吞没第一相，双相波稳定可重复。原书 P.46–47 **未印载蟾蜍坐骨神经传导速度实测参考区间**（待核对原书），报告须如实记录室温、对应点类型、`Δs`、`Δt` 与 `v` 原始数据。

## 五、常见实验失败现象与排错对照

| 异常现象 | 常见原因 | 现场补救与预防 |
| --- | --- | --- |
| 仅 `1 道` 有波、`2 道` 无波 | 神经长度不足未贴实 `r₂、r′₂`；电极间误伤；`2 道` 接线松脱 | 核查 `2 道` 接线并重搭压实；若中段阻滞则换对侧较长标本 |
| 两道波幅极小或平贴基线 | 表面液膜过多致电极间短路；刺激未达阈；标本干燥 | 滤纸片或棉球吸除多余任氏液；渐增刺激强度或复润静置 |
| 刺激伪迹吞没 `1 道` 第一相 | `s′₁` 与 `r₁` 间距过近；脉宽/强度过大或盒内漏电 | 拉开刺激与记录间距、降脉宽强度并吸干多余积液 |
| `2 道` 波形右缘被截断 | 采样频率过高导致单屏扫描总时长过短 | 适度调低采样率，确保完整容纳两道双相波 |
| 波形锯齿失真、叠加毛刺 | 欠采样；屏蔽盒未盖严或接地不良 | 适度升高采样率；合严屏蔽盒盖并检查接地线 |
| 算出速度严重偏高或离谱 | 神经弯曲松弛导致虚距；误读伪迹；单位错输 | 自然拉直勿过牵；核查 `mm/cm` 输入单位与对应点 |
| 波幅渐降且 `Δt` 逐渐延长 | 连续高频强刺激致疲劳、标本干燥或室温降低 | 暂停刺激、滴新鲜任氏液恢复并改用单次间歇触发 |

## 六、原书思考题与主动回忆自测

:::recall 原书思考题 1：本实验可否只用一组记录电极来测量传导速度？
提示：比较“刺激点 → 单对电极”与“双对电极区间法”各自混入哪些非传导误差。
---
**解析与推理链**：**原则上不推荐直接用单组记录电极测速**。单对电极测得的潜伏期除真正的轴突传导耗时外，还混入三类误差：① **刺激利用时**（局部电流使阴极下膜去极化达阈所需的启动时间）；② **有效兴奋起点不确定**（电流在组织液扩散，兴奋未必严格起于 `s′₁` 金属针正下方）；③ **仪器触发与延迟偏差**。改用双对电极（`r₁、r′₁` 与 `r₂、r′₂`）同步记录后，用 `t₂ − t₁` 计算两段共同经过的时间差，上述起始误差恰好相互抵消，所得区间速度更准确。若仅有一道放大器，也可固定一对记录电极，在神经干远、近两点先后刺激并测潜伏期差（移动刺激法，即赫尔姆霍茨经典思路），原理等价。
:::

:::recall 原书思考题 2：试分析各组同学实验数据不同的原因有哪些？
提示：从标本、温度保湿、测距读点与仪器采样四个维度逐一归纳。
---
**解析与推理链**：① **标本差异**：种属、个体大小、粗有髓纤维比例及是否轻度夹伤牵拉不同；② **温度保湿**：室温、任氏液温度与干湿状态影响通道动力学；③ **读点测距**：混用起点与波峰、视差、神经松弛或 `mm/cm` 单位错误；④ **刺激采样**：强度不当影响波形伪迹，欠采样致峰值漂移。
:::

:::recall 延伸自测 3：“波峰差”与“波起点差”算出的速度为何通常不同？
提示：回顾混合神经干中快慢纤维的速度离散与群体叠加效应。
---
**解析与推理链**：坐骨神经干是由直径、髓鞘厚度和传导速度均不相同的纤维捆绑而成的混合神经干。两道复合电位的起点对应**最快那批粗有髓纤维**率先抵达电极的时刻，因此“起点差法”代表最大传导速度；波形峰值则是数量最多、电贡献最大的**优势纤维群**叠加高点，因速度离散落后于起点，故“波峰差法”算出的速度通常略低于“起点差法”。横向对比各组实验数据时，必须先统一对应点标准。
:::

:::recall 延伸自测 4：为何采样频率不宜过大或过小？
提示：权衡离散采样时间分辨率与固定缓存点数下的单屏总扫描时长。
---
**解析与推理链**：在 D-951 等微机化系统中，固定缓存点数下采样频率同时决定相邻采样点的时间间隔与整屏总时长。若**采样频率过小**，点距过宽易漏失动作电位尖峰并引起波形畸变，显著放大 `Δt` 误差；若**采样频率过大**，单次扫描总窗口过短，右端易截断较晚抵达的 `2 道` 复合电位，且会引入更多高频电子噪声。因此须折中选择既能平滑描记双相波形、又完整囊括两通道波峰的采样档位。
:::

## 注释

[^1]: **兴奋传导速度**：动作电位单位时间沿轴突传导距离。参见 [主站词卡](../../index.html#term-conduction-velocity) · P.46–47。
[^2]: **神经干动作电位**：混合神经干众多纤维叠加的复合电位。参见 [主站词卡](../../index.html#term-compound-ap) · P.44–46。
[^3]: **任氏液**：两栖类等渗缓冲生理盐溶液（NaCl 6.5g、KCl 0.14g、CaCl₂ 0.12g、NaHCO₃ 0.2g、NaH₂PO₄ 0.01g，水至 1000ml）。参见 [主站词卡](../../index.html#term-ringer-solution) · P.22–23。
[^4]: **刺激伪迹**：刺激电流瞬时耦合形成的尖锐偏转。参见 [主站词卡](../../index.html#term-stimulus-artifact) · P.45–46。
[^5]: **容积导体**：可传导电流的组织或电解质液膜。参见 [主站词卡](../../index.html#term-volume-conductor) · P.44。
[^6]: **有效不应期**：兴奋后暂不能再兴奋的时期，保单向传导。参见 [主站词卡](../../index.html#term-effective-refractory-period)。
[^7]: **阈刺激**：刚能引起最易兴奋纤维兴奋的最小强度。参见 [主站词卡](../../index.html#term-threshold-stimulus) · P.35。
[^8]: **阈上刺激**：超过阈值、募集更多纤维放电的刺激。参见 [主站词卡](../../index.html#term-suprathreshold-stimulus) · P.35。
[^9]: **最大刺激**：使全部可兴奋纤维同步兴奋的最小强度。参见 [主站词卡](../../index.html#term-maximal-stimulus) · P.35。
[^10]: **玻璃分针**：圆钝绝缘玻璃棒，专用于无创分离神经。参见 [主站词卡](../../index.html#term-glass-dissecting-needle) · P.20。
[^11]: **氯化银电极**：低极化稳定电极，须成对用同种金属。参见 [主站词卡](../../index.html#term-ag-agcl-electrode) · P.11–12。

## 参考来源

- 刘少金、胡祁生 主编：《生理学实验指导》，武汉大学出版社，2001 年 9 月第 1 版第 1 次印刷：第四章 实验七《神经干兴奋传导速度的测定》（P.46–47，撰稿：董峰）。
- 关联章节：第四章 实验六《神经干的动作电位》（P.44–45，撰稿：董峰）；第二章表 2-1（P.11–13）、表 2-2 与表 2-3（P.22–23）。
- **待核对原书项**：P.46 未明示测量/打印键具体键符、`Δs` 输入单位（`mm`/`cm`）、电极金属材质、测距工具与棉球滤纸耗材，亦未载蟾蜍坐骨神经传导速度实测参考表；图 4-14 未标注 `s₁、s′₁` 刺激极性；实验六 P.45 印为 `“神经干 AP 记”`、采样率 `20 000～50 000` 未印单位，且时间常数 `0.05s` 与表 2-1（`0.001s`）存在差异。
