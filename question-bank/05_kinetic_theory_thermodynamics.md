# Question Bank #5: Kinetic Theory, Thermodynamics & Stat Mech

> **28 Core Bespoke Solved Questions** (Official JAM PH PYQs 2020–2026 + JAM 2027 Expected) &nbsp;|&nbsp; **Weightage:** 13.3% &nbsp;|&nbsp; **+ 1,250 Verified Drills:** [05_kinetic_theory_thermodynamics_drills.md](../drills-md/05_kinetic_theory_thermodynamics_drills.md)

### PH-THM-001 — Entropy of Mixing & Thermal Contact (Official PYQ 2022 Q53)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★★`

A hot body with constant heat capacity C₁ = 800 J/K at T₁ = 925 K is dropped gently into 1 kg of water (c = 4200 J/(kg·K)) at T₂ = 300 K. Neglecting losses, the total entropy change ΔS of the combined system is ____ J/K. (Round to 1 decimal place)

![carnot](../assets/svg/carnot.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `537.6`

**🟢 In Simple Terms (Plain Intuition):** Hot metal cools down while cool water warms up until both meet at one middle temperature (T_f). Add the negative entropy change of the hot metal to the bigger positive entropy change of the water — the total is always positive!

**🔵 Standard Terminology (Exam-Grade):** Thermal equilibrium sets T_f = (C₁T₁ + C₂T₂)/(C₁ + C₂) = 400 K. Total entropy change of the isolated system is ΔS_univ = C₁ ln(T_f/T₁) + C₂ ln(T_f/T₂) = +537.6 J/K > 0 (Clausius inequality).

**Step-by-Step Reasoning:**
1. Heat capacity of water: C₂ = m c = 1 × 4200 = 4200 J/K.
2. Energy balance (isolated): C₁(T₁ − T_f) = C₂(T_f − T₂) ⇒ 800(925 − T_f) = 4200(T_f − 300).
3. Solve T_f: (800×925 + 4200×300) / (800 + 4200) = (740000 + 1260000) / 5000 = 2000000 / 5000 = 400 K! (Super clean number!)
4. ΔS_hot = 800 ln(400 / 925) = 800 × (−0.83833) = −670.66 J/K.
5. ΔS_water = 4200 ln(400 / 300) = 4200 × (+0.28768) = +1208.26 J/K.
6. Total ΔS = −670.66 + 1208.26 = +537.6 J/K (> 0, irreversible process ✓!).

**⚠️ Exam Trap:** Calculating ΔS using T_avg = 612.5 K instead of heat-capacity-weighted T_f = 400 K!

**⚡ AIR-1 Shortcut:** ΔS_tot = C₁ ln(T_f/T₁) + C₂ ln(T_f/T₂) is ALWAYS strictly positive whenever T₁ ≠ T₂.

</details>

---

### PH-THM-002 — Phase Transitions (1st Order) (Official PYQ 2023 Q35)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

In a first-order phase transition at temperature T_c (g = specific Gibbs free energy, s = specific entropy, v = specific volume, C_p = heat capacity), which statement(s) is/are true?

- (A) Specific Gibbs energy g(T) is continuous with a sharp kink at T_c
- (B) Specific volume v(T) has a jump discontinuity at T_c
- (C) Specific entropy s(T) has a jump discontinuity at T_c
- (D) First derivative (∂g/∂P)_T is continuous at T_c

![phase1](../assets/svg/phase1.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,B,C`

**🟢 In Simple Terms (Plain Intuition):** When ice melts or water boils, the Gibbs energy curve stays smooth (continuous), yet its slope (entropy & volume) suddenly jumps — that's why boiling absorbs latent heat at a steady temperature!

**🔵 Standard Terminology (Exam-Grade):** In a first-order phase transition (Ehrenfest classification), specific Gibbs potential g(T, P) is continuous across the coexistence curve while its first derivatives s = −(∂g/∂T)_P and v = (∂g/∂P)_T exhibit finite jump discontinuities.

**Step-by-Step Reasoning:**
1. At equilibrium across T_c, μ₁ = μ₂ ⇒ specific Gibbs energy g is continuous, with slope −s changing abruptly (kink!) ⇒ (A) TRUE.
2. Since v = (∂g/∂P)_T is a first derivative of g, v jumps discontinuously (e.g., water → steam!) ⇒ (B) TRUE, (D) FALSE.
3. Since s = −(∂g/∂T)_P is a first derivative of g, Δs = L/T_c ≠ 0 (jump!) ⇒ (C) TRUE.

**Why Wrong Options Fail:**
- **(D)** (∂g/∂P)_T = v is DISCONTINUOUS in a first-order transition!

**⚠️ Exam Trap:** NOTE on C_p at T_c: mathematically C_p = T(∂S/∂T)_P contains a Dirac delta spike (C_p → ∞ right AT T_c) because S jumps! Know BOTH the ideal δ-spike and the standard textbook distinction from 2nd-order λ-divergence.

**⚡ AIR-1 Shortcut:** 1st order = 1st derivatives (S, V) jump; G continuous with a kink!

</details>

---

### PH-THM-003 — Maxwell Relations & Exactness (Official PYQ 2023 Q17)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

Given volume expansivity β = (1/V)(∂V/∂T)_P and isothermal compressibility κ = −(1/V)(∂V/∂P)_T, considering dV/V = d(ln V) is a perfect differential, which relation follows?

- (A) (∂β/∂P)_T = (∂κ/∂T)_P
- (B) (∂κ/∂T)_P = −(∂β/∂P)_T
- (C) (∂β/∂P)_T = −(∂κ/∂T)_P
- (D) (∂κ/∂P)_T = (∂β/∂T)_P

![thermo_square](../assets/svg/thermo_square.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 In Simple Terms (Plain Intuition):** Because volume only cares about current T and P (not the path you took), mixed second derivatives must match! Comparing the T-slope of κ with the P-slope of β locks them equal with a minus sign.

**🔵 Standard Terminology (Exam-Grade):** Exactness of state differential dV/V = β dT − κ dP requires equality of mixed partials: (∂β/∂P)_T = −(∂κ/∂T)_P.

**Step-by-Step Reasoning:**
1. Total differential of ln V(T, P): d(ln V) = (∂ln V/∂T)_P dT + (∂ln V/∂P)_T dP.
2. Substitute definitions β = (∂ln V/∂T)_P and κ = −(∂ln V/∂P)_T ⇒ d(ln V) = β dT − κ dP.
3. Since d(ln V) is an exact differential, cross-derivatives are equal: (∂β/∂P)_T = −(∂κ/∂T)_P.

**Why Wrong Options Fail:**
- **(A)** Misses the minus sign inside the definition of κ!
- **(B)** Wait — (B) and (C) are algebraically identical if read as β_P = −κ_T; in official 2023 Q17, the options contrast signs of (∂β/∂P)_T vs (∂κ/∂T)_P and (∂β/∂T)_P vs (∂κ/∂P)_T. Always derive d(ln V) = β dT − κ dP directly!

**⚠️ Exam Trap:** Dropping the minus sign in compressibility κ = −(1/V)(∂V/∂P)_T!

**⚡ AIR-1 Shortcut:** d(ln V) = β dT − κ dP ⇒ ∂β/∂P = −∂κ/∂T in 2 seconds!

</details>

---

### PH-THM-004 — Maxwell Relations & Heat Capacity (Official PYQ 2025 Q25)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

A thermodynamic system has equation of state P = AT/V² + BT³/V (A, B constants). Using Maxwell's relation (∂S/∂V)_T = (∂P/∂T)_V, how does (∂C_V/∂V)_T vary with temperature T?

- (A) T²
- (B) T
- (C) T⁻¹
- (D) T³

![thermo_square](../assets/svg/thermo_square.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** How heat capacity C_V changes with volume is controlled completely by the CURVATURE of pressure vs temperature! Differentiate P twice with respect to T and multiply by T — the AT term dies instantly!

**🔵 Standard Terminology (Exam-Grade):** Combining C_V = T(∂S/∂T)_V with Maxwell relation (∂S/∂V)_T = (∂P/∂T)_V gives (∂C_V/∂V)_T = T(∂²P/∂T²)_V = 6BT²/V ∝ T².

**Step-by-Step Reasoning:**
1. Start from C_V = T(∂S/∂T)_V ⇒ (∂C_V/∂V)_T = T ∂²S/(∂V∂T) = T (∂/∂T)_V [(∂S/∂V)_T].
2. Substitute Maxwell's relation (∂S/∂V)_T = (∂P/∂T)_V ⇒ (∂C_V/∂V)_T = T (∂²P/∂T²)_V.
3. Differentiate P = AT/V² + BT³/V once: (∂P/∂T)_V = A/V² + 3BT²/V.
4. Differentiate twice: (∂²P/∂T²)_V = 0 + 6BT/V.
5. Multiply by T: (∂C_V/∂V)_T = 6BT²/V ∝ T² ⇒ Option (A)!

**Why Wrong Options Fail:**
- **(B)** Misses the outer factor of T.
- **(C)** Incorrect negative power.
- **(D)** Forgot to take the second derivative before multiplying by T!

**⚠️ Exam Trap:** Always derive (∂C_V/∂V)_T = T(∂²P/∂T²)_V: differentiate twice (T³ → T² → T), THEN multiply by T → T²!

**⚡ AIR-1 Shortcut:** Memorize: (∂C_V/∂V)_T = T (∂²P/∂T²)_V. Any term linear in T vanishes identically (that's why ideal gas & van der Waals have (∂C_V/∂V)_T = 0!).

</details>

---

### PH-THM-005 — Carnot Engine & Entropy (Official PYQ 2021 Q36)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

A Carnot engine operates between T_L = 100 K and T_H = 150 K. Each cycle lasts 0.5 s and delivers power 500 J/s. Let Q_H be heat absorbed and Q_L heat rejected per cycle. Identify the correct statement(s):

- (A) Q_H = 750 J
- (B) Q_H / Q_L ≤ 2/3
- (C) Entropy change of (engine + hot bath) in one cycle is 5 J/K
- (D) Entropy change of the engine in 0.5 s is zero

![carnot](../assets/svg/carnot.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,D`

**🟢 In Simple Terms (Plain Intuition):** A Carnot engine is the best possible heat engine allowed by physics — its efficiency depends ONLY on the cold and hot Kelvin temperatures: 1 − T_L/T_H. Knowing its work per cycle gives Q_H and Q_L immediately!

**🔵 Standard Terminology (Exam-Grade):** For a reversible Carnot cycle, η = 1 − T_L/T_H = W/Q_H = 1/3 and ΔS_cycle = Q_H/T_H − Q_L/T_L = 0.

**Step-by-Step Reasoning:**
1. Work done per cycle: W = 500 J/s × 0.5 s = 250 J.
2. Carnot efficiency: η = 1 − T_L/T_H = 1 − 100/150 = 1/3.
3. Heat absorbed: Q_H = W / η = 250 / (1/3) = 750 J ⇒ (A) TRUE!
4. Heat rejected: Q_L = Q_H − W = 500 J ⇒ Q_H / Q_L = 750/500 = 3/2 (NOT ≤ 2/3!) ⇒ (B) FALSE.
5. Hot bath loses Q_H at T_H: ΔS_hot = −750/150 = −5 J/K (NOT +5 J/K!) ⇒ (C) FALSE.
6. Engine finishes a complete cycle: ΔS_engine = 0 ⇒ (D) TRUE.

**Why Wrong Options Fail:**
- **(B)** Q_H/Q_L = T_H/T_L = 3/2, inverted in option (B).
- **(C)** Sign error! Hot bath LOSES heat so ΔS = −5 J/K.

**⚠️ Exam Trap:** Using P = 500 J/cycle instead of multiplying by 0.5 s = 250 J/cycle!

**⚡ AIR-1 Shortcut:** ΔS_engine = 0 over any full cycle is a 0-second free check!

</details>

---

### PH-THM-006 — Kinetic Theory (Viscosity & MFP) (Official PYQ 2023 Q3)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

Which statement about the viscosity η of a dilute ideal gas is correct?

- (A) It is independent of pressure at fixed temperature
- (B) It increases with increasing pressure at fixed temperature
- (C) It is independent of temperature
- (D) It decreases with increasing temperature

![mb_dist](../assets/svg/mb_dist.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Weird but famous gas fact: making an ideal gas thicker (higher pressure) does NOT make it stickier! More molecules carry momentum, sure — but they bump into each other proportionally sooner, cancelling out completely!

**🔵 Standard Terminology (Exam-Grade):** Elementary kinetic theory yields η ≈ (1/3) ρ v̄ λ = (1/3)(m v̄)/(√2 σ), which is independent of pressure/density and scales as η ∝ √T (for hard spheres).

**Step-by-Step Reasoning:**
1. Kinetic theory formula: η = (1/3) ρ v_avg λ.
2. Substitute ρ = n m and λ = 1/(√2 π d² n): η = (m v_avg) / (3√2 π d²).
3. Notice number density n (and therefore pressure P = nk_BT) cancels out completely!
4. Since v_avg = √(8k_BT/πm) ∝ √T, η ∝ √T and is independent of P at fixed T.

**Why Wrong Options Fail:**
- **(B)** Wrong intuition — fails because mean free path shrinks as 1/P.
- **(C)** η grows as √T (opposite of liquids!).
- **(D)** Liquids get less viscous when heated; GASES get MORE viscous when heated!

**⚠️ Exam Trap:** Applying liquid intuition (honey gets thinner when hot) to gases!

**⚡ AIR-1 Shortcut:** η_gas ∝ √T · P⁰ (same for thermal conductivity κ_gas of a dilute ideal gas!).

</details>

---

### PH-THM-007 — Maxwell–Boltzmann Speed Ratios (Official PYQ 2023 Q28)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

For the Maxwell–Boltzmann speed distribution, the ratio of root-mean-square speed (v_rms) to most probable speed (v_p) is:

- (A) √(3/2)
- (B) √(2/3)
- (C) 3/2
- (D) 2/3

![mb_dist](../assets/svg/mb_dist.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Remember the 1-2-3 speed ladder: most probable uses √2, average uses √(8/π), and rms uses √3! So the ratio v_rms : v_p is always √(3/2) ≈ 1.225!

**🔵 Standard Terminology (Exam-Grade):** From the Maxwell–Boltzmann speed distribution, v_p = √(2k_BT/m), v_avg = √(8k_BT/πm), and v_rms = √(3k_BT/m), giving v_rms/v_p = √(3/2).

**Step-by-Step Reasoning:**
1. v_rms = √(3k_BT/m).
2. v_p (peak of f(v) where df/dv = 0) = √(2k_BT/m).
3. Ratio: v_rms / v_p = √(3k_BT/m) / √(2k_BT/m) = √(3/2) ≈ 1.225.

**Why Wrong Options Fail:**
- **(B)** Inverts the ratio (must be > 1 since v_rms > v_p!).
- **(C)** Forgot the square root!
- **(D)** Inverted and forgot square root.

**⚠️ Exam Trap:** Remember alphabetical-reverse ordering: RMS > AVG > MP (3 > 2.55 > 2 inside the square root!).

**⚡ AIR-1 Shortcut:** v_rms / v_p = √(3/2) > 1!

</details>

---

### PH-THM-008 — Mean Free Path Scaling (Official PYQ 2023 Q56)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

Container 1 holds N He atoms in volume V (mean free path λ_He). Container 2 holds N Ar atoms in volume 2V (mean free path λ_Ar). If atomic radius r_Ar = 1.5 r_He, the ratio λ_Ar / λ_He is ____. (Round to 2 decimal places)

![mb_dist](../assets/svg/mb_dist.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.89`

**🟢 In Simple Terms (Plain Intuition):** Mean free path asks how far a molecule flies between bumps. More room (bigger V) stretches the gap (∝ V), while fatter atoms (bigger radius r) bump WAY sooner (∝ 1/r²)!

**🔵 Standard Terminology (Exam-Grade):** Hard-sphere mean free path is λ = V / (√2 N π d²) ∝ V / r². At fixed N, λ_Ar/λ_He = (V_Ar/V_He)(r_He/r_Ar)² = 2 / 1.5² ≈ 0.89.

**Step-by-Step Reasoning:**
1. Write λ = V / (4√2 π r² N) (since diameter d = 2r).
2. Ratio with equal N: λ_Ar / λ_He = (V_Ar / V_He) × (r_He / r_Ar)².
3. Substitute V_Ar/V_He = 2 and r_Ar/r_He = 1.5 = 3/2:
4. λ_Ar / λ_He = 2 × (2/3)² = 2 × 4/9 = 8/9 ≈ 0.8889 ≈ 0.89.

**⚠️ Exam Trap:** Using r⁻¹ instead of r⁻² (cross-section scales as area ∝ r²!).

**⚡ AIR-1 Shortcut:** λ_Ar/λ_He = 2 / 1.5² = 2 / 2.25 = 8/9 = 0.89!

</details>

---

### PH-THM-009 — Two-Level Canonical Partition Function (Official PYQ 2022 Q3)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

A classical gas of N non-interacting molecules is in equilibrium at temperature T. Each molecule has two energy levels: −ε and +ε. The mean energy of the gas is:

- (A) 0
- (B) Nε tanh(ε / k_BT)
- (C) −Nε tanh(ε / k_BT)
- (D) 2ε

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 In Simple Terms (Plain Intuition):** At freezing cold, every molecule sits lazily on the bottom floor (energy −ε). At blazing hot, they split 50–50 between bottom and top (average energy 0). The smooth hyperbolic curve −ε tanh(ε/k_BT) bridges both extremes!

**🔵 Standard Terminology (Exam-Grade):** Canonical partition function Z₁ = e^{βε} + e^{−βε} = 2 cosh(βε) yields mean single-particle energy ⟨e⟩ = −∂(ln Z₁)/∂β = −ε tanh(ε/k_BT).

**Step-by-Step Reasoning:**
1. Single-molecule partition function: Z₁ = e^{+βε} + e^{−βε} = 2 cosh(βε), where β = 1/(k_BT).
2. Mean energy per molecule: ⟨e⟩ = −∂(ln Z₁)/∂β = −[ε(e^{βε} − e^{−βε})]/(e^{βε} + e^{−βε}) = −ε tanh(βε).
3. For N independent molecules: ⟨E⟩ = N⟨e⟩ = −Nε tanh(ε / k_BT).

**Why Wrong Options Fail:**
- **(A)** Only true in the T → ∞ limit.
- **(B)** Wrong sign! Mean energy MUST be negative (lower state −ε is favored!).
- **(D)** Not even temperature-dependent!

**⚠️ Exam Trap:** Dropping the minus sign! Always test T → 0: tanh(∞) = 1 ⇒ ⟨E⟩ = −Nε (ground state)!

**⚡ AIR-1 Shortcut:** Check T → 0 limit: only (C) gives −Nε!

</details>

---

### PH-THM-010 — Quantum Statistics Pressure Ranking (Official PYQ 2023 Q30)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

A fixed number N of non-interacting particles occupy a container of volume V at temperature T. If they obey Fermi–Dirac, Bose–Einstein, and Maxwell–Boltzmann statistics, their pressures satisfy:

- (A) P_FD > P_MB > P_BE
- (B) P_FD > P_MB = P_BE
- (C) P_FD > P_BE > P_MB
- (D) P_FD = P_MB = P_BE

![fermi_p](../assets/svg/fermi_p.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Fermions refuse to share a seat, so they push outward hardest (highest pressure!). Bosons love crowding into the same slow seat (lowest pressure!). Classical particles sit cleanly in the middle!

**🔵 Standard Terminology (Exam-Grade):** Quantum exchange statistics induce effective repulsion for fermions (Pauli exclusion) and effective attraction for bosons relative to Maxwell–Boltzmann particles, enforcing P_FD > P_MB > P_BE at fixed (N, V, T).

**Step-by-Step Reasoning:**
1. For non-relativistic 3D ideal gases, P = (2/3)(U/V) for ALL three statistics.
2. Compare total internal energy U at fixed N, V, T:
3. Fermions cannot pile into low-energy states (Pauli exclusion) ⇒ highest U ⇒ highest P_FD.
4. Bosons preferentially occupy the lowest energy state ⇒ lowest U ⇒ lowest P_BE.
5. Therefore: P_FD > P_MB > P_BE.

**Why Wrong Options Fail:**
- **(B)** Bosons definitely differ from MB at low T / high density.
- **(C)** Swaps BE and MB.
- **(D)** Only true in the high-T classical limit.

**⚠️ Exam Trap:** Remember: Fermions = 'social distancing' (higher pressure); Bosons = 'group hug' (lower pressure)!

**⚡ AIR-1 Shortcut:** P_FD > P_MB > P_BE (alphabetical check? Reverse alphabetical inside? Just remember F = Fight = High P, B = Bunch = Low P!).

</details>

---

### PH-THM-011 — Blackbody Energy Density Conversion (Official PYQ 2025 Q48)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `1M` · Relevance `★★★★`

At some temperature T, Planck's frequency energy density is ρ_T(ν) = 8×10⁻¹⁸ J/(m³·Hz) at ν = 3×10¹⁴ Hz. Taking c = 3×10⁸ m/s, the wavelength energy density ρ_T(λ) at the corresponding wavelength λ is ____ ×10² J/(m³·m). (Integer)

![blackbody_wien](../assets/svg/blackbody_wien.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `24`

**🟢 In Simple Terms (Plain Intuition):** Energy per unit frequency isn't the same number as energy per unit wavelength! Multiply by |dν/dλ| = c/λ² (= ν²/c) so the total energy in every color band stays exact!

**🔵 Standard Terminology (Exam-Grade):** By conservation of spectral energy ρ_T(λ)|dλ| = ρ_T(ν)|dν| with ν = c/λ, the Jacobian transformation yields ρ_T(λ) = (ν²/c) ρ_T(ν) = 24 J/m⁴.

**Step-by-Step Reasoning:**
1. Jacobian rule for density transformation: ρ_T(λ) = ρ_T(ν) · |dν/dλ|.
2. Since ν = c/λ, |dν/dλ| = c/λ² = ν² / c.
3. Compute ν²/c = (3×10¹⁴)² / (3×10⁸) = 9×10²⁸ / (3×10⁸) = 3×10²⁰ Hz/m.
4. Multiply: ρ_T(λ) = (8×10⁻¹⁸) × (3×10²⁰) = 24×10² J/(m³·m) ⇒ coefficient = 24.

**⚠️ Exam Trap:** Forgetting the Jacobian c/λ² = ν²/c! Notice units: [J/(m³·Hz)] × [Hz/m] = J/(m³·m) ✓!

**⚡ AIR-1 Shortcut:** ρ(λ) = ρ(ν) × ν² / c = 8×10⁻¹⁸ × 3×10²⁰ = 24×10²!

</details>

---

### PH-THM-012 — Clausius–Clapeyron Equation (JAM 2027 Expected (High-Yield Gap))
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★★`

Water boils at T = 373 K at P = 1 atm with latent heat L = 2.26×10⁶ J/kg. If v_liquid = 10⁻³ m³/kg and v_vapor = 1.67 m³/kg, estimate the boiling-point rise ΔT (in K) when pressure increases by ΔP = 3.5 kPa. (Round to 2 decimal places)

![phase1](../assets/svg/phase1.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.96`

**🟢 In Simple Terms (Plain Intuition):** Squeezing water raises its boiling point because steam takes up way more room than liquid water! Clausius–Clapeyron simply links extra pressure ΔP straight to the temperature jump ΔT.

**🔵 Standard Terminology (Exam-Grade):** The Clausius–Clapeyron equation dP/dT = L / (T Δv) gives ΔT ≈ (T Δv / L) ΔP = 0.96 K for the given pressure rise.

**Step-by-Step Reasoning:**
1. Clausius–Clapeyron: ΔT / ΔP ≈ T (v_v − v_l) / L.
2. Volume change: Δv = 1.67 − 0.001 = 1.669 m³/kg.
3. Compute ΔT = (373 × 1.669 × 3500) / (2.26×10⁶) = 2,178,879.5 / 2,260,000 ≈ 0.964 K ≈ 0.96 K.

**⚠️ Exam Trap:** Converting ΔP to Pascals (3.5 kPa = 3500 Pa) — mixing kPa with J/kg causes a 1000× error!

**⚡ AIR-1 Shortcut:** ΔT = T Δv ΔP / L (all SI: K, m³/kg, Pa, J/kg)!

</details>

---

### PH-THM-013 — Carnot Cycle on T–S Diagram (Official PYQ 2026 Q29)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

In a Carnot cycle A→B (isothermal expansion at T₁ from V₁ to V₂), B→C (adiabatic expansion to T₂), C→D (isothermal compression at T₂), D→A (adiabatic compression back to T₁). Using sign convention W_on = −∫PdV (or standard W_by = +∫PdV), which statement is exact for W_AB?

- (A) W_on = −n R T₁ ln(V₂ / V₁)  [i.e. gas expands & does work]
- (B) W_BC = 0
- (C) W_CD = −n R T₁ ln(V₂ / V₁)
- (D) W_DA = 0

![carnot](../assets/svg/carnot.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** On a T–S graph, constant temperature is a flat horizontal line and constant entropy (adiabatic) is a straight vertical line — so an entire Carnot cycle is literally just a neat rectangle!

**🔵 Standard Terminology (Exam-Grade):** A reversible Carnot cycle maps to a rectangle on the T–S plane bounded by isotherms T₁, T₂ and isentropes S_A, S_B; enclosed area equals net work W = (T₁ − T₂)(S_B − S_A).

**Step-by-Step Reasoning:**
1. Isothermal AB (T₁, ΔU = 0): W_on = −∫_{V₁}^{V₂} (nRT₁/V) dV = −nRT₁ ln(V₂/V₁) ⇒ (A) TRUE!
2. Adiabatic BC (Q = 0): W_BC = −ΔU ≠ 0 (temperature drops T₁ → T₂!) ⇒ (B) FALSE.
3. Isothermal CD runs at cold temperature T₂ (NOT T₁!), so W_CD = +nRT₂ ln(V₂/V₁) ⇒ (C) FALSE.
4. Adiabatic DA (Q = 0): W_DA = −ΔU ≠ 0 (temperature rises T₂ → T₁!) ⇒ (D) FALSE.

**Why Wrong Options Fail:**
- **(B)** Confuses Q = 0 with W = 0!
- **(C)** Uses wrong temperature T₁ instead of T₂!
- **(D)** Confuses Q = 0 with W = 0!

**⚠️ Exam Trap:** Always distinguish Q = 0 (adiabatic) from W = 0 (isochoric) — and check sign convention (work BY vs work ON)!

**⚡ AIR-1 Shortcut:** Adiabats have Q = 0 (vertical on T–S), NEVER W = 0! Kills (B) & (D) immediately!

</details>

---

### PH-THM-014 — Ideal Gas Entropy & Internal Energy (Official PYQ 2026 Q37)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

Consider an ideal gas with entropy S, constant molar heat capacity C_V, pressure P, and volume V. Which statement(s) is/are true?

- (A) Internal energy U depends ONLY on temperature T
- (B) At constant T, entropy S varies linearly with ln V (ΔS ∝ ln V)
- (C) Entropy S is always identically zero
- (D) Internal energy U depends on both T and P

![carnot](../assets/svg/carnot.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,B`

**🟢 In Simple Terms (Plain Intuition):** For an ideal gas, internal energy U only cares about temperature T (never volume!), while entropy S grows logarithmically when you heat it up (ln T) or give it more room to spread out (ln V).

**🔵 Standard Terminology (Exam-Grade):** For a constant-C_V ideal gas, U(T) = nC_V T + const and S(T,V) = nC_V ln T + nR ln V + const; adiabatic reversible processes obey TV^{γ−1} = const (ΔS = 0).

**Step-by-Step Reasoning:**
1. For an ideal gas (∂U/∂V)_T = T(∂P/∂T)_V − P = T(nR/V) − P = 0 ⇒ U = U(T) only ⇒ (A) TRUE, (D) FALSE.
2. From TdS = dU + PdV = nC_V dT + (nRT/V)dV ⇒ S = nC_V ln T + nR ln V + S₀ ⇒ at constant T, ΔS ∝ ln V ⇒ (B) TRUE.
3. S = 0 only at T → 0 for a perfect crystal (3rd law), never for an ideal gas at T > 0 ⇒ (C) FALSE.

**Why Wrong Options Fail:**
- **(C)** False (entropy > 0).
- **(D)** False for ideal gas (true only for real gases).

**⚠️ Exam Trap:** Check the wording 'assuming C_V is constant': gives S = nC_V ln T + nR ln V + const!

**⚡ AIR-1 Shortcut:** Ideal gas = U(T) only & ΔS_iso = nR ln(V₂/V₁)!

</details>

---

### PH-THM-015 — Reversible Isothermal Heat Transfer (Official PYQ 2026 Q45)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

One mole of an ideal gas expands reversibly and isothermally from V_i = 1.5×10⁻⁵ m³ to V_f = 1.6×10⁻⁵ m³ at T = 273 K. The heat absorbed is Q = α·R (R = universal gas constant). The value of α is ____. (Round to 1 decimal place)

![carnot](../assets/svg/carnot.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `17.6`

**🟢 In Simple Terms (Plain Intuition):** At steady temperature, an ideal gas has zero change in internal energy — so every joule of heat poured in turns straight into expansion work: Q = nRT ln(V_f/V_i)!

**🔵 Standard Terminology (Exam-Grade):** Along a reversible isotherm (ΔU = 0), the first law gives Q = W = nRT ln(V_f/V_i) = (1)(8.314)(273) ln(1.6/1.5) ≈ 17.6 J.

**Step-by-Step Reasoning:**
1. Ratio: V_f / V_i = 1.6 / 1.5 = 16/15 = 1.06667.
2. Natural log: ln(16/15) = 0.064539.
3. Heat transfer: Q = 1 · R · 273 × 0.064539 = 17.619 R ⇒ α = 17.6 (matches official key 16.5–18.5!).

**⚠️ Exam Trap:** Using log₁₀ instead of natural log ln gives 7.65 instead of 17.6!

**⚡ AIR-1 Shortcut:** Small ΔV/V: ln(1 + 1/15) ≈ 1/15 − 1/450 = 0.0644 ⇒ 273 × 0.0644 = 17.6!

</details>

---

### PH-THM-016 — Diathermic Equilibrium & Equipartition (Official PYQ 2026 Q47)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

Two systems separated by a diathermic wall have U₁ = (3/2) N₁ R T₁ and U₂ = (5/2) N₂ R T₂, with N₁ = 3, N₂ = 2. Total energy in equilibrium (T₁ = T₂ = T) is U_tot = 1500 J. Find U₁ (in J, nearest integer).

![mb_dist](../assets/svg/mb_dist.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `711`

**🟢 In Simple Terms (Plain Intuition):** When two gases touch through a heat-conducting wall, they just share total energy according to their heat capacity size (3×3 = 9 parts vs 5×2 = 10 parts) — you don't even need to calculate T!

**🔵 Standard Terminology (Exam-Grade):** Equipartition assigns constant heat capacities C₁ = (3/2)N₁R and C₂ = (5/2)N₂R. Thermal equilibrium equalizes T, partitioning energy proportionally: U₁ = U_tot [C₁/(C₁ + C₂)] = 1500 × (9/19) ≈ 711 J.

**Step-by-Step Reasoning:**
1. C₁ = (3/2)(3) R = 4.5 R.
2. C₂ = (5/2)(2) R = 5.0 R.
3. Total: C₁ + C₂ = 9.5 R.
4. Share of system 1: U₁ = U_tot × (4.5 / 9.5) = 1500 × (9/19) = 710.53 J ≈ 711 J (matches official key 709–712!).

**⚠️ Exam Trap:** Never need to compute R or T — it's just a weighted ratio 9 : 10!

**⚡ AIR-1 Shortcut:** U₁ : U₂ = 3(3) : 5(2) = 9 : 10 ⇒ U₁ = 1500 × 9/19 = 711 J!

</details>

---

### PH-THM-017 — Entropy of Disordered Spins (Official PYQ 2023 Q5)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

A system has N spins, each able to occupy 4 equally probable states. The entropy difference ΔS = S_disordered − S_ordered (ordered has Ω = 1) is:

- (A) 2N k_B ln 2
- (B) N k_B ln 2
- (C) 4 k_B ln N
- (D) 2N k_B ln 4

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Each spin has 4 choices, so N spins have 4^N total patterns! Take the log of 4^N (= 2N ln 2) and multiply by k_B — ordered state only has 1 pattern (ln 1 = 0).

**🔵 Standard Terminology (Exam-Grade):** By Boltzmann's entropy formula S = k_B ln Ω, Ω_dis = 4^N and Ω_ord = 1 yield ΔS = k_B ln(4^N) = 2N k_B ln 2.

**Step-by-Step Reasoning:**
1. Ordered state: all spins locked in 1 pattern ⇒ Ω_ord = 1 ⇒ S_ord = k_B ln 1 = 0.
2. Disordered state: 4 choices per spin × N spins ⇒ Ω_dis = 4^N.
3. Entropy: S_dis = k_B ln(4^N) = N k_B ln(2²) = 2N k_B ln 2.

**Why Wrong Options Fail:**
- **(B)** Only for 2-state (spin-½) system!
- **(C)** Confuses 4^N with N^4.
- **(D)** Double-counts: ln(4^N) = 2N ln 2, not 2N ln 4.

**⚠️ Exam Trap:** Check the power: 4^N has ln(4^N) = 2N ln 2 (NOT N ln 2, which is for 2^N!).

**⚡ AIR-1 Shortcut:** 4 = 2² ⇒ S = k_B ln(4^N) = 2N k_B ln 2!

</details>

---

### PH-THM-018 — 3-Level Canonical Mean Energy (Official PYQ 2023 Q27)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

Particles occupy three non-degenerate states: 0 meV, 1 meV, and 2 meV. At T = 300 K (k_B = 0.086 meV/K), the mean energy ⟨E⟩ (in meV) is closest to:

- (A) 0.12
- (B) 0.97
- (C) 1.32
- (D) 1.82

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** Notice room-temp thermal energy (25.8 meV) is HUGE compared to the tiny gaps (0, 1, 2 meV)! So all three shelves are almost equally crowded, putting average energy just a hair under 1.00 meV!

**🔵 Standard Terminology (Exam-Grade):** Canonical expectation ⟨E⟩ = (∑ E_i e^{−βE_i})/(∑ e^{−βE_i}) with β⁻¹ = k_BT = 25.8 meV yields ⟨E⟩ ≈ 0.97 meV.

**Step-by-Step Reasoning:**
1. Thermal energy: k_BT = 0.086 × 300 = 25.8 meV ⇒ β = 1/25.8 = 0.03876 meV⁻¹.
2. Boltzmann weights: w₀ = e⁰ = 1, w₁ = e^{−0.03876} = 0.9620, w₂ = e^{−0.07752} = 0.9254.
3. Partition function: Z = 1 + 0.9620 + 0.9254 = 2.8874.
4. Mean energy: ⟨E⟩ = [0(1) + 1(0.9620) + 2(0.9254)] / 2.8874 = 2.8128 / 2.8874 = 0.974 meV ≈ 0.97 meV.

**Why Wrong Options Fail:**
- **(A)** Way too low (would require T ≪ 10 K!).
- **(C)** IMPOSSIBLE! ⟨E⟩ must be STRICTLY ≤ 1.00 meV for any positive T!
- **(D)** IMPOSSIBLE (> 1.00 meV requires negative T!).

**⚠️ Exam Trap:** Because k_BT = 25.8 meV ≫ 2 meV, options (C) and (D) are physically impossible and (A) is absurdly cold — you get (B) 0.97 meV in 2 seconds!

**⚡ AIR-1 Shortcut:** High-T limit (T→∞): ⟨E⟩ → 1.00 meV from below → ONLY (B) 0.97 meV is possible!

</details>

---

### PH-THM-019 — Blackbody (Wien + Stefan–Boltzmann) (Official PYQ 2023 Q31)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

A blackbody's spectral energy density u_T(λ) peaks at λ_max. If its absolute temperature T is doubled (T → 2T), which statement(s) is/are correct?

- (A) Peak shifts to λ_max / 2
- (B) Peak shifts to 2 λ_max
- (C) Total area under u_T(λ) becomes 16× original
- (D) Total area under u_T(λ) becomes 8× original

![blackbody_wien](../assets/svg/blackbody_wien.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,C`

**🟢 In Simple Terms (Plain Intuition):** Double a glowing object's Kelvin temperature and its peak color shifts to HALF the wavelength (hotter = bluer!), while its total radiated power EXPLODES by 2⁴ = 16 times!

**🔵 Standard Terminology (Exam-Grade):** By Wien's displacement law (λ_max T = b), T → 2T halves λ_max; by Stefan–Boltzmann's law (u = aT⁴), total energy density scales by 2⁴ = 16.

**Step-by-Step Reasoning:**
1. Wien's displacement law: λ_max' = b / (2T) = λ_max / 2 ⇒ (A) TRUE, (B) FALSE.
2. Area under u_T(λ) vs λ = total energy density u = a T⁴ ⇒ u' / u = (2T/T)⁴ = 16 ⇒ (C) TRUE, (D) FALSE.

**Why Wrong Options Fail:**
- **(B)** Hotter objects emit shorter, not longer, peak wavelengths.
- **(D)** 2³ = 8 instead of 2⁴ = 16.

**⚠️ Exam Trap:** Don't confuse peak HEIGHT (∝ T⁵!) with total AREA (∝ T⁴!)!

**⚡ AIR-1 Shortcut:** λ_max ∝ T⁻¹ (÷2), Area ∝ T⁴ (×16), Peak height ∝ T⁵ (×32)!

</details>

---

### PH-THM-020 — Carnot Cycle Isothermal Volume Ratio (Official PYQ 2022 Q43)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★`

An ideal gas cycle has two isotherms AB (T₁) and CD (T₂ < T₁) connected by two adiabats BC and DA. If V_C / V_B = 2, then V_D / V_A = ____. (Integer)

![carnot](../assets/svg/carnot.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `2`

**🟢 In Simple Terms (Plain Intuition):** In any Carnot rectangle, the two straight vertical adiabats connect the exact same pair of temperatures T₁ and T₂ — which forces the expansion ratio on the hot side to match the compression ratio on the cold side!

**🔵 Standard Terminology (Exam-Grade):** Along adiabats T₁V_B^{γ−1} = T₂V_C^{γ−1} and T₁V_A^{γ−1} = T₂V_D^{γ−1}; dividing yields V_B/V_A = V_C/V_D (and V_C/V_B = V_D/V_A = 2).

**Step-by-Step Reasoning:**
1. Adiabat BC: T₁ V_B^{γ−1} = T₂ V_C^{γ−1} ⇒ (V_C / V_B)^{γ−1} = T₁ / T₂.
2. Adiabat DA: T₁ V_A^{γ−1} = T₂ V_D^{γ−1} ⇒ (V_D / V_A)^{γ−1} = T₁ / T₂.
3. Equate: V_D / V_A = V_C / V_B = 2!

**⚠️ Exam Trap:** Notice this is also equivalent to V_B/V_A = V_C/V_D (Carnot's equal expansion/compression ratio law!).

**⚡ AIR-1 Shortcut:** Carnot rectangle on ln V – ln T: opposite sides have equal ratios ⇒ V_D/V_A = V_C/V_B = 2!

</details>

---

### PH-THM-021 — Isothermal Expansion (ΔS, ΔU, ΔF) (Official PYQ 2022 Q14)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

An ideal gas expands isothermally at temperature T to twice its initial volume (V → 2V). For changes in entropy ΔS, internal energy ΔU, and Helmholtz free energy ΔF:

- (A) ΔS < 0, ΔU > 0, ΔF < 0
- (B) ΔS > 0, ΔU = 0, ΔF < 0
- (C) ΔS < 0, ΔU = 0, ΔF > 0
- (D) ΔS > 0, ΔU > 0, ΔF = 0

![carnot](../assets/svg/carnot.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** Constant temperature means ΔU = 0! Spreading into double the room increases entropy by +nR ln 2, which automatically pulls Helmholtz free energy F = U − TS DOWN by −nRT ln 2!

**🔵 Standard Terminology (Exam-Grade):** For an isothermal ideal-gas doubling (V → 2V): ΔU = 0, ΔS = nR ln 2 > 0, and ΔF = ΔU − TΔS = −nRT ln 2 < 0.

**Step-by-Step Reasoning:**
1. ΔU = nC_V ΔT = 0 (since ΔT = 0).
2. ΔS = nR ln(2V / V) = +nR ln 2 > 0.
3. ΔF = ΔU − TΔS = 0 − nRT ln 2 < 0.

**Why Wrong Options Fail:**
- **(A)** Expansion increases entropy.
- **(C)** Signs flipped.
- **(D)** Ideal gas ΔU = 0 at const T.

**⚠️ Exam Trap:** Forgetting ΔF = −nRT ln(V₂/V₁) < 0 (free energy decreases as spontaneous expansion occurs!).

**⚡ AIR-1 Shortcut:** ΔU = 0, ΔS > 0, ΔF = −TΔS < 0 → (B)!

</details>

---

### PH-THM-022 — Mean Free Path Distribution (Official PYQ 2022 Q15)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

In a dilute gas, the number of molecules with free path ≥ x is N(x) = N₀ e^{−x/λ}. The fraction with free path between λ and 2λ is:

- (A) 1/e
- (B) e − 1/e
- (C) e⁻¹ − e
- (D) (e − 1) / e²

![mb_dist](../assets/svg/mb_dist.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 In Simple Terms (Plain Intuition):** N(x)/N₀ is simply the fraction surviving at least distance x! So the fraction stopping BETWEEN λ and 2λ is just (survivors at λ) minus (survivors at 2λ) = e⁻¹ − e⁻²!

**🔵 Standard Terminology (Exam-Grade):** For exponential survival distribution P(X ≥ x) = e^{−x/λ}, the probability in interval [λ, 2λ] is P(λ ≤ X ≤ 2λ) = e⁻¹ − e⁻².

**Step-by-Step Reasoning:**
1. Fraction ≥ λ: e^{−λ/λ} = e⁻¹.
2. Fraction ≥ 2λ: e^{−2λ/λ} = e⁻².
3. Fraction in [λ, 2λ]: e⁻¹ − e⁻² = (e − 1) / e² (≈ 0.368 − 0.135 = 0.233).

**Why Wrong Options Fail:**
- **(A)** Fraction ≥ λ (all the way to ∞!).
- **(B)** > 1 (impossible fraction!).
- **(C)** Negative (impossible fraction!).

**⚠️ Exam Trap:** Positive probability check: e ≈ 2.718 instantly kills (B) (> 2) and (C) (< 0)!

**⚡ AIR-1 Shortcut:** N(λ) − N(2λ) = e⁻¹ − e⁻² = (e−1)/e²!

</details>

---

### PH-THM-023 — Free Expansion vs Adiabatic (Official PYQ 2021 Q32)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

An isolated ideal gas (P₁, V₁) undergoes Joule FREE expansion into vacuum to (P₂, V₂). Identify the correct statement(s):

- (A) This is an adiabatic process (Q = 0)
- (B) P₁V₁ = P₂V₂
- (C) P₁V₁^γ = P₂V₂^γ
- (D) This is an isobaric process

![carnot](../assets/svg/carnot.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,B`

**🟢 In Simple Terms (Plain Intuition):** In free expansion into a vacuum, the gas pushes against nothing (zero work!) and no heat enters (isolated!) — so energy and temperature stay flat! Still, it's irreversible, so entropy shoots UP!

**🔵 Standard Terminology (Exam-Grade):** Joule free expansion has Q = W = 0 ⇒ ΔU = 0 ⇒ ΔT = 0 for an ideal gas; because expansion into vacuum is irreversible, ΔS = nR ln(V₂/V₁) > 0.

**Step-by-Step Reasoning:**
1. Isolated container ⇒ Q = 0 (adiabatic!) ⇒ (A) TRUE.
2. Expanding into vacuum ⇒ P_ext = 0 ⇒ W = 0 ⇒ ΔU = Q − W = 0 ⇒ T₂ = T₁ ⇒ P₁V₁ = P₂V₂ ⇒ (B) TRUE.
3. Process is wildly IRREVERSIBLE ⇒ P₁V₁^γ = P₂V₂^γ does NOT apply! ⇒ (C) FALSE.
4. Pressure drops sharply (V₂ > V₁ ⇒ P₂ < P₁) ⇒ NOT isobaric ⇒ (D) FALSE.

**Why Wrong Options Fail:**
- **(C)** BIGGEST thermo trap! PV^γ = const requires REVERSIBLE + adiabatic.
- **(D)** P drops.

**⚠️ Exam Trap:** Free expansion is adiabatic (Q=0) AND isothermal (T₁=T₂), yet IRREVERSIBLE (ΔS = nR ln(V₂/V₁) > 0)!

**⚡ AIR-1 Shortcut:** Free expansion: Q=0, W=0, ΔU=0, ΔT=0, P₁V₁=P₂V₂!

</details>

---

### PH-THM-024 — Gas Mixture Specific Heat Ratio (Official PYQ 2020 Q38)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

1 mole of ideal gas with γ₁ = 1.6 is mixed with 1 mole of ideal gas with γ₂ = 1.4. Which statement(s) is/are correct for the mixture?

- (A) C_V / R ≈ 2.08
- (B) C_P / R ≈ 2.90
- (C) C_P / C_V ≈ 1.48
- (D) C_P / C_V ≈ 1.52

![carnot](../assets/svg/carnot.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,C`

**🟢 In Simple Terms (Plain Intuition):** Never average γ directly! Convert each gas to its heat capacity C_V = R/(γ − 1), average those by moles, add 1R for C_P, then divide C_P/C_V to get the true mixture γ!

**🔵 Standard Terminology (Exam-Grade):** Molar heat capacities add extensively: C_V,mix = (n₁C_V1 + n₂C_V2)/(n₁+n₂) = 2.083R, C_P,mix = C_V,mix + R = 3.083R, yielding γ_mix = C_P,mix/C_V,mix = 1.48.

**Step-by-Step Reasoning:**
1. Gas 1 (γ₁ = 1.6): C_V1 = R / (1.6 − 1) = R / 0.6 = 1.6667 R.
2. Gas 2 (γ₂ = 1.4): C_V2 = R / (1.4 − 1) = R / 0.4 = 2.5000 R.
3. Equal moles mixture: C_V,mix = (1.6667 + 2.5000)/2 · R = 2.0833 R ⇒ (A) TRUE!
4. Mayer's law: C_P,mix = C_V,mix + R = 3.0833 R (NOT 2.90 R!) ⇒ (B) FALSE.
5. Mixture γ: C_P / C_V = 3.0833 / 2.0833 = 1.480 ⇒ (C) TRUE, (D) FALSE.

**Why Wrong Options Fail:**
- **(B)** Wrong (must equal C_V/R + 1 = 3.08!).
- **(D)** Wrong ratio.

**⚠️ Exam Trap:** Averaging γ directly gives (1.6+1.4)/2 = 1.50 — WRONG! Always average C_V!

**⚡ AIR-1 Shortcut:** C_V/R = 1/(γ−1): avg(1.67, 2.50) = 2.08 ⇒ γ_mix = 3.08/2.08 = 1.48!

</details>

---

### PH-THM-025 — Entropy with Constant Reservoir (Official PYQ 2020 Q57)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

A body (constant heat capacity C_P) at temperature T is placed in contact with a huge reservoir at 2T until equilibrium is reached at constant pressure. The total entropy change ΔS_universe / C_P is ____. (Round to 2 decimal places)

![carnot](../assets/svg/carnot.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.19`

**🟢 In Simple Terms (Plain Intuition):** The body warms smoothly from T to 2T (entropy +C_P ln 2), while the huge ocean stays at 2T and gives up heat C_P T (entropy −½C_P). Add them: +0.693 − 0.500 = +0.193 C_P!

**🔵 Standard Terminology (Exam-Grade):** ΔS_body = ∫_T^{2T} (C_P/T') dT' = C_P ln 2 and ΔS_res = −Q/(2T) = −C_P/2; total universe entropy increase is ΔS_univ/C_P = ln 2 − 0.5 ≈ 0.19.

**Step-by-Step Reasoning:**
1. Body entropy change: ΔS_body = ∫_T^{2T} (C_P dT')/T' = C_P ln 2 = +0.6931 C_P.
2. Heat absorbed by body = C_P(2T − T) = +C_P T ⇒ reservoir loses −C_P T at constant 2T.
3. Reservoir entropy change: ΔS_res = −C_P T / (2T) = −0.5000 C_P.
4. Total universe entropy change: ΔS_tot / C_P = ln 2 − 0.5 = 0.6931 − 0.5 = +0.1931 ≈ 0.19.

**⚠️ Exam Trap:** Check 2nd law: ΔS_tot = +0.193 C_P > 0 ✓ (never negative!).

**⚡ AIR-1 Shortcut:** ΔS/C_P = ln(2) − 1/2 = 0.693 − 0.5 = 0.19!

</details>

---

### PH-THM-026 — Sequential Thermal Reservoirs (Official PYQ 2025 Q53)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★★`

1 kg of water (c = 1 cal/(g·K), so C = 1000 cal/K) at 27°C (300 K) contacts a reservoir at 37°C (310 K) until equilibrium, then contacts a reservoir at 47°C (320 K) until equilibrium. Total entropy change of the UNIVERSE (water + both reservoirs) is ____ cal/K. (Round to 2 decimal places)

![carnot](../assets/svg/carnot.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `1.03`

**🟢 In Simple Terms (Plain Intuition):** Heating water in two gentler steps (300→310→320 K) wastes way less entropy than dunking straight into 320 K! Compute water's total entropy gain minus each reservoir's loss at its own fixed Kelvin temperature.

**🔵 Standard Terminology (Exam-Grade):** Because entropy is a state function, ΔS_water = C ln(320/300) = +64.54 cal/K. Subtracting reservoir losses (10000/310 + 10000/320) yields ΔS_univ = +1.03 cal/K.

**Step-by-Step Reasoning:**
1. ΔS_water = 1000 ln(320 / 300) = 1000 × 0.0645385 = +64.539 cal/K.
2. Reservoir 1 (310 K) supplies 1000×(310−300) = 10,000 cal ⇒ ΔS₁ = −10000 / 310 = −32.258 cal/K.
3. Reservoir 2 (320 K) supplies 1000×(320−310) = 10,000 cal ⇒ ΔS₂ = −10000 / 320 = −31.250 cal/K.
4. Total ΔS_univ = 64.539 − 32.258 − 31.250 = +1.031 cal/K ≈ 1.03 cal/K! (Notice how staging cut ΔS_univ in HALF vs jumping straight 300→320 K which gives 2.04 cal/K!)

**⚠️ Exam Trap:** Using Celsius (27, 37, 47) instead of Kelvin (300, 310, 320) completely destroys the answer!

**⚡ AIR-1 Shortcut:** ΔS_univ = 1000 [ln(320/300) − 10/310 − 10/320] = 1.03 cal/K!

</details>

---

### PH-THM-027 — Unconventional EOS Entropy (U = PV) (Official PYQ 2022 Q28)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

A thermodynamic system has internal energy U = PV and pressure P = c T² (c = const). Its entropy S is proportional to:

- (A) UV
- (B) U/V
- (C) V/U
- (D) √(UV)

![thermo_square](../assets/svg/thermo_square.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 In Simple Terms (Plain Intuition):** Smartest exam trick ever: entropy doubles if you double both energy AND volume! Check the four options — only √(UV) doubles when you double both U and V!

**🔵 Standard Terminology (Exam-Grade):** Substituting U = PV and P = cT² into dS = (dU + PdV)/T yields the exact differential dS = √c d[2√(UV)] ⇒ S ∝ √(UV) (consistent with degree-1 extensivity).

**Step-by-Step Reasoning:**
1. Since U = PV and P = cT²: U = cT² V ⇒ T = √(U / (cV)).
2. Substitute into dS = (dU + PdV)/T = (dU + (U/V)dV) / √(U/(cV)) = √c · [√V/√U dU + √U/√V dV].
3. Recognize exact differential: d[2√(UV)] = (√V/√U)dU + (√U/√V)dV!
4. Therefore S = 2√c · √(UV) ∝ √(UV)!

**Why Wrong Options Fail:**
- **(A)** Fails extensivity (if U→2U, V→2V, S must → 2S, NOT 4S!).
- **(B)** Fails extensivity (S must be homogeneous degree 1!).
- **(C)** Fails extensivity!

**⚠️ Exam Trap:** GENIUS EXTENSIVITY SHORTCUT! Entropy S is extensive: scale (U, V) → (λU, λV) ⇒ S MUST scale as λ¹! Check options: (A) λ², (B) λ⁰, (C) λ⁰, (D) √(λ²) = λ¹ ✓!

**⚡ AIR-1 Shortcut:** Scale (U, V) → (2U, 2V): S must double! ONLY (D) √(UV) doubles — solved in 1 second!

</details>

---

### PH-THM-028 — van der Waals Critical Point (JAM 2027 Expected (High-Yield Gap))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

For a van der Waals gas (P + a/v²)(v − b) = RT, the critical compressibility factor Z_c = P_c v_c / (R T_c) equals:

- (A) 1/2
- (B) 3/8
- (C) 8/27
- (D) 1/3

![vdw_isotherm](../assets/svg/vdw_isotherm.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** At the critical point of a real gas, the bumpy S-curve flattens out completely! Plug the famous trio v_c = 3b, P_c = a/(27b²), RT_c = 8a/(27b) into Z_c = P_c v_c/(RT_c) — every constant cancels to 3/8!

**🔵 Standard Terminology (Exam-Grade):** Enforcing (∂P/∂v)_T = (∂²P/∂v²)_T = 0 on the van der Waals EOS gives universal critical compressibility factor Z_c = P_c v_c/(RT_c) = 3/8 = 0.375.

**Step-by-Step Reasoning:**
1. v_c = 3b.
2. P_c = a / (27b²).
3. R T_c = 8a / (27b).
4. Z_c = P_c v_c / (R T_c) = [(a/27b²)(3b)] / [8a/(27b)] = 3 / 8 = 0.375 (universal constant!).

**Why Wrong Options Fail:**
- **(A)** Wrong.
- **(C)** That's the factor inside T_c = (8/27)(a/Rb).
- **(D)** Wrong.

**⚠️ Exam Trap:** Memorize ALL 4: v_c = 3b, P_c = a/(27b²), T_c = 8a/(27Rb), Z_c = 3/8!

**⚡ AIR-1 Shortcut:** Plug v_c=3b, P_c=a/27b², RT_c=8a/27b ⇒ 27 cancels, leaves 3/8!

</details>

---
