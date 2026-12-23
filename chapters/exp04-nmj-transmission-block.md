---
slug: exp04-nmj-transmission-block
exp_no: 4
title: 神经-肌肉接头处兴奋的传递与阻滞
system: nerve-muscle
book_ref: 原书第四章 · 实验四 · P.39–42
animal: 蟾蜍或青蛙（两栖类）
anesthesia: 经枕骨大孔双毁髓（按常规方法破坏脑和脊髓）
key_reagents: 任氏液、筒箭毒任氏液（3 μmol/L 与 5 μmol/L，原书亦泛称箭毒）
instruments: D-951微机化实验教学系统、肌张力传感器、蛙类手术器械、双凹夹、铁支架、标本盒（屏蔽盒）、药槽、滴管（步骤中另用锌铜弓、鳄鱼夹、刺激电极、乏极化引导电极、双脉冲刺激器、手持电极及解剖显微镜或放大镜）
difficulty: 3
duration: 约 2 学时
summary: 通过制备蟾蜍坐骨神经-缝匠肌标本并结合最小潜伏期定位、双脉冲相对不应期分离与筒箭毒梯度阻断，验证神经-肌肉接头以乙酰胆碱进行化学传递，呈现终板电位保留而肌动作电位与收缩依次消失的分离现象。
updated: 2026-12-22
---

## 实验核心导读

本实验承接前三个骨骼肌力学实验，将观察镜头推进到运动神经与骨骼肌之间的关键关隘——==神经-肌肉接头==[^1]。实验选用薄片状、肌纤维平行的蟾蜍**坐骨神经-缝匠肌标本**，在 `D-951` 系统第 1、2 道同步记录电信号与肌张力：先凭最小潜伏期锁定终板区，再借双脉冲的相对不应期将慢波与尖锐肌脉冲分离，最后用 `3 μmol/L` 与 `5 μmol/L` 筒箭毒梯度浸浴，直观验证乙酰胆碱化学传递与受体竞争性阻滞规律。

![实验四 · 琥珀试剂瓶排阵与玻璃滴管悬于恒温双槽之上（教学氛围插画）](assets/hero.jpg "实验四 · 琥珀试剂瓶排阵与玻璃滴管悬于恒温双槽之上（教学氛围插画），非写实解剖图")

## 引言：从“箭毒”到突触化学传递

十九世纪中叶，克劳德·伯纳德研究箭毒时发现：中毒蛙的运动神经仍可传导冲动，直刺骨骼肌也能收缩，唯独刺激神经不再引起肌肉抽搐。这一发现将阻滞靶点锁定在神经与肌肉的接合处，推动后世阐明乙酰胆碱（`ACh`，原书印作 `Ach`）化学传递及临床非去极化肌松药（如维库溴铵）机制。

研读原书 P.39 须留意一处差异：引言写道“引导神经的动作电位……观察到神经动作电位依然存在，而肌肉收缩不再出现”；而 P.40–41 实操步骤将引导电极置于**缝匠肌终板区与肌腱**之间，记录的是**终板电位与肌肉动作电位**，配合张力曲线判读收缩。

## 一、核心生理学原理

### 1. 化学传递的“渡船模型”

> **物理类比**：把运动神经末梢与终板膜之间宽约几十纳米的突触间隙，想象成一条无法跨步的窄河。神经电信号不能直接跳过河面，而是充当调度员，促使载着信使的“渡船”（囊泡）靠岸卸货；信使划过河面推开对岸感应闸门（受体通道），离子涌入对岸后才重新点燃电火花。

**回到标准生理学机制**：当电刺激达到==阈刺激==[^2]及以上时，动作电位沿坐骨神经传至末梢，开放电压门控钙通道，细胞外 `Ca²⁺` 内流促使突触囊泡胞吐释放**乙酰胆碱（`ACh`）**。`ACh` 扩散至终板膜并与 `N` 型化学门控通道结合，引发以 `Na⁺` 内流为主（兼少量 `K⁺` 外流）的局部去极化，形成==终板电位==[^3]（`EPP`）。一旦 `EPP` 使邻近肌膜去极化至阈电位，便触发“全或无”肌肉动作电位沿肌纤维扩布，经兴奋-收缩耦联启动肌丝滑行与肌肉收缩。

### 2. 终板电位与肌动作电位对比及分离策略

正常单次神经冲动释放的 `ACh` 裕度很高，`EPP` 刚起升就被高幅尖锐的肌肉动作电位吞没。两类电位性质截然不同：

