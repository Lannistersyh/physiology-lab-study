---
slug: exp10-esr
exp_no: 10
title: 红细胞沉降率试验
system: blood
book_ref: 原书第五章 · 实验十 · P.50–51
animal: 家兔
anesthesia: 无需麻醉（清醒保定，经兔耳静脉采血）
key_reagents: 3.8% 枸橼酸钠溶液（新鲜配制，血液与抗凝剂容积比 4:1）
instruments: 魏氏沉降管、血沉架、5ml 注射器、8 号针头、5ml 小瓶
difficulty: 2
duration: 约 2 学时（含 1 小时垂直静置观察）
summary: 采用魏氏法将家兔抗凝全血按 4:1 比例与 3.8% 枸橼酸钠混匀后垂直置于血沉管中，记录 1 小时末血浆层高度以测定红细胞沉降率，借此验证重力沉降、表面电荷排斥与血浆蛋白促叠连对血液悬浮稳定性的影响规律。
updated: 2026-12-22
---

## 实验核心导读

本实验是第五章“血液实验”的核心基础课，任务是以魏氏法（原书拼作 `Westergreen`，待核对原书）测定家兔==红细胞沉降率==[^1]。操作精髓有四：**新鲜等渗**（`3.8%` 枸橼酸钠）、**精确配比**（全血 `1.6ml` 配抗凝剂 `0.4ml`，严守 `4:1`）、**轻柔无泡**（忌剧烈振荡，吸至“0”刻度不夹气）以及**垂直静置 1 小时**。所得血浆层高度（`mm/h`）虽仅单一数值，却集中验证了血浆蛋白主导的叠连加速与细胞电荷排斥之间的力学平衡，是连接基础血液理化与临床炎症随访的经典窗口。

![实验十 · 垂直魏氏血沉管玻璃架与窗前静谧长影（教学氛围插画）](assets/hero.jpg "实验十 · 垂直魏氏血沉管玻璃架与窗前静谧长影（教学氛围插画），非写实解剖图")

## 引言：垂直玻璃管里的百年筛查智慧

1897 年比尔纳茨基发现炎症血液中红细胞下沉显著加速，1918 年法雷乌斯系统将其联系至妊娠与感染引起的血浆蛋白改变，1921 年魏斯特格伦（Alf Westergren）确立了垂直细管静置 `1` 小时读取血浆层高度的标准化方案。原书 P.51 将其印作 `Westergreen`（国际通用拼写为 `Westergren`，待核对原书），但现代自动血沉分析仪仍常以经典魏氏法作为校对基准。

红细胞密度高于血浆，正常时却能长期抵抗重力、缓慢下沉，这种特性称为==红细胞悬浮稳定性==[^2]。临床上活动性肺结核、风湿热及多种急慢性炎症常伴血沉明显加快；尽管它缺乏病因特异性，却胜在简便灵敏、适于动态随访。在第五章编排中，本实验上承低渗溶血（实验九），下启抗原抗体凝集（实验十一），共同勾勒红细胞膜力学、表面电荷与免疫特征的完整图景。

## 一、核心生理学原理

### 1. 悬浮稳定与叠连：散落慢、抱团快

> **物理类比**：同样重量的饼干片，散开投入水中时迎水面积大、彼此阻滞，缓缓飘落；叠成圆柱后总迎水面积骤减，阻力下降，便迅速沉底。

**回到标准生理学机制**：红细胞膜外富含唾液酸，在血浆中带负电荷并建立==ζ电位==[^3]，静电排斥使双凹圆盘状红细胞保持分散。同时单个红细胞**表面积与容积之比（S/V）**较大，下沉时摩擦阻力显著，且下落挤压血浆产生向上托流，共同维持悬浮稳定性。

当血浆成分发生特定变化时，红细胞会以凹面对凹面贴合成一串古钱币般的“缗钱状”，即==红细胞叠连==[^4]。叠连不改变红细胞团块总容积，却使**总外表面积与容积之比明显减小**、与血浆摩擦力大幅下降，故下沉加速（原书 P.51）。须严格区分叠连与紧随其后的实验十一（P.51）==红细胞凝集==[^5]：叠连系纤维蛋白原等非对称长链大分子屏蔽膜负电荷并架桥所致，属**可逆物理现象**，将叠连细胞重悬于等渗盐水或正常血浆即重新分散；凝集则是膜抗原与对应抗体发生的特异免疫交联成簇，**不可逆**且常伴红细胞破坏。

