# Question Bank #2: Oscillations, Waves & Optics

> **28 Core Bespoke Solved Questions** (Official JAM PH PYQs 2020–2026 + JAM 2027 Expected) &nbsp;|&nbsp; **Weightage:** 15.6% &nbsp;|&nbsp; **+ 1,250 Verified Drills:** [02_oscillations_waves_optics_drills.md](../drills-md/02_oscillations_waves_optics_drills.md)

### PH-OPT-001 — Optical Rotation (Official PYQ 2026 Q1)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

Light of wavelength λ = 632 nm passes through an optically active medium of thickness d = 20 cm, exhibiting an optical rotation of θ = 18°. The magnitude of |n_L − n_R| (difference in refractive indices for LCP and RCP light) is:

- (A) 1.81×10⁻⁵
- (B) 3.16×10⁻⁷
- (C) 3.62×10⁻⁵
- (D) 6.32×10⁻⁷

![malus_brewster](../assets/svg/malus_brewster.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 Core Intuition (Why This Works):** Linearly polarized light is a 50-50 mix of left and right circularly polarized waves. If one travels slightly faster, the polarization plane rotates by θ = (πd/λ)|n_L − n_R| radians!

**Step-by-Step Reasoning:**
1. Convert θ to radians FIRST: θ = 18° × (π/180°) = π/10 rad.
2. Convert units to meters: d = 0.20 m, λ = 632×10⁻⁹ m.
3. Apply optical rotation formula: θ = (πd/λ)|n_L − n_R|.
4. Notice π cancels cleanly! 1/10 = (0.20 / 632×10⁻⁹)|n_L − n_R|.
5. Solve: |n_L − n_R| = (632×10⁻⁹) / (10 × 0.20) = 632×10⁻⁹ / 2 = 3.16×10⁻⁷.

**Why Wrong Options Fail:**
- **(A)** 1.81×10⁻⁵ comes from forgetting to convert 18° to radians (multiplying by 18/π ≈ 57.3× too big)!
- **(C)** Forgets conversion AND factor of 2.
- **(D)** 6.32×10⁻⁷ misses the factor of 2 (using 2πd/λ instead of πd/λ).

**⚠️ Exam Trap:** Option (A) is a classic degree-vs-radian trap! Remember 18° = π/10 rad so π cancels cleanly.

**⚡ AIR-1 Shortcut:** θ = (π/10) = πdΔn/λ ⇒ Δn = λ/(10d) = 632 nm / 2 m = 3.16×10⁻⁷!

</details>

---

### PH-OPT-002 — Michelson Interferometer & Coherence (Official PYQ 2026 Q53)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

A light source with spectral linewidth Δν = 10¹⁰ Hz is used in a Michelson interferometer (c = 3×10⁸ m/s). Initially both arms are equal. The minimum distance d that mirror M₁ must be moved for the interference pattern to completely disappear is ____ cm. (Round to 1 decimal place)

![thin_film_wedge](../assets/svg/thin_film_wedge.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `1.5`

**🟢 Core Intuition (Why This Works):** A light wave only stays in phase with itself over its coherence length L_c = c/Δν. Because moving a Michelson mirror by d adds a ROUND-TRIP path difference of 2d, fringes vanish when 2d = L_c!

**Step-by-Step Reasoning:**
1. Coherence time: τ_c = 1/Δν = 10⁻¹⁰ s.
2. Coherence length: L_c = c τ_c = (3×10⁸ m/s)(10⁻¹⁰ s) = 0.03 m = 3.0 cm.
3. In a Michelson interferometer, moving mirror M₁ by distance d changes the optical path difference by Δx = 2d (there and back!).
4. Fringes disappear when Δx = L_c ⇒ 2d = 3.0 cm ⇒ d = 1.5 cm.

**⚠️ Exam Trap:** Writing d = L_c = 3.0 cm and forgetting the factor of 2 for the round-trip beam in a Michelson interferometer!

**⚡ AIR-1 Shortcut:** d_min = c / (2Δν) = 3×10⁸ / (2×10¹⁰) = 0.015 m = 1.5 cm!

</details>

---

### PH-OPT-003 — Thin-Film Interference (Official PYQ 2026 Q55)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★★`

On a thin water film (n = 1.33) in air, two beams λ₁ = 0.64 μm and λ₂ = 0.40 μm are incident at angle i = 30°. λ₁ shows maximum reflection while λ₂ shows zero reflection. The minimum thickness t of the film (in μm) is ____. (Round to 2 decimal places)

![thin_film_wedge](../assets/svg/thin_film_wedge.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.66 (range 0.61–0.71)`

**🟢 Core Intuition (Why This Works):** First compute the refracted angle r inside water using Snell's law! Then match the reflected-bright condition for λ₁ with the reflected-dark condition for λ₂ simultaneously.

**Step-by-Step Reasoning:**
1. Snell's law: sin r = sin 30° / 1.33 = 0.5 / 1.33 = 0.3759 ⇒ cos r = √(1 − sin²r) = 0.9267.
2. For a water film in air (denser film surrounded by air): bright reflection is 2nt cos r = (2m₁ + 1)(λ₁/2); dark reflection is 2nt cos r = m₂ λ₂.
3. Notice λ₁/λ₂ = 0.64/0.40 = 8/5. Set (2m₁ + 1)(0.32) = m₂(0.40) ⇒ (2m₁ + 1) × 4 = 5 m₂.
4. Smallest integers: m₂ = 4 and 2m₁ + 1 = 5 (m₁ = 2) ⇒ 2nt cos r = 4 × 0.40 = 1.60 μm (check λ₁: 1.60/0.64 = 2.5 ✓!).
5. Solve t = 1.60 / (2 × 1.33 × 0.9267) = 1.60 / 2.465 ≈ 0.65 μm (in accepted range 0.61–0.71).

**⚠️ Exam Trap:** Plugging cos 30° instead of cos r from Snell's law!

**⚡ AIR-1 Shortcut:** Find smallest odd multiple of λ₁/2 that equals an integer multiple of λ₂: 5×0.32 = 4×0.40 = 1.60 μm!

</details>

---

### PH-OPT-004 — Rayleigh Criterion (Official PYQ 2026 Q41)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

Taking the human eye pupil diameter D = 2 mm and light wavelength λ = 500 nm, the angular resolution θ_min of the eye in minutes of arc is ____. (Round to 2 decimal places)

![fraunhofer](../assets/svg/fraunhofer.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `1.05 (range 1.01–1.11)`

**🟢 Core Intuition (Why This Works):** A circular pupil diffracts light into an Airy disc. Rayleigh says two stars are just resolved when the center of one lands on the first dark ring of the other: θ = 1.22 λ/D radians.

**Step-by-Step Reasoning:**
1. Compute θ in radians: θ = 1.22 × (500×10⁻⁹ m) / (2×10⁻³ m) = 3.05×10⁻⁴ rad.
2. Convert radians → degrees: 3.05×10⁻⁴ × (180/π) = 0.017475°.
3. Convert degrees → arcminutes (× 60): 0.017475 × 60 = 1.0485′ ≈ 1.05 arcmin.

**⚠️ Exam Trap:** Forgetting 1.22 for circular apertures (giving 0.86′), or stopping at degrees instead of multiplying by 60!

**⚡ AIR-1 Shortcut:** Memorize: 1 rad = 3437.75 arcmin ⇒ 3.05×10⁻⁴ × 3438 = 1.05′!

</details>

---

### PH-OPT-005 — Phase & Group Velocity (Official PYQ 2023 Q19)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

The phase velocity of transverse waves on a 1D crystal with atomic spacing d is v_p = C [sin(kd/2) / (kd/2)]. The group velocity v_g is:

- (A) C[sin(kd/2)/(kd/2) − cos(kd/2)]
- (B) C cos(kd/2)
- (C) C[sin(kd/2)/(kd/2) + cos(kd/2)]
- (D) C sin(kd/2)/(kd/2)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 Core Intuition (Why This Works):** ALWAYS convert v_p back to ω(k) = k·v_p first! The kd in the denominator cancels instantly, making the derivative dω/dk trivial!

**Step-by-Step Reasoning:**
1. Compute angular frequency: ω(k) = k · v_p = k · C [sin(kd/2) / (kd/2)] = (2C/d) sin(kd/2).
2. Differentiate with respect to k to get group velocity:
3. v_g = dω/dk = (2C/d) · (d/2) cos(kd/2) = C cos(kd/2).

**Why Wrong Options Fail:**
- **(A)** Sign/product-rule mistake.
- **(C)** Did not cancel k before differentiating.
- **(D)** Just copies v_p instead of computing dω/dk.

**⚠️ Exam Trap:** Applying v_g = v_p + k dv_p/dk blindly takes 2 minutes and invites algebra errors — computing ω = kv_p takes 5 seconds!

**⚡ AIR-1 Shortcut:** At kd = π (Brillouin zone edge), standing waves form so v_g = 0! Check: only (B) gives cos(π/2) = 0!

</details>

---

### PH-OPT-006 — Polarization & Brewster's Law (Official PYQ 2024 Q7)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★`

A plane EM wave hits an interface between media n₁ = 1.5 and n₂ = 2.0 at Brewster's angle θ_B. The angle α (in degrees) between the reflected ray and the refracted ray is:

- (A) 120°
- (B) 116°
- (C) 90°
- (D) 74°

![malus_brewster](../assets/svg/malus_brewster.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 Core Intuition (Why This Works):** Brewster's angle is physically defined by the exact condition that reflected and refracted rays are perpendicular — so dipoles driven along the refracted electric field cannot radiate along the reflected direction!

**Step-by-Step Reasoning:**
1. At Brewster's angle: tan θ_B = n₂/n₁ = sin θ_B / cos θ_B.
2. By Snell's law: n₁ sin θ_B = n₂ sin θ_t ⇒ sin θ_t = (n₁/n₂) sin θ_B = cos θ_B = sin(90° − θ_B).
3. Thus θ_B + θ_t = 90°.
4. Since reflection angle = θ_B, angle between reflected & refracted rays is α = 180° − (θ_B + θ_t) = 180° − 90° = 90°.

**Why Wrong Options Fail:**
- **(A)** Ignores the fundamental Brewster orthogonality property.
- **(B)** Distractor computed from arctan(2/1.5).
- **(D)** Distractor.

**⚠️ Exam Trap:** Wasting time calculating θ_B = arctan(4/3) = 53.1° on the virtual calculator! It's ALWAYS 90° for ANY n₁, n₂.

**⚡ AIR-1 Shortcut:** At Brewster angle, reflected ⊥ refracted ⇒ α = 90° instantly!

</details>

---

### PH-OPT-007 — Damped Oscillations (Critical) (Official PYQ 2023 Q47)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

A spring-mass system has mass m₀ = 0.5 kg, spring constant k = 2 N/m, and drag coefficient b = 3 kg/s. The additional mass Δm required to make the motion critically damped is ____ kg. (Round to 3 decimal places)

![damped_shm](../assets/svg/damped_shm.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.625`

**🟢 Core Intuition (Why This Works):** Critical damping sits right on the knife-edge between oscillating and sluggishly creeping back to zero: damping rate γ = b/(2m) equals natural frequency ω₀ = √(k/m), i.e. b² = 4km!

**Step-by-Step Reasoning:**
1. Critical damping condition: b² = 4 k m_total.
2. Plug in b = 3, k = 2: 3² = 4 × 2 × m_total ⇒ 9 = 8 m_total ⇒ m_total = 9/8 = 1.125 kg.
3. Subtract existing mass m₀ = 0.5 kg: Δm = 1.125 − 0.500 = 0.625 kg.

**⚠️ Exam Trap:** Entering total mass 1.125 kg instead of ADDITIONAL mass Δm = 0.625 kg! (Note: the printed Fiziks PDF had a typo '6.20–6.30', off by 10× — our Python check confirms 9/8 − 0.5 = 0.625 kg exact! Verify: γ = 3/(2×1.125) = 1.333, ω₀ = √(2/1.125) = 1.333 ✓!)

**⚡ AIR-1 Shortcut:** m_total = b²/(4k) = 9/8 = 1.125 → Δm = 0.625 kg!

</details>

---

### PH-OPT-008 — Polarization & Malus's Law (Official PYQ 2020 Q19)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

Unpolarized light of intensity I₀ passes through 4 identical linear polarizers in a row. Each successive transmission axis is rotated by 30° from the previous one. The transmitted intensity ratio I / I₀ is:

- (A) 81/256
- (B) 9/16
- (C) 27/64
- (D) 27/128

![malus_brewster](../assets/svg/malus_brewster.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 Core Intuition (Why This Works):** The FIRST polarizer cuts unpolarized light cleanly in HALF (I₁ = I₀/2). Each of the remaining (N − 1) = 3 gaps applies Malus's law cos²30° = 3/4!

**Step-by-Step Reasoning:**
1. After polarizer #1 (unpolarized → linearly polarized): I₁ = I₀ / 2.
2. After polarizer #2 (angle 30°): I₂ = I₁ cos²30° = (I₀/2)(3/4).
3. After polarizer #3 (angle 30°): I₃ = I₂ cos²30° = (I₀/2)(3/4)².
4. After polarizer #4 (angle 30°): I₄ = I₃ cos²30° = (I₀/2)(3/4)³ = (1/2)(27/64) = 27/128.

**Why Wrong Options Fail:**
- **(A)** 81/256 = (3/4)⁴ — mistakenly applies cos²30° to the FIRST polarizer instead of 1/2!
- **(B)** 9/16 = (3/4)² — only counts 2 gaps.
- **(C)** 27/64 = (3/4)³ — forgets the initial 1/2 from the first polarizer!

**⚠️ Exam Trap:** With N polarizers there are N − 1 = 3 Malus gaps, plus the initial ½ factor for unpolarized input!

**⚡ AIR-1 Shortcut:** I/I₀ = ½ (cos²θ)^{N−1} = ½ (3/4)³ = 27/128!

</details>

---

### PH-OPT-009 — Double-Slit Fraunhofer Diffraction (Official PYQ 2025 Q19)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★`

In two-slit Fraunhofer diffraction, each slit width is a = 0.1 mm and slit separation is d = 0.8 mm. The total number of interference minima between the first diffraction minima on both sides of the central maximum is:

- (A) 16
- (B) 18
- (C) 8
- (D) 9

![fraunhofer](../assets/svg/fraunhofer.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** First diffraction minimum sits at sin θ = λ/a. Inside that entire window [−λ/a, +λ/a], interference minima occur at every half-integer multiple of λ/d: (m + ½)λ/d!

**Step-by-Step Reasoning:**
1. First diffraction minima: sin θ_diff = ±λ/a.
2. Interference minima: d sin θ = (m + ½)λ ⇒ sin θ = (m + ½)(λ/d).
3. Inside the central diffraction envelope: |(m + ½)(λ/d)| < λ/a ⇒ |m + ½| < d/a = 0.8/0.1 = 8.
4. Positive side (m ≥ 0): m = 0, 1, 2, 3, 4, 5, 6, 7 (gives 0.5, 1.5, …, 7.5 < 8) ⇒ 8 minima.
5. By symmetry, negative side also has 8 minima ⇒ total = 8 + 8 = 16 interference minima.

**Why Wrong Options Fail:**
- **(B)** Overcounts the boundary.
- **(C)** Counts only one side (8) instead of both sides (16)!
- **(D)** Confuses maxima count with minima count.

**⚠️ Exam Trap:** Always check maxima vs minima: bright fringes inside central envelope = 2(d/a) − 1 = 15 (since order m = ±8 are missing), while dark fringes = 2(d/a) = 16!

**⚡ AIR-1 Shortcut:** For integer d/a = k: #interference minima = 2k = 16; #interference maxima = 2k − 1 = 15.

</details>

---

### PH-OPT-010 — N-Slit Interference Intensity (Official PYQ 2020 Q17)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

If the primary maximum intensity of a 2-slit interference pattern is I₂ and that of an identical 3-slit pattern (far-field) is I₃, the ratio I₂ / I₃ is:

- (A) 3/2
- (B) 9/4
- (C) 2/3
- (D) 4/9

![fraunhofer](../assets/svg/fraunhofer.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 Core Intuition (Why This Works):** At a principal maximum ALL waves arrive in phase, so AMPLITUDES add linearly (A_total = N·A₁), and intensity goes as amplitude SQUARED (I_max = N² I₁)!

**Step-by-Step Reasoning:**
1. For 2 slits in phase: A₂ = 2A₁ ⇒ I₂ = 4I₁.
2. For 3 slits in phase: A₃ = 3A₁ ⇒ I₃ = 9I₁.
3. Ratio: I₂ / I₃ = 4I₁ / 9I₁ = 4/9.

**Why Wrong Options Fail:**
- **(A)** Inverts ratio and forgets squaring.
- **(B)** Calculates I₃ / I₂ instead of I₂ / I₃!
- **(C)** Forgets intensity ∝ (amplitude)².

**⚠️ Exam Trap:** Read the numerator vs denominator order twice: I₂/I₃ = 4/9, NOT 9/4!

**⚡ AIR-1 Shortcut:** Principal max intensity = N² I₁ ⇒ I₂/I₃ = 2²/3² = 4/9.

</details>

---

### PH-OPT-011 — Waves on Taut Strings (Official PYQ 2023 Q49)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★`

A rectangular pulse of width w₁ = 0.5 cm travels on a taut string of linear mass density μ₁ into an attached string of density μ₂ at the same tension T. The transmitted pulse width is w₂ = 0.7 cm. The ratio μ₁ / μ₂ is ____. (Round to 2 decimal places)

![standing_pipe](../assets/svg/standing_pipe.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `1.96`

**🟢 Core Intuition (Why This Works):** The pulse duration Δt is fixed by the source shaking the junction, so spatial width w = v·Δt ∝ v = √(T/μ) ∝ 1/√μ!

**Step-by-Step Reasoning:**
1. Same tension T ⇒ wave speed v = √(T/μ) ∝ μ⁻¹/².
2. Pulse width w = v · Δt, with Δt identical for incident and transmitted pulse.
3. Therefore w₂ / w₁ = v₂ / v₁ = √(μ₁ / μ₂).
4. Square both sides: μ₁ / μ₂ = (w₂ / w₁)² = (0.7 / 0.5)² = (1.4)² = 1.96.

**⚠️ Exam Trap:** Since the pulse got WIDER (0.5 → 0.7 cm), it SPED UP — so the second string is LIGHTER (μ₂ < μ₁), hence μ₁/μ₂ > 1!

**⚡ AIR-1 Shortcut:** μ₁/μ₂ = (w₂/w₁)² = 1.4² = 1.96!

</details>

---

### PH-OPT-012 — Thin Lens & Minimum Distance (Official PYQ 2025 Q42)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★`

The shortest distance between an object and its real image formed by a thin convex lens of focal length f = 20 cm is ____ cm. (Integer)

![thin_lens_4f](../assets/svg/thin_lens_4f.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `80`

**🟢 Core Intuition (Why This Works):** For a real image, object distance |u| and image distance v satisfy 1/v + 1/|u| = 1/f. By symmetry, the sum D = |u| + v is minimized when |u| = v = 2f, giving D_min = 4f!

**Step-by-Step Reasoning:**
1. Let object distance be x (> 0) and real image distance be v = D − x.
2. Thin lens formula: 1/x + 1/(D − x) = 1/f ⇒ x(D − x) = fD ⇒ x² − Dx + fD = 0.
3. Real solutions for x exist iff discriminant ≥ 0: D² − 4fD ≥ 0 ⇒ D ≥ 4f.
4. Minimum distance: D_min = 4f = 4 × 20 cm = 80 cm.

**⚠️ Exam Trap:** Answering 2f (40 cm) — that's the distance from object to LENS, not object to IMAGE (4f = 80 cm)!

**⚡ AIR-1 Shortcut:** D_min (real object ↔ real image) = 4f = 80 cm!

</details>

---

### PH-OPT-013 — Polarization Superposition (Official PYQ 2026 Q3)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

Two waves E₁ = î A₁ cos(kz − ωt) and E₂ = ĵ A₂ sin(kz − ωt + φ) superpose. Which condition gives an elliptically polarized wave with semi-major axis strictly along î or ĵ?

- (A) φ = 0 and A₁ ≠ A₂
- (B) φ = π/2 and A₁ = A₂
- (C) φ = π/2 and A₁ ≠ A₂
- (D) φ = 0 and A₁ = A₂

![malus_brewster](../assets/svg/malus_brewster.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Notice E₁ already uses cos and E₂ already uses sin — they are ALREADY 90° out of phase when φ = 0! So E_x²/A₁² + E_y²/A₂² = 1 (upright ellipse along î, ĵ) when φ = 0 and A₁ ≠ A₂!

**Step-by-Step Reasoning:**
1. At φ = 0: E_x = A₁ cos α, E_y = A₂ sin α (where α = kz − ωt).
2. Eliminate α via cos²α + sin²α = 1: (E_x/A₁)² + (E_y/A₂)² = 1.
3. This is an axis-aligned ellipse (axes along î, ĵ) iff A₁ ≠ A₂ (if A₁ = A₂ it's a circle!).
4. At φ = π/2: sin(α + π/2) = cos α ⇒ E_y = (A₂/A₁)E_x (linearly polarized!).

**Why Wrong Options Fail:**
- **(B)** Linearly polarized at 45°!
- **(C)** Linearly polarized at arctan(A₂/A₁)!
- **(D)** Circularly polarized!

**⚠️ Exam Trap:** Because one wave is cos and the other is sin, φ = 0 gives ellipse/circle while φ = π/2 gives LINEAR!

**⚡ AIR-1 Shortcut:** cos & sin with φ = 0 ⇒ (x/A₁)² + (y/A₂)² = 1 (ellipse if A₁≠A₂)!

</details>

---

### PH-OPT-014 — Total Internal Reflection (Multilayer) (Official PYQ 2026 Q16)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

A multilayer slab has n₁ = 1.45, n₂ = 1.95, n₃ = 1.33, n₄ = 1.45. A ray in Layer 1 strikes the Layer 1–2 interface at 20° with the HORIZONTAL interface (so angle of incidence i₁ = 70° with the normal). What happens?

- (A) Emerges at 20° with horizontal in Layer 4
- (B) Emerges at 56° with horizontal in Layer 4
- (C) Total internal reflection — ray does NOT enter Layer 3
- (D) Emerges at 44° with horizontal in Layer 4

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 Core Intuition (Why This Works):** In parallel flat layers, Snell's invariant n·sin θ (measured from the NORMAL!) is identical across EVERY layer — so you can compare Layer 1 directly to Layer 3, skipping Layer 2 entirely!

**Step-by-Step Reasoning:**
1. Angle with interface = 20° ⇒ angle of incidence with normal = 90° − 20° = 70°.
2. Snell invariant in Layer 1: n₁ sin 70° = 1.45 × 0.9397 = 1.3626.
3. To enter Layer 3 (n₃ = 1.33), we need n₃ sin θ₃ = 1.3626 ⇒ sin θ₃ = 1.3626 / 1.33 = 1.0245 > 1!
4. IMPOSSIBLE! Total internal reflection occurs at the Layer 2–3 interface — ray never enters Layer 3!

**Why Wrong Options Fail:**
- **(A)** Would require sin θ₃ = 1.025 (impossible).
- **(B)** Impossible.
- **(D)** Impossible.

**⚠️ Exam Trap:** Using 20° (glancing angle) instead of 70° (normal incidence angle) gives sin θ₃ = 0.37 and completely misses TIR!

**⚡ AIR-1 Shortcut:** Compare n₁ sin(70°) = 1.363 directly vs n₃ = 1.33: since 1.363 > 1.33, instant TIR before Layer 3!

</details>

---

### PH-OPT-015 — Spring Time Period & Static Stretch (Official PYQ 2026 Q21)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

A mass hung from a vertical massless spring stretches it statically by Δx and oscillates with period T = 0.2 s (g = 9.8 m/s²). The static stretch Δx (in cm, nearest integer) is:

- (A) 2
- (B) 3
- (C) 4
- (D) 1

![damped_shm](../assets/svg/damped_shm.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 Core Intuition (Why This Works):** At static equilibrium kΔx = mg ⇒ m/k = Δx/g! So a hanging spring has the EXACT same period formula as a simple pendulum of length Δx: T = 2π√(Δx/g)!

**Step-by-Step Reasoning:**
1. Equilibrium: k Δx = mg ⇒ m/k = Δx / g.
2. Period: T = 2π√(m/k) = 2π√(Δx/g) ⇒ Δx = g T² / (4π²).
3. Plug g = 9.8, T = 0.2: Δx = (9.8 × 0.04) / 39.478 = 0.392 / 39.478 = 0.00993 m = 0.99 cm ≈ 1 cm.

**Why Wrong Options Fail:**
- **(A)** Off by 2×.
- **(B)** Off by 3×.
- **(C)** Off by 4×.

**⚠️ Exam Trap:** Units: formula gives meters (0.01 m) — convert to cm (1 cm)!

**⚡ AIR-1 Shortcut:** Δx(cm) ≈ 24.8 × T² = 24.8 × 0.04 = 0.99 cm ≈ 1 cm!

</details>

---

### PH-OPT-016 — Standing Waves (Nodes & Antinodes) (Official PYQ 2026 Q31)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

A standing wave on a string is y(x,t) = 2A cos(kx) sin(ωt), where k = 2π/λ. Which statement(s) is/are correct?

- (A) Nodes are at x = nλ/2
- (B) Antinodes are at x = (n + 1/2)λ/2
- (C) Nodes are at x = (n + 1/2)λ/2
- (D) Antinodes are at x = nλ/2

![standing_pipe](../assets/svg/standing_pipe.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C,D`

**🟢 Core Intuition (Why This Works):** Always test x = 0! At x = 0, cos(0) = 1 (maximum swing!) — so x = 0 is an ANTINODE, NOT a node!

**Step-by-Step Reasoning:**
1. Test x = 0: cos(0) = ±1 ⇒ ANTINODE at x = 0, λ/2, λ, …, nλ/2 ⇒ (D) TRUE, (B) FALSE.
2. Nodes occur where cos(kx) = 0 ⇒ kx = (n + ½)π ⇒ (2π/λ)x = (n + ½)π ⇒ x = (n + ½)(λ/2) ⇒ (C) TRUE, (A) FALSE.

**Why Wrong Options Fail:**
- **(A)** Matches sin(kx), NOT cos(kx)!
- **(B)** Matches sin(kx), NOT cos(kx)!

**⚠️ Exam Trap:** Memorizing 'nodes at nλ/2' blindly — that's only for sin(kx)! Always plug x = 0.

**⚡ AIR-1 Shortcut:** Plug x = 0: cos(0) = 1 ⇒ antinode at 0 ⇒ (D) and its opposite (C)!

</details>

---

### PH-OPT-017 — 2D Interference Fringe Width (Official PYQ 2026 Q28)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

Two coherent plane waves with k₁ = (2π/λ)(½î − (√3/2)ĵ) and k₂ = (2π/λ)(−½î − (√3/2)ĵ) overlap on a screen in the xz-plane. The bright-fringe spacing β is:

- (A) λ/2
- (B) 2λ
- (C) (√3/2)λ
- (D) λ

![thin_film_wedge](../assets/svg/thin_film_wedge.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 Core Intuition (Why This Works):** The phase difference on the screen is Δφ = (k₁ − k₂)·r = Δk_x · x! Bright fringes repeat whenever Δφ changes by 2π, so β = 2π / |Δk_x|!

**Step-by-Step Reasoning:**
1. Compute wavevector difference: Δk = k₁ − k₂ = (2π/λ)[(½ − (−½))î + 0ĵ] = (2π/λ) î.
2. On the xz-screen (y = 0): Δφ = Δk · r = (2π/λ) x.
3. Adjacent bright fringes differ by Δφ = 2π ⇒ (2π/λ) β = 2π ⇒ β = λ.

**Why Wrong Options Fail:**
- **(A)** Factor-of-2 mistake.
- **(B)** Factor-of-2 mistake.
- **(C)** Used the ĵ component (which cancels out completely!).

**⚠️ Exam Trap:** Using sin(θ) for the whole angle instead of just Δk_parallel = 2π/λ on the screen!

**⚡ AIR-1 Shortcut:** Fringe width β = 2π / |Δk_screen| = 2π / (2π/λ) = λ!

</details>

---

### PH-OPT-018 — Lissajous Figures (Official PYQ 2025 Q20)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

Two orthogonal SHMs are y₁ = a cos(2ωt) and y₂ = b cos(ωt + φ). If φ = π, the resultant trajectory is:

- (A) a parabola
- (B) a hyperbola
- (C) an ellipse
- (D) a circle

![lissajous](../assets/svg/lissajous.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Use cos(2ωt) = 2cos²(ωt) − 1! Because y₂ = −b cos(ωt), y₁ is purely quadratic in y₂ — a textbook parabola!

**Step-by-Step Reasoning:**
1. At φ = π: y₂ = b cos(ωt + π) = −b cos(ωt) ⇒ cos(ωt) = −y₂ / b.
2. Double-angle identity: y₁ = a [2 cos²(ωt) − 1] = a [2 y₂²/b² − 1].
3. This is linear in y₁ and quadratic in y₂ ⇒ a parabola!

**Why Wrong Options Fail:**
- **(B)** Requires hyperbolic functions.
- **(C)** Requires 1:1 frequency ratio.
- **(D)** Requires 1:1, a = b, φ = π/2.

**⚠️ Exam Trap:** Confusing 2:1 φ = 0/π (parabola) with 2:1 φ = π/2 (figure-8)!

**⚡ AIR-1 Shortcut:** y₁ ∝ cos(2θ) = 2cos²θ − 1 = linear in y₂² ⇒ PARABOLA!

</details>

---

### PH-OPT-019 — Polarizer Projection of Elliptical Light (Official PYQ 2025 Q57)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★`

A beam E = 4 sin(kz−ωt) î + 2 sin(kz−ωt + π/6) ĵ (V/m) passes through an ideal linear polarizer whose axis makes 60° with the +x-axis. The emerging electric field amplitude (in V/m) is ____. (Round to 2 decimal places)

![malus_brewster](../assets/svg/malus_brewster.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `3.61`

**🟢 Core Intuition (Why This Works):** Project E onto the polarizer unit vector p̂ = cos 60° î + sin 60° ĵ, then combine two phase-shifted sine waves of the same frequency using phasors!

**Step-by-Step Reasoning:**
1. p̂ = ½ î + (√3/2) ĵ.
2. Projected field: E_out = E·p̂ = (4)(½) sin α + (2)(√3/2) sin(α + 30°) = 2 sin α + √3 sin(α + 30°).
3. Phasor amplitude squared: E₀² = 2² + (√3)² + 2(2)(√3) cos 30° = 4 + 3 + 4√3(√3/2) = 7 + 6 = 13.
4. Taking square root: E₀ = √13 = 3.6056 V/m ≈ 3.61 V/m.

**⚠️ Exam Trap:** Adding amplitudes linearly (2 + √3 = 3.73) ignores the 30° phase shift!

**⚡ AIR-1 Shortcut:** E₀² = A² + B² + 2AB cos δ = 4 + 3 + 6 = 13 ⇒ E₀ = √13 = 3.61 V/m!

</details>

---

### PH-OPT-020 — Wedge-Shaped Thin Film (Official PYQ 2025 Q58)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

A wedge-shaped soap film (n = 1.25) illuminated normally by λ = 600 nm shows 10 fringes per cm. The wedge angle θ is ____ ×10⁻⁵ rad. (Integer)

![thin_film_wedge](../assets/svg/thin_film_wedge.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `24`

**🟢 Core Intuition (Why This Works):** Adjacent wedge fringes correspond to film thickness rising by Δt = λ/(2n). So fringe width β = λ/(2nθ)!

**Step-by-Step Reasoning:**
1. Fringe width: β = (1 cm) / 10 = 0.1 cm = 10⁻³ m.
2. Wedge formula: β = λ / (2 n θ) ⇒ θ = λ / (2 n β).
3. Plug in SI: θ = (600×10⁻⁹) / (2 × 1.25 × 10⁻³) = 600×10⁻⁹ / (2.5×10⁻³) = 240×10⁻⁶ = 24×10⁻⁵ rad.

**⚠️ Exam Trap:** Forgetting the factor of 2 in 2nθ or forgetting to match cm → m!

**⚡ AIR-1 Shortcut:** θ = (fringe density) × λ/(2n) = (1000 m⁻¹) × (600 nm / 2.5) = 24×10⁻⁵ rad!

</details>

---

### PH-OPT-021 — Standing Waves in Closed Pipe (Official PYQ 2022 Q57)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★`

A pipe of length L = 1 m closed at one end resonates at f = 400 Hz (speed of sound v = 320 m/s). The number of displacement nodes in the standing wave inside the pipe is ____. (Integer)

![standing_pipe](../assets/svg/standing_pipe.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `3`

**🟢 Core Intuition (Why This Works):** Find wavelength λ = v/f = 0.8 m, so L = 1.0 m = 1.25 λ = 5(λ/4) — the 5th harmonic (3rd mode) of a closed-open pipe! Draw nodes every λ/2 from the closed end!

**Step-by-Step Reasoning:**
1. Wavelength: λ = v / f = 320 / 400 = 0.80 m.
2. Pipe length in quarter-wavelengths: L / (λ/4) = 1.0 / 0.20 = 5 (odd integer ✓, valid resonance!).
3. Displacement nodes sit at x = 0 (closed end), λ/2 = 0.40 m, and λ = 0.80 m.
4. Next node would be at 1.20 m (> 1 m, outside pipe!). Total nodes inside pipe = 3! (Note: Fiziks printed '5' confusing antinodes+nodes or harmonic number — actual displacement node count at 0, 0.4, 0.8 m is EXACTLY 3!)

**⚠️ Exam Trap:** Always list actual node coordinates (0, 0.4, 0.8 m) rather than guessing harmonic number!

**⚡ AIR-1 Shortcut:** Closed pipe harmonic n = 2k−1 ⇒ #nodes = #antinodes = k! Here n = 5 = 2(3)−1 ⇒ k = 3!

</details>

---

### PH-OPT-022 — Newton's Rings (Air Gap) (Official PYQ 2024 Q20)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

In a Newton's rings experiment (λ = 580 nm), there is a small air gap d between the plano-convex lens and glass plate, making the central fringe BRIGHT. The least non-zero possible value of d (in nm) is:

- (A) 145
- (B) 290
- (C) 580
- (D) 72.5

![newtons_rings](../assets/svg/newtons_rings.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Reflection from the bottom glass plate flips phase by π (equivalent to λ/2). So the smallest bright gap needs the remaining round-trip 2d to add another λ/2!

**Step-by-Step Reasoning:**
1. Bright-fringe condition in reflected air film (n = 1): 2d = (m + ½)λ.
2. Least positive thickness sets m = 0: 2d = λ/2 ⇒ d = λ/4.
3. Substitute λ = 580 nm: d = 580 / 4 = 145 nm.

**Why Wrong Options Fail:**
- **(B)** λ/2 = 290 nm gives the FIRST DARK fringe!
- **(C)** λ = 580 nm is dark.
- **(D)** λ/8 — half too small.

**⚠️ Exam Trap:** Forgetting the π phase flip at the air→glass reflection!

**⚡ AIR-1 Shortcut:** First bright air-film gap = λ/4 = 580/4 = 145 nm!

</details>

---

### PH-OPT-023 — Wave Plate (Retarder Thickness) (Official PYQ 2024 Q21)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

Linearly polarized light (λ₀ = 600 nm) hits a retarder plate (n_e − n_o = 0.05) normally. The emergent light stays linearly polarized for EVERY orientation of the input polarization. The minimum thickness (in μm) is:

- (A) 6
- (B) 3
- (C) 2
- (D) 1

![malus_brewster](../assets/svg/malus_brewster.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** A QWP (δ = π/2) makes circular/elliptical light at 45°; only a HALF-wave plate (δ = π) keeps emergent light linearly polarized for ALL input angles!

**Step-by-Step Reasoning:**
1. Condition for always-linear output: δ = mπ (minimum non-zero: m = 1, i.e., Half-Wave Plate).
2. Retarder thickness: t = λ₀ / [2 |n_e − n_o|].
3. Plug numbers: t = 600 nm / (2 × 0.05) = 600 nm / 0.1 = 6000 nm = 6 μm.

**Why Wrong Options Fail:**
- **(B)** 3 μm is a QWP (turns 45° linear into circular!).
- **(C)** Too thin.
- **(D)** Too thin.

**⚠️ Exam Trap:** Picking QWP (3 μm) instead of HWP (6 μm)! Read 'irrespective of angle' = HWP.

**⚡ AIR-1 Shortcut:** HWP: t = λ/(2Δn) = 600/(0.1) = 6000 nm = 6 μm!

</details>

---

### PH-OPT-024 — Critical Angle vs Brewster Angle (Official PYQ 2022 Q58)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★`

A crystal in air has critical angle θ_c = 30°. Its Brewster polarizing angle θ_B (in degrees, nearest integer) is ____.

![malus_brewster](../assets/svg/malus_brewster.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `63`

**🟢 Core Intuition (Why This Works):** Critical angle gives refractive index n = 1 / sin θ_c = 2. Then Brewster angle is simply tan θ_B = n = 2!

**Step-by-Step Reasoning:**
1. Critical angle (crystal → air): sin θ_c = 1/n ⇒ n = 1/sin 30° = 2.
2. Brewster angle (air → crystal): tan θ_B = n = 2 ⇒ θ_B = arctan(2) = 63.43° ≈ 63°.

**⚠️ Exam Trap:** Forgetting to round 63.43° to nearest integer 63°!

**⚡ AIR-1 Shortcut:** tan θ_B = 1/sin θ_c = 2 ⇒ arctan(2) ≈ 63°!

</details>

---

### PH-OPT-025 — Physical vs Simple Pendulum (Official PYQ 2023 Q23)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

A uniform stick of length l pivoted at its top end oscillates with small-angle frequency ω_r. A simple pendulum of the same length l oscillates with ω_s. The ratio ω_r / ω_s is:

- (A) √3
- (B) √(3/2)
- (C) √2
- (D) 1/√3

![damped_shm](../assets/svg/damped_shm.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 Core Intuition (Why This Works):** A uniform stick has effective pendulum length l_eff = I/(md) = (⅓ml²)/(m·½l) = (2/3)l — shorter than l, so it swings FASTER!

**Step-by-Step Reasoning:**
1. Simple pendulum: ω_s = √(g / l).
2. Stick pivoted at end: I = ml²/3, d = l/2 ⇒ ω_r = √(mgd / I) = √[(mgl/2)/(ml²/3)] = √(3g / 2l).
3. Ratio: ω_r / ω_s = √(3/2).

**Why Wrong Options Fail:**
- **(A)** Wrong MOI factor.
- **(C)** Confuses rod with l_eff = l/2.
- **(D)** Less than 1 (impossible since stick CM is closer to pivot!).

**⚠️ Exam Trap:** Checking physically: stick CM is at l/2, so it swings FASTER than a bob at l ⇒ ratio > 1!

**⚡ AIR-1 Shortcut:** l_eff(rod) = 2l/3 ⇒ ω_r/ω_s = √(l / l_eff) = √(3/2)!

</details>

---

### PH-OPT-026 — Dispersion Relation & Group Velocity (Official PYQ 2022 Q29)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

For a wave with dispersion relation ω = √(k² + a²) (a > 0), what are the limits of group velocity v_g = dω/dk as k → 0 and k → ∞?

- (A) v_g(0) = 1, v_g(∞) = 0
- (B) v_g(0) = 0, v_g(∞) = 1 (saturates smoothly from 0 to 1)
- (C) v_g(0) = 0, v_g(∞) = ∞
- (D) v_g(0) = a, v_g(∞) = 1

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 Core Intuition (Why This Works):** Differentiate ω = (k² + a²)^{1/2}: v_g = k / √(k² + a²). It starts at 0, rises monotonically (concave down), and flattens toward asymptote 1!

**Step-by-Step Reasoning:**
1. v_g = dω/dk = (1/2)(k² + a²)^{−1/2} · 2k = k / √(k² + a²).
2. As k → 0: v_g ≈ k/a → 0 (linear rise!).
3. As k → ∞: v_g = 1 / √(1 + a²/k²) → 1 (horizontal asymptote!).

**Why Wrong Options Fail:**
- **(A)** Matches v_p? No, v_p → ∞ at k→0!
- **(C)** Exceeds asymptote 1.
- **(D)** Starts at 0, not a.

**⚠️ Exam Trap:** This is literally the relativistic dispersion ω = c√(k² + (mc/ℏ)²)! v_g starts at 0 and NEVER exceeds c!

**⚡ AIR-1 Shortcut:** Plug k = 0 → 0; plug k = ∞ → 1!

</details>

---

### PH-OPT-027 — SHM Position–Velocity & Acceleration (Official PYQ 2022 Q34)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★`

A particle executes SHM with period T. Let x, v, a be displacement, velocity, and acceleration at time t. Which statement(s) is/are true?

- (A) (a T²) / x does not change with time
- (B) (a T / 2π) + v does not change with time
- (C) x and v are related by a straight line
- (D) v and a are related by an ellipse

![damped_shm](../assets/svg/damped_shm.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,D`

**🟢 Core Intuition (Why This Works):** In SHM, a = −ω²x = −(2π/T)²x (so a/x is constant!), while v and a are 90° out of phase (so their phase-space plot is an ellipse!).

**Step-by-Step Reasoning:**
1. a = −(4π²/T²)x ⇒ aT²/x = −4π² = constant ⇒ (A) TRUE.
2. aT/(2π) = −ωx; −ωx + v = −ωA(sin ωt + cos ωt) varies with time ⇒ (B) FALSE.
3. (x/A)² + (v/ωA)² = 1 is an ELLIPSE, not a line ⇒ (C) FALSE.
4. (v/ωA)² + (a/ω²A)² = 1 is an ELLIPSE ⇒ (D) TRUE.

**Why Wrong Options Fail:**
- **(B)** Depends on t (not constant).
- **(C)** Phase plot (x, v) is an ellipse, never a straight line.

**⚠️ Exam Trap:** Dimensional check on (A): [aT²/x] = (LT⁻²·T²)/L = 1 (dimensionless constant −4π²!).

**⚡ AIR-1 Shortcut:** Any two variables 90° out of phase (x vs v, v vs a) always trace an ELLIPSE!

</details>

---

### PH-OPT-028 — Diffraction Grating Resolving Power (JAM 2027 Expected (High-Yield Gap))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

A diffraction grating is used in 2nd order (m = 2) to just resolve the sodium doublet λ₁ = 589.0 nm and λ₂ = 589.6 nm. The minimum total number of slits (lines) N that must be illuminated is ____. (Integer)

![fraunhofer](../assets/svg/fraunhofer.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `491`

**🟢 Core Intuition (Why This Works):** Grating resolving power is R = λ / Δλ = m N! Notice it does NOT even depend on the grating spacing d — only the order m and total illuminated lines N!

**Step-by-Step Reasoning:**
1. Average wavelength λ ≈ 589.3 nm (or 589.0 nm), separation Δλ = 0.6 nm.
2. Required resolving power: R = λ / Δλ = 589.3 / 0.6 = 982.17.
3. Equate to m N (m = 2): N = 982.17 / 2 = 491.08 ⇒ minimum whole lines = 491 (or 492).

**⚠️ Exam Trap:** Forgetting to divide by spectral order m = 2 (giving 982 lines instead of 491!).

**⚡ AIR-1 Shortcut:** N = λ / (m Δλ) = 589 / (2 × 0.6) ≈ 491!

</details>

---