| 对比维度 | 终板电位（`EPP`） | 肌肉动作电位（肌 `AP`） |
| --- | --- | --- |
| 电位性质与幅度 | 局部电位，无“全或无”，随受体开放数分级 | “全或无”，达阈电位即爆发固定高幅尖波 |
| 传播与时间总和 | 仅在终板局部电紧张衰减；双刺激下**可时间总和** | 沿肌膜不衰减扩布；存在绝对与相对不应期 |
| 箭毒敏感性 | 低浓度仍留存，高浓度下幅值逐步减小 | 低浓度 `3 μmol/L` 即率先消失（跌破阈电位） |

原书给出两种将 `EPP` 从肌动作电位中剥离的方法：**双脉冲法**让第二个神经冲动落入第一冲动的**相对不应期**，肌膜点火门槛暂高，使第二个 `EPP` 延搁显露，间隔极短时更可融合叠加；**筒箭毒阻滞法**则利用==筒箭毒==[^4]竞争性占据 `N` 型受体且无内在活性，`3 μmol/L` 先压低 `EPP` 至阈值以下使肌动作电位消失，`5 μmol/L` 进一步减少可用受体使 `EPP` 幅值继续缩小。

### 3. 最小潜伏期与平行薄肌优势

相较厚实的腓肠肌，缝匠肌薄片状、肌纤维平行排列，药液更易由表面均匀浸透。由于湿润组织构成三维==容积导体==[^5]，电刺激瞬间电流沿液膜漏导至引导电极产生==刺激伪迹==[^6]，而真正兴奋还须经历神经传导、接头延搁与肌膜扩布才抵达电极。因此，**刺激伪迹与肌动作电位起点间距（潜伏期）最短处，即最靠近终板区**。