<figure class="svg-figure">
  <div class="svg-stage">
    <svg viewBox="0 0 680 240" width="680" height="240" role="img" aria-label="散在悬浮红细胞与缗钱状叠连红细胞的表面积容积比与受力对比示意图">
      <rect x="0" y="0" width="680" height="240" rx="12" fill="var(--surface-2)"/>
      <rect x="18" y="16" width="306" height="208" rx="9" fill="var(--blue)" fill-opacity="0.06" stroke="var(--blue)" stroke-opacity="0.35" stroke-width="1.4"/>
      <text x="171" y="38" text-anchor="middle" font-size="12.5" fill="var(--blue)" font-weight="700">A. 散在悬浮（稳定高 · 沉降慢）</text>
      <ellipse cx="88" cy="96" rx="22" ry="9" fill="var(--red)" fill-opacity="0.72" stroke="var(--red)" stroke-width="1.3"/>
      <line x1="76" y1="96" x2="100" y2="96" stroke="var(--surface-2)" stroke-width="1.5" stroke-opacity="0.65"/>
      <ellipse cx="171" cy="84" rx="22" ry="9" fill="var(--red)" fill-opacity="0.72" stroke="var(--red)" stroke-width="1.3"/>
      <line x1="159" y1="84" x2="183" y2="84" stroke="var(--surface-2)" stroke-width="1.5" stroke-opacity="0.65"/>
      <ellipse cx="254" cy="98" rx="22" ry="9" fill="var(--red)" fill-opacity="0.72" stroke="var(--red)" stroke-width="1.3"/>
      <line x1="242" y1="98" x2="266" y2="98" stroke="var(--surface-2)" stroke-width="1.5" stroke-opacity="0.65"/>
      <text x="88" y="79" text-anchor="middle" font-size="11" fill="var(--blue)" font-weight="700">−  −</text>
      <text x="171" y="67" text-anchor="middle" font-size="11" fill="var(--blue)" font-weight="700">−  −</text>
      <text x="254" y="81" text-anchor="middle" font-size="11" fill="var(--blue)" font-weight="700">−  −</text>
      <line x1="118" y1="90" x2="141" y2="86" stroke="var(--blue)" stroke-width="1.3" stroke-dasharray="3,2"/>
      <text x="129" y="106" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">排斥</text>
      <line x1="201" y1="88" x2="224" y2="92" stroke="var(--blue)" stroke-width="1.3" stroke-dasharray="3,2"/>
      <text x="213" y="106" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">排斥</text>
      <line x1="146" y1="152" x2="146" y2="112" stroke="var(--blue)" stroke-width="2.4" marker-end="url(#esrBlueUp)"/>
      <text x="136" y="137" text-anchor="end" font-size="11" fill="var(--blue)" font-weight="600">摩擦阻力大</text>
      <line x1="196" y1="116" x2="196" y2="148" stroke="var(--red)" stroke-width="2.2" marker-end="url(#esrRedDn)"/>
      <text x="206" y="137" text-anchor="start" font-size="11" fill="var(--red)" font-weight="600">净沉降力小</text>
      <text x="171" y="182" text-anchor="middle" font-size="11.5" fill="var(--text)" font-weight="600">负电荷（ζ 电位）高 · S/V 比值大</text>
      <text x="171" y="203" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">红细胞保持分散，悬浮稳定不易下沉</text>
      <line x1="330" y1="120" x2="349" y2="120" stroke="var(--amber)" stroke-width="2.8" marker-end="url(#esrAmberR)"/>
      <rect x="356" y="16" width="306" height="208" rx="9" fill="var(--red)" fill-opacity="0.06" stroke="var(--red)" stroke-opacity="0.35" stroke-width="1.4"/>
      <text x="509" y="38" text-anchor="middle" font-size="12.5" fill="var(--red)" font-weight="700">B. 缗钱状叠连（稳定降 · 沉降快）</text>
      <ellipse cx="422" cy="76" rx="28" ry="8" fill="var(--red)" fill-opacity="0.80" stroke="var(--red)" stroke-width="1.2"/>
      <ellipse cx="422" cy="90" rx="28" ry="8" fill="var(--red)" fill-opacity="0.80" stroke="var(--red)" stroke-width="1.2"/>
      <ellipse cx="422" cy="104" rx="28" ry="8" fill="var(--red)" fill-opacity="0.80" stroke="var(--red)" stroke-width="1.2"/>
      <ellipse cx="422" cy="118" rx="28" ry="8" fill="var(--red)" fill-opacity="0.80" stroke="var(--red)" stroke-width="1.2"/>
      <ellipse cx="422" cy="132" rx="28" ry="8" fill="var(--red)" fill-opacity="0.80" stroke="var(--red)" stroke-width="1.2"/>
      <line x1="452" y1="83" x2="480" y2="73" stroke="var(--amber)" stroke-width="1.4" stroke-dasharray="3,2"/>
      <text x="484" y="75" text-anchor="start" font-size="10.5" fill="var(--amber)" font-weight="600">血浆大分子架桥</text>
      <text x="484" y="90" text-anchor="start" font-size="9.5" fill="var(--text-muted)">纤维蛋白原 / 球蛋白</text>
      <line x1="518" y1="140" x2="518" y2="114" stroke="var(--blue)" stroke-width="2.2" marker-end="url(#esrBlueUp)"/>
      <text x="518" y="156" text-anchor="middle" font-size="10.5" fill="var(--blue)" font-weight="600">阻力↓</text>
      <line x1="588" y1="100" x2="588" y2="146" stroke="var(--red)" stroke-width="2.8" marker-end="url(#esrRedDn)"/>
      <text x="588" y="160" text-anchor="middle" font-size="10.5" fill="var(--red)" font-weight="600">沉降↑</text>
      <text x="509" y="182" text-anchor="middle" font-size="11.5" fill="var(--text)" font-weight="600">叠连成柱 · 总外表面积/容积比减小</text>
      <text x="509" y="203" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">接触血浆相对面积骤降，沉降显著加快</text>
      <defs>
        <marker id="esrBlueUp" markerWidth="7" markerHeight="7" refX="3.5" refY="3.5" orient="auto">
          <path d="M0,1 L6,3.5 L0,6 Z" fill="var(--blue)"/>
        </marker>
        <marker id="esrRedDn" markerWidth="7" markerHeight="7" refX="3.5" refY="3.5" orient="auto">
          <path d="M0,1 L6,3.5 L0,6 Z" fill="var(--red)"/>
        </marker>
        <marker id="esrAmberR" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
          <path d="M0,1 L6,3.5 L0,6 Z" fill="var(--amber)"/>
        </marker>
      </defs>
    </svg>
  </div>
  <figcaption>图 10-1：散在悬浮与“缗钱状”叠连红细胞的 S/V 比与沉降受力示意（教学示意结构图，具体数值以原书实测为准）。</figcaption>
