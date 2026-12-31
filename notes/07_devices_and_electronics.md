# Priority #7: Semiconductor Devices & Electronics

> **Weightage:** 8.7% (47 Q across 2018–2026, ~5.2 Q/paper) &nbsp;|&nbsp; **Difficulty:** Easy–Med &nbsp;|&nbsp; **Trend:** Stable &nbsp;|&nbsp; **Best Textbook:** Boylestad & Nashelsky; Floyd (Digital)

**Official Syllabus (Section 7 (Part B)):** p-n junction diode, I-V characteristics, Zener diode and its applications; BJT characteristics in CB, CE, CC modes; Single stage amplifier, two-stage R-C coupled amplifiers; Simple Oscillators, Barkhausen condition, sinusoidal oscillators; OPAMP and applications (inverting, non-inverting, subtractor, integrator/differentiator); Boolean algebra, binary number systems, conversions, binary addition/subtraction, logic gates (AND, OR, NOT, NAND, NOR, XOR), truth tables, gate combinations, De Morgan's theorem.

8.7% (~5.2 Q/paper) — literally the BEST marks-per-hour investment in JAM! Five golden rules solve 95% of all questions: Diode drop, Zener ON bounds, BJT KVL, Ideal Op-Amp, and Boolean/De Morgan.

![zener](../assets/svg/zener.svg)

![opamp](../assets/svg/opamp.svg)

![pn_junction_e](../assets/svg/pn_junction_e.svg)

![bjt_ce](../assets/svg/bjt_ce.svg)

## 1. p-n Junction Diodes & Zener Voltage Regulators

- **🟢 Ultra-Simple Intuition:** A diode is a one-way check valve for current (needs ~0.7 V to open for Si, ~0.3 V for Ge). A Zener diode is designed to hold a rock-steady voltage V_Z when pushed backward — as long as the supply V_i isn't too low (Zener sleeps) or too high (Zener burns out!).
- **🔵 Standard Exam Explanation:** Shockley diode eq: I = I_s(e^{V/(ηV_T)} − 1), V_T = k_BT/q ≈ 26 mV at 300 K. Dynamic resistance: r_ac = dV/dI = ηV_T / I (at I = 26 mA, η=1 ⇒ r_ac = 1 Ω!). Zener regulator with R_S, R_L, V_Z, I_ZM: V_L = V_Z when ON. Turn-on minimum: V_i,min = V_Z(1 + R_S/R_L). Safe maximum: I_S,max = I_L + I_ZM = V_Z/R_L + I_ZM ⇒ V_i,max = V_Z + R_S(V_Z/R_L + I_ZM).
- **⚠️ JAM Trap / Edge Case:** Always check if V_thevenin = V_i R_L/(R_S+R_L) ≥ V_Z FIRST! If not, the Zener is OFF (open circuit) and V_out = V_thevenin, NOT V_Z!

## 2. BJT Configurations (CB, CE, CC), RC Amplifiers & Oscillators

- **🟢 Ultra-Simple Intuition:** A BJT is a tiny water valve: a trickle of base current I_B controls a giant collector current I_C = β I_B. Use KVL around the Base–Emitter loop to find I_B, multiply by β to get I_C, then KVL around Collector–Emitter to get V_C or V_CE!
- **🔵 Standard Exam Explanation:** I_E = I_B + I_C, I_C = β I_B = α I_E, β = α/(1−α). Active region: V_BE ≈ 0.7 V (Si), V_CE > V_CE,sat (~0.2 V). Saturation: I_C,sat = (V_CC − V_CE,sat)/(R_C+R_E) and I_B ≥ I_C,sat/β. Voltage divider bias: use Thevenin V_TH = V_CC R₂/(R₁+R₂), R_TH = R₁∥R₂ ⇒ I_B = (V_TH − V_BE)/(R_TH + (β+1)R_E). Barkhausen criterion for sustained sinusoidal oscillations: loop gain |Aβ| = 1 and phase shift = 0° or 360°.
- **⚠️ JAM Trap / Edge Case:** In a voltage-divider biased BJT (JAM 2023 Q22), do NOT assume I_B = 0 unless βR_E ≫ 10R₂! Using exact Thevenin equivalent ALWAYS works cleanly.

## 3. Ideal Op-Amp Applications & CMRR

