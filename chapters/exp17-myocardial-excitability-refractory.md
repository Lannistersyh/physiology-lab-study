---
slug: exp17-myocardial-excitability-refractory
exp_no: 17
title: 蟾蜍心肌兴奋性与不应性的测定
system: circulation
book_ref: 原书第六章 · 实验十七 · P.61–62
animal: 蟾蜍或青蛙（两栖类）
anesthesia: 经枕骨大孔双毁髓（按蛙心灌流法制备离体心脏，无需全身麻醉药）
key_reagents: 任氏液（20℃左右灌流；配方见表 2-2、2-3，P.22–23）
instruments: D-951 微机化实验教学系统、刺激器 2 台（刺激器甲与乙）、蛙类手术器械、针形电极 2 对、蛙心夹（焊有细导线）、蛙心插管、滴管、100 Ω 电阻、铁支架、细导线
difficulty: 3
duration: 约 2 学时
summary: 通过剪除蟾蜍静脉窦消除自律起搏，以刺激器甲按 60 次/分人工起搏心室，再借串联 100 Ω 电阻的刺激器乙施加可控延时试验脉冲，测定心室肌舒张阈电流强度与有效不应期，验证心肌兴奋性周期性变化与不发生强直收缩的规律。
updated: 2026-12-22
---

## 实验核心导读

本实验聚焦心肌电生理的核心规律：心肌细胞每产生一次兴奋，其兴奋性便按严格时序发生周期性波动。操作上需先制备灌流良好的离体蟾蜍心脏，剪除静脉窦以排除自发节律干扰，再采用“双刺激器同步触发”策略——刺激器甲在心室底部施加 `60 次/分` 的规则人工起搏，刺激器乙在心室中部投放可控延时的试验脉冲。通过串联 `100 Ω` 电阻换算电流求取**舒张阈**，并在最大刺激下缓缩间隔捕捉**有效不应期**，直观验证心肌抗强直保护机制。

![实验十七 · 双脉冲刻度转盘与黄铜接触开关微距（教学氛围插画）](assets/hero.jpg "实验十七 · 双脉冲刻度转盘与黄铜接触开关微距（教学氛围插画），非写实解剖图")

## 引言：从早搏探测到临床心脏电生理

1876 年，马雷首次在蛙心实验揭示心肌“不应期”：收缩期对额外刺激不响应，舒张后期才恢复。今日临床**程控电刺激（PES）**仍沿用 `S₁` 起搏 + 提前 `S₂` 早搏思路，用以测定心房/心室有效不应期、评估折返性心律失常与抗心律失常药效。本实验（原书 P.61–62，刘少金）利用 `20℃` ==任氏液==[^1]灌流离体蟾蜍心，将早搏试探推进为可量化的阈值电流与时间窗测定。

## 一、核心生理学原理

### 1. 心肌兴奋性的周期性变化与闪光灯类比

心室肌动作电位具有漫长 `2` 期平台期（`Ca²⁺` 内流与 `K⁺` 外流抗衡），复极缓慢。兴奋性随膜电位与快 `Na⁺` 通道复活状态分三阶段：① **有效不应期（ERP）**：`0` 期至复极约 `-60 mV`，绝大多数快 `Na⁺` 通道失活，任何强度刺激均不能引发可扩布动作电位；② **相对不应期（RRP）**：`-60 mV` 至 `-80 mV`，部分通道复活，需强于阈值刺激方可兴奋且上升较慢；③ **超常期（SNP）与舒张期**：`-80 mV` 至 `-90 mV` 兴奋性略高于正常，随后稳于舒张基线。

> **物理类比**：把心室肌想成**老式相机闪光灯**。击发（`0` 期除极）后电容电量骤空进入强制锁定，按再重也不亮（**有效不应期**）；充至七八成时强按可挤出偏弱补闪（**相对不应期**）；彻底充满指示灯亮后轻按即发（**舒张末期**，最小触发力即舒张阈）。

**回到标准离子通道机制**：心肌“强制锁定”源于电压与时间依赖性的**快 `Na⁺` 通道失活**。漫长 `2` 期平台期将膜电位拖留在 `-60 mV` 以上，只有复极拉回 `-60 mV` 以下通道才陆续复位；因不应期覆盖整个收缩期与舒张早期，心肌绝不发生机械强直。

### 2. 剪除静脉窦与双脉冲 S₁–S₂ 设计

完整蛙心中静脉窦是==正常起搏点==[^2]，==自动节律性==[^3]最高。剪除静脉窦并用==斯氏蛙心套管==[^4]持续灌流约 `20℃` 任氏液后，由刺激器甲在心室底施加 `60 次/分`（周期 `1000 ms`、波宽 `0.2 ms`）人工起搏（`S₁`），建立稳定基准；同时由甲触发刺激器乙（`S₂`，波宽 `0.2 ms`）投向心室中。因==有效不应期==[^5]覆盖整个收缩期，心肌不发生骨骼肌式的==强直收缩==[^6]：