<figure class="svg-figure">
  <div class="svg-stage">
    <svg viewBox="0 0 680 240" width="680" height="240" role="img" aria-label="神经-肌肉接头化学传递与筒箭毒竞争性阻滞示意图">
      <rect x="0" y="0" width="680" height="240" rx="12" fill="var(--surface-2)"/>
      <text x="340" y="21" text-anchor="middle" font-size="11.5" fill="var(--text-muted)">动作电位抵末梢 → Ca²⁺ 内流 → ACh 释放 → 终板膜去极化（EPP）→ 肌膜动作电位与收缩</text>
      <!-- Axon & Terminal -->
      <rect x="18" y="96" width="60" height="44" fill="var(--blue-soft)" stroke="var(--blue)" stroke-width="1.6"/>
      <rect x="64" y="48" width="170" height="138" rx="28" fill="var(--blue-soft)" stroke="var(--blue)" stroke-width="1.6"/>
      <rect x="58" y="97.5" width="16" height="41" fill="var(--blue-soft)"/>
      <text x="44" y="109" text-anchor="middle" font-size="10.5" fill="var(--blue-text)" font-weight="600">AP</text>
      <line x1="25" y1="118" x2="62" y2="118" stroke="var(--blue)" stroke-width="2.2" marker-end="url(#nmjBlue)"/>
      <text x="149" y="72" text-anchor="middle" font-size="12.5" fill="var(--blue-text)" font-weight="700">运动神经末梢</text>
      <!-- Vesicles -->
      <circle cx="116" cy="112" r="11" fill="var(--surface)" stroke="var(--blue)" stroke-width="1.4"/>
      <circle cx="113" cy="110" r="2.2" fill="var(--green)"/>
      <circle cx="119" cy="115" r="2.2" fill="var(--green)"/>
      <circle cx="156" cy="100" r="11" fill="var(--surface)" stroke="var(--blue)" stroke-width="1.4"/>
      <circle cx="153" cy="98" r="2.2" fill="var(--green)"/>
      <circle cx="159" cy="102" r="2.2" fill="var(--green)"/>
      <circle cx="148" cy="142" r="11" fill="var(--surface)" stroke="var(--blue)" stroke-width="1.4"/>
      <circle cx="145" cy="140" r="2.2" fill="var(--green)"/>
      <circle cx="152" cy="144" r="2.2" fill="var(--green)"/>
      <circle cx="192" cy="122" r="11" fill="var(--surface)" stroke="var(--blue)" stroke-width="1.4"/>
      <circle cx="189" cy="120" r="2.2" fill="var(--green)"/>
      <circle cx="195" cy="124" r="2.2" fill="var(--green)"/>
      <!-- Ca2+ channel -->
      <rect x="116" y="179" width="24" height="10" rx="3" fill="var(--amber)" stroke="var(--surface)" stroke-width="1"/>
      <line x1="128" y1="199" x2="128" y2="167" stroke="var(--amber)" stroke-width="2" marker-end="url(#nmjAmber)"/>
      <text x="128" y="211" text-anchor="middle" font-size="10.5" fill="var(--amber-text)" font-weight="600">Ca²⁺ 内流</text>
      <!-- Synaptic cleft -->
      <text x="269" y="42" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">突触间隙</text>
      <circle cx="246" cy="90" r="3" fill="var(--green)"/>
      <circle cx="264" cy="84" r="3" fill="var(--green)"/>
      <circle cx="256" cy="112" r="3" fill="var(--green)"/>
      <circle cx="274" cy="126" r="3" fill="var(--green)"/>
      <circle cx="252" cy="144" r="3" fill="var(--green)"/>
      <line x1="242" y1="100" x2="286" y2="90" stroke="var(--green)" stroke-width="1.6" stroke-dasharray="3,2" marker-end="url(#nmjGreen)"/>
      <text x="269" y="211" text-anchor="middle" font-size="10.5" fill="var(--green-text)" font-weight="600">ACh 扩散</text>
      <!-- Muscle end-plate -->
      <rect x="304" y="48" width="356" height="138" rx="16" fill="var(--surface)" stroke="var(--border)" stroke-width="1.6"/>
      <line x1="304" y1="62" x2="304" y2="172" stroke="var(--green)" stroke-width="3.5"/>
      <!-- Open N receptor -->
      <rect x="294" y="72" width="24" height="7" rx="2" fill="var(--green)"/>
      <rect x="294" y="92" width="24" height="7" rx="2" fill="var(--green)"/>
      <circle cx="290" cy="85.5" r="3.2" fill="var(--green)"/>
      <line x1="322" y1="85.5" x2="424" y2="85.5" stroke="var(--green)" stroke-width="2.2" marker-end="url(#nmjGreen)"/>
      <text x="330" y="67" font-size="10.5" fill="var(--green-text)" font-weight="700">N 型受体（结合 ACh 开放）</text>
      <text x="372" y="102" text-anchor="middle" font-size="10.5" fill="var(--green-text)">Na⁺ 内流为主</text>
      <!-- Blocked receptor -->
      <rect x="294" y="131" width="24" height="7" rx="2" fill="var(--red)"/>
      <rect x="294" y="151" width="24" height="7" rx="2" fill="var(--red)"/>
      <polygon points="282,144.5 290,136 298,144.5 290,153" fill="var(--red)"/>
      <line x1="307" y1="139" x2="319" y2="150" stroke="var(--red)" stroke-width="2"/>
      <line x1="319" y1="139" x2="307" y2="150" stroke="var(--red)" stroke-width="2"/>
      <text x="330" y="143" font-size="10.5" fill="var(--red-text)" font-weight="700">筒箭毒竞争性占据</text>
      <text x="330" y="159" font-size="10" fill="var(--text-muted)">通道关闭，压低 EPP</text>
      <!-- Output boxes -->
      <rect x="466" y="62" width="176" height="44" rx="10" fill="var(--green-soft)" stroke="var(--green)" stroke-width="1.4"/>
      <text x="554" y="81" text-anchor="middle" font-size="12" fill="var(--green-text)" font-weight="700">终板电位（EPP）</text>
      <text x="554" y="97" text-anchor="middle" font-size="10" fill="var(--text-muted)">局部电位 · 可时间总和</text>
      <line x1="430" y1="84" x2="462" y2="84" stroke="var(--green)" stroke-width="1.8" marker-end="url(#nmjGreen)"/>
      <line x1="554" y1="108" x2="554" y2="127" stroke="var(--text-muted)" stroke-width="1.8" marker-end="url(#nmjMuted)"/>
      <text x="564" y="121" font-size="9.5" fill="var(--text-muted)">达阈电位</text>
      <rect x="466" y="130" width="176" height="44" rx="10" fill="var(--amber-soft)" stroke="var(--amber)" stroke-width="1.4"/>
      <text x="554" y="149" text-anchor="middle" font-size="12" fill="var(--amber-text)" font-weight="700">肌膜 AP → 肌肉收缩</text>
      <text x="554" y="165" text-anchor="middle" font-size="10" fill="var(--text-muted)">箭毒阻断后依次消失</text>
      <!-- Legend -->
      <circle cx="96" cy="227" r="4" fill="var(--green)"/>
      <text x="106" y="231" font-size="10.5" fill="var(--text-muted)">ACh 递质分子</text>
      <polygon points="246,227 251,222 256,227 251,232" fill="var(--red)"/>
      <text x="262" y="231" font-size="10.5" fill="var(--text-muted)">筒箭毒（非去极化阻滞）</text>
      <rect x="444" y="223" width="10" height="8" rx="2" fill="var(--blue)"/>
      <text x="460" y="231" font-size="10.5" fill="var(--text-muted)">神经干兴奋传导不受箭毒阻断</text>
      <defs>
        <marker id="nmjBlue" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0.5 L6.5,3.5 L0,6.5 Z" fill="var(--blue)"/></marker>
        <marker id="nmjGreen" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0.5 L6.5,3.5 L0,6.5 Z" fill="var(--green)"/></marker>
        <marker id="nmjRed" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0.5 L6.5,3.5 L0,6.5 Z" fill="var(--red)"/></marker>
        <marker id="nmjAmber" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0.5 L6.5,3.5 L0,6.5 Z" fill="var(--amber)"/></marker>
        <marker id="nmjMuted" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0.5 L6.5,3.5 L0,6.5 Z" fill="var(--text-muted)"/></marker>
      </defs>
    </svg>
  </div>
  <figcaption>图 4-1：神经-肌肉接头化学传递与筒箭毒阻滞位点示意（教学示意结构图，具体参数以原书实测为准）。</figcaption>