- **🟢 Ultra-Simple Intuition:** In negative feedback, an ideal Op-Amp obeys TWO golden rules: (1) Zero current enters its + or − pins; (2) It adjusts V_out to make V₊ = V₋ (virtual short!). Solve ANY Op-Amp circuit in 2 lines with KCL at the − node!
- **🔵 Standard Exam Explanation:** Inverting amp: V_out = −(R_f/R₁)V_in. Non-inverting: V_out = (1 + R_f/R₁)V_in. Difference amp (balanced R_f/R₁ = R₃/R₂): V_out = (R_f/R₁)(V₂ − V₁). Integrator: V_out = −(1/RC)∫V_in dt; Differentiator: V_out = −RC(dV_in/dt) (ramp input → flat constant step output!). Finite CMRR: V_out = A_d V_d + A_cm V_cm where V_d = V₁−V₂, V_cm = ½(V₁+V₂), CMRR = |A_d/A_cm|.
- **⚠️ JAM Trap / Edge Case:** CMRR is sometimes given as a ratio (e.g. 100 in JAM 2026 Q43) and sometimes in dB (= 20 log₁₀(A_d/A_cm)). Watch out for the factor of 20 (voltage gain), NOT 10!

## 4. Digital Electronics: Binary, Logic Gates & De Morgan

- **🟢 Ultra-Simple Intuition:** Binary only knows 0 and 1 (place values 1, 2, 4, 8, 16… and ½, ¼, ⅛…). De Morgan's magic scissors: 'break the bar, flip the gate' (AND↔OR). NAND and NOR are universal — you can build ANY logic circuit out of them!
- **🔵 Standard Exam Explanation:** De Morgan: (A·B)' = A' + B', (A+B)' = A'·B'. Key identities: A + A'B = A + B, AB + AB' = A, A + AB = A, A ⊕ B = A'B + AB'. Alternating even-length m-bit binary (1010…10): decimal = 2(4^{m/2} − 1)/3 = 2(2^m − 1)/3! (Check m=2: '10' = 2; m=4: '1010' = 10 — exact!). Binary fractional: .b₁b₂ = b₁/2 + b₂/4.
- **⚠️ JAM Trap / Edge Case:** Always verify your simplified Boolean expression by plugging in 2–3 test rows of the truth table — catches careless bar-flipping errors 100% of the time!

## 5. Diode Clippers, Clampers & Ideal Op-Amp Integrator/Differentiator

- **🟢 Ultra-Simple Intuition:** Diodes clip off the top or bottom of a sine wave wherever they turn ON (flat ceiling at V_ref + 0.7 V!). An Op-Amp differentiator turns a rising ramp into a flat negative rectangle; an integrator turns a flat square wave into a ramp triangle!
- **🔵 Standard Exam Explanation:** Clipping circuit: replace forward-biased Si diode with 0.7 V battery (Ge: 0.3 V), reverse-biased Zener with V_Z battery. Differentiator: V_out = −RC (dV_in/dt) (positive ramp → constant negative DC!). Integrator: V_out = −(1/RC) ∫V_in dt. Two-stage RC-coupled amplifier: midband gain A = A₁·A₂, bandwidth narrows slightly because gain drops at f_L (coupling caps) and f_H (stray/junction caps).
- **⚠️ JAM Trap / Edge Case:** In JAM 2025 Q10, a positive ramp fed into an inverting Op-Amp differentiator outputs a NEGATIVE constant step (NOT positive, and NOT a parabola!)!

### BJT Modes Comparison

| Mode | Input / Output | Current Gain | Voltage Gain | Phase Shift |
|---|---|---|---|---|
| CB (Common Base) | E → C | α < 1 (~0.99) | High | 0° |
| CE (Common Emitter) | B → C | β = α/(1−α) (high) | High | 180° (inverting) |
| CC (Emitter Follower) | B → E | β + 1 (high) | ≈ 1 | 0° (high Z_in, low Z_out) |

### Universal Logic Gates Truth Table Quick Check

| A | B | AND | OR | NAND | NOR | XOR |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

## ⚡ Formula Lock Card

- `r_ac = ηV_T/I (V_T ≈ 26 mV)  |  Zener: V_i,min = V_Z(1+R_S/R_L), V_i,max = V_Z+R_S(I_L+I_ZM)`
- `BJT: I_C = βI_B, I_E = (β+1)I_B  |  Barkhausen: Aβ = 1∠0°`
- `Op-Amp: V₊ = V₋, I₊ = I₋ = 0  |  V_out = A_d(V_d + V_cm/CMRR)`
- `De Morgan: (AB)' = A' + B', (A+B)' = A'B'  |  XOR = A'B + AB'`

---
→ Practice solved questions for this module: [Electronics Question Bank](../question-bank/07_devices_and_electronics.md) | [1,250 Verified Drills](../drills-md/07_devices_and_electronics_drills.md)