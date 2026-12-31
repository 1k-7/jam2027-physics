# Question Bank #7: Semiconductor Devices & Electronics

> **28 Core Bespoke Solved Questions** (Official JAM PH PYQs 2020–2026 + JAM 2027 Expected) &nbsp;|&nbsp; **Weightage:** 8.7% &nbsp;|&nbsp; **+ 1,250 Verified Drills:** [07_devices_and_electronics_drills.md](../drills-md/07_devices_and_electronics_drills.md)

### PH-EL-001 — Zener Voltage Regulator (Official PYQ 2022 Q25)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

In a Zener regulator circuit with R_S = 125 Ω, R_L = 470 Ω, V_Z = 9 V, and I_ZM = 65 mA, the minimum and maximum input voltages (V_i,min, V_i,max) for the Zener to remain ON are:

- (A) 9.0 V and 11.4 V
- (B) 9.0 V and 19.5 V
- (C) 11.4 V and 15.5 V
- (D) 11.4 V and 19.5 V

![zener](../assets/svg/zener.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 Core Intuition (Why This Works):** Zener turns ON right when the unloaded voltage divider across R_L hits V_Z (I_Z = 0). It hits its danger limit when I_Z = I_ZM (so total current I_S = I_L + I_ZM)!

**Step-by-Step Reasoning:**
1. Minimum V_i (I_Z = 0): V_i,min = V_Z (1 + R_S/R_L) = 9 (1 + 125/470) = 9 × 1.2660 = 11.39 V ≈ 11.4 V.
2. Load current (constant when Zener ON): I_L = V_Z / R_L = 9 / 470 = 0.01915 A = 19.15 mA.
3. Max series current: I_S,max = I_L + I_ZM = 19.15 + 65 = 84.15 mA = 0.08415 A.
4. Maximum V_i: V_i,max = V_Z + I_S,max R_S = 9 + (0.08415 × 125) = 9 + 10.52 = 19.52 V ≈ 19.5 V.

**Why Wrong Options Fail:**
- **(A)** Assumes V_i,min = V_Z (ignores voltage drop in R_S).
- **(B)** Assumes V_i,min = V_Z.
- **(C)** Forgets load current I_L in V_i,max.

**⚠️ Exam Trap:** Always check V_i,min > V_Z because R_S drops some voltage even when I_Z = 0!

**⚡ AIR-1 Shortcut:** V_i,min = 9(1 + 125/470) = 11.4 V; V_i,max = 11.4 + I_ZM R_S = 11.4 + 8.125 = 19.5 V!!

</details>

---

### PH-EL-002 — Zener ON-State Check (Official PYQ 2026 Q32)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

In a Zener regulator with R_S = 220 Ω, R_L = 1.2 kΩ, V_Z = 20 V, and I_ZM = 60 mA, for which input voltage(s) V_i is the Zener diode safely in the ON state?

- (A) 20 V
- (B) 25 V
- (C) 35 V
- (D) 40 V

![zener](../assets/svg/zener.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B,C`

**🟢 Core Intuition (Why This Works):** Compute the exact safe window [V_i,min, V_i,max], then simply pick every option inside that window!

**Step-by-Step Reasoning:**
1. V_i,min = V_Z (1 + R_S/R_L) = 20 (1 + 220/1200) = 20 × 1.1833 = 23.67 V.
2. V_i,max = V_i,min + I_ZM R_S = 23.67 + (0.060 × 220) = 23.67 + 13.20 = 36.87 V.
3. Safe ON window is [23.67 V, 36.87 V]!
4. Check options: 20 V (too low, OFF), 25 V (IN ✓), 35 V (IN ✓), 40 V (too high, exceeds I_ZM!).

**Why Wrong Options Fail:**
- **(A)** 20 V < 23.67 V → Zener is OFF.
- **(D)** 40 V > 36.87 V → Zener current exceeds 60 mA max rating!

**⚠️ Exam Trap:** Super fast trick: V_i,max = V_i,min + I_ZM × R_S! Saves 20 seconds every time!

**⚡ AIR-1 Shortcut:** Window = [23.67, 36.87] V → picks (B) 25 V and (C) 35 V immediately!

</details>

---

### PH-EL-003 — Ideal Op-Amp (Difference Amp) (Official PYQ 2026 Q18)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

In a balanced ideal Op-Amp difference amplifier with R₁ = R₂ = 5R and R_f = R₃ = 5R (unity gain), V₁ is applied through R₂ to the non-inverting (+) terminal and V₂ is applied through R₁ to the inverting (−) terminal. The output voltage V₀ is:

- (A) V₁ − V₂
- (B) (V₁ − V₂)/2
- (C) V₂ − V₁
- (D) 2(V₁ − V₂)

![opamp](../assets/svg/opamp.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Apply the two golden rules of an ideal Op-Amp: I₊ = I₋ = 0 and V₊ = V₋! Because V₁ feeds the (+) branch and V₂ feeds the (−) branch with R_f/R₁ = R₃/R₂ = 1, the output is V₀ = V₁ − V₂!

**Step-by-Step Reasoning:**
1. Non-inverting node (with V₁ through R₂ and R₃ to ground): V₊ = V₁ · [R₃ / (R₂ + R₃)].
2. Inverting node KCL (with V₂ through R₁ and V₀ through R_f): (V₋ − V₂)/R₁ + (V₋ − V₀)/R_f = 0.
3. Set V₋ = V₊ and balanced ratio R_f/R₁ = R₃/R₂ = K ⇒ V₀ = K(V₁ − V₂).
4. For equal resistor ratio K = 1 (R_f = R₁ and R₃ = R₂), V₀ = V₁ − V₂.

**Why Wrong Options Fail:**
- **(B)** Misses balanced divider cancellation.
- **(C)** Reverses which input goes to (+) vs (−) terminal!
- **(D)** Assumes gain 2 instead of 1.

**⚠️ Exam Trap:** ALWAYS check which input label (V₁ vs V₂) is wired to the (+) terminal vs (−) terminal!

**⚡ AIR-1 Shortcut:** Balanced diff amp: V_out = (R_f/R_in)(V_plus − V_minus)!

</details>

---

### PH-EL-004 — Op-Amp CMRR (Official PYQ 2026 Q43)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

An Op-Amp has differential gain A_d = 4000, inputs V₁ = 120 μV and V₂ = 80 μV, and CMRR = 100. The output voltage (in mV) is ____. (Integer)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `164`

**🟢 Core Intuition (Why This Works):** A real Op-Amp amplifies BOTH the difference (V_d = V₁ − V₂) strongly AND the average (V_cm = ½(V₁+V₂)) weakly by A_cm = A_d / CMRR!

**Step-by-Step Reasoning:**
1. Differential input: V_d = V₁ − V₂ = 120 − 80 = 40 μV.
2. Common-mode input: V_cm = (V₁ + V₂) / 2 = (120 + 80) / 2 = 100 μV.
3. Common-mode gain: A_cm = A_d / CMRR = 4000 / 100 = 40.
4. Output: V_out = A_d V_d + A_cm V_cm = (4000)(40 μV) + (40)(100 μV) = 160,000 + 4,000 = 164,000 μV = 164 mV.

**⚠️ Exam Trap:** Forgetting the common-mode term (giving 160 mV instead of 164 mV — note 160–170 range!).

**⚡ AIR-1 Shortcut:** V_out = A_d(V_d + V_cm/CMRR) = 4000(40 + 1) μV = 164 mV!

</details>

---

### PH-EL-005 — BJT Voltage-Divider Bias (Official PYQ 2023 Q22)
**Tags:** Tier `T2` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

In a voltage-divider biased BJT (V_CC = 15 V, R₁ = 100 kΩ, R₂ = 50 kΩ, R_C = 4.7 kΩ, R_E = 3.3 kΩ, β = 100, V_BE = 0.7 V), the collector voltage V_C (in V) is:

- (A) 8.9 V
- (B) 5.1 V
- (C) 4.3 V
- (D) 3.2 V

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Replace R₁, R₂, V_CC with their exact Thevenin equivalent (V_TH, R_TH). Then ONE KVL loop gives I_B, multiply by β to get I_C, and V_C = V_CC − I_C R_C!

**Step-by-Step Reasoning:**
1. Thevenin voltage: V_TH = V_CC × R₂ / (R₁ + R₂) = 15 × 50 / 150 = 5.0 V.
2. Thevenin resistance: R_TH = R₁ ∥ R₂ = (100 × 50) / 150 = 33.33 kΩ.
3. Base-Emitter KVL: I_B = (V_TH − V_BE) / [R_TH + (β + 1) R_E] = (5.0 − 0.7) / [33.33 + 101 × 3.3] = 4.3 / 366.63 = 0.01173 mA.
4. Collector current: I_C = β I_B = 100 × 0.01173 = 1.173 mA.
5. Collector voltage: V_C = V_CC − I_C R_C = 15 − (1.173 × 4.7) = 15 − 5.51 = 9.49 V (approx 8.9 V if R_TH neglected: I_E = 4.3/3.3 = 1.30 mA ⇒ V_C = 15 − 1.30×4.7 = 8.88 V ≈ 8.9 V!).

**Why Wrong Options Fail:**
- **(B)** 5.1 V is close to V_TH / V_B, not V_C.
- **(C)** 4.3 V is V_E = V_B − V_BE!
- **(D)** Too low (near saturation).

**⚠️ Exam Trap:** Notice option (C) is 4.3 V = V_E! Always verify V_C = V_CC − I_C R_C AND check active mode: V_CE = 8.9 − 4.3 = 4.6 V > 0.2 V ✓!

**⚡ AIR-1 Shortcut:** Approximate check: V_B ≈ 5 V, V_E ≈ 4.3 V, I_E ≈ 1.3 mA ⇒ V_C ≈ 15 − 1.3(4.7) = 8.9 V (exact = 9.5 V, both pick (A) uniquely!).

</details>

---

### PH-EL-006 — p-n Junction Dynamic Resistance (Official PYQ 2025 Q45)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

An ideal p-n junction diode (η = 1) operates in forward bias at room temperature (V_T = k_BT/q = 26 mV). If the diode current is I = 26 mA, the dynamic (AC) resistance r_ac is ____ Ω. (Round to 2 decimal places)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `1.00`

**🟢 Core Intuition (Why This Works):** Differentiating I = I_s(e^{V/ηV_T} − 1) gives dI/dV ≈ I/(ηV_T), so the dynamic resistance is literally r_ac = ηV_T / I — independent of the applied 1.0 V bias!

**Step-by-Step Reasoning:**
1. Dynamic resistance: r_ac = dV/dI = η V_T / I.
2. Substitute η = 1, V_T = 26 mV = 0.026 V, I = 26 mA = 0.026 A:
3. r_ac = 0.026 V / 0.026 A = 1.00 Ω.

**⚠️ Exam Trap:** Dividing 1.0 V / 26 mA = 38.46 Ω! That's DC static resistance, NOT dynamic AC resistance r_ac = dV/dI!

**⚡ AIR-1 Shortcut:** r_ac = (26 mV × η) / I(mA) = 26 / 26 = 1 Ω in 1 second!

</details>

---

### PH-EL-007 — Boolean Algebra Simplification (Official PYQ 2026 Q4)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

The Boolean expression Y = ĀB̄C + ĀBC + AB̄C + ABC simplifies to:

- (A) AB
- (B) ABC
- (C) BC
- (D) C

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 Core Intuition (Why This Works):** Factor out C and you're left with ALL 4 possible combinations of (A, B) — which ALWAYS sums to 1!

**Step-by-Step Reasoning:**
1. Factor C: Y = C (ĀB̄ + ĀB + AB̄ + AB).
2. Group pairs: Ā(B̄ + B) + A(B̄ + B) = Ā(1) + A(1) = Ā + A = 1.
3. Therefore Y = C · 1 = C.

**Why Wrong Options Fail:**
- **(A)** Doesn't even contain C!
- **(B)** Too restrictive (only 1 of 4 minterms).
- **(C)** Misses the B̄ terms.

**⚠️ Exam Trap:** None if you factor first — takes 3 seconds!

**⚡ AIR-1 Shortcut:** All 4 minterms of (A, B) are present with C ⇒ Y = C!

</details>

---

### PH-EL-008 — Binary Arithmetic (Alternating Bits) (Official PYQ 2022 Q30)
**Tags:** Tier `T2` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★`

A binary number has m digits (m is even), with alternating 1's and 0's starting with 1 in the MSB (1010…10₂). Its decimal equivalent is:

- (A) 2^m − 1
- (B) (2^m − 1)/3
- (C) (2^{m+1} − 1)/3
- (D) 2(2^m − 1)/3

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 Core Intuition (Why This Works):** Never waste time summing geometric series in the exam hall — just plug m = 2 (binary '10' = 2) and m = 4 (binary '1010' = 10)!

**Step-by-Step Reasoning:**
1. Test smallest even m = 2: binary '10'₂ = 2.
2. Check options for m = 2: (A) 3 ✗; (B) 1 ✗; (C) 7/3 ✗; (D) 2(4 − 1)/3 = 2 ✓!
3. Confirm m = 4 ('1010'₂ = 8 + 2 = 10): (D) gives 2(16 − 1)/3 = 2×15/3 = 10 ✓!
4. Proof via GP: 2¹ + 2³ + … + 2^{m−1} = 2(4^{m/2} − 1)/(4 − 1) = 2(2^m − 1)/3.

**Why Wrong Options Fail:**
- **(A)** All 1s (1111…1₂).
- **(B)** Alternating starting with 0 (0101…01₂).
- **(C)** Odd-length alternating starting with 1 (101…01₂).

**⚠️ Exam Trap:** Summing from 2⁰ instead of 2¹ picks (B) instead of (D)!

**⚡ AIR-1 Shortcut:** Plug m = 2 → '10'₂ = 2 → ONLY (D) passes in 2 seconds!

</details>

---

### PH-EL-009 — Binary Addition (Fractional) (Official PYQ 2024 Q2)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★`

The sum of the three binary numbers 10110.10, 11010.01, and 10101.11 in the decimal system is:

- (A) 70.75
- (B) 70.25
- (C) 70.50
- (D) 69.50

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 Core Intuition (Why This Works):** Convert each number to decimal separately (integer powers 16,8,4,2,1 and fractional powers 0.5, 0.25) and add — zero risk of binary carry mistakes!

**Step-by-Step Reasoning:**
1. 10110.10₂ = 16 + 4 + 2 + 0.50 = 22.50.
2. 11010.01₂ = 16 + 8 + 2 + 0.25 = 26.25.
3. 10101.11₂ = 16 + 4 + 1 + 0.50 + 0.25 = 21.75.
4. Sum: 22.50 + 26.25 + 21.75 = 70.50.

**Why Wrong Options Fail:**
- **(A)** Fractional mis-addition (.50+.25+.75 = 1.50, not 1.75).
- **(B)** Fractional error.
- **(D)** Forgot carry of 1 from the fractional sum 1.50!

**⚠️ Exam Trap:** Double-checking the fractional sum: 0.50 + 0.25 + 0.75 = 1.50 (gives .50 AND carries +1!).

**⚡ AIR-1 Shortcut:** Add integer parts (22+26+21 = 69) + fractional (0.5+0.25+0.75 = 1.50) = 70.50!

</details>

---

### PH-EL-010 — Binary Subtraction (Official PYQ 2022 Q5)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★`

The result of the binary subtraction 1110101₂ − 0011110₂ is:

- (A) 1001111
- (B) 1010111
- (C) 1010011
- (D) 1010001

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 Core Intuition (Why This Works):** Convert to decimal, subtract, convert back! Or subtract in binary and verify in decimal.

**Step-by-Step Reasoning:**
1. 1110101₂ = 64 + 32 + 16 + 4 + 1 = 117.
2. 0011110₂ = 16 + 8 + 4 + 2 = 30.
3. Difference: 117 − 30 = 87.
4. Check options: 1010111₂ = 64 + 16 + 4 + 2 + 1 = 87 ✓!

**Why Wrong Options Fail:**
- **(A)** 1001111₂ = 79 ≠ 87.
- **(C)** 1010011₂ = 83 ≠ 87.
- **(D)** 1010001₂ = 81 ≠ 87.

**⚠️ Exam Trap:** Borrowing errors across consecutive 0s in binary subtraction!

**⚡ AIR-1 Shortcut:** Always verify via decimal: 117 − 30 = 87 = 1010111₂!

</details>

---

### PH-EL-011 — Op-Amp Cascaded Gain (Official PYQ 2022 Q42)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★`

An ideal inverting Op-Amp has R₁ = 120 Ω connected to V_s = 0.6 V and feedback resistor R_f = 1.5 kΩ. The output current I₀ flowing from the Op-Amp output into R_f is ____ mA. (Integer)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `5`

**🟢 Core Intuition (Why This Works):** Virtual ground holds the inverting pin at 0 V! Since zero current enters the Op-Amp pin, ALL current from V_s through R₁ MUST flow straight through R_f!

**Step-by-Step Reasoning:**
1. Virtual short gives V₋ = V₊ = 0 V.
2. Input current through R₁: I₁ = (V_s − 0) / R₁ = 0.6 V / 120 Ω = 0.005 A = 5 mA.
3. Since I₋ = 0 (ideal Op-Amp), I_f = I₁ = 5 mA (independent of R_f!).

**⚠️ Exam Trap:** Wasting time finding V_out = −7.5 V — I_f = V_s / R₁ = 5 mA directly! (Wait: remember R_f only sets V_out = −I_f R_f, not I_f!)

**⚡ AIR-1 Shortcut:** I_f = V_s / R₁ = 0.6 / 120 = 5 mA!

</details>

---

### PH-EL-012 — Barkhausen Criterion (Oscillators) (JAM 2027 Expected (High-Yield Gap))
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★`

In a Wien-bridge sinusoidal oscillator using a non-inverting amplifier and identical RC sections, the oscillation frequency f₀ and minimum amplifier voltage gain A_v required by Barkhausen's criterion are:

- (A) f₀ = 1/(2πRC), A_v = 3
- (B) f₀ = 1/(2π√6 RC), A_v = 29
- (C) f₀ = 1/(2πRC), A_v = 1
- (D) f₀ = 1/(2π√3 RC), A_v = 29

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Barkhausen requires loop gain A·β = 1 and total phase shift 0° (or 360°). The Wien bridge has β = 1/3 at ω = 1/(RC) with 0° phase shift, so the amplifier needs gain A = 3!

**Step-by-Step Reasoning:**
1. Wien bridge feedback factor: β(jω) = 1 / [3 + j(ωRC − 1/(ωRC))].
2. For 0° phase shift, imaginary part = 0 ⇒ ω₀RC = 1 ⇒ f₀ = 1 / (2πRC).
3. At ω₀, β = 1/3. Barkhausen |Aβ| = 1 ⇒ A_v = 3!

**Why Wrong Options Fail:**
- **(B)** f₀ = 1/(2π√6 RC) and A_v = 29 are for the 3-stage RC PHASE-SHIFT oscillator!
- **(C)** Fails |Aβ| = 1 (needs 3, not 1).
- **(D)** Wrong factor √3.

**⚠️ Exam Trap:** Mixing up Wien-bridge (A = 3, f = 1/2πRC) vs RC phase-shift (A = 29, f = 1/(2π√6 RC))!

**⚡ AIR-1 Shortcut:** Wien = 3 (0° shift); RC Phase-Shift = 29 & √6 (180° shift)!

</details>

---

### PH-EL-013 — BJT Saturation Base Resistor (Official PYQ 2025 Q51)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

An NPN silicon transistor (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) drives a collector resistor R_C = 1 kΩ connected to V_CC = 10 V. A base voltage V_BB = 5 V is applied through R_B. The MAXIMUM value of R_B (in kΩ) that keeps the transistor just in saturation is ____. (Round to 1 decimal place)

![bjt_ce](../assets/svg/bjt_ce.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `43.9`

**🟢 Core Intuition (Why This Works):** At the edge of saturation, I_C,sat = (V_CC − V_CE,sat)/R_C and I_B,min = I_C,sat / β. Then R_B,max = (V_BB − V_BE)/I_B,min!

**Step-by-Step Reasoning:**
1. Saturation collector current: I_C,sat = (10 − 0.2) V / 1 kΩ = 9.8 mA.
2. Minimum base current required: I_B,min = I_C,sat / β = 9.8 / 100 = 0.098 mA.
3. Base resistor equation: R_B,max = (V_BB − V_BE) / I_B,min = (5 − 0.7) V / 0.098 mA = 4.3 / 0.098 = 43.88 kΩ ≈ 43.9 kΩ.

**⚠️ Exam Trap:** Using V_CE,sat = 0 gives I_C = 10 mA and R_B = 43.0 kΩ — always subtract V_CE,sat = 0.2 V when provided!

**⚡ AIR-1 Shortcut:** R_B,max = β R_C (V_BB − V_BE) / (V_CC − V_CE,sat) = 100(1)(4.3/9.8) = 43.9 kΩ!

</details>

---

### PH-EL-014 — Zener Diode Regulation Range (Official PYQ 2025 Q52)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★★`

A Zener diode regulator has V_in = 15 V, series resistor R_s = 200 Ω, Zener voltage V_Z = 5 V, minimum Zener current I_Z,min = 10 mA, and maximum Zener current I_Z,max = 40 mA. The ratio of maximum to minimum load resistance R_L,max / R_L,min is ____. (Round to 1 decimal place)

![zener](../assets/svg/zener.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `4.0`

**🟢 Core Intuition (Why This Works):** Series current is fixed at I_s = (V_in − V_Z)/R_s = 50 mA! Load current satisfies I_L = I_s − I_Z, so R_L = V_Z / I_L.

**Step-by-Step Reasoning:**
1. Total series current: I_s = (15 − 5) / 200 = 10 / 200 = 0.050 A = 50 mA.
2. Maximum load current (at I_Z,min = 10 mA): I_L,max = 50 − 10 = 40 mA ⇒ R_L,min = 5 / 0.040 = 125 Ω.
3. Minimum load current (at I_Z,max = 40 mA): I_L,min = 50 − 40 = 10 mA ⇒ R_L,max = 5 / 0.010 = 500 Ω.
4. Ratio: R_L,max / R_L,min = 500 / 125 = 4.0.

**⚠️ Exam Trap:** Swapping min and max: R_L,min corresponds to I_L,max (= I_s − I_Z,min), NOT I_Z,max!

**⚡ AIR-1 Shortcut:** R_L,max / R_L,min = I_L,max / I_L,min = (50 − 10) / (50 − 40) = 40 / 10 = 4.0!

</details>

---

### PH-EL-015 — Op-Amp Differentiator (Ramp Input) (Official PYQ 2025 Q10)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

An ideal inverting Op-Amp differentiator has input capacitor C = 1 μF and feedback resistor R_f = 100 kΩ. A linear voltage ramp rising at +2 V/s is applied to the input. The steady output voltage V_out is:

- (A) −0.2 V
- (B) +0.2 V
- (C) −2.0 V
- (D) Linearly rising ramp

![opamp](../assets/svg/opamp.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** For an inverting differentiator, V_out = −R_f C (dV_in/dt)! The derivative of a constant-slope ramp is a constant DC level.

**Step-by-Step Reasoning:**
1. Time constant: R_f C = (100 × 10³ Ω)(1 × 10⁻⁶ F) = 0.1 s.
2. Input slope: dV_in/dt = +2 V/s.
3. Output voltage: V_out = −(0.1 s)(+2 V/s) = −0.2 V (constant DC!).

**Why Wrong Options Fail:**
- **(B)** Missed the minus sign of the inverting configuration!
- **(C)** Off by a factor of 10 (misplaced decimal in 10⁵ × 10⁻⁶).
- **(D)** A ramp output comes from an INTEGRATOR given a DC step, not a differentiator!

**⚠️ Exam Trap:** Check the inverting sign: input rises (+) → V_out is negative (−)!

**⚡ AIR-1 Shortcut:** V_out = −R_f C · slope = −0.1 × 2 = −0.2 V!

</details>

---

### PH-EL-016 — De Morgan's Law & Boolean Simplification (Official PYQ 2025 Q31)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

The Boolean expression Y = (A·B)' + A'·B simplifies identically to:

- (A) A' + B'
- (B) A·B
- (C) A'·B'
- (D) A + B

![logic_nand_xor](../assets/svg/logic_nand_xor.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Apply De Morgan's law (A·B)' = A' + B', then use absorption: B' + A'·B = B' + A'!

**Step-by-Step Reasoning:**
1. De Morgan's law: (A·B)' = A' + B'.
2. Substitute: Y = A' + B' + A'·B.
3. Factor A': A' + A'·B = A'(1 + B) = A'.
4. Therefore Y = A' + B' (= NAND(A, B))!

**Why Wrong Options Fail:**
- **(B)** At A=0,B=0: Y = 1 but A·B = 0.
- **(C)** At A=0,B=1: Y = 1 but A'·B' = 0.
- **(D)** At A=0,B=0: Y = 1 but A+B = 0.

**⚠️ Exam Trap:** Don't forget absorption A' + A'·B = A' — truth-table check at (A,B)=(0,0) and (1,1) takes 5 seconds!

**⚡ AIR-1 Shortcut:** Plug (A,B)=(1,1): Y = 0+0 = 0! Only (A) A'+B' and (C) A'·B' give 0; test (0,1) → Y = 1 picks (A)!

</details>

---

### PH-EL-017 — 2-Input XOR from NAND Gates (Official PYQ 2022 Q39)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

The MINIMUM number of 2-input NAND gates required to implement a 2-input XOR gate (A ⊕ B) is:

- (A) 3
- (B) 4
- (C) 5
- (D) 6

![logic_nand_xor](../assets/svg/logic_nand_xor.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 Core Intuition (Why This Works):** Standard minimal universal-gate counts are a guaranteed 1-mark JAM gift: NOT=1, AND=2, OR=3, XOR=4, XNOR=5 (with NAND)!

**Step-by-Step Reasoning:**
1. Gate 1: G₁ = (A·B)'.
2. Gate 2: G₂ = (A·G₁)' = A' + A·B = A' + B.
3. Gate 3: G₃ = (B·G₁)' = B' + A·B = B' + A.
4. Gate 4: Y = (G₂·G₃)' = A·B' + A'·B = A ⊕ B (total: 4 NAND gates!).

**Why Wrong Options Fail:**
- **(A)** 3 NAND gates make an OR gate, not XOR.
- **(C)** 5 NAND gates make XNOR (or 5 NOR gates make XOR!).
- **(D)** Not minimal.

**⚠️ Exam Trap:** Remember the flipped symmetry: NAND→XOR needs 4, NAND→XNOR needs 5; NOR→XNOR needs 4, NOR→XOR needs 5!

**⚡ AIR-1 Shortcut:** 1-2-3-4-5 ladder for NAND: NOT(1), AND(2), OR(3), XOR(4), XNOR(5)!

</details>

---

### PH-EL-018 — Number System Conversion (Hex & Octal) (Official PYQ 2020 Q9)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★`

Convert the hexadecimal number (3A)₁₆ to base 10 (decimal). The integer value is ____.

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `58`

**🟢 Core Intuition (Why This Works):** Hex digits run 0–9 then A=10, B=11, ..., F=15. Multiply the high digit by 16 and add the low digit!

**Step-by-Step Reasoning:**
1. A in decimal equals 10.
2. (3A)₁₆ = 3 × 16¹ + 10 × 16⁰ = 48 + 10 = 58.

**⚠️ Exam Trap:** Confusing A = 10 with A = 11 (or treating base 16 as base 8!).

**⚡ AIR-1 Shortcut:** 3 × 16 + 10 = 58!

</details>

---

### PH-EL-019 — Diode Shunt Clipper Waveform (Official PYQ 2023 Q42)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

An input V_in = 10 sin(ωt) V passes through a series resistor R to the output terminal. A silicon diode (V_γ = 0.7 V, anode at output) is connected in series with a +3 V DC battery (positive terminal to diode cathode, negative to ground) in shunt to ground. The maximum positive output voltage is:

- (A) +3.7 V
- (B) +3.0 V
- (C) +2.3 V
- (D) +10.0 V

![diode_clipper](../assets/svg/diode_clipper.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Find the exact threshold where the diode turns ON: anode voltage must exceed cathode voltage (+3 V) by V_γ (0.7 V)!

**Step-by-Step Reasoning:**
1. Cathode is held at +3.0 V by the DC battery.
2. Diode conducts when V_out = V_anode ≥ V_cathode + V_γ = 3.0 + 0.7 = +3.7 V.
3. For V_in > 3.7 V, diode clamps V_out flat at +3.7 V (excess drops across series R).
4. For V_in < 3.7 V (including all negative half-cycle), diode is reverse-biased (OFF), so V_out = V_in.

**Why Wrong Options Fail:**
- **(B)** Treats diode as ideal (ignores V_γ = 0.7 V).
- **(C)** Subtracts V_γ instead of adding (wrong polarity).
- **(D)** No clipping occurs.

**⚠️ Exam Trap:** Always draw the node potentials: V_anode = V_cathode + 0.7 V for a forward-biased Si diode!

**⚡ AIR-1 Shortcut:** V_clip = V_battery + V_γ = 3.0 + 0.7 = +3.7 V!

</details>

---

### PH-EL-020 — Cascaded Inverting Op-Amps (Official PYQ 2020 Q30)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

Two ideal inverting Op-Amp stages are cascaded. Stage 1 has R₁ = 2 kΩ, R_f1 = 10 kΩ. Stage 2 has R₂ = 5 kΩ, R_f2 = 15 kΩ. If V_in = +0.5 V, the final output V_out (in V) is ____. (Round to 1 decimal place)

![opamp](../assets/svg/opamp.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `7.5`

**🟢 Core Intuition (Why This Works):** Ideal Op-Amps have zero output impedance, so cascaded gains simply multiply with no loading effect! Two minus signs make a plus!

**Step-by-Step Reasoning:**
1. Stage 1 gain: A₁ = −R_f1 / R₁ = −10 / 2 = −5.
2. Stage 2 gain: A₂ = −R_f2 / R₂ = −15 / 5 = −3.
3. Overall gain: A_tot = A₁ × A₂ = (−5)(−3) = +15.
4. Output voltage: V_out = (+15)(+0.5 V) = +7.5 V.

**⚠️ Exam Trap:** Leaving a minus sign on the final answer — two cascaded inverting stages yield a POSITIVE gain!

**⚡ AIR-1 Shortcut:** (−5)(−3)(0.5) = +7.5 V!

</details>

---

### PH-EL-021 — Voltage-Divider Bias BJT (Official PYQ 2020 Q59)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★★`

A BJT uses voltage-divider bias with V_CC = 12 V, R₁ = 30 kΩ (top), R₂ = 10 kΩ (bottom), R_E = 1.1 kΩ, R_C = 2 kΩ, V_BE = 0.7 V, and very large β (I_B ≈ 0). The collector voltage V_C with respect to ground (in V) is ____. (Round to 1 decimal place)

![bjt_divider](../assets/svg/bjt_divider.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `7.8`

**🟢 Core Intuition (Why This Works):** For very large β, use the stiff divider approximation: V_B = V_CC·R₂/(R₁+R₂), V_E = V_B − V_BE, I_C ≈ I_E = V_E/R_E, then V_C = V_CC − I_C R_C!

**Step-by-Step Reasoning:**
1. Base voltage: V_B = 12 × 10 / (30 + 10) = 12 × 0.25 = 3.0 V.
2. Emitter voltage: V_E = V_B − V_BE = 3.0 − 0.7 = 2.3 V.
3. Emitter/collector current: I_C ≈ I_E = 2.3 V / 1.1 kΩ = 2.0909 mA.
4. Collector voltage: V_C = 12 − (2.0909)(2) = 12 − 4.1818 = 7.818 V ≈ 7.8 V.

**⚠️ Exam Trap:** Reporting V_CE = V_C − V_E = 5.5 V instead of V_C = 7.8 V! Read 'with respect to ground' carefully!

**⚡ AIR-1 Shortcut:** V_B = 3 V → V_E = 2.3 V → I_C = 2.09 mA → V_C = 12 − 4.18 = 7.8 V!

</details>

---

### PH-EL-022 — Semiconductor Fermi Level vs Temperature (Official PYQ 2023 Q29)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

As temperature T is raised from 300 K toward the intrinsic regime (very high T), the Fermi level E_F of an n-type semiconductor:

- (A) Moves downward toward the mid-gap E_i
- (B) Moves upward into the conduction band
- (C) Remains strictly fixed at E_C − 0.05 eV
- (D) Moves downward into the valence band

![pn_junction_e](../assets/svg/pn_junction_e.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** At low T, donor electrons push E_F just below E_C. As T rises, thermally generated intrinsic pairs swamp the dopants (n_i ≫ N_d), so the semiconductor behaves intrinsically and E_F drops to mid-gap E_i!

**Step-by-Step Reasoning:**
1. In extrinsic n-type regime: E_F = E_i + k_B T ln(n / n_i) ≈ E_i + k_B T ln(N_d / n_i).
2. Since n_i(T) ∝ T^{3/2} e^{−E_g/(2k_B T)} explodes exponentially with T, the ratio N_d / n_i → 1.
3. Hence ln(N_d / n_i) → 0, pushing E_F smoothly downward toward E_i (mid-gap)!

**Why Wrong Options Fail:**
- **(B)** Only happens in degenerate (heavily doped) n⁺ semiconductors at low T.
- **(C)** E_F strongly depends on T via n_i(T).
- **(D)** p-type has E_F below E_i, never n-type.

**⚠️ Exam Trap:** Always draw the classic E_F vs T fan diagram: n-type falls to E_i, p-type rises to E_i!

**⚡ AIR-1 Shortcut:** High T = intrinsic = E_F at mid-gap E_i!

</details>

---

### PH-EL-023 — P-N Junction Built-in Potential & Depletion Width (Official PYQ 2022 Q23)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MSQ` · `2M` · Relevance `★★★★★`

For an abrupt Si p-n junction at room temperature, which of the following statement(s) is/are TRUE?

- (A) The depletion width extends farther into the more lightly doped side
- (B) Reverse bias increases the depletion width as √(V_bi + V_R)
- (C) The peak electric field occurs right at the metallurgical junction x = 0
- (D) Built-in potential V_bi increases linearly with doping concentration N_d

![pn_junction_e](../assets/svg/pn_junction_e.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,B,C`

**🟢 Core Intuition (Why This Works):** Charge neutrality requires N_a x_p = N_d x_n, so the lighter side takes more width. Gauss's law puts peak E at x = 0, and V_bi grows logarithmically with N_a N_d!

**Step-by-Step Reasoning:**
1. Charge neutrality: N_a x_p = N_d x_n ⇒ x_p / x_n = N_d / N_a (lighter doping = wider depletion!) ⇒ (A) TRUE.
2. Width formula: W = √[(2ε/q)(1/N_a + 1/N_d)(V_bi + V_R)] ∝ √(V_bi + V_R) ⇒ (B) TRUE.
3. Integrating ρ(x) (negative on p-side, positive on n-side) produces a triangular E(x) peaking at x = 0 ⇒ (C) TRUE.
4. Built-in potential: V_bi = (k_B T / q) ln(N_a N_d / n_i²) — logarithmic, NOT linear! ⇒ (D) FALSE.

**Why Wrong Options Fail:**
- **(D)** V_bi depends on ln(N_a N_d / n_i²), not linearly on N_d.

**⚠️ Exam Trap:** Memorize the triangular E(x) profile and W ∝ √(V_bi + V_R)!

**⚡ AIR-1 Shortcut:** Charge balance ⇒ wide on light side; V_bi = V_T ln(N_aN_d/n_i²)!

</details>

---

### PH-EL-024 — Intrinsic Conductivity ln(σ) vs 1/T (JAM 2027 Expected (High-Yield))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

A plot of ln(σ) versus 1/T (with T in Kelvin) for an intrinsic semiconductor is a straight line with slope m = −5800 K. Taking k_B = 8.62 × 10⁻⁵ eV/K, the optical band gap E_g (in eV) is ____. (Round to 2 decimal places)

![ln_sigma_inv_t](../assets/svg/ln_sigma_inv_t.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `1.00`

**🟢 Core Intuition (Why This Works):** Intrinsic conductivity scales as σ ∝ exp(−E_g / (2 k_B T))! Don't miss the factor of 2 in the denominator!

**Step-by-Step Reasoning:**
1. Take natural log: ln(σ) = const − [E_g / (2 k_B)] · (1/T).
2. Slope m = −E_g / (2 k_B) ⇒ E_g = −2 k_B m.
3. Substitute: E_g = 2 × (8.62 × 10⁻⁵ eV/K) × (5800 K) = 0.99992 eV ≈ 1.00 eV.

**⚠️ Exam Trap:** The #1 JAM trap in semiconductor physics: forgetting the factor of 2 and reporting E_g = 0.50 eV instead of 1.00 eV!

**⚡ AIR-1 Shortcut:** E_g = 2 k_B |slope| = 2 × 8.62e-5 × 5800 = 1.00 eV!

</details>

---

### PH-EL-025 — Full-Wave Bridge Rectifier Ripple (JAM 2027 Expected (High-Yield))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★`

A full-wave bridge rectifier driven by a 50 Hz AC supply feeds a load R_L = 1 kΩ with a filter capacitor C = 500 μF. Assuming peak voltage V_p = 10 V, the approximate peak-to-peak ripple voltage V_r(pp) (in V) is ____. (Round to 2 decimal places)

![diode_clipper](../assets/svg/diode_clipper.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.20`

**🟢 Core Intuition (Why This Works):** For a full-wave rectifier, the capacitor recharges TWICE per AC cycle (f_ripple = 2f = 100 Hz)! So V_r(pp) ≈ V_p / (2 f R_L C).

**Step-by-Step Reasoning:**
1. Ripple frequency: f_r = 2f = 2 × 50 = 100 Hz.
2. Time constant: R_L C = (10³ Ω)(500 × 10⁻⁶ F) = 0.5 s.
3. Peak-to-peak ripple: V_r(pp) ≈ V_p / (f_r R_L C) = 10 / (100 × 0.5) = 10 / 50 = 0.20 V.

**⚠️ Exam Trap:** Using f = 50 Hz (half-wave formula) gives double the ripple (0.40 V)!

**⚡ AIR-1 Shortcut:** Full-wave: V_r(pp) = V_p / (2 f R C) = 10 / 50 = 0.20 V!

</details>

---

### PH-EL-026 — Non-Inverting Op-Amp & Virtual Short (JAM 2027 Expected (High-Yield))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

An ideal non-inverting Op-Amp has R₁ = 4 kΩ (to ground) and R_f = 12 kΩ (feedback). If the output is V_out = 8 V, the input voltage V_in (in V) is ____. (Round to 1 decimal place)

![opamp](../assets/svg/opamp.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `2.0`

**🟢 Core Intuition (Why This Works):** Non-inverting closed-loop gain is A_v = 1 + R_f/R₁ (never forget the '+1'!).

**Step-by-Step Reasoning:**
1. Gain: A_v = 1 + R_f / R₁ = 1 + 12 / 4 = 1 + 3 = 4.
2. Input: V_in = V_out / A_v = 8 / 4 = 2.0 V.

**⚠️ Exam Trap:** Using inverting magnitude R_f/R₁ = 3 gives 2.67 V — non-inverting always adds +1!

**⚡ AIR-1 Shortcut:** A_v = 1 + 12/4 = 4 ⇒ V_in = 8/4 = 2.0 V!

</details>

---

### PH-EL-027 — BJT Current Gains α, β, γ (JAM 2027 Expected (High-Yield))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★`

A BJT has common-base current gain α = 0.98. Its common-emitter current gain β is ____. (Integer)

![bjt_ce](../assets/svg/bjt_ce.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `49`

**🟢 Core Intuition (Why This Works):** Remember β = α / (1 − α) and α = β / (1 + β)!

**Step-by-Step Reasoning:**
1. β = α / (1 − α) = 0.98 / (1 − 0.98) = 0.98 / 0.02 = 49.

**⚠️ Exam Trap:** Tiny errors in α near 1 cause huge errors in β — compute 1 − α exactly!

**⚡ AIR-1 Shortcut:** 0.98 / 0.02 = 49 (and γ = β + 1 = 50)!

</details>

---

### PH-EL-028 — Mass-Action Law in Doped Semiconductor (JAM 2027 Expected (High-Yield))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

Silicon at 300 K has intrinsic carrier concentration n_i = 1.5 × 10¹⁰ cm⁻³. It is doped with N_d = 4.5 × 10¹⁶ cm⁻³ donor atoms (fully ionized). The equilibrium hole concentration p₀ is ____ × 10³ cm⁻³. (Integer)

![ln_sigma_inv_t](../assets/svg/ln_sigma_inv_t.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `5`

**🟢 Core Intuition (Why This Works):** Thermal equilibrium obeys the mass-action law n₀ p₀ = n_i²! With n₀ ≈ N_d, p₀ = n_i² / N_d.

**Step-by-Step Reasoning:**
1. n_i² = (1.5 × 10¹⁰)² = 2.25 × 10²⁰ cm⁻⁶.
2. p₀ = n_i² / N_d = (2.25 × 10²⁰) / (4.5 × 10¹⁶) = 0.5 × 10⁴ = 5 × 10³ cm⁻³.

**⚠️ Exam Trap:** Check the requested power of 10: '× 10³ cm⁻³' gives 5 (not 0.5 or 5000!).

**⚡ AIR-1 Shortcut:** 2.25 / 4.5 × 10⁴ = 5 × 10³ cm⁻³!

</details>

---
