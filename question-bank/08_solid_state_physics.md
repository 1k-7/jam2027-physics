# Question Bank #8: Solid State Physics

> **28 Core Bespoke Solved Questions** (Official JAM PH PYQs 2020–2026 + JAM 2027 Expected) &nbsp;|&nbsp; **Weightage:** 7.0% &nbsp;|&nbsp; **+ 1,250 Verified Drills:** [08_solid_state_physics_drills.md](../drills-md/08_solid_state_physics_drills.md)

### PH-SSP-001 — Unit Cell Ion Count (NaCl) (Official PYQ 2024 Q1)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

The total number of Na⁺ and Cl⁻ ions per conventional unit cell of the NaCl crystal is:

- (A) 2
- (B) 4
- (C) 8
- (D) 16

![crystal_cells](../assets/svg/crystal_cells.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 Core Intuition (Why This Works):** NaCl is FCC lattice + 2-ion basis (Na⁺ at (0,0,0), Cl⁻ at (½,0,0)). FCC has 4 lattice points → 4 Na⁺ + 4 Cl⁻ = 8 total ions!

**Step-by-Step Reasoning:**
1. Cl⁻ ions on FCC sites: 8 corners × (1/8) + 6 faces × (1/2) = 1 + 3 = 4.
2. Na⁺ ions on edge centers + body center: 12 edges × (1/4) + 1 center × 1 = 3 + 1 = 4.
3. Total ions (Na⁺ + Cl⁻) = 4 + 4 = 8.

**Why Wrong Options Fail:**
- **(A)** CsCl has 2 total ions (1 Cs⁺ + 1 Cl⁻).
- **(B)** 4 is the number of NaCl FORMULA UNITS (4 pairs), NOT total ions!
- **(D)** Double-counted.

**⚠️ Exam Trap:** Read carefully: 'formula units' = 4 vs 'total Na⁺ and Cl⁻ ions' = 8!

**⚡ AIR-1 Shortcut:** NaCl = FCC (4) × 2-ion basis = 8 total ions!

</details>

---

### PH-SSP-002 — Packing Fraction (BCC) (Official PYQ 2026 Q17)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

For a BCC lattice with one atom per lattice point, the maximum atomic packing fraction (APF) is close to:

- (A) 53%
- (B) 68%
- (C) 74%
- (D) 81%

![crystal_cells](../assets/svg/crystal_cells.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 Core Intuition (Why This Works):** In BCC, atoms touch along the body diagonal: 4r = a√3, and there are n = 2 atoms per cell!

**Step-by-Step Reasoning:**
1. Effective atoms per cell: n = 8(1/8) + 1 = 2.
2. Body diagonal touching condition: 4r = a√3 ⇒ r = a√3/4.
3. APF = [n · (4/3)πr³] / a³ = [2 · (4/3)π (3√3/64)] = (√3 π) / 8 ≈ 0.6802 = 68%.

**Why Wrong Options Fail:**
- **(A)** 52.4% is Simple Cubic (SC)!
- **(C)** 74% is Face-Centered Cubic (FCC) / HCP!
- **(D)** Exceeds Kepler's max 3D sphere packing limit (74.05%)!

**⚠️ Exam Trap:** Confusing the Big 3: SC = 52%, BCC = 68%, FCC/HCP = 74%!

**⚡ AIR-1 Shortcut:** Instant recall: 52 – 68 – 74!

</details>

---

### PH-SSP-003 — Mass-Action Law (Semiconductors) (Official PYQ 2026 Q2)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

An n-type silicon sample has fully ionized donor density N_d = 10¹⁷ cm⁻³ and intrinsic density n_i = 1.5×10¹⁰ cm⁻³. The equilibrium hole concentration p (in cm⁻³) is:

- (A) 2.25×10³
- (B) 1.55×10³
- (C) 3.01×10³
- (D) 4.52×10³

![ln_sigma_inv_t](../assets/svg/ln_sigma_inv_t.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Mass-action law n·p = n_i² holds in thermal equilibrium regardless of doping! Since N_d ≫ n_i, n ≈ N_d.

**Step-by-Step Reasoning:**
1. Majority carrier density: n ≈ N_d = 10¹⁷ cm⁻³.
2. Mass-action law: p = n_i² / n = (1.5×10¹⁰)² / 10¹⁷ = (2.25×10²⁰) / 10¹⁷ = 2.25×10³ cm⁻³.

**Why Wrong Options Fail:**
- **(B)** Forgets to square 1.5 → 2.25!
- **(C)** 2×1.5 instead of 1.5².
- **(D)** Arithmetic error.

**⚠️ Exam Trap:** Forgetting to square the coefficient 1.5² = 2.25!

**⚡ AIR-1 Shortcut:** p = 1.5² × 10^{20−17} = 2.25×10³ cm⁻³ in 2 seconds!

</details>

---

### PH-SSP-004 — Bragg's Law (Simple Cubic) (Official PYQ 2026 Q49)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

The first-order Bragg peak for the (100) plane of a simple cubic crystal (a = 5 Å) is measured using X-rays of wavelength λ = 1 Å. The Bragg angle θ (in degrees) is ____. (Round to 2 decimal places)

![bragg](../assets/svg/bragg.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `5.74 (range 5.55–5.95)`

**🟢 Core Intuition (Why This Works):** Direct 1-line plug-in: d₁₀₀ = a = 5 Å, then 2d sin θ = nλ gives sin θ = 0.1!

**Step-by-Step Reasoning:**
1. Interplanar spacing: d₁₀₀ = a / √(1² + 0² + 0²) = 5 Å.
2. Bragg's law (n = 1): 2 d sin θ = λ ⇒ sin θ = 1 / (2 × 5) = 0.1.
3. θ = arcsin(0.1) = 5.739° ≈ 5.74°.

**⚠️ Exam Trap:** Entering 2θ = 11.48° when asked for Bragg angle θ (check wording: 'Bragg angle θ' vs 'diffraction angle 2θ')!

**⚡ AIR-1 Shortcut:** Small angle: θ ≈ 0.1 rad × 57.3°/rad = 5.73°!

</details>

---

### PH-SSP-005 — Miller Indices (Planes) (Official PYQ 2024 Q11)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

A crystal plane intercepts the axes a₁, a₂, a₃ at 3a₁, 4a₂, and 2a₃, respectively. Its Miller indices are:

- (A) (436)
- (B) (342)
- (C) (634)
- (D) (243)

![miller_planes](../assets/svg/miller_planes.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** 3-step rule: Intercepts → Reciprocals → Clear fractions with LCM!

**Step-by-Step Reasoning:**
1. Fractional intercepts: (3, 4, 2).
2. Take reciprocals: (1/3, 1/4, 1/2).
3. Multiply by LCM(3, 4, 2) = 12: (4, 3, 6) ⇒ Miller indices (436).

**Why Wrong Options Fail:**
- **(B)** Forgot to take reciprocals!
- **(C)** Scrambled order.
- **(D)** Wrong reciprocal clearing.

**⚠️ Exam Trap:** Forgetting to take reciprocals gives (342) — always remember: smaller intercept = larger Miller index!

**⚡ AIR-1 Shortcut:** Smallest intercept is on a₃ (2) → largest index must be l = 6! Only (A) ends in 6!

</details>

---

### PH-SSP-006 — HCP Primitive Basis (Official PYQ 2024 Q12)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

The number of atoms in the basis of a primitive unit cell of the hexagonal close-packed (HCP) structure is:

- (A) 1
- (B) 2
- (C) 3
- (D) 4

![crystal_cells](../assets/svg/crystal_cells.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 Core Intuition (Why This Works):** HCP is NOT a Bravais lattice! It is a simple hexagonal Bravais lattice with a 2-atom basis: one at (0,0,0) and one at (⅔, ⅓, ½)!

**Step-by-Step Reasoning:**
1. A primitive hexagonal cell has 1 lattice point.
2. The ABAB… stacking puts a second layer atom halfway up inside the cell (not equivalent by lattice translation alone).
3. Therefore, the primitive HCP basis contains EXACTLY 2 atoms!

**Why Wrong Options Fail:**
- **(A)** 1 atom/basis would be simple hexagonal (NOT close-packed!).
- **(C)** Not HCP.
- **(D)** 4 is the FCC conventional cell count.

**⚠️ Exam Trap:** Confusing conventional hexagonal prism (6 atoms) with the primitive HCP cell basis (2 atoms)!

**⚡ AIR-1 Shortcut:** SC/BCC/FCC = 1-atom basis; Diamond & HCP = 2-atom basis!

</details>

---

### PH-SSP-007 — Crystal Density & Lattice Constant (Official PYQ 2023 Q41)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

Copper (FCC, atomic mass M = 63.55 g/mol) has density ρ = 8.91 g/cm³. Using N_A = 6.023×10²³ mol⁻¹, the lattice constant a (in Å) is ____. (Round to 2 decimal places)

![crystal_cells](../assets/svg/crystal_cells.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `3.62 (range 3.60–3.65)`

**🟢 Core Intuition (Why This Works):** Density of the crystal = mass of one unit cell / volume of one unit cell = (nM / N_A) / a³! For FCC, n = 4.

**Step-by-Step Reasoning:**
1. Use ρ = nM / (N_A a³) with n = 4 (FCC).
2. Solve a³ = (4 × 63.55) / (6.023×10²³ × 8.91) = 254.2 / (5.3665×10²⁴) = 4.7368×10⁻²³ cm³.
3. Convert to Å³ (1 cm = 10⁸ Å ⇒ 1 cm³ = 10²⁴ Å³): a³ = 47.368 Å³.
4. Cube root: a = (47.368)^{1/3} = 3.618 Å ≈ 3.62 Å.

**⚠️ Exam Trap:** Forgetting n = 4 for FCC (using n = 1 gives a = 2.28 Å, wrong!) or forgetting cm → Å conversion!

**⚡ AIR-1 Shortcut:** Cu FCC lattice constant is famously 3.61–3.62 Å!

</details>

---

### PH-SSP-008 — XRD Systematic Absences (BCC) (Official PYQ 2025 Q40)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `MSQ` · `1M` · Relevance `★★★★★`

For a body-centered cubic (BCC) crystal, X-ray diffraction peaks are observed for which of the following value(s) of h² + k² + l²?

- (A) 3
- (B) 4
- (C) 5
- (D) 7

![bragg](../assets/svg/bragg.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 Core Intuition (Why This Works):** For BCC, reflection occurs iff h + k + l is EVEN. Notice parity: (h+k+l)² ≡ h² + k² + l² (mod 2), so h² + k² + l² must ALSO be EVEN!

**Step-by-Step Reasoning:**
1. BCC selection rule: h + k + l = even integer.
2. Check parity: h² + k² + l² is even iff h + k + l is even.
3. Among {3, 4, 5, 7}, ONLY 4 is even (corresponding to (200) plane: 2+0+0 = 2, even!) ⇒ (B) ONLY!

**Why Wrong Options Fail:**
- **(A)** 3 = (111): 1+1+1 = 3 (odd) → forbidden in BCC (allowed in FCC!).
- **(C)** 5 = (210): odd → forbidden.
- **(D)** 7: cannot even be written as sum of three integer squares!

**⚠️ Exam Trap:** 7, 15, 23, 28, ... can NEVER be written as h² + k² + l² for ANY crystal lattice (Legendre's three-square theorem)!

**⚡ AIR-1 Shortcut:** BCC allowed = EVEN sums (2, 4, 6, 8, 10, 12, 14…)! Only (B) 4 is even.

</details>

---

### PH-SSP-009 — Max Diffraction Order (Official PYQ 2021 Q58)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

Cu (FCC, a = 3.61 Å) is probed by X-rays of wavelength λ = 0.090 nm (= 0.90 Å) on the {110} family of planes. The highest diffraction order n_max present is ____. (Integer)

![bragg](../assets/svg/bragg.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `5`

**🟢 Core Intuition (Why This Works):** Since sin θ ≤ 1 always, Bragg's law gives n = (2d sin θ)/λ ≤ 2d/λ! Take the floor (greatest integer ≤ 2d/λ)!

**Step-by-Step Reasoning:**
1. Interplanar spacing for {110}: d₁₁₀ = a / √(1² + 1² + 0²) = 3.61 / √2 = 2.5527 Å.
2. Convert λ = 0.090 nm = 0.90 Å (same units as a!).
3. Max order bound: n ≤ 2d / λ = (2 × 2.5527) / 0.90 = 5.1053 / 0.90 = 5.6725.
4. Since n must be an integer: n_max = ⌊5.6725⌋ = 5!

**⚠️ Exam Trap:** Rounding 5.67 UP to 6! sin θ = 6/5.67 > 1 is IMPOSSIBLE — always round DOWN (floor)!

**⚡ AIR-1 Shortcut:** n_max = ⌊2a / (λ√(h²+k²+l²))⌋ = ⌊7.22 / 1.273⌋ = ⌊5.67⌋ = 5!

</details>

---

### PH-SSP-010 — Orthorhombic Interplanar Spacing (Official PYQ 2025 Q59)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

In an orthorhombic crystal with lattice constants a = 3.0 Å, b = 3.2 Å, c = 4.0 Å, the spacing d₁₀₁ between successive (101) planes is ____ Å. (Round to 1 decimal place)

![miller_planes](../assets/svg/miller_planes.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `2.4`

**🟢 Core Intuition (Why This Works):** For orthorhombic (90° axes, unequal a,b,c), 1/d² = h²/a² + k²/b² + l²/c². Notice k = 0 kills the ugly b = 3.2 Å completely, leaving a 3-4-5 right triangle!

**Step-by-Step Reasoning:**
1. Formula: 1 / d₁₀₁² = 1²/3.0² + 0²/3.2² + 1²/4.0² = 1/9 + 0 + 1/16 = 25/144.
2. Take reciprocal square root: d₁₀₁ = √(144/25) = 12/5 = 2.4 Å!

**⚠️ Exam Trap:** Using the cubic formula a/√(h²+k²+l²) fails for orthorhombic crystals!

**⚡ AIR-1 Shortcut:** 3–4–5 triangle: d = (3×4)/5 = 12/5 = 2.4 Å!

</details>

---

### PH-SSP-011 — Fermi Energy (3D Free Electron Gas) (Official PYQ 2021 Q46)
**Tags:** Tier `T2` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

Two metals A and B have Fermi energies ε_A and ε_B. If the free-electron number density of A is 64 times that of B (n_A = 64 n_B), the ratio ε_A / ε_B is ____. (Round to 2 decimal places)

![fermi_dos_3d](../assets/svg/fermi_dos_3d.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `16.00`

**🟢 Core Intuition (Why This Works):** In 3D, Fermi energy scales as E_F = (ℏ²/2m)(3π²n)^{2/3} ∝ n^{2/3}! Notice 64 = 4³, so 64^{2/3} = 4² = 16!

**Step-by-Step Reasoning:**
1. 3D Fermi energy scaling: E_F ∝ n^{2/3}.
2. Ratio: ε_A / ε_B = (n_A / n_B)^{2/3} = 64^{2/3} = (64^{1/3})² = 4² = 16.00.

**⚠️ Exam Trap:** Remember dimension dependence! 1D: E_F ∝ n²; 2D: E_F ∝ n¹; 3D: E_F ∝ n^{2/3}!

**⚡ AIR-1 Shortcut:** 3D metal: (64)^{2/3} = 4² = 16!

</details>

---

### PH-SSP-012 — Extrinsic Semiconductor Conductivity (Official PYQ 2022 Q40)
**Tags:** Tier `T2` · Difficulty `Medium` · Type `MSQ` · `2M` · Relevance `★★★★★`

For n-type silicon, ln(σ) is plotted vs 1/T. Region I = intrinsic (high T), Region II = saturation (room T), Region III = freeze-out (low T). Which statement(s) is/are correct?

- (A) Magnitude of slope in Region I is proportional to band gap E_g
- (B) Magnitude of slope in Region III is proportional to donor ionization energy E_d
- (C) In Region II, conduction-band electron density equals donor density (n ≈ N_d)
- (D) In Region III, all donor levels are ionized

![fermi_p](../assets/svg/fermi_p.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,B,C`

**🟢 Core Intuition (Why This Works):** As T drops (1/T rises), an n-type semiconductor shifts from band-to-band excitation (slope ∝ E_g), to flat plateau where all donors are ionized (n = N_d), to freeze-out where donors re-capture electrons (slope ∝ E_d)!

**Step-by-Step Reasoning:**
1. Region I (high T, intrinsic): σ ∝ e^{−E_g/(2k_BT)} ⇒ |slope| = E_g/(2k_B) ∝ E_g ⇒ (A) TRUE.
2. Region III (low T, freeze-out): σ ∝ e^{−E_d/(2k_BT)} ⇒ |slope| ∝ E_d ⇒ (B) TRUE.
3. Region II (saturation plateau): all donors ionized, intrinsic carriers negligible ⇒ n ≈ N_d ⇒ (C) TRUE.
4. In Region III, donors are NOT fully ionized (they are 'frozen out'!) ⇒ (D) FALSE.

**Why Wrong Options Fail:**
- **(D)** Full donor ionization defines Region II (saturation), not Region III (freeze-out).

**⚠️ Exam Trap:** Knowing exact slope factor: |d(ln σ)/d(1/T)| = E_g/(2k_B) (factor of 2 in denominator!).

**⚡ AIR-1 Shortcut:** Think of the 3 zones left→right on 1/T: Intrinsic (steep E_g) → Saturation (flat, n=N_d) → Freeze-out (shallow E_d)!

</details>

---

### PH-SSP-013 — SC, BCC, FCC Planar Density & Interplanar Spacing (Official PYQ 2025 Q49)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★★`

For a simple cubic crystal with lattice constant a, the ratio of the interplanar spacing d₁₀₀ : d₁₁₀ : d₁₁₁ equals 1 : 0.707 : x. The value of x is ____. (Round to 3 decimal places)

![miller_planes](../assets/svg/miller_planes.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.577`

**🟢 Core Intuition (Why This Works):** For any cubic lattice, d_hkl = a / √(h² + k² + l²)! Therefore the ratio d₁₀₀ : d₁₁₀ : d₁₁₁ is simply 1 : 1/√2 : 1/√3!

**Step-by-Step Reasoning:**
1. d₁₀₀ = a / √1 = a.
2. d₁₁₀ = a / √2 = 0.7071 a.
3. d₁₁₁ = a / √3 = 0.57735 a ≈ 0.577 a ⇒ x = 0.577.

**⚠️ Exam Trap:** For BCC, the (100) reflection is extinct (use (200), giving d₂₀₀ = a/2); for FCC, (110) and (100) are extinct (first allowed is (111) and (200))!

**⚡ AIR-1 Shortcut:** 1/√3 = 0.577 (memorize 1/√2 = 0.707, 1/√3 = 0.577)!

</details>

---

### PH-SSP-014 — 2D Hexagonal Atomic Packing Fraction (Official PYQ 2025 Q50)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

Identical hard discs of radius R are close-packed in a 2D hexagonal (triangular) lattice. The atomic packing fraction (area fraction covered by discs) is ____. (Round to 2 decimal places)

![crystal_cells](../assets/svg/crystal_cells.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.91`

**🟢 Core Intuition (Why This Works):** In a 2D hexagonal lattice, each primitive rhombus cell (side a = 2R, angle 60°) contains 1 disc (area πR²) inside cell area a² sin 60° = 2√3 R²!

**Step-by-Step Reasoning:**
1. Nearest-neighbor contact: a = 2R.
2. Area of primitive unit cell (60° rhombus): A_cell = a² sin 60° = 4R² (√3/2) = 2√3 R².
3. Number of discs per primitive cell: N = 1 (4 corners × weighted 60°/360° + 120°/360° = 2×(1/6) + 2×(1/3) = 1!).
4. Packing fraction: APF = πR² / (2√3 R²) = π / (2√3) = 3.14159 / 3.46410 = 0.9069 ≈ 0.91.

**⚠️ Exam Trap:** Comparing with 2D square packing (π/4 = 0.785) — hexagonal is the densest possible 2D packing (0.907)!

**⚡ AIR-1 Shortcut:** 2D hex APF = π / (2√3) ≈ 0.907 (2D square = π/4 ≈ 0.785)!

</details>

---

### PH-SSP-015 — Perpendicular Cubic Lattice Planes (Official PYQ 2025 Q33)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

In a cubic crystal, two planes (h₁k₁l₁) and (h₂k₂l₂) are perpendicular iff their normal dot product h₁h₂ + k₁k₂ + l₁l₂ = 0. Which of the following pair(s) of planes are perpendicular?

- (A) (111) and (11̄0)
- (B) (100) and (011)
- (C) (210) and (12̄1)
- (D) (110) and (111)

![miller_planes](../assets/svg/miller_planes.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,B,C`

**🟢 Core Intuition (Why This Works):** In cubic crystals ONLY, the direction [hkl] is perpendicular to the plane (hkl), so cos θ = (h₁h₂+k₁k₂+l₁l₂)/√[(h₁²+k₁²+l₁²)(h₂²+k₂²+l₂²)]!

**Step-by-Step Reasoning:**
1. (A) 1(1) + 1(−1) + 1(0) = 0 ⇒ PERPENDICULAR ✓!
2. (B) 1(0) + 0(1) + 0(1) = 0 ⇒ PERPENDICULAR ✓!
3. (C) 2(1) + 1(−2) + 0(1) = 0 ⇒ PERPENDICULAR ✓!
4. (D) 1(1) + 1(1) + 0(1) = 2 ≠ 0 (θ = 35.26°) ⇒ NOT perpendicular ✗.

**Why Wrong Options Fail:**
- **(D)** Dot product = 2 ≠ 0.

**⚠️ Exam Trap:** Bar notation 1̄ means −1! Check every dot product term by term.

**⚡ AIR-1 Shortcut:** h₁h₂ + k₁k₂ + l₁l₂ = 0 kills (D) in 2 seconds!

</details>

---

### PH-SSP-016 — Monoclinic to Tetragonal Volume Change (Official PYQ 2021 Q47)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★`

A monoclinic crystal has a = b = c and β = 120° (α = γ = 90°). It undergoes a phase transition to a tetragonal crystal with the SAME edge lengths a, b, c (α = β = γ = 90°). The fractional volume increase (V_tet − V_mono) / V_mono is ____. (Round to 2 decimal places)

![crystal_cells](../assets/svg/crystal_cells.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.15`

**🟢 Core Intuition (Why This Works):** For a monoclinic cell (α = γ = 90°, β ≠ 90°), V_mono = abc sin β! For tetragonal, V_tet = abc.

**Step-by-Step Reasoning:**
1. V_mono = abc sin 120° = abc (√3 / 2) = 0.8660 abc.
2. V_tet = abc.
3. Fractional increase: (V_tet − V_mono) / V_mono = (1 − √3/2) / (√3/2) = 2/√3 − 1 = 1.1547 − 1 = 0.1547 ≈ 0.15.

**⚠️ Exam Trap:** Dividing by V_tet gives 1 − 0.866 = 0.134 instead of dividing by V_mono (0.155)!

**⚡ AIR-1 Shortcut:** (1 / sin 120°) − 1 = 2/√3 − 1 = 0.155!

</details>

---

### PH-SSP-017 — Low-T Specific Heat (Electrons + Phonons) (Official PYQ 2023 Q6)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

At very low temperatures (T ≪ Θ_D), the total molar specific heat C_V of a simple metal varies as C_V = γT + βT³. Plotting C_V / T versus T² produces a straight line whose:

- (A) Slope is β (phonon contribution) and y-intercept is γ (electronic contribution)
- (B) Slope is γ and y-intercept is β
- (C) Slope is 3β and y-intercept is 0
- (D) Curve is parabolic with zero intercept

![cv_low_t](../assets/svg/cv_low_t.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Divide C_V = γT + βT³ by T to linearize: C_V/T = γ + β(T²)! Comparing to y = c + mx puts γ on the intercept and β on the slope.

**Step-by-Step Reasoning:**
1. Start with Debye + Sommerfeld low-T law: C_V = γT + βT³.
2. Divide both sides by T: C_V / T = γ + β T².
3. Plot y = C_V / T vs x = T²: slope = β (lattice/phonon Debye term), intercept = γ (free-electron Sommerfeld term).

**Why Wrong Options Fail:**
- **(B)** Swapped slope and intercept.
- **(C)** Didn't divide by T before interpreting.
- **(D)** γ > 0 for all metals!

**⚠️ Exam Trap:** For an INSULATOR (no free electrons), γ = 0 so the line passes through the origin!

**⚡ AIR-1 Shortcut:** C_V/T = γ + βT² ⇒ y = c + mx!

</details>

---

### PH-SSP-018 — BCC Lattice Constant from Density (Official PYQ 2020 Q28)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

Sodium crystallizes in a BCC lattice (Z = 2 atoms/cell) with atomic mass M = 23 g/mol and density ρ = 0.97 g/cm³. Using N_A = 6.022 × 10²³ mol⁻¹, the lattice constant a (in Å) is ____. (Round to 2 decimal places)

![crystal_cells](../assets/svg/crystal_cells.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `4.29`

**🟢 Core Intuition (Why This Works):** Master crystal density formula: ρ = (Z M) / (N_A a³)! Solve for a = (ZM / ρN_A)^{1/3}.

**Step-by-Step Reasoning:**
1. a³ = (Z M) / (ρ N_A) = (2 × 23) / (0.97 × 6.022 × 10²³) = 46 / (5.84134 × 10²³) = 7.8749 × 10⁻²³ cm³.
2. Convert to Å³ (1 cm = 10⁸ Å ⇒ 1 cm³ = 10²⁴ Å³): a³ = 78.749 Å³.
3. Cube root: a = (78.749)^{1/3} = 4.286 Å ≈ 4.29 Å.

**⚠️ Exam Trap:** Using Z = 4 (FCC) instead of Z = 2 (BCC) multiplies a by 2^{1/3} = 1.26 → 5.40 Å!

**⚡ AIR-1 Shortcut:** Remember Z: SC=1, BCC=2, FCC=4, Diamond=8!

</details>

---

### PH-SSP-019 — Miller Indices from Intercepts (Official PYQ 2020 Q6)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

A crystal plane intercepts the crystallographic axes at (a/2, b, ∞). Its Miller indices (hkl) are:

- (A) (210)
- (B) (120)
- (C) (201)
- (D) (½ 1 0)

![miller_planes](../assets/svg/miller_planes.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Step 1: Divide intercepts by (a, b, c) → (1/2, 1, ∞). Step 2: Take reciprocals → (2, 1, 0). Step 3: Clear fractions → (210)!

**Step-by-Step Reasoning:**
1. Fractional intercepts: (1/2, 1, ∞).
2. Reciprocals: (2, 1, 0).
3. Already smallest integers ⇒ Miller indices = (210).

**Why Wrong Options Fail:**
- **(B)** Inverted order (120) corresponds to intercepts (a, b/2, ∞).
- **(C)** Zero goes in l (parallel to z-axis), not k.
- **(D)** Miller indices are reciprocals, not intercepts!

**⚠️ Exam Trap:** Parallel to z-axis means intercept = ∞ → reciprocal = 0 in the 3rd slot!

**⚡ AIR-1 Shortcut:** Reciprocals of (½, 1, ∞) = (210)!

</details>

---

### PH-SSP-020 — Bragg Diffraction on FCC Lattice (Official PYQ 2020 Q48)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★★`

X-rays of wavelength λ = 1.54 Å diffract from an FCC metal with lattice constant a = 4.00 Å. What is the FIRST-ORDER Bragg angle θ (in degrees) for the (111) plane? (Round to 1 decimal place)

![bragg](../assets/svg/bragg.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `19.5`

**🟢 Core Intuition (Why This Works):** First compute d₁₁₁ = a/√3, then apply Bragg's law 2 d₁₁₁ sin θ = λ!

**Step-by-Step Reasoning:**
1. Interplanar spacing: d₁₁₁ = 4.00 / √3 = 2.3094 Å.
2. Bragg's law (n = 1): sin θ = λ / (2 d₁₁₁) = 1.54 / (2 × 2.3094) = 1.54 / 4.6188 = 0.3334.
3. θ = arcsin(0.3334) = 19.47° ≈ 19.5°.

**⚠️ Exam Trap:** Reporting 2θ = 39.0° instead of the Bragg angle θ = 19.5°!

**⚡ AIR-1 Shortcut:** sin θ = λ√3 / (2a) = 1.54(1.732)/8 = 0.333 ⇒ θ = 19.5°!

</details>

---

### PH-SSP-021 — BCC First Allowed Diffraction Ratio (Official PYQ 2021 Q9)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

In powder X-ray diffraction of a BCC crystal, the sequence of allowed values of (h² + k² + l²) starts with:

- (A) 2, 4, 6, 8, 10, 12
- (B) 1, 2, 3, 4, 5, 6
- (C) 3, 4, 8, 11, 12, 16
- (D) 3, 8, 11, 16, 19, 24

![bragg](../assets/svg/bragg.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Selection rules from the structure factor S_hkl: SC = all integers; BCC = h+k+l EVEN (so h²+k²+l² = even); FCC = all even OR all odd; Diamond = FCC + h+k+l ≠ 4n+2!

**Step-by-Step Reasoning:**
1. BCC condition: h + k + l must be EVEN.
2. Check lowest sums: (110)→2, (200)→4, (211)→6, (220)→8, (310)→10, (222)→12.
3. Note sin²θ ∝ (h²+k²+l²), so consecutive ratios are 1 : 2 : 3 : 4 : 5 : 6!

**Why Wrong Options Fail:**
- **(B)** Simple cubic (SC) — includes forbidden (100)→1.
- **(C)** FCC (all odd or all even).
- **(D)** Diamond cubic (drops 4, 12, ...).

**⚠️ Exam Trap:** Notice BCC is missing 14 only much later (7 is impossible as sum of 3 squares, 14 = 9+4+1 IS allowed!).

**⚡ AIR-1 Shortcut:** SC: 1,2,3,4 | BCC: 2,4,6,8 | FCC: 3,4,8,11 | Diamond: 3,8,11,16!

</details>

---

### PH-SSP-022 — Reciprocal Lattice of BCC & FCC (JAM 2027 Expected (High-Yield))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

If a crystal has real-space primitive cell volume V_p, its reciprocal lattice primitive cell volume (including the 2π physics convention) is:

- (A) (2π)³ / V_p
- (B) (2π)² / V_p
- (C) 1 / V_p
- (D) (2π)³ V_p

![miller_planes](../assets/svg/miller_planes.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 Core Intuition (Why This Works):** Reciprocal vectors are b₁ = 2π(a₂×a₃)/V_p etc., so b₁·(b₂×b₃) = (2π)³ / V_p! And remember the dual pairs: BCC ↔ FCC, SC ↔ SC!

**Step-by-Step Reasoning:**
1. By vector triple-product identity, b₁·(b₂×b₃) = (2π)³ / [a₁·(a₂×a₃)] = (2π)³ / V_p.
2. Also recall: reciprocal of FCC (a) is BCC (4π/a), and reciprocal of BCC (a) is FCC (4π/a).

**Why Wrong Options Fail:**
- **(B)** Only 2D reciprocal area has (2π)².
- **(C)** Crystallography convention without 2π (physics uses 2π!).
- **(D)** Wrong dimensions [L³] instead of [L⁻³].

**⚠️ Exam Trap:** Check dimensions: [b] = L⁻¹ ⇒ [V_rec] = L⁻³ ⇒ must divide by V_p!

**⚡ AIR-1 Shortcut:** V_rec = (2π)³ / V_p, and BCC* = FCC, FCC* = BCC!

</details>

---

### PH-SSP-023 — Nearest-Neighbor Distance & APF (JAM 2027 Expected (High-Yield))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

Aluminum is FCC with lattice constant a = 4.05 Å. Its atomic radius R (in Å) is ____. (Round to 2 decimal places)

![crystal_cells](../assets/svg/crystal_cells.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `1.43`

**🟢 Core Intuition (Why This Works):** In FCC, atoms touch along the face diagonal: 4R = √2 a ⇒ R = a / (2√2) = a√2 / 4.

**Step-by-Step Reasoning:**
1. Face diagonal length = √2 a = 1.4142 × 4.05 = 5.7276 Å.
2. 4R = 5.7276 Å ⇒ R = 5.7276 / 4 = 1.4319 Å ≈ 1.43 Å.

**⚠️ Exam Trap:** Using the BCC formula R = a√3/4 (= 1.75 Å) instead of FCC R = a√2/4 (= 1.43 Å)!

**⚡ AIR-1 Shortcut:** SC: a/2 | BCC: a√3/4 | FCC: a√2/4!

</details>

---

### PH-SSP-024 — Hall Coefficient & Carrier Sign (JAM 2027 Expected (High-Yield))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

A p-type semiconductor slab of thickness t = 1 mm carries current I = 10 mA in a transverse magnetic field B = 0.5 T. The measured Hall voltage is V_H = +2.5 mV. The hole concentration p is ____ × 10²¹ m⁻³. (Take e = 1.6 × 10⁻¹⁹ C; round to 1 decimal place)

![hall_effect](../assets/svg/hall_effect.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `12.5`

**🟢 Core Intuition (Why This Works):** Hall voltage V_H = (I B) / (n e t)! Notice the width w cancels completely — only thickness t (parallel to B) survives!

**Step-by-Step Reasoning:**
1. Solve for carrier density: p = (I B) / (e t V_H).
2. Substitute SI units: I = 0.01 A, B = 0.5 T, e = 1.6×10⁻¹⁹ C, t = 10⁻³ m, V_H = 2.5×10⁻³ V.
3. p = (0.01 × 0.5) / (1.6×10⁻¹⁹ × 10⁻³ × 2.5×10⁻³) = 5×10⁻³ / (4×10⁻²⁵) = 1.25 × 10²² m⁻³ = 12.5 × 10²¹ m⁻³.

**⚠️ Exam Trap:** Convert mm → m and mV → V! One missed factor of 10⁻³ ruins the answer by 1000×.

**⚡ AIR-1 Shortcut:** p = IB / (etV_H) = 12.5 × 10²¹ m⁻³!

</details>

---

### PH-SSP-025 — Fermi Energy vs Electron Density (JAM 2027 Expected (High-Yield))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

A 3D free-electron gas has Fermi energy E_F = 4.0 eV. If the electron number density n is increased by a factor of 8, the new Fermi energy (in eV) is ____. (Integer)

![fermi_dos_3d](../assets/svg/fermi_dos_3d.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `16`

**🟢 Core Intuition (Why This Works):** In 3D, E_F = (ℏ²/2m)(3π²n)^{2/3} ∝ n^{2/3}! Multiply n by 8 → E_F multiplies by 8^{2/3} = 4!

**Step-by-Step Reasoning:**
1. E_F' / E_F = (n' / n)^{2/3} = 8^{2/3} = (8^{1/3})² = 2² = 4.
2. E_F' = 4 × 4.0 eV = 16 eV.

**⚠️ Exam Trap:** Check dimensionality! 3D: E_F ∝ n^{2/3} | 2D: E_F ∝ n¹ | 1D: E_F ∝ n²!

**⚡ AIR-1 Shortcut:** 8^{2/3} = 4 ⇒ 4 × 4 = 16 eV!

</details>

---

### PH-SSP-026 — Moseley's Law (K_α X-ray Line) (JAM 2027 Expected (High-Yield))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

The K_α X-ray wavelength of copper (Z = 29) is 1.54 Å. Using Moseley's law √(1/λ) ∝ (Z − 1), the K_α wavelength of molybdenum (Z = 42) is ____ Å. (Round to 2 decimal places)

![compton_scatter](../assets/svg/compton_scatter.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.72`

**🟢 Core Intuition (Why This Works):** For K_α lines, the screening constant is σ = 1, so λ ∝ 1 / (Z − 1)²!

**Step-by-Step Reasoning:**
1. Ratio: λ_Mo / λ_Cu = [(Z_Cu − 1) / (Z_Mo − 1)]² = (28 / 41)².
2. Compute: (28 / 41)² = 784 / 1681 = 0.46639.
3. λ_Mo = 1.54 × 0.46639 = 0.7182 Å ≈ 0.72 Å (actual experimental Mo K_α = 0.71 Å!).

**⚠️ Exam Trap:** Forgetting the screening constant σ = 1 (using 29/42 instead of 28/41)!

**⚡ AIR-1 Shortcut:** λ_Mo = 1.54 × (28/41)² = 0.72 Å!

</details>

---

### PH-SSP-027 — Superconductor Critical Field (JAM 2027 Expected (High-Yield))
**Tags:** Tier `T2` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★`

A Type-I superconductor has critical temperature T_c = 7.2 K and zero-temperature critical field B_c(0) = 0.080 T. Using the parabolic law B_c(T) = B_c(0)[1 − (T/T_c)²], the critical field at T = 3.6 K (in T) is ____. (Round to 2 decimal places)

![sc_bc_curve](../assets/svg/sc_bc_curve.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.06`

**🟢 Core Intuition (Why This Works):** At half the critical temperature (T/T_c = 1/2), 1 − (1/2)² = 3/4 = 0.75!

**Step-by-Step Reasoning:**
1. T / T_c = 3.6 / 7.2 = 0.5.
2. B_c(3.6 K) = 0.080 × [1 − (0.5)²] = 0.080 × 0.75 = 0.060 T.

**⚠️ Exam Trap:** Forgetting to square (T/T_c) gives 0.04 T instead of 0.06 T!

**⚡ AIR-1 Shortcut:** At T = T_c/2, B_c = (3/4) B_c(0) = 0.06 T!

</details>

---

### PH-SSP-028 — Coordination Number & Effective Atoms (JAM 2027 Expected (High-Yield))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

Which of the following crystal structure statements is/are TRUE?

- (A) Both FCC and HCP have coordination number 12 and packing fraction 0.74
- (B) Diamond cubic has 8 atoms per conventional unit cell and coordination number 4
- (C) BCC has coordination number 8 and packing fraction 0.68
- (D) Simple cubic (SC) has packing fraction π/3 ≈ 1.05

![crystal_cells](../assets/svg/crystal_cells.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,B,C`

**🟢 Core Intuition (Why This Works):** Memorize the master Solid State summary table: SC (Z=1, CN=6, APF=0.52), BCC (Z=2, CN=8, APF=0.68), FCC/HCP (Z=4/6, CN=12, APF=0.74), Diamond (Z=8, CN=4, APF=0.34)!

**Step-by-Step Reasoning:**
1. (A) FCC and HCP are both close-packed: CN = 12, APF = π/(3√2) = 0.7405 ⇒ TRUE!
2. (B) Diamond = FCC (4) + 4 interior tetrahedral sites = 8 atoms/cell, tetrahedral CN = 4, APF = √3π/16 = 0.34 ⇒ TRUE!
3. (C) BCC: CN = 8, APF = √3π/8 = 0.6802 ⇒ TRUE!
4. (D) Packing fraction can NEVER exceed 1! SC has APF = π/6 = 0.5236 ⇒ FALSE.

**Why Wrong Options Fail:**
- **(D)** Impossible (>1); SC APF = π/6 ≈ 0.52.

**⚠️ Exam Trap:** Always reject any APF > 1 (and note Diamond is famously loose at 0.34)!

**⚡ AIR-1 Shortcut:** SC 0.52 | BCC 0.68 | FCC/HCP 0.74 | Diamond 0.34!

</details>

---