</figure>

## 二、实验前准备：器材分工、溶液与 D-951 参数

依据原书 P.40–41 清点器材，并确认计算机外壳与标本盒可靠接地：

| 分类 | 原书指定项目 | 关键规范与要点 |
| --- | --- | --- |
| 对象 | 蟾蜍或青蛙 | 常规双毁髓，抓握避开耳后腺防毒液入眼 |
| 解剖 | 蛙类手术器械、解剖显微镜或放大镜 | 暴露神经分支后须用==玻璃分针==[^7]钝性分离 |
| 固定 | 标本盒（屏蔽盒）、鳄鱼夹、双凹夹、铁支架、==锌铜弓==[^8] | 屏蔽盒接地降噪；锌铜弓沾湿快触检验活性 |
| 传感 | 肌==张力传感器==[^9]、刺激电极、乏极化引导电极（==氯化银电极==[^10]）、双脉冲刺激器、手持电极 | 电极忌强流极化；直刺肌肉时另换手持电极 |
| 试剂 | ==任氏液==[^11]、`3 μmol/L` 与 `5 μmol/L` 筒箭毒任氏液、药槽、滴管 | 双槽明确标记防混；肌肉浸浴 `20～30 min` |

**D-951 微机化实验教学系统预设参数（原书 P.40–41）**：

| 通道 / 输出 | 记录 / 输出对象 | 时间常数 | 高频滤波 | 灵敏度 / 刺激参数 |
| --- | --- | --- | --- | --- |
| 第 1 道 | 终板电位 | `0.05 s` | `10 kHz` | 经乏极化引导电极输入 |
| 第 2 道 | 肌肉收缩曲线 | `DC` | `10 kHz` | 预选 `5～10 mV/cm`（张力传感器） |
| 单刺激 | 坐骨神经 | — | — | 波宽 `0.2 ms`，强度 `2 V` |
| 双脉冲 | 分离 `EPP` | — | — | 波宽 `0.1 ms`，先间隔 `10 ms` 后渐缩 |

**任氏液配方速查（原书表 2-2，P.22）**：蒸馏水配至 `1000 ml`，含 `NaCl 6.5 g`、`KCl 0.14 g`、`CaCl₂ 0.12 g`（须最后逐滴加入防沉淀）、`NaHCO₃ 0.2 g`、`NaH₂PO₄ 0.01 g`，必要时临用加入葡萄糖 `2.0 g`。

> [!SAFETY] 药液安全与传感器红线（原书 P.40–41 及第二章）
> 筒箭毒属强效神经肌肉阻滞剂，严禁入口、入眼或接触皮肤破口；移液用专用滴管并分槽操作，废液按规程回收。浸浴药槽时务必先放松张力连线，传感器严禁进液，过载不得超满量程 `20%`。

## 三、手术与操作全流程拆解

下列 9 步据原书 P.40–42 拆解为原子微步骤，可逐项勾选演练：

