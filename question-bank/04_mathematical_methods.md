# Question Bank #4: Mathematical Methods & Error Analysis

> **28 Core Bespoke Solved Questions** (Official JAM PH PYQs 2020–2026 + JAM 2027 Expected) &nbsp;|&nbsp; **Weightage:** 13.7% &nbsp;|&nbsp; **+ 1,250 Verified Drills:** [04_mathematical_methods_drills.md](../drills-md/04_mathematical_methods_drills.md)

### PH-MATH-001 — Error Analysis (NEW 2026–27!) (Official PYQ 2026 Q59)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

In a simple pendulum experiment, the time for 100 oscillations is measured as t = 80 s using a stopwatch of least count 1 s. The percentage error in g is 2.5%. The maximum percentage error in the measured length l is ____ %. (Integer)

![error_bell](../assets/svg/error_bell.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `5`

**🟢 In Simple Terms (Plain Intuition):** Since length goes like time SQUARED (l ∝ t²), every 1% slip in timing hits length TWICE (2%)! Add the % error in g to double the % error in time to get the worst-case total.

**🔵 Standard Terminology (Exam-Grade):** From T = 2π√(l/g) with T = t/N, l = gt²/(4π²N²). Maximum relative uncertainty adds linearly: (δl/l)_max = δg/g + 2(δt/t) = 2.5% + 2(1/80×100%) = 5.0%.

**Step-by-Step Reasoning:**
1. Pendulum formula: T = 2π√(l/g) ⇒ l = gT²/(4π²).
2. Since T = t / N (with exact integer N = 100), fractional error ΔT/T = Δt/t = 1/80 = 0.0125 = 1.25%.
3. Propagate worst-case percentage error: %error(l) = %error(g) + 2 × %error(T).
4. %error(l) = 2.5% + 2 × (1.25%) = 2.5% + 2.5% = 5%.

**⚠️ Exam Trap:** Writing ΔT/T = 1/0.8 = 125% (WRONG! Measuring 100 swings shrinks the least-count error by 100× to 1/80 = 1.25%!).

**⚡ AIR-1 Shortcut:** ΔT/T = Δt/t = 1/80 = 1.25% ⇒ %l = 2.5 + 2(1.25) = 5%!

</details>

---

### PH-MATH-002 — Divergence Theorem (Official PYQ 2025 Q1)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

Consider a volume V enclosed by a closed surface S with outward unit normal n̂. For r = xî + yĵ + zk̂, the value of (1/9) ∯_S r · n̂ dS is:

- (A) V
- (B) 3V
- (C) V/3
- (D) V/9

![vec_thms](../assets/svg/vec_thms.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 In Simple Terms (Plain Intuition):** The position arrow r points straight outward everywhere like spokes on a 3D ball. Its total 'outwardness' (divergence) is simply 1 + 1 + 1 = 3 — multiply by the ball's volume to get total flux!

**🔵 Standard Terminology (Exam-Grade):** By Gauss's divergence theorem, ∬_S r·n̂ dS = ∭_V (∇·r) dV. Since ∇·r = ∂x/∂x + ∂y/∂y + ∂z/∂z = 3, the closed surface flux equals 3V.

**Step-by-Step Reasoning:**
1. Apply Gauss's Divergence Theorem: ∯_S r · n̂ dS = ∭_V (∇ · r) dV.
2. Compute divergence: ∇ · r = 1 + 1 + 1 = 3.
3. Integrate constant 3 over volume V: ∭_V 3 dV = 3V.
4. Multiply by prefactor 1/9: (1/9)(3V) = V/3.

**Why Wrong Options Fail:**
- **(A)** Forgot the factor 1/9 or got ∇·r = 9.
- **(B)** Forgot to divide by 9!
- **(D)** Assumed ∇·r = 1 instead of 3!

**⚠️ Exam Trap:** Always check the number of spatial dimensions: ∇·r = 3 in 3D, 2 in 2D!

**⚡ AIR-1 Shortcut:** ∯ r·n̂ dS = 3V ⇒ (1/9)(3V) = V/3 in 1 second!

</details>

---

### PH-MATH-003 — Matrices & Eigenvalues (Official PYQ 2026 Q26)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

A 2×2 matrix A has det(A) = −1 and Tr(A) = 1. The eigenvalues of A are:

- (A) 1, 0
- (B) (1+√5)/2, (1−√5)/2
- (C) (1+√5)/4, (1−√5)/4
- (D) −√5/2, 1−√5/2

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** Two eigenvalues always ADD up to the trace (1) and MULTIPLY to the determinant (−1)! Just solve λ² − λ − 1 = 0 to grab the famous golden ratio pair.

**🔵 Standard Terminology (Exam-Grade):** The characteristic polynomial of a 2×2 matrix is λ² − Tr(A)λ + det(A) = 0. Substituting Tr = 1, det = −1 gives λ² − λ − 1 = 0 ⇒ λ = (1 ± √5)/2.

**Step-by-Step Reasoning:**
1. Write λ² − Tr(A)λ + det(A) = 0 ⇒ λ² − λ − 1 = 0.
2. Apply quadratic formula: λ = [1 ± √(1 − 4(1)(−1))] / 2 = (1 ± √5) / 2.
3. Quick verify: sum = (1+√5+1−√5)/2 = 1 ✓; product = (1 − 5)/4 = −1 ✓!

**Why Wrong Options Fail:**
- **(A)** Product is 0 ≠ −1.
- **(C)** Sum is 1/2 ≠ 1.
- **(D)** Product is negative wrong value.

**⚠️ Exam Trap:** Sign slip in λ² − Tr(A)λ + det(A) = 0 (minus sign on trace, plus sign on determinant!).

**⚡ AIR-1 Shortcut:** Check sum = 1 and product = −1 across options → only (B) passes!

</details>

---

### PH-MATH-004 — Matrix Functions & Trace (Official PYQ 2023 Q55)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

Let A = [[2, 1], [−0.5, 0.5]]. The sum of the eigenvalues (λ₁ + λ₂) of the matrix B = I + A + A² is ____. (Round to 2 decimal places)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `7.75`

**🟢 In Simple Terms (Plain Intuition):** Never actually multiply the whole matrix out to find eigenvalues of I + A + A²! Just apply the exact same formula to the sum of eigenvalues using Trace (sum) and Determinant (product) — 10× faster!

**🔵 Standard Terminology (Exam-Grade):** Using similarity invariance, Tr(I + A + A²) = n + Tr(A) + Tr(A²). Since Tr(A²) = Tr(A)² − 2 det(A) for 2×2 matrices, Tr(B) = 2 + 2.5 + (6.25 − 3) = 7.75.

**Step-by-Step Reasoning:**
1. Tr(A) = 2 + 0.5 = 2.5; det(A) = (2)(0.5) − (1)(−0.5) = 1.0 + 0.5 = 1.5.
2. Notice λ₁² + λ₂² = (λ₁ + λ₂)² − 2λ₁λ₂ = [Tr(A)]² − 2 det(A) = (2.5)² − 2(1.5) = 6.25 − 3.0 = 3.25!
3. Sum of eigenvalues of B = Tr(B) = Tr(I) + Tr(A) + Tr(A²) = 2 + 2.5 + 3.25 = 7.75.

**⚠️ Exam Trap:** Forgetting Tr(I) = 2 (using 1 instead of 2 for a 2×2 identity matrix!).

**⚡ AIR-1 Shortcut:** Tr(B) = 2 + Tr(A) + Tr(A)² − 2det(A) = 2 + 2.5 + 6.25 − 3 = 7.75!

</details>

---

### PH-MATH-005 — Complex Numbers (De Moivre) (Official PYQ 2026 Q46)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

The value of (1 − i√3)³ is ____. (Integer)

![complex_plane](../assets/svg/complex_plane.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `-8`

**🟢 In Simple Terms (Plain Intuition):** Write the complex number as a length (2) times a clock angle (−60°). Cubing simply cubes the length (2³ = 8) and triples the clock angle (−180° = straight left on the number line = −8)!

**🔵 Standard Terminology (Exam-Grade):** In polar form, 1 − i√3 = 2 e^{−iπ/3}. By De Moivre's theorem, (1 − i√3)³ = 2³ e^{−iπ} = 8(−1) = −8.

**Step-by-Step Reasoning:**
1. Convert z = 1 − i√3 to polar form: r = √(1² + (−√3)²) = √4 = 2.
2. Since x = 1 > 0, y = −√3 < 0 (4th quadrant): θ = arctan(−√3) = −π/3.
3. Apply De Moivre's theorem: z³ = r³ e^{i·3θ} = 2³ e^{−iπ} = 8(cos(−π) + i sin(−π)) = 8(−1 + 0) = −8.

**⚠️ Exam Trap:** Writing +8 instead of −8 due to sign slip in e^{−iπ} = −1.

**⚡ AIR-1 Shortcut:** Notice (1−i√3)/2 = e^{−iπ/3} is a cube root of −1! So z³ = 2³(−1) = −8!

</details>

---

### PH-MATH-006 — Hermitian & Unitary Matrices (Official PYQ 2020 Q31)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MSQ` · `2M` · Relevance `★★★★★`

If P and Q are Hermitian matrices (P† = P, Q† = Q), which of the following is/are ALWAYS Hermitian?

- (A) PQ + QP
- (B) i(PQ − QP)
- (C) PQ
- (D) PQ − QP

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,B`

**🟢 In Simple Terms (Plain Intuition):** Flipping a product reverses its order: (PQ)† = Q†P† = QP. So PQ stays symmetric ONLY when P and Q commute — while P + Q and the anticommutator PQ + QP always stay safely Hermitian!

**🔵 Standard Terminology (Exam-Grade):** Given P† = P and Q† = Q: (P + Q)† = P + Q and (PQ + QP)† = QP + PQ are always Hermitian; (PQ)† = QP = PQ iff [P, Q] = 0, and i[P, Q] is Hermitian while [P, Q] is anti-Hermitian.

**Step-by-Step Reasoning:**
1. Check (A): (PQ + QP)† = Q†P† + P†Q† = QP + PQ = PQ + QP ⇒ ALWAYS Hermitian ✓.
2. Check (B): [i(PQ − QP)]† = (−i)(QP − PQ) = +i(PQ − QP) ⇒ ALWAYS Hermitian ✓.
3. Check (C): (PQ)† = QP ≠ PQ unless [P, Q] = 0 ⇒ NOT always Hermitian ✗.
4. Check (D): (PQ − QP)† = QP − PQ = −(PQ − QP) ⇒ Skew-Hermitian, NOT Hermitian ✗.

**Why Wrong Options Fail:**
- **(C)** Fails for Pauli matrices: σ_x σ_y = iσ_z is skew-Hermitian!
- **(D)** Commutator of two Hermitian matrices is anti-Hermitian (purely imaginary eigenvalues).

**⚠️ Exam Trap:** Forgetting to complex-conjugate the factor i → −i when taking the dagger of i(PQ − QP)!

**⚡ AIR-1 Shortcut:** Use Pauli matrices P = σ_x, Q = σ_y as instant counterexamples! σ_xσ_y = iσ_z kills (C) & (D) immediately.

</details>

---

### PH-MATH-007 — Vector Calculus (Double Curl) (Official PYQ 2026 Q27)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

For the vector field V = xyz k̂, the resultant vector ∇ × (∇ × V) lies in:

- (A) the xy-plane
- (B) the yz-plane
- (C) the xz-plane
- (D) the x-direction only

![vec_thms](../assets/svg/vec_thms.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Use the vector identity 'div minus Lap' instead of taking two giant curls! Wait — for V = xyz k̂, each term is easy enough to compute explicitly without missing a sign.

**🔵 Standard Terminology (Exam-Grade):** Applying ∇ × (∇ × V) = ∇(∇·V) − ∇²V: since ∇²(xyz) = 0, it reduces cleanly to ∇(∂(xyz)/∂z) = ∇(xy) = y î + x ĵ, lying strictly in the xy-plane.

**Step-by-Step Reasoning:**
1. Use identity: ∇ × (∇ × V) = ∇(∇ · V) − ∇²V.
2. Compute divergence: ∇ · V = ∂(xyz)/∂z = xy.
3. Compute Laplacian: ∇²(xyz) = (∂²/∂x² + ∂²/∂y² + ∂²/∂z²)(xyz) = 0 + 0 + 0 = 0.
4. Compute gradient: ∇(xy) = y î + x ĵ (zero k̂ component!) ⇒ lies entirely in the xy-plane.

**Why Wrong Options Fail:**
- **(B)** Has zero x-component (wrong: V has y î).
- **(C)** Has zero y-component (wrong: V has x ĵ).
- **(D)** Omits x ĵ.

**⚠️ Exam Trap:** Computing two 3×3 curl determinants by hand wastes 3 minutes when the identity takes 10 seconds!

**⚡ AIR-1 Shortcut:** ∇(∇·V) = ∇(xy) = yî + xĵ → xy-plane!

</details>

---

### PH-MATH-008 — Fourier Series Symmetry (Official PYQ 2023 Q32)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★`

The periodic function f(x) = x² for −π < x < π is expanded in a Fourier series a₀/2 + ∑(aₙ cos nx + bₙ sin nx). Which statement(s) is/are correct?

- (A) Coefficients of all sine terms are zero
- (B) The first (constant) term a₀/2 is π²/3
- (C) The n=1 term is −4 cos x
- (D) Coefficients of all cosine terms are zero

![fourier_parity](../assets/svg/fourier_parity.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,B,C`

**🟢 In Simple Terms (Plain Intuition):** Since x² looks identical mirrored left-to-right (even function!), ALL sine waves automatically disappear (bₙ = 0). Only the flat average (a₀) and symmetric cosine waves (aₙ) survive!

**🔵 Standard Terminology (Exam-Grade):** Because f(x) = x² is even on [−π, π], Fourier sine coefficients vanish identically (bₙ = 0). Cosine coefficients are a₀ = 2π²/3 and aₙ = 4(−1)ⁿ/n².

**Step-by-Step Reasoning:**
1. Parity: f(−x) = (−x)² = x² = f(x) (even) ⇒ all bₙ = 0 ⇒ (A) TRUE, (D) FALSE.
2. Constant term: a₀/2 = (1/2π)∫₋π^π x² dx = (1/π)(π³/3) = π²/3 ⇒ (B) TRUE.
3. Cosine coeff: aₙ = (2/π)∫₀^π x² cos(nx)dx = 4(−1)ⁿ/n² (via integration by parts twice).
4. For n = 1: a₁ = 4(−1)¹/1² = −4 ⇒ term is −4 cos x ⇒ (C) TRUE.

**Why Wrong Options Fail:**
- **(D)** Even functions keep cosines and drop sines, never the reverse.

**⚠️ Exam Trap:** Confusing a₀ = 2π²/3 with the constant term a₀/2 = π²/3!

**⚡ AIR-1 Shortcut:** At x = 0, f(0) = 0 = π²/3 + ∑4(−1)ⁿ/n² ⇒ check sign: for n=1, −4 cos(0) = −4 pulls π²/3 ≈ 3.29 down toward 0!

</details>

---

### PH-MATH-009 — Green's Theorem (Official PYQ 2025 Q54)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

For F = (1/π)[−sin y î + x(1 − cos y) ĵ], the anticlockwise line integral ∮ F · dr around the unit circle x² + y² = 1 is ____. (Integer)

![vec_thms](../assets/svg/vec_thms.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `1`

**🟢 In Simple Terms (Plain Intuition):** Never integrate around a circle line-by-line when Green's theorem lets you turn it into a super-simple flat area integral! Subtract ∂P/∂y from ∂Q/∂x — all the messy trig terms cancel cleanly!

**🔵 Standard Terminology (Exam-Grade):** By Green's theorem, ∮(P dx + Q dy) = ∬(∂Q/∂x − ∂P/∂y) dA. Here ∂Q/∂x − ∂P/∂y = (1/π)[(1 − cos y) − (−cos y)] = 1/π, so the integral equals (1/π)(π·1²) = 1.

**Step-by-Step Reasoning:**
1. Identify P = −(1/π) sin y, Q = (1/π) x(1 − cos y).
2. Compute ∂Q/∂x = (1/π)(1 − cos y).
3. Compute ∂P/∂y = −(1/π) cos y.
4. Subtract: ∂Q/∂x − ∂P/∂y = (1/π)(1 − cos y + cos y) = 1/π!
5. Integrate over unit disk (Area = π·1² = π): ∬ (1/π) dA = (1/π)·π = 1.

**⚠️ Exam Trap:** Double-negative sign error: (1 − cos y) − (−cos y) = 1, NOT 1 − 2cos y!

**⚡ AIR-1 Shortcut:** Green's theorem kills trig terms → (1/π) × Area(unit circle) = (1/π)×π = 1!

</details>

---

### PH-MATH-010 — Second-Order Linear ODEs (Official PYQ 2022 Q51)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

Given y'' + 4y' + 5y = 0 with y(0) = 0 and y'(0) = 1, the value of y(π/2) is ____. (Round to 3 decimal places)

![damped_shm](../assets/svg/damped_shm.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.043`

**🟢 In Simple Terms (Plain Intuition):** That's the exact equation of a damped spring! Solve its characteristic quadratic (−2 ± i) to get a shrinking sine wave e^{−2x} sin x, then plug in π/2!

**🔵 Standard Terminology (Exam-Grade):** Characteristic equation r² + 4r + 5 = 0 yields roots r = −2 ± i, giving general solution y(x) = e^{−2x}(A cos x + B sin x). Initial conditions y(0) = 0, y'(0) = 1 give y(x) = e^{−2x} sin x ⇒ y(π/2) = e^{−π} ≈ 0.043.

**Step-by-Step Reasoning:**
1. Auxiliary equation: r² + 4r + 5 = 0 ⇒ (r + 2)² + 1 = 0 ⇒ r = −2 ± i.
2. General solution: y(x) = e^{−2x}(c₁ cos x + c₂ sin x).
3. Apply y(0) = 0 ⇒ c₁ = 0 ⇒ y(x) = c₂ e^{−2x} sin x.
4. Apply y'(0) = c₂(1) = 1 ⇒ c₂ = 1 ⇒ y(x) = e^{−2x} sin x.
5. Evaluate at x = π/2: y(π/2) = e^{−π} sin(π/2) = e^{−π} ≈ 0.0432 ≈ 0.043.

**⚠️ Exam Trap:** Rounding e^{−3.14159} carelessly — remember e^π ≈ 23.14 ⇒ e^{−π} ≈ 0.0432.

**⚡ AIR-1 Shortcut:** Recognize y'' + 2γy' + (γ²+ω²)y = 0 with y(0)=0, y'(0)=1 ⇒ y = (1/ω)e^{−γx} sin(ωx)!

</details>

---

### PH-MATH-011 — Jacobian Determinant (Official PYQ 2025 Q15)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

Given u = ½(x² − y²) and v = xy, the Jacobian determinant |∂(u,v) / ∂(r,θ)| in plane polar coordinates (r, θ) is:

- (A) r
- (B) 1/r
- (C) r²
- (D) r³

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 In Simple Terms (Plain Intuition):** Use the chain rule for area scaling (Jacobians multiply!): first go from (u, v) to (x, y) getting r², then go from (x, y) to polar (r, θ) getting r — multiply them to get r³!

**🔵 Standard Terminology (Exam-Grade):** By the Jacobian chain rule, ∂(u,v)/∂(r,θ) = [∂(u,v)/∂(x,y)][∂(x,y)/∂(r,θ)] = (x² + y²)(r) = r³.

**Step-by-Step Reasoning:**
1. Method 1 (Chain Rule): ∂(u,v)/∂(x,y) = det[[x, −y], [y, x]] = x² + y² = r².
2. We know ∂(x,y)/∂(r,θ) = r.
3. Multiply: ∂(u,v)/∂(r,θ) = [∂(u,v)/∂(x,y)] · [∂(x,y)/∂(r,θ)] = r² · r = r³.

**Why Wrong Options Fail:**
- **(A)** Just ∂(x,y)/∂(r,θ) = r.
- **(B)** Inverted Jacobian.
- **(C)** Just ∂(u,v)/∂(x,y) = r² (forgot the polar factor r!).

**⚠️ Exam Trap:** Stopping at x² + y² = r² and forgetting to multiply by the Cartesian-to-polar Jacobian r!

**⚡ AIR-1 Shortcut:** Dimensional check: u, v ~ L², r ~ L, θ ~ 1 ⇒ ∂(u,v)/∂(r,θ) ~ (L²·L²)/(L·1) = L³ ⇒ r³!

</details>

---

### PH-MATH-012 — Determinant of Inverse & Error Analysis (Official PYQ 2026 Q10)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

For the cyclic permutation matrix A = [[0, 1, 1], [0, 0, 1], [1, 0, 0]], the value of det(A⁻¹) is:

- (A) 4
- (B) 1
- (C) 1/4
- (D) 0

![error_bell](../assets/svg/error_bell.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** Flipping a matrix turns its determinant upside down: det(A⁻¹) = 1 / det(A). So just compute the tiny determinant of A once and take its reciprocal!

**🔵 Standard Terminology (Exam-Grade):** Using the multiplicative property det(A A⁻¹) = det(I) = 1, det(A⁻¹) = 1/det(A). Expanding A yields det(A) = 1 ⇒ det(A⁻¹) = 1 (verify row expansion).

**Step-by-Step Reasoning:**
1. Expand det(A) along Row 3 = [1, 0, 0] (two zeros!).
2. Sign of (3,1) entry is (−1)^{3+1} = +1.
3. Minor of (3,1) is det([[1, 1], [0, 1]]) = (1)(1) − (1)(0) = 1.
4. So det(A) = (+1)(1) = 1 ⇒ det(A⁻¹) = 1 / det(A) = 1/1 = 1.

**Why Wrong Options Fail:**
- **(A)** Confused with scaling determinant.
- **(C)** Incorrect inverse.
- **(D)** Matrix is invertible since det(A) = 1 ≠ 0.

**⚠️ Exam Trap:** Expanding along Row 1 carelessly invites a minus-sign error (notice an online site even had −1 in its headline and +1 in its body!). Always pick the row with the most zeros!

**⚡ AIR-1 Shortcut:** Upper-triangular swap: move row 3 up two spots (2 swaps = even = +1) → upper triangular with 1s on diagonal → det = +1!

</details>

---

### PH-MATH-013 — Second-Order ODE (Boundary Value) (Official PYQ 2026 Q8)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

Consider d²y/dt² + ω²y = 0 (ω > 0) with y(0) = 1/2 and y'(0) = 1. What is y(t = π/(2ω))?

- (A) 1/ω
- (B) 2π/ω
- (C) 0
- (D) 1

![damped_shm](../assets/svg/damped_shm.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** This is pure simple harmonic motion (A cos ωt + B sin ωt). At a quarter period (ωt = π/2), cosine dies to zero and sine hits 1 — so only B (= y'(0)/ω) survives!

**🔵 Standard Terminology (Exam-Grade):** Solution of y'' + ω²y = 0 is y(t) = A cos(ωt) + B sin(ωt) with A = y(0) = 1/2 and B = y'(0)/ω = 1/ω. Evaluating at t = π/(2ω) yields y = B = 1/ω.

**Step-by-Step Reasoning:**
1. y(t) = A cos(ωt) + B sin(ωt).
2. y'(t) = −Aω sin(ωt) + Bω cos(ωt).
3. Initial condition y'(0) = 1 ⇒ Bω = 1 ⇒ B = 1/ω. (And y(0) = 1/2 ⇒ A = 1/2.)
4. At t = π/(2ω): ωt = π/2 ⇒ y = A(0) + B(1) = 1/ω!

**Why Wrong Options Fail:**
- **(B)** Wrong factor 2π.
- **(C)** Confuses cos and sin.
- **(D)** Forgot to divide by ω!

**⚠️ Exam Trap:** Don't forget the chain-rule factor ω when differentiating sin(ωt) → ω cos(ωt)!

**⚡ AIR-1 Shortcut:** y(π/2ω) = B = y'(0)/ω = 1/ω!

</details>

---

### PH-MATH-014 — Taylor Series Expansion (Official PYQ 2026 Q25)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

Expand f(x) = x³ − 8 as a Taylor polynomial up to second order around x₀ = 1. After expanding and collecting powers of x, the coefficient of x is:

- (A) −2
- (B) 3
- (C) 2
- (D) −3

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 In Simple Terms (Plain Intuition):** Careful with the wording! First write the Taylor formula centered at x₀ = 1 using (x − 1) and (x − 1)². Then expand the brackets — the plain x term is 3 − 6 = −3, NOT +3!

**🔵 Standard Terminology (Exam-Grade):** Second-order Taylor polynomial of f(x) = x³ − 8 around x₀ = 1 is P₂(x) = f(1) + f'(1)(x−1) + ½f''(1)(x−1)² = −7 + 3(x−1) + 3(x−1)² = 3x² − 3x − 7, whose linear x-coefficient is −3.

**Step-by-Step Reasoning:**
1. For f(x) = x³ − 8 around x₀ = 1: f(1) = −7, f'(1) = 3(1)² = 3, f''(1) = 6(1) = 6.
2. Second-order Taylor polynomial: P₂(x) = −7 + 3(x − 1) + 3(x − 1)².
3. Expand: −7 + 3x − 3 + 3(x² − 2x + 1) = 3x² + (3 − 6)x − 7 = 3x² − 3x − 7.
4. Coefficient of x is −3 ⇒ Option (D).

**Why Wrong Options Fail:**
- **(A)** Wrong sign/magnitude.
- **(B)** +3 is coefficient of (x − 1), NOT coefficient of x after expanding (x − 1)²!
- **(C)** Wrong value.

**⚠️ Exam Trap:** Super clever trap! Coefficient of (x − 1) is +3, while coefficient of x after expanding up to (x − 1)² is 3 − 6 = −3!

**⚡ AIR-1 Shortcut:** Always expand (x − 1)² completely if asked for 'coefficient of x' (not '(x−1)')!

</details>

---

### PH-MATH-015 — Chain Rule (Total Derivative) (Official PYQ 2025 Q12)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

Given f(x, y) = (x/a) e^y + (y/b) e^x with x = at and y = bt (a, b non-zero constants), the value of df/dt at t = 0 is:

- (A) −1
- (B) 0
- (C) 1
- (D) 2

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 In Simple Terms (Plain Intuition):** Don't waste time with scary partial derivatives! Plug x = at and y = bt straight in FIRST — both a and b vanish instantly leaving t(e^{bt} + e^{at}), whose slope at 0 is just 1 + 1 = 2!

**🔵 Standard Terminology (Exam-Grade):** Direct substitution reduces f(x(t), y(t)) = t(e^{bt} + e^{at}). Applying the product rule gives df/dt = e^{bt} + e^{at} + t(be^{bt} + ae^{at}), evaluating to 2 at t = 0.

**Step-by-Step Reasoning:**
1. Substitute x = at, y = bt: f(t) = t e^{bt} + t e^{at} = t (e^{bt} + e^{at}).
2. Product rule: df/dt = 1·(e^{bt} + e^{at}) + t(b e^{bt} + a e^{at}).
3. Plug t = 0: df/dt|_{t=0} = (1 + 1) + 0 = 2!

**Why Wrong Options Fail:**
- **(A)** Sign error.
- **(B)** Forgot the product-rule derivative of t.
- **(C)** Forgot the second term (y/b)e^x.

**⚠️ Exam Trap:** Using partial-derivative chain rule ∂f/∂x · dx/dt + ∂f/∂y · dy/dt takes 4× longer and invites algebra slips!

**⚡ AIR-1 Shortcut:** Substitute t first → f(t) = t(e^{bt} + e^{at}) → f'(0) = 1 + 1 = 2!

</details>

---

### PH-MATH-016 — Homogeneous Linear System (Official PYQ 2025 Q13)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

The homogeneous linear system x + my + az = 0, 2x + ay + mz = 0, ax + 2y − z = 0 (with m, a ≠ 0) admits a non-trivial solution. Which condition must hold?

- (A) m² − a² = 3
- (B) m² − a² = −3
- (C) a² − 2m² = −3
- (D) m² − 2a² = 3

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** For a system equal to zero to have a sneaky non-zero answer, its determinant MUST equal zero! Set det(A) = 0 to get m² − a² = −3, then double-check with a = 2, m = 1 (two columns become identical!).

**🔵 Standard Terminology (Exam-Grade):** A homogeneous linear system Ax = 0 admits non-trivial solutions iff det(A) = 0. Expanding det = a(3 + m² − a²) = 0 with a ≠ 0 requires m² − a² = −3.

**Step-by-Step Reasoning:**
1. det([[1, m, a], [2, a, m], [a, 2, −1]]) = 1(−a − 2m) − m(−2 − am) + a(4 − a²).
2. Expand: −a − 2m + 2m + am² + 4a − a³ = 3a + am² − a³ = a(3 + m² − a²).
3. Set a(3 + m² − a²) = 0 (since a ≠ 0): a² − m² = 3 ⇒ m² − a² = −3 ⇒ Option (B).
4. Verify with test point a = 2, m = 1 (m²−a² = 1−4 = −3): rows [1,1,2], [2,2,1], [2,2,−1] → columns 1 & 2 are identical so det = 0 ✓.

**Why Wrong Options Fail:**
- **(A)** Sign flipped! Check a=2, m=1 (m²−a²=−3) makes cols 1 & 2 equal!
- **(C)** Does not vanish at a=2, m=1.
- **(D)** Does not vanish at a=2, m=1.

**⚠️ Exam Trap:** Always plug a clean test point (a = 2, m = 1) back into the matrix to confirm det = 0!

**⚡ AIR-1 Shortcut:** Spot m = 1, a = 2 gives identical columns 1 & 2 ⇒ det = 0 ⇒ m² − a² = −3!

</details>

---

### PH-MATH-017 — Complex Powers ((1−i)/(1+i)) (Official PYQ 2025 Q14)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

If [(1 − i) / (1 + i)]^{n/2} = −1, one possible value of n is:

- (A) 2
- (B) 4
- (C) 6
- (D) 8

![complex_plane](../assets/svg/complex_plane.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** First simplify the fraction (1−i)/(1+i) by multiplying top and bottom by (1−i): it shrinks all the way down to just −i! Now just count how many quarter-turns reach −1!

**🔵 Standard Terminology (Exam-Grade):** Rationalizing yields (1 − i)/(1 + i) = −i = e^{−iπ/2}. Raising to power n/2 gives e^{−inπ/4} = −1 = e^{−i(2k+1)π} ⇒ n = 4(2k + 1) (e.g., n = 4).

**Step-by-Step Reasoning:**
1. (1 − i)/(1 + i) = (1 − i)² / [(1+i)(1−i)] = (1 − 2i − 1) / 2 = −i.
2. Substitute: (−i)^{n/2} = −1.
3. Powers of −i: (−i)¹ = −i, (−i)² = −1 ✓, (−i)³ = +i, (−i)⁴ = +1.
4. So n/2 = 2 ⇒ n = 4 (general: n = 4, 12, 20, ...).

**Why Wrong Options Fail:**
- **(A)** n=2 ⇒ (−i)¹ = −i ≠ −1.
- **(C)** n=6 ⇒ (−i)³ = +i ≠ −1.
- **(D)** n=8 ⇒ (−i)⁴ = +1 ≠ −1.

**⚠️ Exam Trap:** Confusing (1−i)/(1+i) = −i with (1+i)/(1−i) = +i!

**⚡ AIR-1 Shortcut:** Memorize: (1−i)/(1+i) = −i, (1+i)/(1−i) = +i! Then (−i)^{n/2} = −1 ⇒ n = 4!

</details>

---

### PH-MATH-018 — Complex Plane Curves (Official PYQ 2022 Q1)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★`

The equation z² + z̄² = 4 in the complex plane represents a/an:

- (A) Ellipse
- (B) Hyperbola
- (C) Circle of radius 2
- (D) Circle of radius 4

![complex_plane](../assets/svg/complex_plane.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** Plug in z = x + iy and watch the imaginary parts cancel! You're left with 2(x² − y²) = 4, or x² − y² = 2 — the textbook equation of a hyperbola!

**🔵 Standard Terminology (Exam-Grade):** Writing z = x + iy, z² + z̄² = 2 Re(z²) = 2(x² − y²) = 4 ⇒ x²/2 − y²/2 = 1, defining a rectangular hyperbola in the Argand plane.

**Step-by-Step Reasoning:**
1. z² = x² − y² + 2ixy; z̄² = x² − y² − 2ixy.
2. Add: z² + z̄² = 2(x² − y²) = 4 ⇒ x² − y² = 2.
3. Opposite signs on x² and y² ⇒ rectangular hyperbola!

**Why Wrong Options Fail:**
- **(A)** Ellipse requires + sign (same sign on x², y²).
- **(C)** Circle is zz̄ = |z|² = x² + y² = 4.
- **(D)** Same.

**⚠️ Exam Trap:** Confusing z² + z̄² (= 2x² − 2y², hyperbola) with |z|² = zz̄ (= x² + y², circle)!

**⚡ AIR-1 Shortcut:** z² + z̄² = 2 Re(z²) = 2(x² − y²) = 4 ⇒ HYPERBOLA!

</details>

---

### PH-MATH-019 — Conservative Force Field Test (Official PYQ 2022 Q8)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

A 2D force field is F(x,y) = (5x² + ay² + bxy)x̂ + (4x² + 4xy + y²)ŷ. If F is conservative, then (a, b) are:

- (A) a = 2, b = 4
- (B) a = 2, b = 8
- (C) a = 4, b = 2
- (D) a = 8, b = 2

![vec_thms](../assets/svg/vec_thms.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** A flat 2D force field is conservative (zero loop work) when its x-part changes with y at the exact same rate its y-part changes with x! Match the coefficients one-by-one.

**🔵 Standard Terminology (Exam-Grade):** Exactness (irrotational condition ∇ × F = 0) in 2D requires ∂F_x/∂y = ∂F_y/∂x ⇒ 2ay + bx = 8x + 4y. Equating like terms yields a = 2, b = 8.

**Step-by-Step Reasoning:**
1. ∂F_x / ∂y = 2ay + bx.
2. ∂F_y / ∂x = 8x + 4y.
3. Equate coefficients: 2a = 4 ⇒ a = 2; b = 8.

**Why Wrong Options Fail:**
- **(A)** b = 4 ≠ 8.
- **(C)** Swapped/wrong.
- **(D)** Swapped.

**⚠️ Exam Trap:** Mixing up ∂F_x/∂y with ∂F_x/∂x!

**⚡ AIR-1 Shortcut:** Match x: b = 8; match y: 2a = 4 ⇒ a = 2!

</details>

---

### PH-MATH-020 — Taylor Expansion (e^{cos x} & e^{sin x}) (Official PYQ 2021 Q1)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

When f(x) = e^{cos x} is Taylor expanded about x = 0, the coefficient of x² is:

- (A) −1/2
- (B) −e/2
- (C) e/2
- (D) 0

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** Plug cos x ≈ 1 − x²/2 into e^{cos x} = e · e^{−x²/2} ≈ e(1 − x²/2)! The number sitting in front of x² pops straight out as −e/2.

**🔵 Standard Terminology (Exam-Grade):** Using Maclaurin series cos x = 1 − x²/2 + O(x⁴), e^{cos x} = e · exp(−x²/2 + O(x⁴)) = e[1 − x²/2 + O(x⁴)], so the x² coefficient is −e/2.

**Step-by-Step Reasoning:**
1. cos x = 1 − x²/2 + x⁴/24 − …
2. e^{cos x} = e^1 · e^{−x²/2 + …} = e [1 − x²/2 + O(x⁴)].
3. Coefficient of x² = −e / 2.

**Why Wrong Options Fail:**
- **(A)** Forgot the prefactor e!
- **(C)** Wrong sign (cos x decreases from 1, so e^{cos x} drops!).
- **(D)** Even function has non-zero x² term.

**⚠️ Exam Trap:** Forgetting e^1 = e in front when factoring e^{1 − x²/2} = e · e^{−x²/2}!

**⚡ AIR-1 Shortcut:** f(0) = e, f''(0) = −e ⇒ coeff of x² = f''(0)/2! = −e/2!

</details>

---

### PH-MATH-021 — Matrix Trace & Determinant → Eigenvalues (Official PYQ 2021 Q2)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

A 2×2 matrix M has Tr(M) = 6 and det(M) = 8. Its eigenvalues are:

- (A) 2 and 4
- (B) 3 and 3
- (C) 2 and 6
- (D) −2 and −3

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Guess two quick numbers that ADD to 6 (trace) and MULTIPLY to 8 (determinant): 2 and 4! No quadratic formula even needed!

**🔵 Standard Terminology (Exam-Grade):** Eigenvalues satisfy λ² − Tr(M)λ + det(M) = λ² − 6λ + 8 = (λ − 2)(λ − 4) = 0 ⇒ λ = 2, 4.

**Step-by-Step Reasoning:**
1. λ₁ + λ₂ = Tr(M) = 6.
2. λ₁ λ₂ = det(M) = 8.
3. Check pairs: 2 + 4 = 6 and 2 × 4 = 8 ✓!

**Why Wrong Options Fail:**
- **(B)** Product = 9 ≠ 8.
- **(C)** Sum = 8 ≠ 6.
- **(D)** Sum = −5 ≠ 6.

**⚠️ Exam Trap:** None — free 1 mark in 2 seconds!

**⚡ AIR-1 Shortcut:** Sum = 6, Product = 8 ⇒ (2, 4)!

</details>

---

### PH-MATH-022 — Fourier Series of e^{sin x} / Polynomials (Official PYQ 2021 Q28)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

In the Fourier series on [−T/2, T/2] of f₁(t) = 4t² + 3 and f₂(t) = 6t³ + 7t (aₙ = cosine, bₙ = sine), which holds?

- (A) f₁: aₙ=0, bₙ≠0; f₂: aₙ≠0, bₙ=0
- (B) f₁: aₙ≠0, bₙ=0; f₂: aₙ=0, bₙ≠0
- (C) f₁: aₙ≠0, bₙ≠0; f₂: aₙ=0, bₙ≠0
- (D) f₁: aₙ=0, bₙ≠0; f₂: aₙ≠0, bₙ≠0

![fourier_parity](../assets/svg/fourier_parity.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** Symmetric (even) curves only build from cosines; flip-symmetric (odd) curves only build from sines! f₁ has only even powers (cosines only) and f₂ has only odd powers (sines only).

**🔵 Standard Terminology (Exam-Grade):** By parity orthogonality on symmetric interval [−T/2, T/2]: f₁(−t) = f₁(t) implies bₙ = 0 (cosine series), while f₂(−t) = −f₂(t) implies a₀ = aₙ = 0 (sine series).

**Step-by-Step Reasoning:**
1. Check parity of f₁(−t) = 4t² + 3 = f₁(t) (even) ⇒ all sine coeffs bₙ = 0, cosine coeffs aₙ ≠ 0.
2. Check parity of f₂(−t) = −6t³ − 7t = −f₂(t) (odd) ⇒ all cosine coeffs a₀ = aₙ = 0, sine coeffs bₙ ≠ 0.

**Why Wrong Options Fail:**
- **(A)** Swaps even and odd.
- **(C)** Even functions never contain sine terms.
- **(D)** Wrong.

**⚠️ Exam Trap:** Remember: cos is EVEN (matches t⁰, t², t⁴); sin is ODD (matches t¹, t³, t⁵)!

**⚡ AIR-1 Shortcut:** Even→cos only, Odd→sin only!

</details>

---

### PH-MATH-023 — Stokes' Theorem (Hemisphere) (Official PYQ 2023 Q21)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

For F = −y î + z ĵ + x² k̂, evaluate the flux ∬_S (∇ × F) · n̂ dS over the upper hemisphere S of radius R centered at the origin (base in xy-plane).

- (A) πR²
- (B) (2/3)πR²
- (C) −πR²
- (D) −(2/3)πR²

![vec_thms](../assets/svg/vec_thms.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Instead of integrating over a whole curved dome, Stokes' theorem lets you just walk around the flat bottom rim circle! Even better: swap the dome for its flat circular lid and use area πR²!

**🔵 Standard Terminology (Exam-Grade):** By Stokes' theorem, ∬_S (∇ × F)·n̂ dS = ∮_∂S F·dr depends only on the equatorial boundary circle z = 0, x² + y² = R². Using ∂F_y/∂x − ∂F_x/∂y = 1 on the flat disc yields πR².

**Step-by-Step Reasoning:**
1. Compute (∇ × F)_z = ∂F_y/∂x − ∂F_x/∂y = ∂(z)/∂x − ∂(−y)/∂y = 0 − (−1) = +1!
2. Replace curved hemisphere with flat disk D (radius R in xy-plane, same anticlockwise rim, normal +ẑ).
3. Integral = ∬_D (+1) dA = Area of disk = π R².

**Why Wrong Options Fail:**
- **(B)** Confuses area of disk with volume factor.
- **(C)** Sign slip on −(−1) = +1!
- **(D)** Both sign and factor wrong.

**⚠️ Exam Trap:** Integrating over spherical coordinates on the dome wastes 5 minutes! Stokes lets you swap ANY surface sharing the same boundary loop.

**⚡ AIR-1 Shortcut:** Only compute (∇×F)_z = +1 → multiply by base circle area πR²!

</details>

---

### PH-MATH-024 — Continuity & Differentiability (|x|) (Official PYQ 2020 Q1)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★`

Which function has a discontinuity in its SECOND derivative at x = 0 (x real)?

- (A) f(x) = x³
- (B) f(x) = x|x|
- (C) f(x) = cos|x|
- (D) f(x) = x²

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** A sharp V-corner like |x| breaks the 1st derivative; a smoother bend like x|x| has a smooth slope (2|x|), so its 1st derivative passes fine — it's the 2nd derivative (curvature) that suddenly jumps!

**🔵 Standard Terminology (Exam-Grade):** For f(x) = x|x|, f'(x) = 2|x| is continuous at x = 0, whereas f''(x) = 2 sgn(x) has a jump discontinuity from −2 to +2 at x = 0 (unlike smooth polynomials or cos|x| = cos x).

**Step-by-Step Reasoning:**
1. x|x| = +x² (x ≥ 0) and −x² (x < 0).
2. f'(x) = +2x (x ≥ 0), −2x (x < 0) = 2|x| (continuous at 0: both sides → 0!).
3. f''(x) = +2 (x > 0), −2 (x < 0) ⇒ JUMP discontinuity of 4 at x = 0!
4. Check others: x³, x², and cos|x| (= cos x, since cos is even!) are ALL infinitely smooth (C^∞)!

**Why Wrong Options Fail:**
- **(A)** Polynomial — infinitely smooth.
- **(C)** cos|x| = cos x — infinitely smooth!
- **(D)** Polynomial — infinitely smooth.

**⚠️ Exam Trap:** Thinking cos|x| has a kink at 0! Because cosine is even, cos(−x) = cos(x), so the absolute value disappears completely!

**⚡ AIR-1 Shortcut:** x|x| → 2|x| (cont.) → 2 sgn(x) (jumps!)!

</details>

---

### PH-MATH-025 — Indeterminate Limit (x^x) (Official PYQ 2020 Q13)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

The value of lim_{x→0⁺} x^x is:

- (A) 0
- (B) ∞
- (C) e
- (D) 1

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 In Simple Terms (Plain Intuition):** Even though 0^0 looks scary, take the log: x ln x shrinks right down to 0 as x approaches 0+ — and e^0 is simply 1!

**🔵 Standard Terminology (Exam-Grade):** Writing L = exp[lim_{x→0⁺} x ln x], apply L'Hôpital's rule to (ln x)/(1/x): lim (−1/x)/(−1/x²) = lim (−x) = 0 ⇒ L = e⁰ = 1.

**Step-by-Step Reasoning:**
1. Let L = lim_{x→0⁺} x^x ⇒ ln L = lim_{x→0⁺} x ln x = lim_{x→0⁺} (ln x) / (1/x) [−∞/∞].
2. Apply L'Hôpital's rule: lim_{x→0⁺} (1/x) / (−1/x²) = lim_{x→0⁺} (−x) = 0.
3. Exponentiate back: L = e⁰ = 1.

**Why Wrong Options Fail:**
- **(A)** Base 0 wins only if exponent is fixed positive constant.
- **(B)** Impossible (x < 1 so x^x < 1).
- **(C)** e is lim(1+x)^{1/x}.

**⚠️ Exam Trap:** Confusing 0⁰ with 1^∞ = e!

**⚡ AIR-1 Shortcut:** Plug x = 0.001 on virtual calc: (0.001)^{0.001} ≈ 0.993 → 1!

</details>

---

### PH-MATH-026 — Matrix Inverse (3×3) (Official PYQ 2023 Q15)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

The inverse of A = [[1, 1, 0], [2, 3, 0], [1, 0, 1]] is:

- (A) [[−1, 2, 1], [1, 3, 0], [0, 0, 1]]
- (B) [[3, −1, 0], [−2, 1, 0], [−3, 1, 1]]
- (C) [[1, −1, 0], [−2, 3, 0], [1, 0, 1]]
- (D) [[3, −2, 3], [−2, 1, 1], [0, 0, 1]]

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** Don't waste 3 minutes computing cofactors! Just multiply A by the option matrix — the correct inverse pops out the identity matrix (1s on diagonal, 0s everywhere else) instantly!

**🔵 Standard Terminology (Exam-Grade):** Since det(A) = 1, A⁻¹ = adj(A) has integer entries; verify directly via AA⁻¹ = I.

**Step-by-Step Reasoning:**
1. Notice top-left 2×2 block M = [[1, 1], [2, 3]] has det = 3−2 = 1, so M⁻¹ = [[3, −1], [−2, 1]]!
2. That instantly fixes top-left 2×2 of A⁻¹ = [[3, −1], [−2, 1]] → only (B) matches!
3. Verify Row 3 of (B): [−3, 1, 1] · Col 1 of A ([1, 2, 1]) = −3 + 2 + 1 = 0 ✓!

**Why Wrong Options Fail:**
- **(A)** Top-left wrong.
- **(C)** Top-left swapped (doesn't swap diagonal!).
- **(D)** Wrong.

**⚠️ Exam Trap:** 2×2 inverse swaps diagonal (a ↔ d) and negates off-diagonal (−b, −c)!

**⚡ AIR-1 Shortcut:** Block-invert top-left 2×2 in 2 seconds → only (B)!

</details>

---

### PH-MATH-027 — Unit Normal to Equipotential Surface (Official PYQ 2023 Q48)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★★`

A unit vector normal to the equipotential surface V(x,y,z) = 4x² + y + z² at point (1, 2, 1) is n̂ = aî + bĵ + ck̂. The value of |b| is ____. (Round to 2 decimal places)

![vec_thms](../assets/svg/vec_thms.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.12`

**🟢 In Simple Terms (Plain Intuition):** The gradient arrow ∇V ALWAYS points straight perpendicular out of any level surface (just like straight uphill on a contour map!). Plug in the point and divide by the arrow's length to make it length 1.

**🔵 Standard Terminology (Exam-Grade):** Unit normal to level surface V(x,y,z) = const is n̂ = ∇V / |∇V|. Evaluating ∇V = (8x, 1, 2z) at (1, 2, 1) gives (8, 1, 2), normalized by √69.

**Step-by-Step Reasoning:**
1. Gradient: ∇V = (8x) î + (1) ĵ + (2z) k̂.
2. Evaluate at (1, 2, 1): ∇V = 8 î + 1 ĵ + 2 k̂.
3. Magnitude: |∇V| = √(8² + 1² + 2²) = √(64 + 1 + 4) = √69 = 8.3066.
4. Component |b| = 1 / √69 = 0.1204 ≈ 0.12.

**⚠️ Exam Trap:** If the question meant V = 4(x²+y²+z²) = const, b = 2/√6 = 0.82; if V = x² + 4y + z², b = 4/√(4+16+4) = 0.82; if V = x² + 4y² + z², check exact exponents! Here for V = 4x² + y + z², |b| = 1/√69 = 0.12 exact.

**⚡ AIR-1 Shortcut:** n̂ = ∇V / |∇V| evaluated at the given point!

</details>

---

### PH-MATH-028 — Error Analysis (Mean, SD & Sig Figs) (JAM 2027 Expected (New Syllabus Topic!))
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

A student measures a resistor 5 times: {10.0, 10.2, 9.8, 10.1, 9.9} Ω. Which statement(s) is/are correct?

- (A) The measurement 0.00361 has 3 significant figures
- (B) Sample mean x̄ = 10.0 Ω and median = 10.0 Ω
- (C) Sample standard deviation s ≈ 0.158 Ω (using N − 1 denominator)
- (D) For P = V²/R, worst-case %error(P) = %error(V) + %error(R)

![error_bell](../assets/svg/error_bell.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,B,C`

**🟢 In Simple Terms (Plain Intuition):** Average gives the best estimate (10.0 Ω), spread measures how tightly clustered your readings are, and dividing standard deviation by √N tells you how trustworthy the average itself is!

**🔵 Standard Terminology (Exam-Grade):** For N measurements {x_i}, sample mean x̄ = (1/N)∑x_i, sample standard deviation s = √[∑(x_i − x̄)²/(N−1)], and standard error of the mean σ_mean = s/√N.

**Step-by-Step Reasoning:**
1. 0.00361 has 3 leading zeros (placeholders only) → digits 3, 6, 1 = 3 sig figs ⇒ (A) TRUE.
2. Sorted: [9.8, 9.9, 10.0, 10.1, 10.2] ⇒ mean = 50.0/5 = 10.0 Ω, median = middle = 10.0 Ω ⇒ (B) TRUE.
3. Deviations²: 0.04 + 0.01 + 0 + 0.01 + 0.04 = 0.10. Sample SD s = √(0.10 / 4) = √0.025 = 0.1581 Ω ⇒ (C) TRUE.
4. P = V² R⁻¹ ⇒ %error(P) = 2×%error(V) + 1×%error(R) (forgot the factor of 2!) ⇒ (D) FALSE.

**Why Wrong Options Fail:**
- **(D)** V is squared, so its percentage error gets multiplied by 2!

**⚠️ Exam Trap:** Sample SD divides by (N − 1) = 4, whereas population SD divides by N = 5!

**⚡ AIR-1 Shortcut:** Symmetric around 10.0 with step 0.1 → deviations {−2,−1,0,1,2}×0.1 → s = 0.1√(10/4) = 0.158!

</details>

---