- **测舒张阈（求==阈刺激==[^7]）**：`S₂` 置心舒末期，渐增至刚引出额外兴奋（更强为==阈上刺激==[^8]）。乙单线串接 `100 Ω` 电阻，测压 `U` 后按 `I = U / 100` 换算实际电流，消除接触阻抗漂移误差。
- **测有效不应期（==最大刺激==[^9]扫查）**：`S₂` 调至最大，自舒张期缓缩 `S₁–S₂` 间隔。落在舒张/相对不应期可诱发==期前收缩==[^10]（窦性心脏中常伴==代偿间歇==[^11]）；缩至仅留孤立==刺激伪迹==[^12]的临界间隔即有效不应期。

<figure class="svg-figure">
  <div class="svg-stage">
    <svg viewBox="0 0 680 240" width="680" height="240" role="img" aria-label="测定蟾蜍心肌兴奋性与不应性的双脉冲刺激及 100 欧姆测流装置连接示意">
      <rect x="0" y="0" width="680" height="240" rx="12" fill="var(--surface-2)"/>
      <defs>
        <marker id="exp17ArrBlue" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
          <path d="M0,1 L6,3.5 L0,6 Z" fill="var(--blue)"/>
        </marker>
        <marker id="exp17ArrAmber" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
          <path d="M0,1 L6,3.5 L0,6 Z" fill="var(--amber)"/>
        </marker>
        <marker id="exp17ArrRed" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
          <path d="M0,1 L6,3.5 L0,6 Z" fill="var(--red)"/>
        </marker>
      </defs>
      <!-- Stimulator A -->
      <rect x="24" y="22" width="144" height="74" rx="8" fill="none" stroke="var(--blue)" stroke-width="1.8"/>
      <text x="96" y="40" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--blue)">刺激器甲 (S₁ 起搏)</text>
      <text x="96" y="54" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">60 次/分 · 波宽 0.2 ms</text>
      <circle cx="34" cy="74" r="3" fill="var(--amber)"/>
      <text x="41" y="77" text-anchor="start" font-size="9.2" fill="var(--text)">触发输入</text>
      <circle cx="96" cy="96" r="3" fill="var(--amber)"/>
      <text x="96" y="88" text-anchor="middle" font-size="8.8" fill="var(--text-muted)">触发输出</text>
      <circle cx="168" cy="68" r="3" fill="var(--blue)"/>
      <circle cx="168" cy="82" r="3" fill="var(--blue)"/>
      <text x="160" y="72" text-anchor="end" font-size="9" fill="var(--text)">刺激</text>
      <text x="160" y="84" text-anchor="end" font-size="9" fill="var(--text)">输出</text>
      <!-- Trigger link A -> B -->
      <line x1="96" y1="99" x2="96" y2="128" stroke="var(--amber)" stroke-width="1.8" marker-end="url(#exp17ArrAmber)"/>
      <text x="103" y="117" text-anchor="start" font-size="9.5" font-weight="600" fill="var(--amber)">触发联动</text>
      <!-- Stimulator B -->
      <rect x="24" y="131" width="144" height="72" rx="8" fill="none" stroke="var(--red)" stroke-width="1.8"/>
      <text x="96" y="149" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--red)">刺激器乙 (S₂ 试验)</text>
      <text x="96" y="163" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">延时可调 · 波宽 0.2 ms</text>
      <circle cx="96" cy="131" r="3" fill="var(--amber)"/>
      <text x="96" y="177" text-anchor="middle" font-size="9" fill="var(--text-muted)">触发输入接甲输出</text>
      <circle cx="168" cy="176" r="3" fill="var(--red)"/>
      <circle cx="168" cy="192" r="3" fill="var(--red)"/>
      <text x="160" y="187" text-anchor="end" font-size="9" fill="var(--text)">输出</text>
      <!-- S1 leads to base of ventricle -->
      <path d="M171,68 L266,68 L266,101 L299,101" fill="none" stroke="var(--blue)" stroke-width="1.6"/>
      <path d="M171,82 L254,82 L254,112 L299,112" fill="none" stroke="var(--blue)" stroke-width="1.6"/>
      <text x="220" y="61" text-anchor="middle" font-size="9.5" fill="var(--blue)" font-weight="600">针形电极（心室底）</text>
      <!-- S2 leads to mid-ventricle with 100 ohm resistor -->
      <path d="M171,176 L266,176 L266,133 L299,133" fill="none" stroke="var(--red)" stroke-width="1.6"/>
      <line x1="171" y1="192" x2="196" y2="192" stroke="var(--red)" stroke-width="1.6"/>
      <rect x="196" y="184" width="46" height="16" rx="3" fill="var(--surface-2)" stroke="var(--red)" stroke-width="1.6"/>
      <text x="219" y="195.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--red)">100 Ω</text>
      <path d="M242,192 L280,192 L280,145 L299,145" fill="none" stroke="var(--red)" stroke-width="1.6"/>
      <text x="219" y="170" text-anchor="middle" font-size="8.8" fill="var(--text-muted)">串接测流电阻</text>
      <text x="282" y="128" text-anchor="end" font-size="8.8" fill="var(--red)" font-weight="600">心室中</text>
      <!-- Iron stand -->
      <line x1="396" y1="32" x2="396" y2="196" stroke="var(--text-muted)" stroke-width="3"/>
      <line x1="376" y1="196" x2="416" y2="196" stroke="var(--text-muted)" stroke-width="3.5" stroke-linecap="round"/>
      <line x1="342" y1="60" x2="396" y2="60" stroke="var(--text-muted)" stroke-width="2.4"/>
      <text x="403" y="128" text-anchor="start" font-size="9.2" fill="var(--text-muted)">铁支架</text>
      <!-- Straub cannula & Frog heart -->
      <rect x="322" y="34" width="20" height="56" rx="4" fill="var(--blue)" fill-opacity="0.18" stroke="var(--blue)" stroke-width="1.4"/>
      <text x="332" y="25" text-anchor="middle" font-size="9.6" fill="var(--text)">蛙心插管（任氏液）</text>
      <ellipse cx="332" cy="126" rx="34" ry="37" fill="var(--red)" fill-opacity="0.2" stroke="var(--red)" stroke-width="1.8"/>
      <text x="332" y="125" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">蛙心室</text>
      <text x="332" y="139" text-anchor="middle" font-size="8.6" fill="var(--text-muted)">已剪静脉窦</text>
      <!-- Needle tips -->
      <circle cx="300" cy="101" r="2.4" fill="var(--blue)"/>
      <circle cx="300" cy="112" r="2.4" fill="var(--blue)"/>
      <circle cx="300" cy="133" r="2.4" fill="var(--red)"/>
      <circle cx="300" cy="145" r="2.4" fill="var(--red)"/>
      <!-- Recording electrodes: cannula wire & heart clamp -->
      <path d="M332,54 L332,46 L456,46 L456,164 L494,164" fill="none" stroke="var(--green)" stroke-width="1.7"/>
      <circle cx="332" cy="54" r="2.4" fill="var(--green)"/>
      <text x="434" y="39" text-anchor="middle" font-size="9.2" fill="var(--green)" font-weight="600">插管液内细导线</text>
      <polygon points="326,163 338,163 332,174" fill="var(--text-muted)" stroke="var(--text)" stroke-width="1"/>
      <path d="M332,174 L332,184 L494,184" fill="none" stroke="var(--green)" stroke-width="1.7"/>
      <text x="436" y="179" text-anchor="middle" font-size="9" fill="var(--green)" font-weight="600">焊线蛙心夹(心尖)</text>
      <!-- D-951 Monitor & Host -->
      <rect x="506" y="26" width="144" height="84" rx="7" fill="none" stroke="var(--text-muted)" stroke-width="1.8"/>
      <rect x="515" y="35" width="126" height="66" rx="4" fill="var(--blue)" fill-opacity="0.06" stroke="var(--text-muted)" stroke-width="1"/>
      <path d="M518,76 L532,76 L535,54 L538,85 L542,76 L556,76 L562,62 L572,76 L594,76 L597,59 L600,82 L603,76 L615,76 L620,66 L628,76 L638,76" fill="none" stroke="var(--green)" stroke-width="1.6"/>
      <text x="578" y="123" text-anchor="middle" font-size="9.3" fill="var(--text-muted)">第 1 通道：蛙心电活动</text>
      <rect x="494" y="138" width="162" height="64" rx="7" fill="none" stroke="var(--text-muted)" stroke-width="1.8"/>
      <text x="575" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">D-951 微机教学系统</text>
      <circle cx="494" cy="164" r="3" fill="var(--green)"/>
      <circle cx="494" cy="184" r="3" fill="var(--green)"/>
      <text x="502" y="177" text-anchor="start" font-size="9.2" fill="var(--text)">信号输入</text>
      <circle cx="640" cy="202" r="3" fill="var(--amber)"/>
      <text x="646" y="191" text-anchor="end" font-size="9" fill="var(--text)">刺激输出</text>
      <!-- Ground symbol -->
      <line x1="472" y1="184" x2="472" y2="200" stroke="var(--text-muted)" stroke-width="1.2" stroke-dasharray="2,2"/>
      <line x1="464" y1="200" x2="480" y2="200" stroke="var(--text-muted)" stroke-width="1.6"/>
      <line x1="467" y1="204" x2="477" y2="204" stroke="var(--text-muted)" stroke-width="1.4"/>
      <line x1="470" y1="208" x2="474" y2="208" stroke="var(--text-muted)" stroke-width="1.2"/>
      <text x="456" y="206" text-anchor="end" font-size="8.6" fill="var(--text-muted)">接地</text>
      <!-- Bottom sync trigger return line -->
      <path d="M640,205 L640,224 L12,224 L12,74 L31,74" fill="none" stroke="var(--amber)" stroke-width="1.4" stroke-dasharray="4,3" marker-end="url(#exp17ArrAmber)"/>
      <rect x="234" y="216" width="212" height="15" rx="3" fill="var(--surface-2)"/>
      <text x="340" y="227" text-anchor="middle" font-size="8.8" fill="var(--amber)">同步触发回线（D-951 刺激输出 → 甲触发输入）</text>
    </svg>
  </div>
  <figcaption>图 17-1：蟾蜍心肌兴奋性与不应性测定装置连接示意（据原书 P.61 图 6-3 重绘并补标节点功能；实际接线与电阻两端测压探头以实验室仪器为准）。</figcaption>