</figure>

### 2. 血浆主导律与斯托克斯框架

按斯托克斯沉降关系，低速下沉颗粒的终末速度与有效半径平方及（细胞与血浆）密度差成正比、与血浆黏度成反比。叠连相当于把有效沉降半径放大数倍，故血沉快慢**主要取决于血浆变化而非红细胞本身**。经典交叉置换试验证实：把血沉极快患者的红细胞洗净后悬入正常人血浆，沉降率立即恢复缓慢；反之将正常人红细胞置入患者血浆，沉降便显著加快。就血浆组分而言，分子量较大、结构细长不对称的**纤维蛋白原**促叠连效力最强，**γ-球蛋白及胆固醇**同样加速血沉；而体积小、呈球形且带负电较多的**白蛋白**与卵磷脂则抑制叠连、保护悬浮稳定。当然细胞侧也会经空间效应介入：当==红细胞比容==[^6]降低（如贫血）时细胞间距拉宽、向上回流阻滞减弱，血沉加快；真性红细胞增多等比容升高时细胞拥挤互挡，血沉减慢；球形或镰状红细胞因难以贴合叠连，即便伴发炎症也往往沉降不快。

### 3. 抗凝等渗与理化约束

体外血液的==凝血时间==[^7]仅数分钟，若不抗凝，纤维蛋白原将迅速在凝血酶作用下转为不溶性==纤维蛋白==[^8]网架，把红细胞锁成血块，使 `1` 小时沉降失败。`3.8%` 枸橼酸钠通过螯合血浆游离 `Ca²⁺`（凝血因子 Ⅳ）可逆阻断凝血瀑布，且几乎不干扰红细胞膜表面电荷特性；同时其渗透压近似等渗，避免了与实验九（P.50）==红细胞渗透脆性==[^9]相关的低渗吸水胀破。温度升高会显著降低血浆黏度并加剧分子碰撞、促进叠连，故原书指出测人血沉以室温 `22℃` 左右为宜；自采血起全流程须在 `2` 小时内完成，以免离体糖酵解产酸、细胞呈棘球形变异而削弱叠连能力；管身须绝对垂直，防止红细胞沿下壁滑落、血浆沿上壁上流的 Boycott 对流使读数成倍虚高。