- [ ] **双毁髓与后肢制备**：捣毁蟾蜍脑和脊髓（呼吸消失、四肢松软），横断脊柱剪除前半身与内脏，剥皮后洗净双手、蛙板与器械，平分脊柱和双后肢。
- [ ] **分离缝匠肌**：腹面朝上（原书 P.40 图 4-7，位于长收肌外侧、内收肌内前侧，起耻骨外侧止胫骨上端）。眼科剪先外后内剪开肌膜，内侧后段严防伤及入肌神经（近耻骨端常无神经）。
- [ ] **切耻骨片与寻神经**：手术刀切下附着耻骨小片作固定把；轻提肌前段分离至后段 `1/3` 处，镜下寻得坐骨神经分支（原书 P.40 印作“坐骨支配缝匠肌的分支” 待核对原书），逆向追至主干并连一小块脊柱骨剪下。
- [ ] **结扎肌腱与测活**：胫骨头处剥开肌腱、结扎剪断。置任氏液浸泡 `10～20 min` 恢复兴奋性，用湿润锌铜弓快触坐骨神经确认收缩。
- [ ] **屏蔽盒悬空固定**：缝匠肌内侧面朝上摊平，耻骨片夹于鳄鱼夹，线结连张力传感器并微拉紧使全肌悬空；坐骨神经架于固定刺激电极上。
- [ ] **接线与参数设定**：乏极化引导电极一极接缝匠肌、一极接肌腱，标本接地。第 1 道接引导电极（`0.05 s`、`10 kHz`），第 2 道接传感器（`DC`、`10 kHz`、`5～10 mV/cm`），单刺激 `0.2 ms`、`2 V`。
- [ ] **寻板与双脉冲**：单刺激沿肌腹移电极锁定最短潜伏期终板区。切双脉冲（`0.1 ms`），间隔自 `10 ms` 渐缩，观察 `EPP` 延搁与融合。
- [ ] **梯度箭毒化复测**：先松连线，依次浸于 `3 μmol/L` 与 `5 μmol/L` 筒箭毒任氏液 `20～30 min`；吸干表面液，保电极于原终板区记录单刺激反应。
- [ ] **手持电极直刺对照**：换手持电极直接刺激箭毒化缝匠肌，验证肌活力（亦可用坐骨神经-腓肠肌标本）。

> [!SAFETY] 手术防毁与信号保真提醒
> 缝匠肌极薄，操作只准夹持耻骨小片与线结，严禁钳夹肌腹；神经干全程勤滴任氏液保湿，肌标本不可贴附盒底金属以免短路与伪迹剧增。

## 四、观察项目、预期曲线与机制逐项解读

按原书干预顺序解读电信号与张力曲线的变化及其因果机制：

| 观察阶段与干预 | 预期电信号与张力变化 | 底层生理学机制 |
| --- | --- | --- |
| 移电极寻板 | 刺激伪迹恒在起点，越近终板潜伏期越短 | 缩短兴奋沿肌膜由终板至引导电极的传导距离 |
| 双脉冲（`10 ms` 渐缩） | 由双峰转为第二波延搁，极短间隔仅见 `EPP` 或融合（图 4-8） | 第二冲动落入第一冲动的相对不应期，点火门槛抬高 |
| `3 μmol/L` 筒箭毒（部分） | 尖锐肌动作电位与张力波先消失，光滑慢波 `EPP` 留存（图 4-9 a） | 部分 `N` 型受体被占据，`EPP` 跌破阈电位而不能点火 |
| `5 μmol/L` 筒箭毒（完全） | 肌动作电位消失更快，`EPP` 幅值进一步减小（图 4-9 b）；双刺激下 `EPP` 叠加总和（图 4-10） | 可用受体进一步减少，呈浓度依赖阻滞与局部电位总和 |
| 手持电极直刺肌肉 | 箭毒化后直接刺激缝匠肌仍干脆收缩 | 阻滞位点仅在终板膜受体，肌膜与收缩装置完好 |

曲线判读时可重点核对原书两幅标尺：**图 4-9**（部分与完全箭毒化 `EPP`）印有校正电压 `0.2 mV` 与时标 `5 ms`，可清晰对比 `3 μmol/L` 与 `5 μmol/L` 下缓圆单相波的幅值衰减；**图 4-10**（不同间隔双刺激下的 `EPP` 总和）仅印校正电压 `2 mV`，未标时标，且原图注将“终板电位”误印作“终极电位”（均 待核对原书）。