</figure>

<figure class="svg-figure">
  <div class="svg-stage">
    <svg viewBox="0 0 680 240" width="680" height="240" role="img" aria-label="心室肌动作电位分期与双脉冲 S1-S2 延时扫查有效不应期示意图">
      <rect x="0" y="0" width="680" height="240" rx="12" fill="var(--surface-2)"/>
      <defs>
        <marker id="exp17ArrowL" markerWidth="6" markerHeight="6" refX="1" refY="3" orient="auto">
          <path d="M6,0.5 L0,3 L6,5.5 Z" fill="var(--red)"/>
        </marker>
        <marker id="exp17ArrowR" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">
          <path d="M0,0.5 L6,3 L0,5.5 Z" fill="var(--red)"/>
        </marker>
        <marker id="exp17ArrowScan" markerWidth="6" markerHeight="6" refX="1" refY="3" orient="auto">
          <path d="M6,0.5 L0,3 L6,5.5 Z" fill="var(--amber)"/>
        </marker>
      </defs>
      <!-- Phase bands -->
      <rect x="82" y="22" width="194" height="114" fill="var(--red)" fill-opacity="0.11"/>
      <rect x="276" y="22" width="68" height="114" fill="var(--amber)" fill-opacity="0.13"/>
      <rect x="344" y="22" width="52" height="114" fill="var(--green)" fill-opacity="0.11"/>
      <rect x="396" y="22" width="166" height="114" fill="var(--blue)" fill-opacity="0.06"/>
      <line x1="276" y1="22" x2="276" y2="198" stroke="var(--red)" stroke-width="1.2" stroke-dasharray="3,3"/>
      <line x1="344" y1="22" x2="344" y2="136" stroke="var(--amber)" stroke-width="1" stroke-dasharray="2,3"/>
      <line x1="396" y1="22" x2="396" y2="136" stroke="var(--green)" stroke-width="1" stroke-dasharray="2,3"/>
      <!-- Band headings -->
      <text x="179" y="36" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--red)">有效不应期 (ERP)</text>
      <text x="179" y="49" text-anchor="middle" font-size="8.6" fill="var(--text-muted)">Na⁺ 通道失活 · 最大刺激无反应</text>
      <text x="310" y="36" text-anchor="middle" font-size="9.6" font-weight="700" fill="var(--amber)">相对</text>
      <text x="310" y="48" text-anchor="middle" font-size="9.4" font-weight="700" fill="var(--amber)">不应期</text>
      <text x="370" y="38" text-anchor="middle" font-size="9.4" font-weight="700" fill="var(--green)">超常期</text>
      <text x="479" y="36" text-anchor="middle" font-size="10" font-weight="700" fill="var(--blue)">正常静息舒张期</text>
      <text x="479" y="49" text-anchor="middle" font-size="8.6" fill="var(--text-muted)">兴奋性基线（测舒张阈）</text>
      <!-- Axes -->
      <line x1="58" y1="22" x2="58" y2="136" stroke="var(--text-muted)" stroke-width="1.2"/>
      <line x1="58" y1="84" x2="642" y2="84" stroke="var(--text-muted)" stroke-width="0.9" stroke-dasharray="3,3"/>
      <text x="52" y="87" text-anchor="end" font-size="8.8" fill="var(--text-muted)">0</text>
      <text x="52" y="129" text-anchor="end" font-size="8.8" fill="var(--text-muted)">静息</text>
      <text x="30" y="76" text-anchor="middle" font-size="9.2" fill="var(--text)" transform="rotate(-90 30 76)">心室肌膜电位(示意)</text>
      <!-- Action potential trace -->
      <path d="M58,126 L82,126 L89,64 Q102,58 134,68 Q186,74 234,82 Q262,96 276,108 Q304,124 344,126 L360,129 L396,126 L562,126 L569,64 Q584,58 614,68 L642,72" fill="none" stroke="var(--blue)" stroke-width="2.4" stroke-linejoin="round"/>
      <!-- ERP span arrow -->
      <line x1="86" y1="146" x2="272" y2="146" stroke="var(--red)" stroke-width="1.6" marker-start="url(#exp17ArrowL)" marker-end="url(#exp17ArrowR)"/>
      <rect x="142" y="139" width="76" height="13" rx="3" fill="var(--surface-2)"/>
      <text x="180" y="149" text-anchor="middle" font-size="8.8" font-weight="700" fill="var(--red)">临界 ERP 间隔</text>
      <!-- Stimulus track -->
      <line x1="58" y1="198" x2="646" y2="198" stroke="var(--text-muted)" stroke-width="1.3"/>
      <text x="48" y="201" text-anchor="end" font-size="8.8" fill="var(--text-muted)">刺激</text>
      <!-- S1 pacing spikes -->
      <line x1="82" y1="198" x2="82" y2="169" stroke="var(--blue)" stroke-width="2.8"/>
      <text x="82" y="164" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--blue)">S₁ 起搏</text>
      <line x1="562" y1="198" x2="562" y2="169" stroke="var(--blue)" stroke-width="2.8"/>
      <text x="562" y="164" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--blue)">下一 S₁</text>
      <!-- S2 probe inside ERP (max, no response) -->
      <line x1="234" y1="198" x2="234" y2="167" stroke="var(--red)" stroke-width="2.5"/>
      <text x="234" y="162" text-anchor="middle" font-size="9" font-weight="700" fill="var(--red)">× 无反应</text>
      <!-- S2 probe inside RRP (max, extra beat) -->
      <line x1="312" y1="198" x2="312" y2="167" stroke="var(--amber)" stroke-width="2.5"/>
      <text x="312" y="162" text-anchor="middle" font-size="9" font-weight="700" fill="var(--amber)">✓ 额外兴奋</text>
      <!-- S2 probe in late diastole (diastolic threshold) -->
      <line x1="482" y1="198" x2="482" y2="180" stroke="var(--green)" stroke-width="2.6"/>
      <text x="482" y="174" text-anchor="middle" font-size="9" font-weight="700" fill="var(--green)">✓ 舒张阈</text>
      <!-- Timeline ticks & scan arrow -->
      <text x="82" y="213" text-anchor="middle" font-size="9" fill="var(--text-muted)">0 ms</text>
      <text x="562" y="213" text-anchor="middle" font-size="9" fill="var(--text-muted)">1000 ms (60 次/分)</text>
      <line x1="252" y1="223" x2="466" y2="223" stroke="var(--amber)" stroke-width="1.4" marker-start="url(#exp17ArrowScan)"/>
      <rect x="282" y="216" width="160" height="14" rx="3" fill="var(--surface-2)"/>
      <text x="362" y="226.5" text-anchor="middle" font-size="8.8" fill="var(--amber)" font-weight="600">测 ERP：最大 S₂ 缓慢缩短延时</text>
    </svg>
  </div>
  <figcaption>图 17-2：心室肌动作电位、兴奋性分期与 S₁–S₂ 双脉冲探测示意图（教学示意曲线，两栖类心肌在 20℃ 下实际复极与 ERP 时程以原书方法实测为准）。</figcaption>