<figure class="svg-figure">
  <div class="svg-stage">
    <svg viewBox="0 0 680 240" width="680" height="240" role="img" aria-label="魏氏血沉管垂直读数基准、斜坡形取中点与管身倾斜加速效应示意图">
      <rect x="0" y="0" width="680" height="240" rx="12" fill="var(--surface-2)"/>
      <text x="115" y="29" text-anchor="middle" font-size="12" fill="var(--text)" font-weight="700">1. 垂直静置（标准读数）</text>
      <rect x="78" y="48" width="16" height="148" rx="2" fill="var(--surface-2)" stroke="var(--text-muted)" stroke-width="1.5"/>
      <rect x="79.5" y="58" width="13" height="50" fill="var(--amber)" fill-opacity="0.28"/>
      <rect x="79.5" y="108" width="13" height="86.5" fill="var(--red)" fill-opacity="0.72"/>
      <line x1="70" y1="58" x2="78" y2="58" stroke="var(--text)" stroke-width="1.3"/>
      <text x="66" y="62" text-anchor="end" font-size="10.5" fill="var(--text)" font-weight="600">0</text>
      <line x1="72" y1="83" x2="78" y2="83" stroke="var(--text-muted)" stroke-width="1"/>
      <line x1="70" y1="108" x2="78" y2="108" stroke="var(--green)" stroke-width="1.3"/>
      <line x1="72" y1="133" x2="78" y2="133" stroke="var(--text-muted)" stroke-width="1"/>
      <line x1="72" y1="158" x2="78" y2="158" stroke="var(--text-muted)" stroke-width="1"/>
      <line x1="72" y1="183" x2="78" y2="183" stroke="var(--text-muted)" stroke-width="1"/>
      <rect x="71" y="196" width="30" height="7" rx="2" fill="var(--text-muted)" fill-opacity="0.45"/>
      <line x1="108" y1="59" x2="108" y2="107" stroke="var(--green)" stroke-width="2" marker-start="url(#esrGStart)" marker-end="url(#esrGEnd)"/>
      <text x="118" y="80" text-anchor="start" font-size="11" fill="var(--green)" font-weight="600">血浆层高度</text>
      <text x="118" y="96" text-anchor="start" font-size="10" fill="var(--text-muted)">即 ESR (mm/h)</text>
      <text x="118" y="152" text-anchor="start" font-size="10.5" fill="var(--red)" font-weight="600">红血柱</text>
      <text x="115" y="223" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">90° 垂直固定 · 液面无气泡</text>
      <line x1="228" y1="22" x2="228" y2="220" stroke="var(--text-muted)" stroke-opacity="0.22" stroke-width="1"/>
      <text x="341" y="29" text-anchor="middle" font-size="12" fill="var(--text)" font-weight="700">2. 斜坡 / 尖锋形界限读数</text>
      <rect x="282" y="48" width="44" height="148" rx="3" fill="var(--surface-2)" stroke="var(--text-muted)" stroke-width="1.5"/>
      <polygon points="283.5,58 324.5,58 324.5,124 283.5,96" fill="var(--amber)" fill-opacity="0.28"/>
      <polygon points="283.5,96 324.5,124 324.5,194.5 283.5,194.5" fill="var(--red)" fill-opacity="0.72"/>
      <line x1="326" y1="96" x2="342" y2="96" stroke="var(--text-muted)" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="274" y1="110" x2="352" y2="110" stroke="var(--green)" stroke-width="2" stroke-dasharray="4,2"/>
      <line x1="326" y1="124" x2="342" y2="124" stroke="var(--text-muted)" stroke-width="1" stroke-dasharray="2,2"/>
      <text x="346" y="96" text-anchor="start" font-size="9.5" fill="var(--text-muted)">上沿（偏高）</text>
      <text x="357" y="114" text-anchor="start" font-size="11" fill="var(--green)" font-weight="700">取斜坡中点</text>
      <text x="346" y="129" text-anchor="start" font-size="9.5" fill="var(--text-muted)">下沿（偏低）</text>
      <text x="341" y="223" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">原书 P.51：按斜坡中间计算</text>
      <line x1="454" y1="22" x2="454" y2="220" stroke="var(--text-muted)" stroke-opacity="0.22" stroke-width="1"/>
      <text x="567" y="29" text-anchor="middle" font-size="12" fill="var(--text)" font-weight="700">3. 管身倾斜（假性加快）</text>
      <line x1="498" y1="54" x2="498" y2="196" stroke="var(--text-muted)" stroke-width="1" stroke-dasharray="4,3" stroke-opacity="0.65"/>
      <g transform="translate(524,128) rotate(22)">
        <rect x="-9" y="-72" width="18" height="142" rx="2" fill="var(--surface-2)" stroke="var(--text-muted)" stroke-width="1.5"/>
        <polygon points="-7.5,-64 7.5,-64 7.5,24 -7.5,-16" fill="var(--amber)" fill-opacity="0.28"/>
        <polygon points="-7.5,-16 7.5,24 7.5,68.5 -7.5,68.5" fill="var(--red)" fill-opacity="0.72"/>
        <line x1="-2" y1="-10" x2="-2" y2="-48" stroke="var(--blue)" stroke-width="1.6" marker-end="url(#esrBlueS)"/>
        <line x1="3" y1="-4" x2="3" y2="42" stroke="var(--surface-2)" stroke-width="1.5" marker-end="url(#esrWhiteS)"/>
      </g>
      <text x="567" y="96" text-anchor="start" font-size="10.5" fill="var(--blue)" font-weight="600">血浆沿上壁上流</text>
      <text x="567" y="138" text-anchor="start" font-size="10.5" fill="var(--red)" font-weight="600">红细胞沿下壁滑落</text>
      <text x="567" y="156" text-anchor="start" font-size="10" fill="var(--text-muted)">对流使读数虚高</text>
      <text x="567" y="223" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">须调平血沉架并远离震动</text>
      <defs>
        <marker id="esrGStart" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto-start-reverse">
          <path d="M0,1 L5,3 L0,5 Z" fill="var(--green)"/>
        </marker>
        <marker id="esrGEnd" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto">
          <path d="M0,1 L5,3 L0,5 Z" fill="var(--green)"/>
        </marker>
        <marker id="esrBlueS" markerWidth="5" markerHeight="5" refX="3" refY="2.5" orient="auto">
          <path d="M0,0.5 L4,2.5 L0,4.5 Z" fill="var(--blue)"/>
        </marker>
        <marker id="esrWhiteS" markerWidth="5" markerHeight="5" refX="3" refY="2.5" orient="auto">
          <path d="M0,0.5 L4,2.5 L0,4.5 Z" fill="var(--surface-2)"/>
        </marker>
      </defs>
    </svg>
  </div>
  <figcaption>图 10-2：魏氏沉降管垂直读数基准、斜坡取中点法与管身倾斜加速示意（教学示意结构图，具体刻度以实验室器皿与原书为准）。</figcaption>