<figure class="svg-figure">
  <div class="svg-stage">
    <svg viewBox="0 0 680 240" width="680" height="240" role="img" aria-label="双脉冲分离、箭毒化梯度及终板电位时间总和教学示意曲线">
      <rect x="0" y="0" width="680" height="240" rx="12" fill="var(--surface-2)"/>
      <!-- Panel A -->
      <rect x="16" y="14" width="208" height="194" rx="10" fill="var(--surface)" stroke="var(--border)" stroke-width="1.3"/>
      <text x="120" y="33" text-anchor="middle" font-size="11.5" fill="var(--text)" font-weight="700">A. 双脉冲分离终板电位</text>
      <path d="M 28 112 L 44 112 L 46 100 L 48 119 L 50 112 L 58 112 Q 66 56 74 78 Q 84 122 96 113 L 122 112 L 124 100 L 126 119 L 129 112 Q 137 104 143 102 Q 150 66 158 88 Q 168 122 184 112 L 210 112" fill="none" stroke="var(--blue)" stroke-width="2" stroke-linejoin="round"/>
      <text x="208" y="61" text-anchor="end" font-size="9.5" fill="var(--blue-text)" font-weight="600">b 间隔较宽（延搁第二峰）</text>
      <path d="M 28 178 L 44 178 L 46 166 L 48 185 L 50 178 L 58 178 Q 66 126 74 146 Q 84 185 95 178 L 103 178 L 105 168 L 107 183 L 111 178 Q 124 152 138 164 Q 152 178 172 178 L 210 178" fill="none" stroke="var(--amber)" stroke-width="2" stroke-linejoin="round"/>
      <text x="208" y="138" text-anchor="end" font-size="9.5" fill="var(--amber-text)" font-weight="600">c 间隔缩短（仅见 EPP 慢波）</text>
      <text x="120" y="199" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">示意对照原书图 4-8（伪迹后潜伏期）</text>
      <!-- Panel B -->
      <rect x="236" y="14" width="208" height="194" rx="10" fill="var(--surface)" stroke="var(--border)" stroke-width="1.3"/>
      <text x="340" y="33" text-anchor="middle" font-size="11.5" fill="var(--text)" font-weight="700">B. 箭毒化梯度（单刺激）</text>
      <path d="M 248 108 L 266 108 L 268 103 L 270 112 L 274 108 L 288 108 Q 318 52 346 82 Q 364 108 388 108 L 430 108" fill="none" stroke="var(--green)" stroke-width="2.2" stroke-linejoin="round"/>
      <text x="430" y="61" text-anchor="end" font-size="9.5" fill="var(--green-text)" font-weight="600">a：3 μmol/L（部分阻断）</text>
      <path d="M 248 176 L 266 176 L 268 171 L 270 180 L 274 176 L 288 176 Q 314 146 338 164 Q 354 176 376 176 L 430 176" fill="none" stroke="var(--red)" stroke-width="2.2" stroke-linejoin="round"/>
      <text x="430" y="140" text-anchor="end" font-size="9.5" fill="var(--red-text)" font-weight="600">b：5 μmol/L（完全阻断）</text>
      <line x1="398" y1="84" x2="398" y2="100" stroke="var(--text-muted)" stroke-width="1.4"/>
      <line x1="394" y1="84" x2="398" y2="84" stroke="var(--text-muted)" stroke-width="1.4"/>
      <line x1="394" y1="100" x2="398" y2="100" stroke="var(--text-muted)" stroke-width="1.4"/>
      <text x="403" y="96" font-size="8.8" fill="var(--text-muted)">0.2mV</text>
      <line x1="382" y1="176" x2="412" y2="176" stroke="var(--text-muted)" stroke-width="1.4"/>
      <line x1="382" y1="171" x2="382" y2="176" stroke="var(--text-muted)" stroke-width="1.4"/>
      <line x1="412" y1="171" x2="412" y2="176" stroke="var(--text-muted)" stroke-width="1.4"/>
      <text x="397" y="166" text-anchor="middle" font-size="8.8" fill="var(--text-muted)">5ms</text>
      <text x="340" y="199" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">参考原书图 4-9 标尺（肌 AP 消失）</text>
      <!-- Panel C -->
      <rect x="456" y="14" width="208" height="194" rx="10" fill="var(--surface)" stroke="var(--border)" stroke-width="1.3"/>
      <text x="560" y="33" text-anchor="middle" font-size="11.5" fill="var(--text)" font-weight="700">C. 终板电位时间总和</text>
      <path d="M 468 110 L 494 110 Q 514 78 530 92 Q 539 98 548 80 Q 560 54 576 88 Q 588 110 612 110 L 650 110" fill="none" stroke="var(--blue)" stroke-width="2.2" stroke-linejoin="round"/>
      <text x="646" y="60" text-anchor="end" font-size="9.5" fill="var(--blue-text)" font-weight="600">a：较宽双刺激叠加</text>
      <path d="M 468 178 L 494 178 Q 512 146 524 156 Q 532 160 542 136 Q 554 122 572 158 Q 586 178 612 178 L 650 178" fill="none" stroke="var(--green)" stroke-width="2.2" stroke-linejoin="round"/>
      <text x="646" y="130" text-anchor="end" font-size="9.5" fill="var(--green-text)" font-weight="600">b：更近双刺激融合增高</text>
      <line x1="636" y1="84" x2="636" y2="108" stroke="var(--text-muted)" stroke-width="1.4"/>
      <line x1="632" y1="84" x2="636" y2="84" stroke="var(--text-muted)" stroke-width="1.4"/>
      <line x1="632" y1="108" x2="636" y2="108" stroke="var(--text-muted)" stroke-width="1.4"/>
      <text x="630" y="100" text-anchor="end" font-size="8.8" fill="var(--text-muted)">2mV</text>
      <text x="560" y="199" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">原书图 4-10（原图未印时标）</text>
      <text x="340" y="227" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">规律提示：肌肉动作电位尖锐、遵循全或无；终板电位缓圆、随受体阻断递减且双刺激可时间总和。</text>
    </svg>
  </div>
  <figcaption>图 4-2：双脉冲分离、梯度箭毒阻滞及终板电位总和三栏对比（教学示意曲线，具体幅值与时间轴以原书实测为准）。</figcaption>