</figure>

## 二、实验前准备：器材、溶液与刺激参数

对照原书 P.61–62 正文及图 6-3 清点物品并预先测试设备联动。凡正文清单未单列但图 6-3 与步骤中实际使用的附件，已在备注中如实标明：

| 类别 | 原书器材 / 试剂 | 用途与来源核对 |
| --- | --- | --- |
| 实验对象 | 健康蟾蜍或青蛙 1 只 | 双毁髓后制备离体蛙心标本 |
| 记录系统 | `D-951` 微机化实验教学系统 | 第 1 通道采集蛙心电活动；`刺激输出` 供同步触发参考 |
| 刺激设备 | 刺激器 2 台（刺激器甲、乙） | 甲作人工起搏，乙接收甲触发输出作延时试验刺激 |
| 电极与连线 | 针形电极 2 对、蛙心夹（焊细导线）、细导线 | 底部/中部双脉冲刺激；心尖夹与插管液内导线记录心电 |
| 测流与支架 | `100 Ω` 电阻、铁支架 | 正文器材栏漏列，据图 6-3 与步骤三补齐（待核对原书） |
| 手术与灌流 | 蛙类手术器械、蛙心插管、滴管 | 剪除静脉窦、完成斯氏插管与持续灌流 |
| 生理溶液 | 任氏液（约 `20℃`） | 维持离体心脏离子稳态（配方见表 2-2/2-3，P.22–23） |