</figure>

## 二、实验前准备：对象、器材与溶液

本实验无需麻醉，也无需 D-951 等电子记录系统，据原书 P.51 清点下列物品：

| 分类 | 原书器材 / 试剂 | 参数与规范 |
| --- | --- | --- |
| 对象 | 健康家兔 | 清醒保定，兔耳静脉采血 |
| 采血 | `5ml` 注射器、`8` 号针头 | 清洁干燥，抽拉顺滑 |
| 抗凝 | `5ml` 小瓶、`3.8%` 枸橼酸钠溶液 | 新鲜配制，`0.4ml` 液配 `1.6ml` 血（`4:1`） |
| 测定 | 魏氏沉降管、血沉架 | 干燥洁净，架台水平稳固 |
| 辅助 | 干棉球、计时器（补充） | 止血及精准记录 `1` 小时 |

**抗凝选择与定量技巧**：魏氏法规定以新鲜 `3.8%` 枸橼酸钠按 `4:1` 稀释全血，而非直接改用==肝素==[^10]。原因在于不同抗凝剂对渗透压、稀释倍率及膜表面电荷的微扰并不相同，擅自替换会令测定值失去与经典魏氏参考区间的可比性。另须留心原书的“多抽少注”设计：小瓶预装 `0.4ml` 抗凝剂，静脉抽取 `2ml` 全血，但最终只精准注入 `1.6ml`（`1.6 ÷ 0.4 = 4:1`），多抽的 `0.4ml` 恰用于抵消针头死腔并排尽微小气泡。