</figure>

> [!EXPECTED] 正常实验判定标准
> 箭毒化前，单刺激应同步引出尖锐肌动作电位与利落的张力收缩波，并能沿肌面定位清晰最小潜伏期终板区。经 `3 μmol/L` 筒箭毒浸浴后，收缩波与肌动作电位消失而光滑 `EPP` 尚存；增至 `5 μmol/L` 后 `EPP` 幅值明显下降；改用手持电极直刺肌肉，仍能立刻诱发迅速收缩。

## 五、常见实验失败现象与排错对照

| 异常现象 | 常见原因 | 现场补救与预防 |
| --- | --- | --- |
| 刺激神经无反应，直刺肌腹有效 | 分离内侧肌膜误伤后段分支，或神经干燥失活 | 解剖镜下逆向游离并勤滴任氏液；若主干断裂则换对侧后肢重制 |
| 刺激伪迹巨大且淹没波形 | 屏蔽盒接地不良、标本贴底积液或强度远超 `2 V` | 核实屏蔽接地与电极匹配，吸除多余表面液膜并确保肌腹悬空 |
| 移电极找不到最小潜伏期 | 引导电极偏于近耻骨无神经区或接触不良 | 移向肌腹中后 `1/3` 内侧面逐点扫描，每移一点重测单刺激 |
| 箭毒浸浴 `20 min` 仍强收缩 | 浓度误配、被残留任氏液稀释或浸透不充分 | 略吸表面液体后轻晃药槽续浸至 `30 min`，复核两槽标签 |
| 箭毒化后连 `EPP` 也完全消失 | 复架标本时电极偏离原终板区或标本失活 | 回原标记终板区微调探测，并用手持电极直刺验证肌活力 |
| 张力通道无曲线或基线漂移 | 浸浴后未复紧结扎线或第 2 道误选交流耦合 | 确认第 2 道设 `DC`、`5～10 mV/cm`，检查线结无滑脱 |

## 六、原书思考题与主动回忆自测

注：原书 P.42 实验四结束后直接进入实验五，**未单列思考题**。以下 4 道主动回忆题紧扣本实验关键设计，建议先思考再展开核对：

:::recall 自测 1：为什么正常单刺激难以记录纯终板电位？双脉冲刺激又是如何将其分离出来的？
提示：比较 `EPP` 的安全系数与第一个动作电位后的相对不应期。
---
**解析与推理链**：
1. 正常单次神经冲动释放 `ACh` 充裕，`EPP` 远超阈电位，瞬即被高幅“全或无”肌动作电位掩盖。
2. 双脉冲（`0.1 ms`，间隔自 `10 ms` 渐缩）使第二冲动落在肌膜**相对不应期**内，点火门槛抬高，第二个 `EPP` 延搁显露甚至与前波融合。
:::

:::recall 自测 2：本实验为何要设置 `3 μmol/L` 与 `5 μmol/L` 两级筒箭毒浓度，而不直接用高浓度一步阻死？
提示：区分“全或无”肌脉冲与“等级性局部电位”的阻断顺序。
---
**解析与推理链**：
1. 过高浓度会让肌动作电位与 `EPP` 一并消失，难分过渡态或电极偏移。
2. `3 μmol/L`（部分箭毒化）使肌动作电位与收缩先失而 `EPP` 留存；`5 μmol/L`（完全箭毒化）使 `EPP` 幅值续降（图 4-9 b），验证浓度依赖性阻滞与 `EPP` 的局部电位属性。
:::

