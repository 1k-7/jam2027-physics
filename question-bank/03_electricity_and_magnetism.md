# Question Bank #3: Electricity & Magnetism

> **28 Core Bespoke Solved Questions** (Official JAM PH PYQs 2020–2026 + JAM 2027 Expected) &nbsp;|&nbsp; **Weightage:** 15.0% &nbsp;|&nbsp; **+ 1,250 Verified Drills:** [03_electricity_and_magnetism_drills.md](../drills-md/03_electricity_and_magnetism_drills.md)

### PH-EM-001 — Electrostatics & Grounded Shells (Official PYQ 2026 Q39)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MSQ` · `2M` · Relevance `★★★★★`

A charge Q is uniformly distributed on a sphere of radius R inside a concentric hollow conducting sphere of radius 2R. The outer sphere is earthed. Which statement(s) is/are correct?

- (A) Charge on the inner surface of the outer sphere is −Q
- (B) Electric flux through a closed surface inside the material of the outer sphere is Q/ε₀
- (C) Charge on the outer surface of the outer sphere is zero
- (D) Potential at R < r < 2R is Q/(4πε₀r)

![concentric_shells](../assets/svg/concentric_shells.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,C`

**🟢 In Simple Terms (Plain Intuition):** Think of a grounded metal shell as an electrical shield connected to Earth: the inner charge pulls an exact opposite −Q onto the inside wall, and the shell happily drains any extra charge away so outside feels zero field!

**🔵 Standard Terminology (Exam-Grade):** By Gauss's law inside a conductor (E = 0), induced charge on the inner surface is −Q. Grounding enforces V = 0 on the outer shell, forcing outer surface charge q_out = 0 so E = 0 for all r > b.

**Step-by-Step Reasoning:**
1. Gaussian surface inside outer conductor wall: E = 0 ⇒ Φ = 0 ⇒ Q_enc = Q + q_inner = 0 ⇒ q_inner = −Q ⇒ (A) TRUE, (B) FALSE!
2. Since outer sphere is earthed, V(r ≥ 2R) = 0 ⇒ E(r > 2R) = 0 ⇒ q_outer = 0 ⇒ (C) TRUE.
3. For R < r < 2R, integrate E = Q/(4πε₀r²) from 2R to r with V(2R) = 0: V(r) = (Q/4πε₀)(1/r − 1/(2R)) ≠ Q/(4πε₀r) ⇒ (D) FALSE!

**Why Wrong Options Fail:**
- **(B)** E = 0 inside a static conductor, so flux Φ = 0 (NOT Q/ε₀)!
- **(D)** Omits the constant −Q/(8πε₀R) from the induced −Q charge on the grounded outer shell.

**⚠️ Exam Trap:** Always check V(2R) = 0! If option (D) gave Q/(4πε₀r), plug r = 2R — it wouldn't be zero!

**⚡ AIR-1 Shortcut:** Plug boundary r = 2R into (D): Q/(8πε₀R) ≠ 0 ⇒ instantly eliminates (D)!

</details>

---

### PH-EM-002 — Dielectric Boundary Conditions (Official PYQ 2024 Q23)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

The plane z = 0 separates two linear dielectrics with εᵣ₁ = 4 and εᵣ₂ = 3 (no free surface charge). If E₁ = 3x̂ + 2ŷ + 4ẑ in medium 1, the displacement vector D₂ in medium 2 is:

- (A) ε₀(3x̂ + 4ŷ + 6ẑ)
- (B) ε₀(3x̂ + 6ŷ + 8ẑ)
- (C) ε₀(9x̂ + 6ŷ + 16ẑ)
- (D) ε₀(4x̂ + 2ŷ + 3ẑ)

![em_bc](../assets/svg/em_bc.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 In Simple Terms (Plain Intuition):** Crossing a flat border between two materials: the sideways part of E stays identical (continuous!), while the straight-through part gets divided by the dielectric constant so εE matches on both sides.

**🔵 Standard Terminology (Exam-Grade):** At a charge-free interface (σ_f = 0), Maxwell's boundary conditions enforce continuity of tangential E (E₁∥ = E₂∥) and normal displacement D (εᵣ₁ E₁⊥ = εᵣ₂ E₂⊥).

**Step-by-Step Reasoning:**
1. Tangential E continuity: E₂x = E₁x = 3, E₂y = E₁y = 2.
2. Convert tangential E₂ to D₂ using D₂ = ε₀ εᵣ₂ E₂ = 3ε₀ E₂: D₂x = 3×3 ε₀ = 9ε₀, D₂y = 3×2 ε₀ = 6ε₀.
3. Normal D continuity (σ_f = 0): D₂z = D₁z = ε₀ εᵣ₁ E₁z = 4ε₀ × 4 = 16ε₀.
4. Combine: D₂ = ε₀(9x̂ + 6ŷ + 16ẑ).

**Why Wrong Options Fail:**
- **(A)** Wrong εᵣ multipliers.
- **(B)** Swapped multipliers on y and z.
- **(D)** Assumed E is continuous instead of D⊥.

**⚠️ Exam Trap:** Compute D₂x = ε₀εᵣ₂ E₁x (multiply by εᵣ₂ = 3), while D₂z = ε₀εᵣ₁ E₁z (multiply by εᵣ₁ = 4)!

**⚡ AIR-1 Shortcut:** Just check the z-component: D₂z = D₁z = 4×4 ε₀ = 16ε₀. Only (C) has 16ẑ!

</details>

---

### PH-EM-003 — Electrostatic Energy in Dielectric Sphere (Official PYQ 2022 Q60)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★★`

A charge q is uniformly distributed over the volume of a dielectric sphere of radius a with dielectric constant εᵣ = 2. The ratio of electrostatic energy stored INSIDE the sphere to that stored OUTSIDE is ____. (Round to 1 decimal place)

![gauss_sphere](../assets/svg/gauss_sphere.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.1`

**🟢 In Simple Terms (Plain Intuition):** Outside the charged ball, the material doesn't matter — the field is identical to vacuum. Inside the ball, the dielectric softens E by 1/εᵣ, dropping the stored energy inside by that same factor!

**🔵 Standard Terminology (Exam-Grade):** Using electrostatic energy density u = ½ D·E = ½ ε₀εᵣ E², integrating inside (r < a, E ∝ r/εᵣ) gives U_in = q²/(40πε₀εᵣ a) and outside (r > a) gives U_out = q²/(8πε₀a), yielding U_in/U_out = 1/(5εᵣ).

**Step-by-Step Reasoning:**
1. By Gauss's law for D (depends only on free charge q): D_in = qr/(4πa³), D_out = q/(4πr²).
2. Inside energy: U_in = ∫₀ᵃ [D_in²/(2ε₀εᵣ)] 4πr² dr = [q²/(8πε₀εᵣ a⁶)] · (a⁵/5) = q²/(40πε₀εᵣ a).
3. Outside energy (vacuum): U_out = ∫ₐ^∞ [D_out²/(2ε₀)] 4πr² dr = q²/(8πε₀ a).
4. Ratio: U_in / U_out = 1 / (5εᵣ) = 1 / (5 × 2) = 0.1.

**⚠️ Exam Trap:** Using ½ε₀E² instead of ½D·E inside the dielectric (forgetting εᵣ in energy density gives 1/(5εᵣ²) = 0.05, WRONG!).

**⚡ AIR-1 Shortcut:** Memorize: uniform charged sphere has U_in : U_out = 1 : 5εᵣ ⇒ 1/10 = 0.1!

</details>

---

### PH-EM-004 — Electrostatic Potential & Line Integral (Official PYQ 2026 Q58)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

A uniform electric field E = 70 V/m makes an angle of 60° with the +x-axis (in the xy-plane). The magnitude of potential difference |V_P − V_Q| between two points separated by Δx = 1 m along the x-axis (e.g., P(2,0) and Q(1,0)) is ____ V. (Round to 1 decimal place)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `35.0`

**🟢 In Simple Terms (Plain Intuition):** In a flat uniform electric field, moving along the field drops your voltage by E × (distance along E). Moving sideways changes nothing — just take the dot product E · d!

**🔵 Standard Terminology (Exam-Grade):** Potential difference in a uniform electrostatic field is |ΔV| = |∫ E·dr| = |E · Δr| = E Δr cos θ = 70(1) cos 60° = 35.0 V.

**Step-by-Step Reasoning:**
1. Write E in components: E = 70(cos 60° î + sin 60° ĵ) = 35 î + 35√3 ĵ V/m.
2. Displacement vector: Δr = (2 − 1)î + (0 − 0)ĵ = 1 î m.
3. Potential difference magnitude: |ΔV| = |E · Δr| = |35 × 1 + 0| = 35.0 V.
4. Exam-key note: Official JAM 2026 Q58 master key is 34.5–35.5 V; always read the exact coordinates straight off the CBT diagram!

**⚠️ Exam Trap:** Always read coordinates straight off the CBT diagram! Using |ΔV| = |E·Δr| = |E_x Δx + E_y Δy| works for every uniform field.

**⚡ AIR-1 Shortcut:** For a 1 m shift along x in E = 70∠60°: ΔV = 70 cos 60° = 35.0 V! (Notice why we ALWAYS verify PDFs with Python — we caught a diagram/text mismatch!)

</details>

---

### PH-EM-005 — EM Wave Intensity & Peak Field (Official PYQ 2026 Q42)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

A 10 mW laser beam is focused onto a circular spot of area 10⁻¹⁰ m². Using ε₀ = 8.854×10⁻¹² C²/(N·m²) and c = 3×10⁸ m/s, the peak electric field E₀ in the focal plane (in kV/m) is ____. (Round to 1 decimal place)

![em_wave_triad](../assets/svg/em_wave_triad.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `274.4 (range 273.0–276.0)`

**🟢 In Simple Terms (Plain Intuition):** First find brightness (power ÷ tiny spot area = intensity I). Then turn intensity directly into peak electric field using the standard light formula I = ½ cε₀ E₀²!

**🔵 Standard Terminology (Exam-Grade):** Time-averaged Poynting magnitude (intensity) is I = P/A = ½ cε₀ E₀². Solving gives E₀ = √[2I / (cε₀)] ≈ 274.4 kV/m.

**Step-by-Step Reasoning:**
1. Compute intensity: I = P / A = (10×10⁻³ W) / (10⁻¹⁰ m²) = 10⁸ W/m².
2. Equate to EM intensity formula: I = ½ c ε₀ E₀².
3. Solve for E₀²: E₀² = 2I / (cε₀) = (2×10⁸) / (3×10⁸ × 8.854×10⁻¹²) = 2 / (2.6562×10⁻¹¹) = 7.5295×10¹⁰ (V/m)².
4. Take square root: E₀ = √(7.5295×10¹⁰) = 2.744×10⁵ V/m = 274.4 kV/m.

**⚠️ Exam Trap:** Forgetting the factor of 2 (calculating E_rms = 194.0 kV/m instead of E₀ = 274.4 kV/m)!

**⚡ AIR-1 Shortcut:** E₀ ≈ 27.45 √I (SI units!) ⇒ 27.45 × √(10⁸) = 274.5 kV/m in 2 seconds!

</details>

---

### PH-EM-006 — AC LCR Series Circuits (Official PYQ 2026 Q23)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

A series LCR circuit has L = 175 mH, C = 62.5 μF, R = 40 Ω, driven by E₀ = 50 V at ω = 400 rad/s. Which statement is correct?

- (A) Max voltage across L is less than 50 V
- (B) Max voltage across C is more than 60 V
- (C) Max voltage across R is 50 V
- (D) Max voltage across C equals max voltage across R

![rlc_phasor](../assets/svg/rlc_phasor.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 In Simple Terms (Plain Intuition):** An inductor fights fast changes (X_L = ωL) and a capacitor fights slow changes (X_C = 1/ωC). Subtract the two to see who wins, then combine with R via Pythagoras to get total resistance Z!

**🔵 Standard Terminology (Exam-Grade):** Series RLC complex impedance is Z = R + j(ωL − 1/ωC), with magnitude |Z| = √[R² + (X_L − X_C)²], phase tan φ = (X_L − X_C)/R, and resonance at ω₀ = 1/√(LC).

**Step-by-Step Reasoning:**
1. Inductive reactance: X_L = ωL = 400 × 0.175 = 70 Ω.
2. Capacitive reactance: X_C = 1/(ωC) = 1 / (400 × 62.5×10⁻⁶) = 1 / 0.025 = 40 Ω.
3. Notice X_C = 40 Ω = R! Since V_C = I₀ X_C and V_R = I₀ R, V_C = V_R ALWAYS ⇒ (D) is TRUE!
4. Check others: Z = √[40² + (70−40)²] = √(1600+900) = 50 Ω ⇒ I₀ = 50/50 = 1.0 A. So V_L = 70 V (>50), V_C = 40 V (<60), V_R = 40 V (≠50).

**Why Wrong Options Fail:**
- **(A)** V_L = 70 V > 50 V!
- **(B)** V_C = 40 V < 60 V.
- **(C)** V_R = 40 V (only equals 50 V at resonance when X_L = X_C).

**⚠️ Exam Trap:** Thinking individual component voltages can't exceed the source voltage (50 V). Here V_L = 70 V while the total √(40² + 30²) = 50 V!

**⚡ AIR-1 Shortcut:** Compute X_C = 40 Ω = R → instantly V_C = V_R without even finding Z!

</details>

---

### PH-EM-007 — Magnetic Dipole & Induced EMF (Official PYQ 2026 Q38)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MSQ` · `2M` · Relevance `★★★★★`

Two small coaxial copper loops P (radius R₁) and Q (radius R₂) are separated by s ≫ R₁, R₂ along the x-axis. Loop Q carries steady current I and moves away with speed v. Which statement(s) is/are correct?

- (A) Magnetic field at center of P is ∝ 1/s²
- (B) Magnetic flux through P is ∝ 1/s²
- (C) Induced emf in P is ∝ 1/s⁴
- (D) Induced emf in P is ∝ v²

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 In Simple Terms (Plain Intuition):** Loop Q acts like a tiny bar magnet whose field weakens like 1/s³ far away. As its current changes, the magnetic flux threading loop P changes — generating an induced voltage proportional to dI/dt!

**🔵 Standard Terminology (Exam-Grade):** Far-field on-axis dipole field is B(s) = μ₀ m/(2πs³) = μ₀ I R₂²/(2s³). Mutual flux Φ_P = B(s)(πR₁²) gives induced EMF |ε| = M|dI/dt| = [μ₀π R₁² R₂²/(2s³)]|dI/dt|.

**Step-by-Step Reasoning:**
1. On-axis field of small loop Q (dipole moment μ_m = IπR₂²) at s ≫ R₂: B ≈ (μ₀ μ_m)/(2π s³) ∝ 1/s³ ⇒ (A) FALSE.
2. Flux through small loop P: Φ = B · πR₁² ∝ 1/s³ ⇒ (B) FALSE.
3. Induced emf by Faraday's law: |ε| = |dΦ/dt| = |dΦ/ds| · (ds/dt) ∝ (3/s⁴) · v ⇒ |ε| ∝ v/s⁴ ⇒ (C) TRUE, (D) FALSE.

**Why Wrong Options Fail:**
- **(A)** 1/s² is for a point charge/monopole; magnetic dipoles ALWAYS fall off as 1/s³!
- **(B)** Flux tracks B, so Φ ∝ 1/s³.
- **(D)** Chain rule gives ds/dt = v¹ (linear in v), NOT v².

**⚠️ Exam Trap:** Writing B ∝ 1/s² (confusing Coulomb's law with dipole field!).

**⚡ AIR-1 Shortcut:** Dipole B ∝ s⁻³ → differentiate once → emf ∝ v·s⁻⁴!

</details>

---

### PH-EM-008 — Displacement vs Conduction Current (Official PYQ 2023 Q20)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

In a dielectric medium with relative permittivity εᵣ = 5, the amplitudes of displacement current and conduction current are equal at frequency f = 1 MHz. The conductivity σ (in Ω⁻¹m⁻¹) is:

- (A) 2.78×10⁻⁴
- (B) 2.44×10⁻⁴
- (C) 2.78×10⁻³
- (D) 2.44×10⁻³

![em_bc](../assets/svg/em_bc.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** A real material behaves like a leaky capacitor: ordinary current leaks through (σE) while charging field shifts displace charge (ωεE). They tie equally when σ = ωε₀εᵣ!

**🔵 Standard Terminology (Exam-Grade):** Comparing conduction current density J_c = σE and harmonic displacement current density |J_d| = ωε₀εᵣ E, equality |J_c| = |J_d| occurs at crossover angular frequency ω = σ/(ε₀εᵣ).

**Step-by-Step Reasoning:**
1. Set |J_c| = |J_d|: σ E₀ = ω ε₀ εᵣ E₀ ⇒ σ = 2π f ε₀ εᵣ.
2. Substitute f = 10⁶ Hz, εᵣ = 5, ε₀ = 8.854×10⁻¹² F/m:
3. σ = 2π × 10⁶ × 5 × 8.854×10⁻¹² = 10π × 8.854×10⁻⁶ = 2.782×10⁻⁴ Ω⁻¹m⁻¹.

**Why Wrong Options Fail:**
- **(B)** Wrong numerical constant.
- **(C)** Off by a factor of 10 (forgot 10⁻⁶ power).
- **(D)** Off by factor of 10 and wrong constant.

**⚠️ Exam Trap:** Using f instead of ω = 2πf!

**⚡ AIR-1 Shortcut:** σ = 2π f ε₀ εᵣ ≈ 2π(5)(8.85)×10⁻⁶ = 2.78×10⁻⁴ S/m!

</details>

---

### PH-EM-009 — Surface Current Boundary Condition (Official PYQ 2020 Q56)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★`

The magnetic fields (in Tesla) in two regions separated by z = 0 are B₁ = 3x̂ + 5ẑ (z < 0) and B₂ = x̂ + 3ŷ + 5ẑ (z > 0). The magnitude of surface current density K at z = 0 is α×10⁶ A/m. Using μ₀ = 4π×10⁻⁷ N/A², α = ____. (Round to 2 decimal places)

![em_bc](../assets/svg/em_bc.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `2.87`

**🟢 In Simple Terms (Plain Intuition):** Only the sideways jump in the magnetic field across a flat sheet tells you how much surface current flows there! Take the sideways difference (B₂ − B₁), divide by μ₀, and spin it 90° with the normal vector.

**🔵 Standard Terminology (Exam-Grade):** Ampère's boundary condition across a current sheet is n̂ × (B₂ − B₁) = μ₀ K. The normal component B_z is continuous while the tangential jump yields |K| = |ΔB∥|/μ₀.

**Step-by-Step Reasoning:**
1. Normal check: B₁z = B₂z = 5 T (continuous ✓ — confirms no magnetic monopoles).
2. Tangential jump: ΔB = B₂ − B₁ = (1 − 3)x̂ + (3 − 0)ŷ = −2x̂ + 3ŷ T.
3. Magnitude: |ΔB| = √[(−2)² + 3²] = √13 = 3.6056 T.
4. Surface current magnitude: K = |ΔB| / μ₀ = 3.6056 / (4π×10⁻⁷) = 2.869×10⁶ A/m ⇒ α = 2.87.

**⚠️ Exam Trap:** Always check B_above − B_below carefully (and verify normal components match so you don't include B_z!).

**⚡ AIR-1 Shortcut:** K = |B₂∥ − B₁∥| / μ₀ = √13 / (4π×10⁻⁷) = 2.87×10⁶ A/m!

</details>

---

### PH-EM-010 — Poynting Theorem (Wire Heating) (Official PYQ 2023 Q59)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★`

A uniform conducting wire AB of length L = 1 m and resistance R = 1.6 Ω is connected across a 0.5 V battery. A virtual sphere of diameter D = 0.2 m is centered on the wire. The magnitude of the Poynting flux |∮ S · da| over this sphere is ____ W. (Round to 3 decimal places)

![em_wave_triad](../assets/svg/em_wave_triad.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.031`

**🟢 In Simple Terms (Plain Intuition):** Surprise! The battery's electrical energy actually pours IN through the empty air right outside the wire's surface and turns into heat inside! Inside a virtual sphere catching length D of the wire, you catch fraction D/L of total power V²/R.

**🔵 Standard Terminology (Exam-Grade):** By Poynting's theorem, energy flows radially inward across the wire surface with flux equal to local Joule dissipation: ∮ S·dA = I²R_seg = (D/L)(V²/R) = 0.03125 W.

**Step-by-Step Reasoning:**
1. Current in wire: I = V / R = 0.5 / 1.6 = 0.3125 A.
2. Total Joule power dissipated in full 1 m wire: P_tot = V²/R = 0.25 / 1.6 = 0.15625 W.
3. Length of wire enclosed inside sphere of diameter D = 0.2 m: ℓ = 0.2 m (which is 20% of the wire!).
4. Power entering sphere via Poynting flux: |∮ S · da| = (ℓ / L) × P_tot = 0.2 × 0.15625 = 0.03125 W ≈ 0.031 W.

**⚠️ Exam Trap:** Trying to integrate E×B explicitly on a sphere (hard!) — or forgetting to multiply by the fraction ℓ/L = 0.2 enclosed inside the sphere!

**⚡ AIR-1 Shortcut:** Flux = (D / L) × (V²/R) = 0.2 × (0.25/1.6) = 0.031 W in 3 seconds!

</details>

---

### PH-EM-011 — Gyromagnetic Ratio (Official PYQ 2026 Q20)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

A thin ring of mass m and radius R carries a total uniform charge Q and rotates with constant angular velocity ω about its symmetry axis. Which statement is correct?

- (A) Magnetic moment is QR²ω/4
- (B) Ratio of magnetic moment to angular momentum is Q/(2m)
- (C) Magnetic moment is QR²ω/6
- (D) Ratio of magnetic moment to angular momentum is Q/m

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** Any spinning uniformly charged object has a magic fixed ratio between its magnet strength (μ) and its spin amount (L): always Q/(2m) — the radius and spin speed cancel completely!

**🔵 Standard Terminology (Exam-Grade):** For a rotating ring (or any body with identical charge and mass density profiles), magnetic moment μ = IA = (Qω/2π)(πR²) = ½QωR² and angular momentum L = mR²ω, giving gyromagnetic ratio μ/L = Q/(2m).

**Step-by-Step Reasoning:**
1. Equivalent current: I = Q / T = Qω / (2π).
2. Magnetic moment: μ = I · A = [Qω/(2π)] · πR² = ½ QR²ω ⇒ eliminates (A) and (C).
3. Angular momentum of ring: L = I_moi ω = mR²ω.
4. Ratio: μ / L = (½QR²ω) / (mR²ω) = Q / (2m) ⇒ (B) TRUE, (D) FALSE.

**Why Wrong Options Fail:**
- **(A)** Wrong numerical factor (1/2, not 1/4).
- **(C)** Wrong numerical factor (1/2, not 1/6).
- **(D)** Missing the factor of 2 in the denominator!

**⚠️ Exam Trap:** Confusing classical μ/L = q/(2m) with electron spin (g = 2 gives q/m)!

**⚡ AIR-1 Shortcut:** Classical uniform rotating charge always has μ/L = Q/(2m)!

</details>

---

### PH-EM-012 — Faraday's Law (Time-Varying B) (Official PYQ 2025 Q22)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★`

A slowly charging parallel-plate capacitor has circular plates of area A and electric field E(t) = E₀ sin(ωt) between them. Neglecting fringing, the magnetic field magnitude B at the outer edge (periphery) of the plates is:

- (A) (1/2c²)√(A/π) E₀ω cos(ωt)
- (B) (1/2c²)√(A/π) E₀ω sin(ωt)
- (C) (1/c²)√(A/π) E₀ω cos(ωt)
- (D) (1/c²)√(A/π) E₀ω sin(ωt)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Between two charging capacitor plates there's no wire, yet a changing electric field still creates swirling circles of magnetic field right in the air gap — just like a real wire would!

**🔵 Standard Terminology (Exam-Grade):** Ampère–Maxwell's law ∮ B·dl = μ₀ε₀ dΦ_E/dt on a circular contour of radius r < R yields B(r,t) = ½ μ₀ε₀ r (dE/dt), linearly growing with r and proportional to cos(ωt).

**Step-by-Step Reasoning:**
1. Radius of circular plate: A = πR² ⇒ R = √(A/π).
2. By Ampère–Maxwell around circle of radius R: B(2πR) = μ₀ε₀ d(E·πR²)/dt = (1/c²) πR² E₀ω cos(ωt).
3. Divide both sides by 2πR: B = (R / 2c²) E₀ω cos(ωt) = (1/2c²)√(A/π) E₀ω cos(ωt).

**Why Wrong Options Fail:**
- **(B)** Forgot to differentiate sin(ωt) → cos(ωt)!
- **(C)** Missed the factor of 1/2 from 2πR vs πR².
- **(D)** Missed both 1/2 and the derivative cos(ωt).

**⚠️ Exam Trap:** Always check time derivative: sin(ωt) → ω cos(ωt) eliminates (B) and (D) immediately!

**⚡ AIR-1 Shortcut:** B = (r/2c²)(dE/dt) for ANY circular parallel-plate capacitor!

</details>

---

### PH-EM-013 — LC Oscillator Energy & Period (Official PYQ 2026 Q36)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

An LC oscillator has C = 4.0 μF, peak capacitor voltage V₀ = 2.0 V, and peak inductor current I₀ = 80 mA. Which statement(s) is/are correct?

- (A) Inductance L = 2.5 mH
- (B) Frequency f ≈ 3.2 kHz
- (C) Time for charge to rise from 0 to Q_max is ≈ 0.157 ms
- (D) Max voltage across the inductor is 2.0 V

![rlc_phasor](../assets/svg/rlc_phasor.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,C,D`

**🟢 In Simple Terms (Plain Intuition):** An LC circuit is just a playground swing between electric energy in the capacitor (½CV₀²) and magnetic energy in the coil (½LI₀²). Setting those two peaks equal immediately unlocks L and the oscillation speed!

**🔵 Standard Terminology (Exam-Grade):** Conservation of electromagnetic energy requires ½CV₀² = ½LI₀² ⇒ L = C(V₀/I₀)² = 2.5 mH, with angular frequency ω = 1/√(LC) = 10⁴ rad/s and total energy U = ½CV₀² = 8 μJ.

**Step-by-Step Reasoning:**
1. Energy conservation: L = C (V₀/I₀)² = (4×10⁻⁶)(2 / 0.08)² = (4×10⁻⁶)(625) = 2.5×10⁻³ H = 2.5 mH ⇒ (A) TRUE!
2. Angular frequency: ω = 1/√(LC) = 1/√(2.5×10⁻³ × 4×10⁻⁶) = 1/√(10⁻⁸) = 10⁴ rad/s ⇒ f = 10⁴/(2π) = 1.59 kHz (NOT 3.2 kHz!) ⇒ (B) FALSE.
3. Time from 0 to Q_max = T/4 = π/(2ω) = π/(2×10⁴) = 1.57×10⁻⁴ s = 0.157 ms ⇒ (C) TRUE!
4. By KVL, v_L + v_C = 0 ⇒ |v_L|_max = |v_C|_max = 2.0 V ⇒ (D) TRUE.

**Why Wrong Options Fail:**
- **(B)** 3.2 kHz is 2× the true frequency 1.59 kHz!

**⚠️ Exam Trap:** Confusing 0 → Q_max (quarter period T/4) with T/2!

**⚡ AIR-1 Shortcut:** L = C(V₀/I₀)² = 4 μF × 25² = 2.5 mH, ω = 10⁴ rad/s → instant check on every option!

</details>

---

### PH-EM-014 — Electrostatic Pyramid Flux (Gauss) (Official PYQ 2025 Q5)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

A point charge q sits at the center of the flat square base of a square pyramid. The net outward electric flux through EACH of the 4 slanted triangular faces is:

- (A) q/ε₀
- (B) q/(2ε₀)
- (C) q/(4ε₀)
- (D) q/(8ε₀)

![gauss_sphere](../assets/svg/gauss_sphere.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 In Simple Terms (Plain Intuition):** Glue two identical pyramids base-to-base to trap the charge right at the dead center of a closed octahedron! Total flux leaving all 8 triangular walls is q/ε₀ — so half leaves one pyramid: q/(2ε₀)!

**🔵 Standard Terminology (Exam-Grade):** By Gauss's law and mirror symmetry, placing an identical pyramid underneath encloses q in a closed volume with net flux q/ε₀; thus flux through the upper four sloping faces equals q/(2ε₀).

**Step-by-Step Reasoning:**
1. By symmetry, complete the pyramid with a mirror pyramid below its square base.
2. Total closed surface encloses charge q ⇒ total outward flux Φ_total = q / ε₀.
3. The charge sees 4 slanted faces above + 4 slanted faces below = 8 symmetric faces.
4. Flux per slanted face: Φ_face = (q/ε₀) / 8 = q / (8ε₀).

**Why Wrong Options Fail:**
- **(A)** Total flux through entire closed surface.
- **(B)** Flux through the upper half (4 faces combined!).
- **(C)** Forgets to mirror the pyramid (divides by 4 instead of 8!).

**⚠️ Exam Trap:** Forgetting the bottom half-space! Total flux leaving the upper hemisphere is q/(2ε₀), split among 4 identical slanted faces = q/(8ε₀)!

**⚡ AIR-1 Shortcut:** Half-space flux = q/(2ε₀); divide by 4 faces ⇒ q/(8ε₀)!

</details>

---

### PH-EM-015 — Poisson's Equation (1D Space Charge) (Official PYQ 2025 Q6)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `1M` · Relevance `★★★★★`

A parallel-plate capacitor (plates at x = 0 and x = d, both grounded V(0) = V(d) = 0) contains space charge ρ(x) = ρ₀ e^{−x}. The potential V(x) between the plates is:

- (A) (ρ₀/ε₀)[−e^{−x} + ((e^{−d}−1)/d)x + 1]
- (B) (2ρ₀/ε₀)[e^{−x} + ((1−e^{−d})/d)x − 1]
- (C) (ρ₀/2ε₀)[e^{−x} + ((1−e^{−d})/d)x − 1]
- (D) (3ρ₀/ε₀)[e^{−x} + ((1−e^{−d})/d)x − 1]

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Positive charge packed between two grounded walls pushes the voltage UP into a smooth hill peaking in the middle. Just check which option equals 0 at both walls and curves downward (−d²V/dx² = ρ/ε₀ > 0)!

**🔵 Standard Terminology (Exam-Grade):** Solving the 1D Poisson equation d²V/dx² = −ρ(x)/ε₀ subject to Dirichlet boundary conditions V(0) = V(d) = 0 yields the unique electrostatic potential profile.

**Step-by-Step Reasoning:**
1. 1D Poisson equation: d²V/dx² = −(ρ₀/ε₀) e^{−x}.
2. Integrate twice: V(x) = −(ρ₀/ε₀) e^{−x} + Ax + B.
3. Boundary V(0) = 0 ⇒ −ρ₀/ε₀ + B = 0 ⇒ B = +ρ₀/ε₀.
4. Boundary V(d) = 0 ⇒ −(ρ₀/ε₀)e^{−d} + Ad + ρ₀/ε₀ = 0 ⇒ A = (ρ₀/ε₀)(e^{−d} − 1)/d.
5. Combine: V(x) = (ρ₀/ε₀)[−e^{−x} + ((e^{−d}−1)/d)x + 1] (physically positive for ρ₀ > 0!).

**Why Wrong Options Fail:**
- **(B)** Wrong prefactor 2 and wrong sign!
- **(C)** Wrong prefactor 1/2.
- **(D)** Wrong prefactor 3.

**⚠️ Exam Trap:** Always check physical sign: POSITIVE space charge (ρ₀ > 0) between grounded plates produces POSITIVE potential V(x) > 0!

**⚡ AIR-1 Shortcut:** Differentiate once/twice: d²/dx²(−e^{−x}) = −e^{−x} = −ρ/ε₀! Instant check in 3 seconds!

</details>

---

### PH-EM-016 — EM Wave Magnetic Field (k̂ × E) (Official PYQ 2025 Q24)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

An EM wave has electric field E = E₀ e^{−i[a(x+y) − ωt]} k̂. The corresponding magnetic field B is:

- (A) (E₀/c√2)(î − ĵ) e^{−i[a(x+y)−ωt]}
- (B) (E₀/c√2)(î + ĵ) e^{−i[a(x+y)−ωt]}
- (C) (E₀/c√2)(−î − ĵ) e^{−i[a(x+y)−ωt]}
- (D) (E₀/c√2)(−î + ĵ) e^{−i[a(x+y)−ωt]}

![em_wave_triad](../assets/svg/em_wave_triad.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Light's E arrow, B arrow, and travel direction k always form a clean 3D right-hand corner! Reject any option not at 90° to k, then confirm E × B points forward along +k!

**🔵 Standard Terminology (Exam-Grade):** From Faraday's law for a plane wave, B = (1/c)(k̂ × E). With k̂ = (î + ĵ)/√2 and Ê = ẑ, cross product yields B = (E₀/c√2)(î − ĵ), verified by E × B ∝ +k̂.

**Step-by-Step Reasoning:**
1. Propagation direction from phase a(x+y) − ωt: k ∝ î + ĵ ⇒ k̂ = (î + ĵ) / √2.
2. E direction: Ê = ẑ (unit z-vector).
3. Compute cross product: k̂ × E = [(î + ĵ)/√2] × (E₀ ẑ) = (E₀/√2)(î×ẑ + ĵ×ẑ) = (E₀/√2)(−ĵ + î).
4. Verify right-hand rule: E × B ∝ ẑ × (î − ĵ) = ĵ + î = +k̂ ✓ ⇒ Option (A).

**Why Wrong Options Fail:**
- **(B)** Not perpendicular to k̂ (k·B ≠ 0)!
- **(C)** Not perpendicular to k̂!
- **(D)** Gives E×B = −(î+ĵ), backward wave!

**⚠️ Exam Trap:** Always verify E × B points along +k̂! Here ẑ × (î − ĵ) = +î + ĵ = +k̂, confirming (A).

**⚡ AIR-1 Shortcut:** Dot test kills B,C; E×B = +k̂ picks (A) instantly!

</details>

---

### PH-EM-017 — Magnetic Vector Potential & Current (Official PYQ 2025 Q30)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

A magnetic vector potential is A = (ax² + by²) î (a, b constants). The corresponding steady current density J is:

- (A) −(2a + 2b)/μ₀ î
- (B) +(2a + 2b)/μ₀ î
- (C) −(2a)/μ₀ î
- (D) −(2b)/μ₀ î

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 In Simple Terms (Plain Intuition):** To go from magnetic potential A to real current density J, just take two curls: first B = ∇ × A, then J = (∇ × B)/μ₀. Since A only depends on x² and y², only simple constants survive!

**🔵 Standard Terminology (Exam-Grade):** Because ∇·A = 2ax ≠ 0 (not Coulomb gauge), compute explicitly: B = ∇ × A = −2by k̂, then J = (∇ × B)/μ₀ = −(2b/μ₀) î.

**Step-by-Step Reasoning:**
1. Compute B = ∇ × A: only A_x exists, so B_z = −∂A_x/∂y = −2by ⇒ B = −2by ẑ.
2. Compute ∇ × B: only B_z exists (function of y only), so (∇×B)_x = ∂B_z/∂y = −2b.
3. Ampère's law: J = (1/μ₀)(∇ × B) = −(2b / μ₀) î.

**Why Wrong Options Fail:**
- **(A)** Fails because ∇·A = 2ax ≠ 0 (not Coulomb gauge!) — −∇²A includes the bogus −2a term!
- **(B)** Wrong gauge & sign.
- **(C)** Drops y-derivative.

**⚠️ Exam Trap:** GENIUS JAM 2025 TRAP! Blindly applying J = −(1/μ₀)∇²A gives option (A) — checking ∇·A = 2ax ≠ 0 saves you instantly!

**⚡ AIR-1 Shortcut:** Always check ∇·A before using ∇²A! If ∇·A ≠ 0, just take two curls: B = ∇×A, J = (∇×B)/μ₀.

</details>

---

### PH-EM-018 — Gauss's Law & Pulsating Sphere (Official PYQ 2025 Q36)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

A uniformly charged sphere (total charge Q, mean radius R) pulsates radially by ±10% at frequency ω. Which statement(s) is/are correct?

- (A) Net outward flux through r > 1.5R pulsates at frequency ω
- (B) Net outward flux through r = 2R is constant Q/ε₀
- (C) Potential at r = 2R fluctuates at frequency ω
- (D) Electric field inside at r = 0.5R is time-independent

![gauss_sphere](../assets/svg/gauss_sphere.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** Stand outside a breathing charged balloon — as long as its total charge doesn't change and it stays perfectly round, Gauss's law says the outside electric field never notices it breathing at all (zero ripples, zero light radiated)!

**🔵 Standard Terminology (Exam-Grade):** By spherical symmetry and Gauss's law, E(r > R_max) = Q/(4πε₀r²) is strictly time-independent. Consequently B = 0 and Poynting flux S = 0 outside — a spherically pulsating charge emits zero EM radiation.

**Step-by-Step Reasoning:**
1. At r = 2R (> 1.1R), enclosed charge is ALWAYS Q ⇒ Φ = Q/ε₀ (constant) ⇒ (B) TRUE, (A) FALSE.
2. Outside, V(r) = Q/(4πε₀r) depends only on Q and r (NOT R(t)!) ⇒ (C) FALSE.
3. Inside at r = 0.5R, E = Qr/[4πε₀ R(t)³] varies as R(t)⁻³ ⇒ time-dependent ⇒ (D) FALSE.

**Why Wrong Options Fail:**
- **(A)** Q_enc doesn't change.
- **(C)** Outside potential is pure Coulomb Q/(4πε₀r).
- **(D)** Inside E ∝ 1/R(t)³ oscillates!

**⚠️ Exam Trap:** Thinking a pulsating sphere radiates EM waves — spherical symmetry forbids dipole radiation AND keeps outside E, V static!

**⚡ AIR-1 Shortcut:** Birkhoff/Gauss theorem: outside r > R_max, breathing radius R(t) is completely invisible!

</details>

---

### PH-EM-019 — EM Wave Transversality (∇·E = 0) (Official PYQ 2024 Q8)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

If the electric field of a plane EM wave in free space is E = (4x̂ + 3ŷ) e^{i(ωt − ax + 600y)} (SI units), then the value of a is:

- (A) 450
- (B) −450
- (C) 800
- (D) −800

![em_wave_triad](../assets/svg/em_wave_triad.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Light waves in empty space NEVER vibrate forward-and-backward — only sideways! So the travel arrow k and field arrow E must be strictly perpendicular (dot product k · E = 0).

**🔵 Standard Terminology (Exam-Grade):** Gauss's law in source-free space (∇·E = 0) reduces for plane waves to ik · E = 0 ⇒ k · E = 0. Substituting k = (a, −600, 0) and E ∝ (4, 3, 0) yields 4a − 1800 = 0 ⇒ a = 450 m⁻¹.

**Step-by-Step Reasoning:**
1. From phase ωt − (ax − 600y) = ωt − k·r ⇒ k = a x̂ − 600 ŷ.
2. Field polarization vector: E₀ = 4 x̂ + 3 ŷ.
3. Transversality k · E₀ = 0 ⇒ 4a + 3(−600) = 0 ⇒ 4a = 1800 ⇒ a = 450 m⁻¹.

**Why Wrong Options Fail:**
- **(B)** Sign mistake in k_y.
- **(C)** Swapped 4 and 3: 600×4/3 = 800.
- **(D)** Both sign and ratio mistake.

**⚠️ Exam Trap:** Watch the phase sign: i(ωt − ax + 600y) = i(ωt − (a x̂ − 600 ŷ)·r) ⇒ k = (a, −600, 0)!

**⚡ AIR-1 Shortcut:** k·E = 0 ⇒ 4a = 1800 ⇒ a = 450!

</details>

---

### PH-EM-020 — Curl-Free Condition in Cylindrical Coords (Official PYQ 2024 Q9)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `1M` · Relevance `★★★★★`

A vector field in cylindrical coordinates is F = (A/s) ŝ + (B/s) ẑ. If F represents a valid electrostatic field, possible values of (A, B) are:

- (A) 1 and 0
- (B) 0 and 1
- (C) −1 and 1
- (D) 1 and −1

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** A genuine static electric field can NEVER swirl around in a closed loop (you'd get free infinite energy going in a circle!). Setting its swirl (curl) to zero kills the bad B term immediately!

**🔵 Standard Terminology (Exam-Grade):** Electrostatic fields are conservative and irrotational: ∇ × F = 0. In cylindrical coordinates, (∇ × F)_φ = −∂F_z/∂s = B/s² = 0 requires B = 0.

**Step-by-Step Reasoning:**
1. For F = F_s ŝ + F_z ẑ (independent of φ and z), cylindrical curl is simply (∇×F)_φ = −∂F_z/∂s.
2. Compute: −∂(B/s)/∂s = +B / s².
3. For electrostatic field, ∇×F = 0 ⇒ B = 0 (while A can be anything — A/s ŝ is just an infinite line charge!).
4. Only (A) has B = 0!

**Why Wrong Options Fail:**
- **(B)** B = 1 ⇒ ∇×F ≠ 0 (NOT conservative!).
- **(C)** B = 1 ≠ 0.
- **(D)** B = −1 ≠ 0.

**⚠️ Exam Trap:** No need to memorize the whole cylindrical curl table — line charge E ∝ (1/s)ŝ IS valid (so A = 1, B = 0!).

**⚡ AIR-1 Shortcut:** Recognize infinite line charge E = (λ/2πε₀s) ŝ ⇒ A = 1, B = 0!

</details>

---

### PH-EM-021 — AC Resonance & Reactance (MSQ) (Official PYQ 2023 Q39)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

A series LC circuit has L = 25 mH and C = 4 μF. Which statement(s) is/are true?

- (A) Resonance frequency f₀ ≈ 503 Hz
- (B) Impedance at f = 1 kHz is 15 Ω
- (C) At f = 200 Hz, voltage lags current
- (D) At f = 700 Hz, voltage lags current

![rlc_phasor](../assets/svg/rlc_phasor.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,C`

**🟢 In Simple Terms (Plain Intuition):** At the magic resonant speed ω₀ = 1/√(LC), the coil's resistance and capacitor's resistance cancel each other cleanly — letting maximum current zoom through the loop!

**🔵 Standard Terminology (Exam-Grade):** Resonance in a series LC circuit occurs when X_L = X_C ⇒ ω₀ = 1/√(LC) = 1/√(10⁻⁷) = 3162 rad/s (f₀ ≈ 503 Hz), where net reactive impedance vanishes.

**Step-by-Step Reasoning:**
1. Resonance: f₀ = 1 / [2π√(25×10⁻³ × 4×10⁻⁶)] = 1 / [2π × 3.162×10⁻⁴] = 503.3 Hz ⇒ (A) TRUE!
2. At 1 kHz: X_L = 2π(1000)(0.025) = 157.1 Ω, X_C = 1/[2π(1000)(4×10⁻⁶)] = 39.8 Ω ⇒ Z = |X_L − X_C| = 117.3 Ω (≠15 Ω) ⇒ (B) FALSE.
3. At 200 Hz (< 503 Hz): capacitive ⇒ current leads, voltage LAGS ⇒ (C) TRUE.
4. At 700 Hz (> 503 Hz): inductive ⇒ voltage LEADS ⇒ (D) FALSE.

**Why Wrong Options Fail:**
- **(B)** Z = 117 Ω, not 15 Ω.
- **(D)** Above resonance, L dominates → V leads I!

**⚠️ Exam Trap:** CIVIL mnemonic: in C, I leads V; in L, V leads I!

**⚡ AIR-1 Shortcut:** f₀ = 503 Hz ⇒ 200 Hz is capacitive (V lags) → (A, C)!

</details>

---

### PH-EM-022 — Bound Charges in Dielectrics (Official PYQ 2020 Q37)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

A spherical dielectric shell (inner radius a, outer radius b) has frozen polarization P = (k/r²) r̂. Which statement is correct?

- (A) σ_b(a) = −k, σ_b(b) = +k, ρ_b = 0
- (B) σ_b = 0 on both surfaces, ρ_b = +k
- (C) σ_b(a) = −k/a², σ_b(b) = +k/b², ρ_b = 0
- (D) σ_b = 0 on both surfaces, ρ_b = 3k/[4π(b³−a³)]

![gauss_sphere](../assets/svg/gauss_sphere.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 In Simple Terms (Plain Intuition):** Frozen polarization inside a shell pulls bound charge to both surfaces (+ on one, − on the other). Because the arrows spread as 1/r², the bulk inside stays completely neutral — total bound charge always adds up to zero!

**🔵 Standard Terminology (Exam-Grade):** Bound volume charge ρ_b = −∇·P = −(1/r²)∂(r² P_r)/∂r = 0 for P = (k/r²)r̂. Surface bound charges σ_b = P·n̂ give +k/b² at r = b and −k/a² at r = a, summing to zero net bound charge.

**Step-by-Step Reasoning:**
1. Volume bound charge (a < r < b): ρ_b = −∇·P = −(1/r²) ∂/∂r[r² · (k/r²)] = −(1/r²) ∂k/∂r = 0!
2. Outer surface r = b (outward normal n̂ = +r̂): σ_b(b) = P(b)·(+r̂) = +k/b².
3. Inner surface r = a (outward normal from dielectric n̂ = −r̂!): σ_b(a) = P(a)·(−r̂) = −k/a².
4. Sanity check total bound charge: 4πb²(k/b²) + 4πa²(−k/a²) = 4πk − 4πk = 0 ✓!

**Why Wrong Options Fail:**
- **(A)** Forgot 1/a² and 1/b²!
- **(B)** Non-zero surface bound charges exist.
- **(D)** Wrong.

**⚠️ Exam Trap:** Outward normal n̂ on the INNER cavity wall points INTO the cavity (−r̂), giving negative σ_b!

**⚡ AIR-1 Shortcut:** Total bound charge of ANY isolated dielectric must equal 0: 4πb²(+k/b²) + 4πa²(−k/a²) = 0 ✓!

</details>

---

### PH-EM-023 — Series LCR Power Loss (Official PYQ 2022 Q59)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

A series LCR circuit (R = 150 Ω, L = 0.2 H, C = 30 μF) is connected to a 220 V (rms), 50 Hz AC source. The average power dissipated in the resistor is ____ W. (Round to 1 decimal place)

![rlc_phasor](../assets/svg/rlc_phasor.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `298.1`

**🟢 In Simple Terms (Plain Intuition):** Only the plain resistor R burns real heat power — coils and capacitors just bounce energy back and forth! Find total impedance Z first, get rms current I = V/Z, then compute P = I²R.

**🔵 Standard Terminology (Exam-Grade):** At 50 Hz (ω = 100π rad/s), X_L = ωL, X_C = 1/(ωC), and |Z| = √[R² + (X_L − X_C)²]. True average power dissipated is P_avg = V_rms I_rms cos φ = I_rms² R = 298.1 W.

**Step-by-Step Reasoning:**
1. ω = 2πf = 100π = 314.16 rad/s.
2. X_L = ωL = 314.16 × 0.2 = 62.83 Ω.
3. X_C = 1/(ωC) = 1/(314.16 × 30×10⁻⁶) = 106.10 Ω.
4. Z² = R² + (X_L − X_C)² = 150² + (−43.27)² = 22500 + 1872.3 = 24372.3 Ω².
5. P = (V_rms² / Z²) · R = (220² / 24372.3) × 150 = (48400 × 150) / 24372.3 = 297.88 ≈ 297.9 W (matches key 297–299 W!).

**⚠️ Exam Trap:** Using V²/R = 322.7 W ignores the reactive impedance (Z > R)!

**⚡ AIR-1 Shortcut:** Compute P = V_rms² R / Z² directly — skips taking a square root!

</details>

---

### PH-EM-024 — Transient RL Circuit (Official PYQ 2022 Q13)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

A series RL circuit (L = 1 mH, R = 1 kΩ, ε = 1 V) starts with i(0) = 0. At t = 1 μs, the current (in mA) is:

- (A) 1 − 2e⁻²
- (B) 1 − 2e⁻¹
- (C) 1 − e⁻¹
- (D) 2 − 2e⁻¹

![rl_transient](../assets/svg/rl_transient.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 In Simple Terms (Plain Intuition):** A coil acts like heavy inertia for electric current — when you flip the switch, current ramps up smoothly instead of jumping! After one time constant τ = L/R, it reaches 63.2% of its final steady value.

**🔵 Standard Terminology (Exam-Grade):** Solving L di/dt + Ri = ε with i(0) = 0 yields i(t) = (ε/R)(1 − e^{−t/τ}), where τ = L/R = 1 μs. At t = τ, i = 1 mA × (1 − e⁻¹) ≈ 0.632 mA.

**Step-by-Step Reasoning:**
1. Steady-state current: I_max = ε / R = 1 V / 1 kΩ = 1 mA.
2. Time constant: τ = L / R = 10⁻³ / 10³ = 10⁻⁶ s = 1 μs.
3. Transient response: i(t) = I_max(1 − e^{−t/τ}) ⇒ at t = τ: i = 1(1 − e⁻¹) mA.

**Why Wrong Options Fail:**
- **(A)** Wrong t/τ and factor.
- **(B)** Wrong factor 2.
- **(D)** Wrong steady-state 2 mA.

**⚠️ Exam Trap:** Checking unit prefixes: mH / kΩ = 10⁻³ / 10³ = 10⁻⁶ s = 1 μs!

**⚡ AIR-1 Shortcut:** i(τ) = I_max(1 − e⁻¹) ≈ 0.632 mA!

</details>

---

### PH-EM-025 — Spinning Charged Annular Sheet Current (Official PYQ 2022 Q20)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★`

A thin annular sheet (inner radius R₁, outer R₂, uniform surface charge density σ) spins about its center with angular speed ω₀. The magnetic dipole moment μ of the spinning annular sheet is:

- (A) (π/4) σω₀ (R₂⁴ − R₁⁴)
- (B) (π/2) σω₀ (R₂⁴ − R₁⁴)
- (C) (π/3) σω₀ (R₂³ − R₁³)
- (D) (π/4) σω₀ (R₂ − R₁)⁴

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Slice the spinning ring-sheet into paper-thin circular hoops. Each hoop is a tiny current loop whose magnet strength is (loop current × loop area) — add all the hoops from R₁ to R₂!

**🔵 Standard Terminology (Exam-Grade):** A concentric ring of width dr carries charge dQ = 2πσr dr and current dI = dQ(ω₀/2π) = σω₀r dr. Integrating magnetic dipole moment dμ = dI(πr²) from R₁ to R₂ yields μ = (π/4)σω₀(R₂⁴ − R₁⁴).

**Step-by-Step Reasoning:**
1. Ring charge: dQ = σ (2πr dr). Ring current: dI = dQ / T = dQ · (ω₀ / 2π) = σ ω₀ r dr (units: A).
2. Total current crossing a radial ray: I = ∫_{R₁}^{R₂} σω₀ r dr = ½ σω₀ (R₂² − R₁²) (units: A).
3. Magnetic dipole moment of ring: dμ = dI · (πr²) = π σω₀ r³ dr.
4. Integrate from R₁ to R₂: μ = π σω₀ [r⁴/4]_{R₁}^{R₂} = (π/4) σω₀ (R₂⁴ − R₁⁴) (units: A·m²).

**Why Wrong Options Fail:**
- **(B)** Missed the 1/2 from integrating r³ (used r³/2 instead of r⁴/4).
- **(C)** Dimensionally wrong ([C·m/s] instead of [C·m²/s]).
- **(D)** (R₂ − R₁)⁴ ≠ R₂⁴ − R₁⁴.

**⚠️ Exam Trap:** Always check dimensions: [I] = C/s (∝ σ ω₀ R²) while [μ] = C·m²/s (∝ σ ω₀ R⁴).

**⚡ AIR-1 Shortcut:** For a spinning uniform annulus: dμ = (σω₀ r dr)(πr²) ⇒ μ = (π/4)σω₀(R₂⁴ − R₁⁴)!

</details>

---

### PH-EM-026 — Magnetic Force & Initial Acceleration (Official PYQ 2022 Q22)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

A uniform field B = B₀ ẑ exists. A charge +q (mass m) is launched from the origin in the yz-plane with speed v at 45° to +ẑ. Ignoring gravity, the initial acceleration a is:

- (A) (qvB₀ / √2m) x̂
- (B) (qvB₀ / √2m) ŷ
- (C) Circular path
- (D) Straight line at constant speed

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Magnetic force NEVER pushes along the velocity or along B — it kicks sideways at 90° to both! Since v lies in the yz-plane and B points along z, the initial kick MUST shoot straight along x!

**🔵 Standard Terminology (Exam-Grade):** Lorentz force F = q(v × B). With v = (v/√2)(ŷ + ẑ) and B = B₀ ẑ, F = (qvB₀/√2)(ŷ × ẑ) = (qvB₀/√2)x̂, giving initial acceleration a = [qvB₀/(√2 m)]x̂ (and helical motion).

**Step-by-Step Reasoning:**
1. Velocity in yz-plane at 45° to ẑ: v = v(sin 45° ŷ + cos 45° ẑ) = (v/√2)(ŷ + ẑ).
2. Cross with B = B₀ ẑ: v × B = (vB₀/√2)(ŷ × ẑ + ẑ × ẑ) = (vB₀/√2) x̂.
3. Acceleration: a = F/m = [qvB₀ / (√2 m)] x̂.
4. Because v_z ≠ 0 and v_⊥ ≠ 0, the particle traces a HELIX (neither circle nor straight line!).

**Why Wrong Options Fail:**
- **(B)** Force must be ⊥ to both v and B!
- **(C)** Circle requires θ = 90° (here helical!).
- **(D)** Straight line requires θ = 0° or 180°.

**⚠️ Exam Trap:** Cross product order: v × B (ŷ × ẑ = +x̂), NOT B × v (−x̂)!

**⚡ AIR-1 Shortcut:** Force ⊥ yz-plane ⇒ must point along ±x̂! Only (A) has x̂!

</details>

---

### PH-EM-027 — Concentric Conducting Shells (Potential) (Official PYQ 2023 Q60)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

A metallic sphere (radius R) is held at potential V inside a concentric thin metallic shell (radius 2R) held at potential 2V. The potential at r = 3R/2 is f·V. The value of f is ____. (Round to 2 decimal places)

![concentric_shells](../assets/svg/concentric_shells.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `1.67`

**🟢 In Simple Terms (Plain Intuition):** Careful — in 3D space between two shells, voltage curves as 1/r, NOT a straight line! Fit A/r + B to the inner and outer walls, then plug in 3R/2 to get 5V/3 (1.67V), slightly higher than 1.5V.

**🔵 Standard Terminology (Exam-Grade):** In the charge-free annular region, spherical Laplace equation ∇²V = 0 yields V(r) = A/r + B. Applying V(R) = V and V(2R) = 2V gives A = −2VR, B = 3V, so V(3R/2) = 5V/3 ≈ 1.67 V.

**Step-by-Step Reasoning:**
1. Spherical Laplace solution: V(r) = A/r + B.
2. At r = R: A/R + B = V. At r = 2R: A/(2R) + B = 2V.
3. Subtract: A/(2R) = −V ⇒ A = −2VR ⇒ B = 2V − (−V) = 3V.
4. Evaluate at r = 3R/2: V(3R/2) = (−2VR)/(3R/2) + 3V = (−4/3 + 3)V = (5/3)V ≈ 1.67 V ⇒ f = 1.67.

**⚠️ Exam Trap:** Taking the straight-line average 1.5V! In 3D spherical symmetry V varies as 1/r, NOT linearly with r!

**⚡ AIR-1 Shortcut:** V(r) = 3V − 2VR/r ⇒ plug r = 1.5R ⇒ 3 − 4/3 = 5/3 = 1.67!

</details>

---

### PH-EM-028 — Method of Images (Grounded Plane) (JAM 2027 Expected (High-Yield Gap))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

A point charge q is held at distance d above an infinite grounded conducting plane. The electrostatic energy U of the system is:

- (A) −q² / (4πε₀d)
- (B) −q² / (8πε₀d)
- (C) −q² / (16πε₀d)
- (D) −q² / (32πε₀d)

![image_charge](../assets/svg/image_charge.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 In Simple Terms (Plain Intuition):** Replace the flat metal mirror with an imaginary twin charge −q at distance d behind the glass. Because the field only actually exists on YOUR side (not behind the mirror), the stored energy is HALF of a normal pair!

**🔵 Standard Terminology (Exam-Grade):** By the method of images, the real charge +q experiences attractive force F(z) = −q²/(16πε₀z²) from image −q at −z. Integrating work from ∞ to d yields electrostatic energy U = −q²/(16πε₀d).

**Step-by-Step Reasoning:**
1. Separation between real charge +q and image charge −q is 2d.
2. Attractive force on +q: F(z) = −q² / [4πε₀ (2z)²] = −q² / (16πε₀ z²).
3. Work done bringing +q from ∞ to d: U = −∫_∞^d F(z) dz = ∫_∞^d q²/(16πε₀ z²) dz = −q² / (16πε₀ d).

**Why Wrong Options Fail:**
- **(A)** Uses d instead of 2d and misses ½.
- **(B)** Full pair energy (double-counts the empty field below the plane!).
- **(D)** Extra factor of 1/2.

**⚠️ Exam Trap:** Always divide dipole pair energy by 2 when one charge is a mirror image in a grounded conductor!

**⚡ AIR-1 Shortcut:** U_image = ½ × [−q² / (4πε₀·2d)] = −q² / (16πε₀d)!

</details>

---