**任氏液要点核对（原书表 2-2、2-3，P.22–23）**：每 `1000 ml` 含 `NaCl 6.5 g`、`KCl 0.14 g`、`CaCl₂ 0.12 g`、`NaHCO₃ 0.2 g`、`NaH₂PO₄ 0.01 g`（可临用加葡萄糖 `2.0 g`）。配制时须先将其他盐类充分稀释，再搅拌逐滴加入 `CaCl₂`，以防产生难溶钙盐沉淀影响心肌兴奋与收缩活性。

**双刺激器预设参数核对表（原书 P.61–62）**：

| 参数项 | 刺激器甲（人工起搏 `S₁`） | 刺激器乙（试验刺激 `S₂`） |
| --- | --- | --- |
| 电极位置 | 蛙心室底部（1 对针形电极） | 蛙心室中部（1 对针形电极） |
| 触发关系 | 独立运行或由 `D-951` 刺激输出触发 | 严格由刺激器甲“触发输出”触发 |
| 刺激频率 | `60 次/分`（周期 `1000 ms`） | 跟随甲，每周期按设定延时发放 |
| 脉冲波宽 | 固定 `0.2 ms` | 固定 `0.2 ms` |
| 输出强度 | 以心室搏动与甲输出 `1:1` 同步为度 | 测舒张阈由小增大；测 ERP 调至最大 |
| 附加元件 | 无 | 其中一根输出导线串联 `100 Ω` 电阻 |