> [!SAFETY] 保定与生物安全（原书 P.51）
> 轻柔保定家兔并压迫耳缘穿刺点止血；建议戴手套操作，用毕 `8` 号针头勿徒手回帽。全部器皿须彻底干燥，严防残水毁坏红细胞。

## 三、手术与操作全流程拆解

据原书 P.51 拆解为 8 步，完成一项勾选一项：

- [ ] **台面调平与检查**：血沉架置远离热源与振动的水平桌面，核查沉降管、小瓶与注射器清洁干燥，室温宜近 `22℃`。
- [ ] **预置抗凝剂**：向干燥 `5ml` 小瓶内准确加入新鲜配制的 `3.8%` 枸橼酸钠溶液 `0.4ml`。
- [ ] **兔耳静脉采血 `2ml`**：合理保定家兔并显露兔耳静脉（常见操作为酒精棉球轻拭使血管扩张、待完全挥干再穿刺），以清洁干燥 `5ml` 注射器配 `8` 号针头平稳抽取血液 `2ml`，切忌用力猛拉活塞产生泡沫或机械损伤。
- [ ] **定量 `1.6ml` 并混匀**：排净针尖前端微泡后核准刻度，沿瓶壁缓注 `1.6ml` 血液入小瓶（严守 `4:1`），加塞轻柔颠倒 `3～4` 次使抗凝剂充分混匀，忌剧烈振荡以防==溶血==[^11]。
- [ ] **吸至“0”刻度**：用干燥魏氏沉降管缓缓吸取抗凝血至弯月面底部精确对齐“`0`”刻度线，吸液时避开液面泡沫，管腔内**严禁夹杂气泡**。
- [ ] **拭血并垂直固定**：用干棉球或滤纸轻拭尖端外周余血（切勿贴口虹吸走管内血柱），垂直卡牢于血沉架上下卡座，核验底垫密封不漏液，立即记录起始时刻。
- [ ] **`1` 小时末读数**：静置期间禁碰桌面。满 `1` 小时保持视线与界面水平平视，读取上层澄清血浆柱高度（`mm`）即为血沉（`mm/h`）；若红血柱上端呈斜坡形或尖锋形，须取**斜坡中间位置**。
- [ ] **排血洗净归位**：取下沉降管排空血液，清水洗净晾干，全流程须在采血后 `2` 小时内完成。

> [!SAFETY] 三大高发失误红线（原书 P.51）
> 1. **超时失效**：自采血起逾 `2` 小时操作易致形态改变、结果失真。
> 2. **猛摇与湿管**：直接破坏红细胞致溶血、分界模糊。
> 3. **漏液与气泡**：底垫不严或管腔夹泡令读数彻底报废。

## 四、观察项目、预期曲线与机制逐项解读

连续观察中，红细胞下沉呈现“慢—快—慢”三阶段曲线，各阶段及关键变量机制如下：

