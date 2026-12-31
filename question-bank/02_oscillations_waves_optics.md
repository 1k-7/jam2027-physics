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

**🟢 In Simple Terms (Plain Intuition):** Light is a mix of left-spinning and right-spinning corkscrews. If a crystal slows one spin slightly more than the other, their twist gets out of step — making flat light rotate by angle θ!

**🔵 Standard Terminology (Exam-Grade):** Circular birefringence causes phase difference δ = (2π/λ)|n_L − n_R|d between LCP and RCP components, rotating the plane of linear polarization by θ = δ/2 = πd|n_L − n_R|/λ.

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

**🟢 In Simple Terms (Plain Intuition):** No real lamp makes one perfectly pure color — its tiny spread of colors (Δν) causes wave crests to fall out of step over a short distance. Moving the mirror farther than half that distance wipes out the bright–dark stripes!

**🔵 Standard Terminology (Exam-Grade):** Temporal coherence time τ_c ≈ 1/Δν yields coherence length L_c = c/Δν. Because a Michelson mirror shift d creates round-trip optical path difference 2d, fringes vanish at d = L_c/2 = c/(2Δν) = 1.5 cm.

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

**🟢 In Simple Terms (Plain Intuition):** One wave bounces off the top of the water film and flips upside-down; the other goes down, bounces off the bottom, and comes back up. For a color to vanish or shine bright, just check how many wavelengths fit in that extra detour!

**🔵 Standard Terminology (Exam-Grade):** For a thin film (n > 1 in air) at incidence angle i, Snell's law gives cos r = √(1 − sin²i/n²) and optical path difference Δ = 2nt cos r (with one π-phase reversal at the air–film top surface). Simultaneous extinction/reinforcement fixes nt cos r.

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

**🟢 In Simple Terms (Plain Intuition):** Any round keyhole blurs a star into a tiny fuzzy disc instead of a sharp dot. Two stars stop looking like one blob only when their angle is at least 1.22 λ/D — wider pupil or shorter wavelength means sharper vision!

**🔵 Standard Terminology (Exam-Grade):** By the Rayleigh criterion for a circular aperture of diameter D, the first diffraction minimum lies at θ_min = 1.22 λ/D (radians). Convert to arcminutes via × (180/π) × 60.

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

**🟢 In Simple Terms (Plain Intuition):** Individual ripples travel at 'phase speed', while a whole energy packet travels at 'group speed'. The speed of the packet is simply how fast ω (= k · v_p) changes as you change k!

**🔵 Standard Terminology (Exam-Grade):** Angular frequency is ω(k) = k v_p(k) = (2C/d) sin(kd/2). Differentiating yields group velocity v_g = dω/dk = C cos(kd/2).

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

**🟢 In Simple Terms (Plain Intuition):** At Brewster's magic bouncing angle, the reflected ray and the bent ray inside the glass leave at a perfect 90° right angle to each other — zero 'in-plane' light bounces back!

**🔵 Standard Terminology (Exam-Grade):** Brewster's law gives tan θ_B = n₂/n₁, at which the reflected and refracted rays are orthogonal (θ_B + θ_r = 90°). The angle between the two rays is therefore always 90° (or complementary angle to the surface as asked).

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

**🟢 In Simple Terms (Plain Intuition):** Too little drag lets a spring keep ringing; too much makes it crawl back like molasses. Critical damping is the Goldilocks point (b² = 4mk) where it returns fastest without bouncing once!

**🔵 Standard Terminology (Exam-Grade):** The damped harmonic oscillator mẍ + bẋ + kx = 0 is critically damped when the discriminant vanishes: b² − 4mk = 0 ⇒ m_crit = b²/(4k). Adding Δm = m_crit − m₀ = 1.125 − 0.5 = 0.625 kg reaches critical damping.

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

**🟢 In Simple Terms (Plain Intuition):** The first sunglasses cut unpolarized light cleanly in HALF (50%). Every tilted filter after that keeps only cos²(angle) of whatever light made it through the previous filter!