## 三、手术与操作全流程拆解

- [ ] **双毁髓与开胸**：捣毁脑脊髓，开胸剪心包暴露心脏。
- [ ] **插管与灌流**：插入斯氏蛙心套管（原书 P.61 印“将蛙插好”，疑漏“心”字，待核对原书），以 `20℃` 任氏液灌流。
- [ ] **心电电极**：焊线蛙心夹轻夹心尖，另线浸套管液，接 `D-951` 第 `1` 通道确认波形平稳。
- [ ] **剪除静脉窦**：背面剪除静脉窦，解除最高自律起搏。
- [ ] **接地联动**：确保主机与两刺激器接地；甲“触发输出”→乙“触发输入”（可选主机触发甲）。
- [ ] **双针极与电阻**：甲接心室底针极；乙接心室中针极并在单根导线串联 `100 Ω` 电阻。
- [ ] **测舒张阈**：甲以 `60 次/分`、`0.2 ms` 起搏达 `1:1` 同步；乙延时落心舒末期，渐增至刚诱发兴奋，测压 `U` 算 `I = U / 100`。
- [ ] **测有效不应期**：乙调最大输出，缓慢缩短 `S₁–S₂` 间隔，记录额外电波刚消失的临界间隔。

> [!SAFETY] 安全与避坑红线
> 1. 彻底双毁髓，避蟾蜍耳毒腺；2. 轻夹心尖防漏液，两对针极防互触或液滴短路；3. 良好接地防 `50 Hz` 干扰，最大输出不宜久停以免电损伤。

## 四、观察项目与预期曲线解读

1. **剪除静脉窦**：节律骤停或极缓，腾出人工起搏窗口。
2. **启动甲起搏（`60 次/分`）**：每 `S₁` 伪迹恒随一次规整心室电波（`1000 ms` 周期）。
3. **测舒张阈**：心舒末期快 `Na⁺` 通道完全复活，达阈即生提前电波；`I = U / 100`（例：`0.15 V → 1.5 mA`）。
4. **测有效不应期**：最大 `S₂` 随间隔缩短跨越临界值后额外波突然消失，仅留孤立伪迹（`20℃` 低温下不应期长于 `37℃` 哺乳类）。

| 探测时相 | `S₂` 刺激条件 | 预期第 1 通道曲线表现 | 通道与兴奋性机制 |
| --- | --- | --- | --- |
| 心舒末期 | 由小到大渐增至舒张阈 | 仅伪迹 → 突然诱发完整提前心室电波 | `Na⁺` 通道完全复活，兴奋性处于正常基线 |
| 相对不应期 | 最大输出刺激 | `S₂` 伪迹后出现额外电波（幅值或略小） | 部分 `Na⁺` 通道复活，须强于阈值的刺激方可激发 |
| 有效不应期 | 最大输出刺激 | 仅见孤立 `S₂` 伪迹，**无额外电波** | `Na⁺` 通道处于失活态，不可产生扩布性兴奋 |

> [!EXPECTED] 预期达标记录特征
> 屏幕上呈现稳定均匀的 `60 次/分` 基线节律（间隔 `1000 ms`）；心舒末期可在较低电流强度处重复诱发期前兴奋；随 `S₁–S₂` 间隔缓缓缩短，额外心室电波在一个清晰、可重复的临界间隔处突然“全或无”消失，且重返较长间隔后仍能再次诱发，证明标本活性良好未受损。

## 五、常见实验失败现象与排错对照