1. **前 `10` 分钟（延迟期 / 叠连形成期）→ 下沉极慢 → 叠连尚未充分形成**：刚入管的红细胞仍分散悬浮、负电荷排斥强且 S/V 大，摩擦阻力足以抗衡重力。
2. **第 `10～40` 分钟（快速沉降期）→ 匀速较快下滑 → 缗钱状叠连大量形成**：有效半径骤增并接近斯托克斯等速沉降，正常与异常血样的差距主要在此阶段拉开。
3. **第 `40～60` 分钟（压缩减慢期）→ 速率复趋平缓 → 管底细胞拥挤受阻**：大量叠连体在管底堆积，孔隙变窄、向上挤出的血浆阻力增大，曲线渐平；故经典方法统一取 `1` 小时末作为可重复终点指标。
4. **室温偏高（显著高于 `22℃`）→ 数值偏快 → 血浆黏度下降且叠连加速**：因此不同室温测得的结果不宜直接横向比较。
5. **管身微倾 → 数值急剧虚高 → 触发 Boycott 对流效应**：红细胞不再正面顶开上升血浆，而是沿下壁顺畅滑落、血浆沿上壁上行。
6. **抗凝比偏离 `4:1` → 过稀偏快或微凝阻滞 → 稀释基准与阻凝双重失准**：抗凝剂过量降低比容并过度稀释，不足则易产生微凝块干扰下沉。
7. **采血后延误超 `2` 小时 → 测定值常偏慢失真 → 离体代谢与细胞变形**：棘球形变异削弱红细胞贴合叠连能力。

| 维度 | 理想合格 | 需复核/警示 | 常见异常指向 |
| --- | --- | --- | --- |
| 血浆色泽 | 清亮淡黄或无色 | 淡粉红或浑浊 | 振荡/残水致溶血 |
| 上下界限 | 平齐清晰 | 轻微斜坡/尖锋 | 取斜坡中点并记洁净度 |
| 液柱连续 | 无气泡、不漏液 | 起点低于 `0` 或夹泡 | 底垫渗漏或吸液过快 |
| `1h` 读数 | 家兔正常沉降极慢 | 读数骤然飙升 | 排查倾斜、室温偏高或比例错误 |

> [!EXPECTED] 预期表现与参考值来源
> 原书 P.51 未直接列正常值。健康家兔血沉通常远慢于人类，静置 `1` 小时末仅现窄条淡黄血浆层（具体以对照实测为准）。作为人类临床常用对照，成年男性一般约 `0～15 mm/h`，女性 `0～20 mm/h`。

## 五、常见实验失败现象与排错对照

| 异常现象 | 常见原因 | 补救与预防 |
| --- | --- | --- |
| 上层血浆发红 | 剧烈摇晃、猛抽或器皿含水致溶血 | 改轻颠 `3～4` 次，器具彻底干燥后重采 |
| 管内出现凝块 | 抗凝剂陈旧、不足 `4:1` 或混匀过迟 | 换新鲜枸橼酸钠，准确注 `1.6ml` 并速混匀 |
| `1h` 读数异常虚高 | 血沉架倾斜、室温过高或振动干扰 | 调平架台、远离热源风口与桌面震动 |
| 红血柱上端斜坡 | 管壁有油污或管身微倾 | 取**斜坡中间位置**计值，课后去油洗净 |
| 液面跌破“0”线 | 底口垫片漏液或拭血虹吸 | 仅轻触外壁余血，更换老化密封垫 |
| 管内夹留气泡 | 吸液过急或吸入瓶内泡沫 | 排回重吸，避开液面泡沫缓慢拉液 |
| `1h` 后几乎无分层 | 溶血严重、微凝阻滞或家兔本身血沉极低 | 强光背衬平视辨认，若为溶血或微凝须立即重做 |
| 同兔复测差值大 | 某管逾 `2` 小时、倾斜度不一或采血量误差 | 双人同步上管计时并复核架台垂直度 |

## 六、原书思考题与主动回忆自测

:::recall 原书思考题 1：红细胞沉降率为什么可以保持相对稳定？
提示：从负电荷排斥、S/V 阻力及回流托力三点作答。
---
**解析与推理链**：正常红细胞膜唾液酸带负电荷（较高 ζ 电位）产生静电排斥，阻止贴合叠连；双凹圆盘形态使其总外表面积/容积比大，与血浆摩擦阻力强；且细胞下沉挤压周围血浆形成向上托流。三力拮抗重力，共同维持血液悬浮稳定。
:::

:::recall 原书思考题 2：影响血沉的因素有哪些？如何影响？
提示：分血浆（主导）、红细胞与理化操作三层总结方向。
---
**解析与推理链**：① **血浆**：纤维蛋白原、γ-球蛋白、胆固醇增多促叠连，血沉**加快**；白蛋白、卵磷脂增多则**减慢**。② **红细胞**：红细胞比容降低（贫血）时阻力小，血沉**加快**；增多或呈球形/镰状难叠连则**减慢**。③ **理化与操作**：升温（高于 `22℃`）及管身倾斜致读数**加快/虚高**；超时（逾 `2` 小时）、溶血或偏离 `4:1` 均会扭曲真实值。
:::