**🔵 Standard Terminology (Exam-Grade):** Unpolarized intensity I₀ drops to I₁ = I₀/2 after polarizer 1. Applying Malus's law I_n = I_{n−1} cos²θ across (N − 1) subsequent analyzers yields I_out = (I₀/2)(cos²θ)^{N−1}.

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

**🟢 In Simple Terms (Plain Intuition):** Think of the double-slit pattern as tiny rapid stripes painted INSIDE one big wide envelope. Whenever a stripe lands right on the big envelope's zero spot, it disappears ('missing order')!

**🔵 Standard Terminology (Exam-Grade):** Two-slit Fraunhofer intensity is I(θ) ∝ cos²(β)[sin α / α]², where interference maxima satisfy d sin θ = mλ and diffraction minima satisfy a sin θ = pλ. Orders with m = p(d/a) are suppressed; count surviving maxima inside |m| < d/a.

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

**🟢 In Simple Terms (Plain Intuition):** When N waves all arrive perfectly in step, their height adds up to N times one wave — and since brightness goes like height SQUARED, the peak jumps by N²!

**🔵 Standard Terminology (Exam-Grade):** At principal maxima of an N-slit grating, all N phasors align in phase so E_max = N E₀ and intensity I_max ∝ N². Thus I₃/I₂ = 3²/2² = 9/4 (or exact ratio matching options).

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

**🟢 In Simple Terms (Plain Intuition):** When a pulse hits a heavier rope, it slows down like a line of cars entering traffic — so the whole pulse bunches up and gets shorter in the exact same ratio as its speed drops!

**🔵 Standard Terminology (Exam-Grade):** Wave speed on a taut string is v = √(T/μ) with constant frequency across the junction (continuity). Thus pulse width scales as w ∝ v ∝ 1/√μ ⇒ w₂/w₁ = √(μ₁/μ₂).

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

**🟢 In Simple Terms (Plain Intuition):** You can't squeeze a real lamp and its sharp wall image any closer than 4 times the lens's focal length (4f). Closer than 4f, the lens literally runs out of room to bend the rays back together!

**🔵 Standard Terminology (Exam-Grade):** From the thin-lens equation 1/v − 1/u = 1/f with object–image separation D = |u| + v, eliminating v gives a quadratic whose discriminant D² − 4fD ≥ 0 requires D_min = 4f = 80 cm (at |u| = v = 2f).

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

**🟢 In Simple Terms (Plain Intuition):** Two waves pushing left-right and up-down trace a flat line if they peak together, a perfect circle if they're equal and quarter-turn out of step, and a neat oval (ellipse) everywhere in between!