:::recall 自测 3：原书注意事项强调“用电极直接刺激肌肉时，应换一手持电极”，这一步有什么不可替代的对照意义？
提示：想想若只观察“刺激神经不收缩”，能否排除箭毒损伤了肌肉本身？
---
**解析与推理链**：
1. 仅见刺激神经不收缩只能说明神经至肌肉之间中断，尚不能排除筒箭毒直接毒性破坏了肌膜兴奋性或兴奋-收缩耦联。
2. 直接刺激箭毒化缝匠肌若仍能迅速收缩，即构成关键**排他对照**，证明被阻断的靶点仅位于接头处而非肌细胞本身；另换手持电极还可避免改动固定刺激极位和污染原引导回路。
:::

:::recall 自测 4：如何利用“最小潜伏期”原则定位终板区？为何原书提示该法还能测定一块肌肉的终板数目？
提示：把潜伏期拆分为固定的传导/延搁段与可变的肌膜传导段。
---
**解析与推理链**：
1. 伪迹至肌动作电位起点的潜伏期包含固定的神经传导与接头延搁，再加上可变的**肌膜传导时间**。
2. 电极沿平行肌纤维移动时，紧贴终板区处的肌膜传导距离趋近于零，潜伏期达最小值。若同一块肌肉存在多个独立神经支配带，扫描沿途会出现多个局部极小值，据此可推断其终板数目。
:::

## 注释

[^1]: **神经-肌肉接头**：运动神经末梢与骨骼肌终板膜间以乙酰胆碱化学传递兴奋的特殊突触。参见 [主站词卡](../../index.html#term-nmj) · 原书 P.39–41。
[^2]: **阈刺激**：刺激持续时间与变化率恒定时，刚能引起组织兴奋的最小刺激强度。参见 [主站词卡](../../index.html#term-threshold-stimulus) · 原书 P.35。
[^3]: **终板电位**：乙酰胆碱作用于终板膜 `N` 型胆碱能受体产生的局部去极化电位，可时间总和。参见 [主站词卡](../../index.html#glossary-section) · 原书 P.40–42。
[^4]: **筒箭毒**：与 `ACh` 竞争结合终板膜 `N` 型受体的非去极化神经肌肉阻滞剂。参见 [主站词卡](../../index.html#glossary-section) · 原书 P.41–42。
[^5]: **容积导体**：能传导电流的三维电解质空间，内部电活动可产生远隔电位场。参见 [主站词卡](../../index.html#term-volume-conductor) · 原书 P.66–67。
[^6]: **刺激伪迹**：刺激电流经液膜直接漏导至引导电极形成的瞬时尖峰，作为潜伏期起点。参见 [主站词卡](../../index.html#term-stimulus-artifact) · 原书 P.12、P.41。
[^7]: **玻璃分针**：尖端圆钝绝缘的细玻璃棒，专用于无创钝性分离神经与血管。参见 [主站词卡](../../index.html#term-glass-dissecting-needle) · 原书 P.20、P.34。
[^8]: **锌铜弓**：一端焊接的锌铜镊状器，触及湿润组织形成微电池检测兴奋性。参见 [主站词卡](../../index.html#term-zinc-copper-arc) · 原书 P.21–22、P.40。
[^9]: **张力传感器**：以应变电桥将肌牵拉力转为电信号，预热 `10 min` 定标，严禁进液及超量程 `20%`。参见 [主站词卡](../../index.html#term-tension-transducer) · 原书 P.15、P.40。
[^10]: **氯化银电极**：表面镀氯化银的乏极化电极（对应原书“乏极化引导电极”），低噪声，避光存 `0.9% NaCl`，忌大电流刺激。参见 [主站词卡](../../index.html#term-ag-agcl-electrode) · 原书 P.17–19、P.40。
[^11]: **任氏液**：两栖类等渗缓冲液（`1000 ml` 含 `NaCl 6.5 g`、`KCl 0.14 g`、`CaCl₂ 0.12 g`、`NaHCO₃ 0.2 g`、`NaH₂PO₄ 0.01 g`）。参见 [主站词卡](../../index.html#term-ringer-solution) · 原书 P.22–23、P.40。

## 参考来源

- 刘少金、胡祁生主编：《生理学实验指导》，武汉大学出版社，2001 年 9 月第 1 版：第四章实验四《神经-肌肉接头处兴奋的传递与阻滞》（原书 P.39–42，撰稿：刘少金）；关联第二章 `D-951` 参数、氯化银电极与任氏液配制（P.11–23）。
- **原书核对备注（待核对原书）**：① P.40 步骤 1 印作“坐骨支配缝匠肌的分支”（疑漏“神经”二字）；② P.42 图 4-10 图注印作“两个终极电位的总和”（疑为“终板电位”之笔误）且未印时标；③ P.39 写作 `Ach` 及“引导神经的动作电位”，而 P.40–41 实操记录部位为缝匠肌终板区与肌腱，本文已如实保留并说明。