:::recall 原书思考题 3：红细胞沉降率的正常值是多少？检测血沉在临床上有何意义？
提示：先注明原书未列正文数字，再补临床参考区间、性别差异与“动态随访”定位。
---
**解析与推理链**：原书 P.51 未印出具体正常值。人类魏氏法临床常用参考区间为**成年男性 `0～15 mm/h`，成年女性 `0～20 mm/h`**（女性因红细胞比容略低及生理周期、妊娠期纤维蛋白原变化常略高于男性；家兔正常血沉则远低于人类）。临床意义在于辅助评估活动性肺结核、风湿热、急慢性炎症、组织坏死及多发性骨髓瘤等疾病活动度与疗效——连续复查血沉下降常提示病情好转。但血沉**缺乏病因特异性**，须结合病史与其它检查综合判读，不可凭单次轻度升高独立确诊。
:::

:::recall 延伸自测 4：为何抽血 2ml 却只向 0.4ml 抗凝剂中准确注入 1.6ml？
提示：结合针头死腔、气泡排空与 `4:1` 定量精度思考。
---
**解析与推理链**：`8` 号针头与注射器前端乳头存在不可忽略的死腔容积，且静脉抽血尾段易混入微小气泡。若仅勉强抽满 `1.6ml`，排尽气泡后再推注，实际入瓶血量往往偏少，打破血液与抗凝剂 `4:1` 的标准容积比，既改变稀释倍数又影响血浆黏度与读数可比性；预抽 `2ml` 留足余量，才能保证精准推注 `1.6ml` 并平稳混匀。
:::

## 注释

[^1]: **红细胞沉降率**：抗凝血垂直静置 `1` 小时末红细胞下沉距离（`mm/h`）。[主站词卡](../../index.html#term-esr) · P.50–51。
[^2]: **红细胞悬浮稳定性**：红细胞抗重力、保持悬浮而不易下沉的特性。[主站词卡](../../index.html#glossary-section) · P.50–51。
[^3]: **ζ电位**：红细胞膜表面负电荷在滑动面建立的排斥电位。[主站词卡](../../index.html#glossary-section)。
[^4]: **红细胞叠连**：血浆大分子促细胞凹面贴合成“缗钱状”的可逆物理过程。[主站词卡](../../index.html#glossary-section) · P.51。
[^5]: **红细胞凝集**：抗原抗体特异结合导致的不可逆免疫交联成簇。[主站词卡](../../index.html#term-agglutination) · P.51。
[^6]: **红细胞比容**：全血中红细胞所占容积百分比，影响沉降阻力。[主站词卡](../../index.html#term-hematocrit)。
[^7]: **凝血时间**：离体血液自接触异物至凝固所需时间。[主站词卡](../../index.html#term-clotting-time)。
[^8]: **纤维蛋白**：凝血终末形成的不溶性丝状蛋白网。[主站词卡](../../index.html#term-fibrin)。
[^9]: **红细胞渗透脆性**：红细胞在低渗液中抵抗胀破的能力。[主站词卡](../../index.html#term-osmotic-fragility) · P.50。
[^10]: **肝素**：增强抗凝血酶活性的常用多糖抗凝剂。[主站词卡](../../index.html#term-heparin)。
[^11]: **溶血**：红细胞破裂、血红蛋白逸入血浆的现象。[主站词卡](../../index.html#term-hemolysis) · P.50–51。

## 参考来源

- 刘少金、胡祁生 主编：《生理学实验指导》，武汉大学出版社，2001 年 9 月第 1 版：第五章 实验十《红细胞沉降率试验》（P.50–51，撰稿：刘少金）；关联实验九（P.50）与实验十一（P.51）。
- 补充参考：成年人魏氏参考值（男 `0～15 mm/h`、女 `0～20 mm/h`）、Boycott 对流与斯托克斯公式属通用教材背景，非原书正文印载。
- **待核对原书项**：P.51 魏氏法英文印作 `Westergreen`（通用拼写为 `Westergren`）；注意事项 4 印为“红血柱”（指红细胞柱），均据扫描原图保留。