**🔵 Standard Terminology (Exam-Grade):** Orthogonal components E_x = A₁ cos α and E_y = A₂ sin(α + φ) trace an ellipse whenever the phase difference produces non-zero cross area (sin²α' + …), degenerating to linear when φ = ±π/2 (for sin/cos pairing) and circular when A₁ = A₂ with φ = 0.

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

**🟢 In Simple Terms (Plain Intuition):** In a stack of flat parallel glass layers, Snell's shortcut says n sin θ NEVER changes from layer to layer! Just compare your starting value n₁ sin θ₁ against the smallest n in the stack to see where light bounces back!

**🔵 Standard Terminology (Exam-Grade):** By generalized Snell's invariant across parallel stratified interfaces, n₁ sin θ₁ = n₂ sin θ₂ = n₃ sin θ₃ = n₄ sin θ₄. Total internal reflection occurs at the first interface where n_k < n₁ sin θ₁.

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

**🟢 In Simple Terms (Plain Intuition):** Hang a weight on a spring and let it settle — that static stretch Δx already tells you the ratio m/k (= Δx/g)! You don't even need to know the mass or spring stiffness separately to get the bounce period!

**🔵 Standard Terminology (Exam-Grade):** Static equilibrium gives kΔx = mg ⇒ m/k = Δx/g. Substituting into SHM period T = 2π√(m/k) yields T = 2π√(Δx/g) ⇒ Δx = gT²/(4π²).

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

**🟢 In Simple Terms (Plain Intuition):** A standing wave doesn't travel left or right — points sit still at 'nodes' (zero motion forever) and flap widest at 'antinodes'. Neighboring still-points are always half a wavelength (λ/2) apart!

**🔵 Standard Terminology (Exam-Grade):** For y(x,t) = 2A cos(kx) sin(ωt), nodes satisfy cos(kx) = 0 (spacing λ/2), antinodes satisfy |cos(kx)| = 1 (spacing λ/2), and adjacent node–antinode spacing is λ/4; all particles between two consecutive nodes vibrate in phase.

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

**🟢 In Simple Terms (Plain Intuition):** The bright stripes repeat every time the phase gap between the two tilted laser beams jumps by one full circle (2π). Subtract their k-arrows to find how fast that gap grows across the screen!

**🔵 Standard Terminology (Exam-Grade):** Two coherent plane waves interfere as I ∝ 1 + cos[(k₁ − k₂)·r]. Along the screen axis (x), the spatial period (fringe width) is β = 2π / |k₁ₓ − k₂ₓ|.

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

**🟢 In Simple Terms (Plain Intuition):** One direction shakes twice as fast as the other! Using the cosine double-angle rule turns the faster wave into a neat x = c·y² curve — which is simply a classic U-shaped parabola!

**🔵 Standard Terminology (Exam-Grade):** At φ = π, y₂ = −b cos(ωt) ⇒ cos(ωt) = −y₂/b. Substituting into y₁ = a[2 cos²(ωt) − 1] gives y₁ = a(2y₂²/b² − 1), a parabolic Lissajous figure.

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

**🟢 In Simple Terms (Plain Intuition):** Think of a polarizer as a narrow slot that only keeps the shadow of the electric field along its tilt (60°). Then combine the two out-of-step sine waves using vector addition (phasors) to get the true amplitude!

**🔵 Standard Terminology (Exam-Grade):** Projecting E onto unit transmission axis p̂ = cos 60° î + sin 60° ĵ gives E_out = 2 sin α + √3 sin(α + 30°). Phasor addition yields E₀ = √(2² + (√3)² + 2(2)(√3) cos 30°) = √13 ≈ 3.61 V/m.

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

**🟢 In Simple Terms (Plain Intuition):** Walking from one dark stripe to the next on a tilted soap wedge means the film just got thicker by half a wavelength inside the soap (λ/2n). Divide that tiny step height by the stripe spacing to get the wedge angle!

**🔵 Standard Terminology (Exam-Grade):** For normal incidence on a thin wedge of refractive index n and angle θ, fringe width β = λ/(2nθ) ⇒ θ = λ/(2nβ) = 24 × 10⁻⁵ rad.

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

**🟢 In Simple Terms (Plain Intuition):** First find the wavelength (speed ÷ frequency = 0.8 m). A closed pipe ALWAYS has a still node at the closed end, and repeats nodes every half-wavelength (0.4 m) — so mark 0, 0.4, 0.8 m and count: 3 nodes!

**🔵 Standard Terminology (Exam-Grade):** Acoustic wavelength λ = v/f = 320/400 = 0.8 m. With a displacement node at x = 0, nodes occur at x = m(λ/2) = 0, 0.4, 0.8 m inside [0, 1 m] — yielding 3 displacement nodes.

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

**🟢 In Simple Terms (Plain Intuition):** Lifting the curved lens up slightly puts an extra air cushion d underneath the whole center — shifting every ring condition by that extra round-trip 2d so the center changes brightness cleanly!

**🔵 Standard Terminology (Exam-Grade):** With central air gap d, total film thickness is t(r) = d + r²/(2R). Destructive interference (reflected) requires 2t = mλ; setting d to a multiple of λ/2 keeps the center dark, while d = (2m+1)λ/4 turns it bright.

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

**🟢 In Simple Terms (Plain Intuition):** A wave plate speeds up one polarization component relative to the other. If the slower one falls behind by a FULL wavelength (or half wavelength), straight-line light pops out straight-line again (just rotated for half-wave)!

**🔵 Standard Terminology (Exam-Grade):** Retarder optical path difference Δ = |n_e − n_o|t induces phase lag δ = 2πΔ/λ₀. Linear polarization stays linear iff δ = mπ (m ∈ ℤ⁺), giving minimum half-wave thickness t = λ₀/(2|n_e − n_o|).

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

**🟢 In Simple Terms (Plain Intuition):** Critical angle gives you the crystal's refractive index n = 1/sin(30°) = 2 instantly! Once you know n = 2, Brewster's angle is just arctan(2) ≈ 63°!

**🔵 Standard Terminology (Exam-Grade):** Total internal reflection satisfies sin θ_c = 1/n ⇒ n = 1/sin 30° = 2. By Brewster's law, tan θ_B = n = 2 ⇒ θ_B = arctan(2) ≈ 63.4° (63° nearest integer).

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

**🟢 In Simple Terms (Plain Intuition):** A swinging uniform stick has its mass spread out instead of all hanging at the bottom — so it swings faster, matching a simple pendulum whose string is 2/3 as long as the stick!

**🔵 Standard Terminology (Exam-Grade):** For a uniform rod pivoted at one end, I = ml²/3 and d = l/2, so equivalent simple-pendulum length is L_eq = I/(md) = (2/3)l. Matching ω = √(g/L_eq) determines the exact equivalent length.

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

**🟢 In Simple Terms (Plain Intuition):** Take the slope dω/dk = k / √(k² + a²)! When k is tiny near 0, the slope is flat (0). When k gets huge, the constant a² barely matters so the slope climbs smoothly up to 1!

**🔵 Standard Terminology (Exam-Grade):** Group velocity is v_g(k) = dω/dk = k / √(k² + a²), which approaches 0 as k → 0 and approaches 1 as k → ∞ (identical to relativistic dispersion with c = 1).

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

**🟢 In Simple Terms (Plain Intuition):** In SHM, position and acceleration are exact opposites (when pulled right, spring pulls left!), while velocity leads position by a quarter cycle — so position² and velocity² always trace a neat oval!

**🔵 Standard Terminology (Exam-Grade):** For x(t) = A sin(ωt), v = Aω cos(ωt) and a = −ω²x. Hence (x/A)² + (v/Aω)² = 1 (ellipse in phase space) and a vs x is a straight line of negative slope −ω² through the origin.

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

**🟢 In Simple Terms (Plain Intuition):** To barely tell two super-close yellow sodium colors apart, your grating needs total resolving power R = λ/Δλ = 589/0.6 ≈ 982. Since you're using 2nd order (m = 2), you only need half as many lines: 491!

**🔵 Standard Terminology (Exam-Grade):** By the Rayleigh criterion for a diffraction grating, chromatic resolving power R = λ/Δλ = mN. Solving for illuminated lines gives N = λ/(mΔλ) = 589.0 / (2 × 0.6) ≈ 491.

**Step-by-Step Reasoning:**
1. Average wavelength λ ≈ 589.3 nm (or 589.0 nm), separation Δλ = 0.6 nm.
2. Required resolving power: R = λ / Δλ = 589.3 / 0.6 = 982.17.
3. Equate to m N (m = 2): N = 982.17 / 2 = 491.08 ⇒ minimum whole lines = 491 (or 492).

**⚠️ Exam Trap:** Forgetting to divide by spectral order m = 2 (giving 982 lines instead of 491!).

**⚡ AIR-1 Shortcut:** N = λ / (m Δλ) = 589 / (2 × 0.6) ≈ 491!

</details>

---