| 异常现象 | 常见原因 | 现场补救与预防 |
| --- | --- | --- |
| 记录基线叠加明显正弦波杂波 | 仪器接地不良或环境电源干扰 | 核查主机与两台刺激器共地牢固，远离电源变压器 |
| 刺激器甲无法使心室 `1:1` 同步 | 刺激强度偏低、静脉窦未剪净或接触不良 | 复查静脉窦切口；略增甲输出至刚同步；调整针极位置 |
| 心舒末期调大乙输出仍无额外反应 | `S₂` 未触发联动、导线断路或串联电阻松脱 | 查甲“触发输出”→乙“触发输入”；核查 `100 Ω` 支路导通 |
| 测得 ERP 异常波动或跳过临界点 | 调节刺激器乙延时过快、标本疲劳或温度漂移 | 慢旋延时，每档等数个稳定搏动再判读；保持 `20℃` 灌流 |
| `100 Ω` 电阻两端压降恒为零或跳变 | 测压表量程不当、夹具虚接或电极间短路 | 检查探头跨接在电阻两端、针极未互触、量程匹配毫伏级 |
| 心室电波突然大幅衰减或消失 | 蛙心夹撕裂心尖、灌流液耗尽或过强刺激损伤 | 补注新鲜任氏液维持液面；检查夹口渗漏并降低强刺激停留时间 |
| 屏幕上难以区分 `S₂` 伪迹与额外电波 | 电极距记录线过近或增益过高削顶 | 适当拉开底部/中部刺激针极间距，微调第 1 通道灵敏度与滤波 |

## 六、原书思考题与主动回忆自测

> 说明：原书第六章 P.61 顶部排印的两道思考题（署“董峰”）位于实验十七标题之前，按版面归属系上一实验（实验十六）之思考题；实验十七正文（P.61–62，署“刘少金”）末尾未另设思考题。下面结合本实验核心目标与邻篇经典考点编制 4 道主动回忆自测题（其中第 2 题明确标注并回应 P.61 顶部邻篇思考题）：

:::recall 自测 1：为什么在测定心肌兴奋性与不应性前，必须先剪去蛙心的静脉窦并用刺激器甲进行 60 次/分人工起搏？
提示：从“起搏点节律稳定性”和“试验脉冲落点可控性”两方面思考。
---
**解析与推理链**：完整蛙心中静脉窦具有最高的自动节律性，是正常起搏点；若予以保留，自发心率容易随温度、机械牵拉和灌流波动而改变，并与人工起搏相互竞争，使刺激器乙的延时脉冲难以稳定命中同一心动时相。剪去静脉窦后，以刺激器甲在心室底部施加 `60 次/分`（周期 `1000 ms`）的恒定人工起搏，才能建立可重复的 `S₁` 时间基准，准确对比舒张末期与不应期各点。
:::

:::recall 自测 2（回应 P.61 顶部邻篇实验十六思考题，原署：董峰）：期前收缩后一定会出现代偿间歇吗？心肌有效不应期长有何生理意义？
提示：区分“期前兴奋能否逆传重设起搏点”以及“电兴奋时程与机械收缩期重叠”两条逻辑链。
---
**解析与推理链**：**不一定**。在完整心脏中，只有当紧随期前收缩而来的正常窦性冲动恰巧落入该次早搏的有效不应期内时，心室无法再次响应，才须等待再下一拍窦性冲动到来而形成完全性代偿间歇；若早搏出现得极早并逆传侵入起搏点将其节律重设，或心率极其缓慢导致早搏不应期在下一次窦性冲动到达前已结束（插入性期前收缩），则不会出现典型完全代偿间歇。**心肌有效不应期长的核心生理意义**在于其持续时间几乎覆盖整个心室收缩期乃至舒张早期，使心肌在完成收缩与初步舒张前无法对后续冲动再次兴奋，从而绝不会发生强直收缩，保障心脏“收缩射血—舒张充盈”交替进行的泵血节律。
:::

:::recall 自测 3：测定舒张阈时，为何要在刺激器乙的一根输出导线上串接 100 Ω 电阻，通过测压换算电流而不是直接读取刺激器旋钮电压？
提示：思考电极-组织界面的接触阻抗是否为恒定常数。
---
**解析与推理链**：针形电极与心肌组织接触面积、极化状态以及心室表面任氏液浸润程度都会引起负载阻抗变化，因此刺激器输出端标注的电压旋钮读数并不能忠实反映实际流入心肌细胞的电流密度。在单根输出线上串联已知的 `100 Ω` 电阻后，依据串联电路电流处处相等与欧姆定律 `I = U / 100`，直接测量电阻两端压降 `U` 即可获得真实流经标本的刺激电流强度（舒张阈）。
:::

:::recall 自测 4：测定有效不应期时，为何须将刺激器乙输出强度调至最大，并强调调节延时的动作“不可过快”？
提示：分别联系“相对不应期的定义边界”与“心动周期逐点扫查精度”。
---
**解析与推理链**：心肌在相对不应期内并非完全失活，只是兴奋阈值显著抬高，若仅用接近舒张阈的弱刺激扫描，脉冲刚进入相对不应期就会失去反应，从而把“相对不应期”误判为“有效不应期”，导致测值虚假偏长。因此必须调至最大输出刺激，确保只有快 `Na⁺` 通道仍处于失活状态的有效不应期内才出现无反应。同时，缓慢调节延时既可避免一次跨越过宽的时间窗而漏掉临界点，也能让每次改动后心脏在稳态下接受多次验证，保证测得的临界 `S₁–S₂` 间隔准确可靠。
:::

## 注释

[^1]: **任氏液**：两栖类等渗缓冲生理盐溶液（含 NaCl 6.5g、KCl 0.14g、CaCl₂ 0.12g、NaHCO₃ 0.2g、NaH₂PO₄ 0.01g，水至 1000ml，可临用加葡萄糖 2.0g），用于离体蛙心约 20℃ 灌流保湿。[主站词卡](../../index.html#term-ringer-solution) · P.22–23。
[^2]: **正常起搏点**：心脏中自律性最高的部位；两栖类为静脉窦（哺乳类为窦房结），本实验将其剪除以建立人工起搏基准。[主站词卡](../../index.html#term-pacemaker) · P.57–59。
[^3]: **自动节律性**：心肌自律细胞在无外来刺激下自动、按一定节律产生兴奋的特性，源自 4 期自动去极化。[主站词卡](../../index.html#term-automaticity) · P.57, P.90–91。
[^4]: **斯氏蛙心套管**：离体两栖类心脏灌流专用玻璃套管，经主动脉弓插入心室，依靠任氏液内灌注维持心肌活性。[主站词卡](../../index.html#term-straub-cannula) · P.62–65。
[^5]: **有效不应期**：从动作电位 0 期除极至复极约 -60 mV 期间，任何强度刺激均不能引发扩布性动作电位的时间窗。[主站词卡](../../index.html#term-effective-refractory-period) · P.59–62。
[^6]: **强直收缩**：高频连续刺激下肌肉收缩融合而持续不舒张的现象；心肌因有效不应期长而不会发生强直收缩。[主站词卡](../../index.html#term-tetanus) · P.36–38。
[^7]: **阈刺激**：固定波宽下刚能引起组织兴奋的最小刺激强度；本实验在心舒末期测得的最小电流强度称舒张阈。[主站词卡](../../index.html#term-threshold-stimulus) · P.35。
[^8]: **阈上刺激**：强度超过阈刺激、足以稳定诱发兴奋甚至招募更多可兴奋单位的刺激脉冲。[主站词卡](../../index.html#term-suprathreshold-stimulus) · P.35。
[^9]: **最大刺激**：能激发全部可兴奋反应的最大强度刺激；本实验用于排除相对不应期干扰以界定有效不应期。[主站词卡](../../index.html#term-maximal-stimulus) · P.35。
[^10]: **期前收缩**：在正常节律下一次搏动到来之前，由额外刺激提前诱发的心室兴奋与收缩（早搏）。[主站词卡](../../index.html#term-extrasystole) · P.59–61。
[^11]: **代偿间歇**：期前收缩之后常紧接一段较长的舒张停顿，使总时长补偿至两倍正常心动周期的现象。[主站词卡](../../index.html#term-compensatory-pause) · P.59–61。
[^12]: **刺激伪迹**：电刺激脉冲瞬间经组织容积传导直接进入记录系统所产生的尖锐瞬态偏转，可作 S₁、S₂ 时刻标记。[主站词卡](../../index.html#term-stimulus-artifact) · P.12, P.44。

## 参考来源

- 刘少金、胡祁生 主编：《生理学实验指导》，武汉大学出版社，2001 年 9 月第 1 版第 1 次印刷：第六章 实验十七《蟾蜍心肌兴奋性与不应性的测定》（P.61–62，撰稿：刘少金）。
- 关联章节：第二章表 2-2 与表 2-3《任氏液配方》（P.22–23）；第六章 P.61 顶部思考题（按版面属上一实验十六，撰稿：董峰）；第六章实验十八《蛙心灌流》（P.62–65，供离体蛙心双毁髓与斯氏蛙心套管灌流操作参照）。
- **待核对原书项**：① 原书 P.61 步骤一 1 印作“根据蛙心灌流的方法将蛙插好”，疑漏“心”字（实指插入蛙心插管）；② 原书 P.61 正文器材栏未单独列写 `100 Ω 电阻`、`铁支架` 及 `细导线`，据同页图 6-3 与步骤一、三补全；③ 原书 P.62 注意事项 2 印作“调节刺激器乙的延时不可过快，使每次刺激落在心动周期的任意时刻”，按语境指缓慢步进延时以覆盖并精准捕捉临界时相。
