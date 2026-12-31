# Priority #4: Mathematical Methods & Error Analysis

> **Weightage:** 13.7% (74 Q across 2018–2026, ~8.2 Q/paper) &nbsp;|&nbsp; **Difficulty:** Easy–Med &nbsp;|&nbsp; **Trend:** Stable &nbsp;|&nbsp; **Best Textbook:** M. Boas / H.K. Dass / Arfken & Weber

**Official Syllabus (Section 1):** Calculus of single and multiple variables, partial derivatives, Jacobian, imperfect and perfect differentials, Taylor expansion, Fourier series; Vector algebra, vector calculus, multiple integrals, Divergence theorem, Green's theorem, Stokes' theorem; First order equations and linear second order differential equations with constant coefficients; Matrices and determinants, eigenvalues/eigenvectors; Algebra of complex numbers; Error analysis of Experimental Data: significant digits and rounding of numbers, types of errors, mean, median, standard deviation.

13.7% direct (~8.2 Q/paper) — AND the toolkit for ALL 7 other units! Study this FIRST if rebuilding basics. Includes the NEW JAM 2026/2027 topic: Error Analysis of Experimental Data.

![vec_thms](../assets/svg/vec_thms.svg)

## 1. Vector Calculus & The 3 Integral Theorems

- **🟢 Ultra-Simple Intuition:** Gradient points steepest uphill. Divergence measures if a point acts like a faucet (positive) or drain (negative). Curl measures if a little paddlewheel spins there. Green/Stokes turn a loop integral into a flat sheet integral; Gauss Divergence turns a surface bubble integral into a volume integral!
- **🔵 Standard Exam Explanation:** Conservative (irrotational) iff ∇×F = 0 (∂F_y/∂x = ∂F_x/∂y). Solenoidal iff ∇·F = 0. Key identities: ∇·r = 3, ∇×r = 0, ∇(rⁿ) = n r^{n-2} r, ∇·(rⁿ r) = (n+3) rⁿ, ∇×(∇×V) = ∇(∇·V) − ∇²V. Divergence: ∯F·n̂ dS = ∭(∇·F)dV (so ∯r·n̂ dS = 3V). Stokes: ∮F·dr = ∬(∇×F)·dS. Green (2D): ∮(Pdx+Qdy) = ∬(∂Q/∂x−∂P/∂y)dA.
- **⚠️ JAM Trap / Edge Case:** Always check singularities at r = 0! ∇·(r̂/r²) = 4πδ³(r), NOT 0 inside a volume containing the origin! And check orientation (anticlockwise = +ẑ normal).

## 2. Matrices, Determinants, Eigenvalues & Special Matrices

- **🟢 Ultra-Simple Intuition:** Trace is the SUM of eigenvalues; Determinant is their PRODUCT! So for any 2×2 matrix you get eigenvalues in 5 seconds via λ² − Tr(A)λ + det(A) = 0 without touching the matrix entries!
- **🔵 Standard Exam Explanation:** Tr(A) = ∑λ_i, det(A) = ∏λ_i, det(A⁻¹) = 1/det(A), det(AB) = det(A)det(B). Eigenvalues of f(A) are f(λ_i) (e.g., B = I + A + A² ⇒ μ_i = 1 + λ_i + λ_i², Tr(B) = ∑μ_i!). Hermitian (A† = A): real eigenvalues, orthogonal eigenvectors. Unitary (A†A = I): |λ| = 1. Orthogonal (AᵀA = I): det = ±1. Skew-Hermitian (A† = −A): purely imaginary or zero eigenvalues.
- **⚠️ JAM Trap / Edge Case:** Product PQ of two Hermitian matrices is Hermitian ONLY IF [P, Q] = 0! However, PQ + QP and i(PQ − QP) are ALWAYS Hermitian (classic JAM MSQ!).

## 3. Calculus, Jacobians, Taylor & Fourier Series

- **🟢 Ultra-Simple Intuition:** A Jacobian is the area/volume stretch factor when you switch coordinates (dx dy = r dr dθ has Jacobian r). Taylor turns ugly functions into polynomials around a point. Fourier breaks ANY repeating shape into pure sine/cosine notes — even functions have ONLY cosines, odd functions have ONLY sines!
- **🔵 Standard Exam Explanation:** Jacobian: J = ∂(u,v)/∂(x,y) = det[[u_x, u_y],[v_x, v_y]]; chain rule: J(u,v; r,θ) = J(u,v; x,y)·J(x,y; r,θ). Exact differential Mdx + Ndy = 0 iff ∂M/∂y = ∂N/∂x. Taylor: f(x) = ∑ f^{(n)}(x₀)(x−x₀)ⁿ/n!. Fourier on [−π, π]: a₀ = (1/π)∫f dx, aₙ = (1/π)∫f cos(nx)dx, bₙ = (1/π)∫f sin(nx)dx. Even f ⇒ bₙ = 0; Odd f ⇒ a₀ = aₙ = 0. Dirichlet: at a jump, series converges to ½[f(x⁺)+f(x⁻)].
- **⚠️ JAM Trap / Edge Case:** Check symmetry BEFORE integrating Fourier coefficients! In JAM 2026 Q24 & 2023 Q32, symmetry instantly eliminates half the coefficients in 2 seconds.

## 4. Complex Numbers & Linear Differential Equations

- **🟢 Ultra-Simple Intuition:** Multiplying by e^{iθ} just rotates a vector by angle θ on the 2D plane! Powers and roots become trivial with De Moivre: raise r to the power, multiply θ by n. For 2nd-order constant-coefficient ODEs, guess y = e^{rx} and solve the quadratic!
- **🔵 Standard Exam Explanation:** z = x + iy = r e^{iθ}, r = |z|, θ = arg(z). De Moivre: zⁿ = rⁿ e^{inθ}. Real part of z² = x² − y² = (z² + z̄²)/2 (so z² + z̄² = 4 is a hyperbola x² − y² = 2!). Linear 2nd-order ODE y'' + ay' + by = 0: auxiliary r² + ar + b = 0. Real distinct: c₁e^{r₁x}+c₂e^{r₂x}; repeated: (c₁+c₂x)e^{rx}; complex α ± iβ: e^{αx}(c₁cos βx + c₂sin βx).
- **⚠️ JAM Trap / Edge Case:** In polar conversion of z = 1 − i√3, watch the quadrant! Here x > 0, y < 0 ⇒ θ = −π/3 (NOT +2π/3). For (1−i√3)³: r³ = 8, 3θ = −π ⇒ −8.

## 5. Error Analysis of Experimental Data (NEW 2026–2027 Syllabus!)

- **🟢 Ultra-Simple Intuition:** Every lab measurement has a wobble (least count / random scatter). Errors ALWAYS add — never cancel! For multiplication/division/powers like g = 4π²L/T², PERCENTAGE errors add multiplied by the exponent magnitude |n|!
- **🔵 Standard Exam Explanation:** Mean x̄ = (1/N)∑x_i. Median = middle sorted value. Sample std dev σ = √[∑(x_i − x̄)²/(N−1)]. Propagation for Z = A^a B^b / C^c: (1) Worst-case max fractional error: ΔZ/Z = |a|(ΔA/A) + |b|(ΔB/B) + |c|(ΔC/C). (2) Independent random (quadrature): (σ_Z/Z)² = a²(σ_A/A)² + b²(σ_B/B)² + c²(σ_C/C)². Significant digits: leading zeros NEVER count (0.00361 has 3); trailing zeros count only with a decimal point.
- **⚠️ JAM Trap / Edge Case:** In JAM 2026 Q59, pendulum T = t/N has ΔT/T = Δt/t (NOT Δt/T!), and L = gT²/(4π²) ⇒ %error(L) = %error(g) + 2×(%error(t)) = 2.5% + 2×(1/80×100%) = 5.0%! Note: JAM uses WORST-CASE additive errors unless 'standard deviation / independent' is stated.

## 6. Indeterminate Forms, Derivatives of |x| & Series Convergence

- **🟢 Ultra-Simple Intuition:** Sharp corners like |x| break the 1st derivative; smoother-looking corners like x|x| keep the 1st derivative continuous but break the 2nd derivative! For 0/0 or ∞/∞ limits, L'Hôpital says take top and bottom derivatives separately.
- **🔵 Standard Exam Explanation:** f(x) = x|x| = ±x²: f'(x) = 2|x| (continuous at 0!), f''(x) = 2 sgn(x) (JUMP discontinuity at x = 0! — JAM 2020 Q1!). L'Hôpital rule: lim_{x→0⁺} x^x = exp(lim x ln x) = exp(0) = 1 (JAM 2020 Q13!). Taylor of e^{sin x} = 1 + x + x²/2 + 0·x³ − x⁴/8 + …; e^{cos x} = e(1 − x²/2 + …) (JAM 2021 Q1!).
- **⚠️ JAM Trap / Edge Case:** For f(x) = |x|³, f''(0) = 6|x| is continuous and only f''' jumps! Always differentiate piecewise (x > 0 vs x < 0) carefully!

### Special Matrices Cheat Sheet (Must Memorize!)

| Type | Definition | Eigenvalues | Key Property |
|---|---|---|---|
| Hermitian | A† = A | Always Real | Orthogonal eigenvectors; observables |
| Skew-Hermitian | A† = −A | Purely Imaginary or 0 | iA is Hermitian |
| Unitary | A†A = I | |λ| = 1 (e^{iφ}) | Preserves norm; |det A| = 1 |
| Orthogonal | AᵀA = I (real) | |λ| = 1 | det A = ±1 (rotation=+1) |
| Idempotent | A² = A | 0 or 1 | Projection operator |

## ⚡ Formula Lock Card

- `Tr(A) = ∑λᵢ,  det(A) = ∏λᵢ,  det(A⁻¹) = 1/det(A)`
- `λ² − Tr(A)λ + det(A) = 0  (2×2 fast eigenvalues)`
- `∯ r·n̂ dS = 3V  |  ∇·(rⁿ r) = (n+3)rⁿ  |  ∇×(∇×V) = ∇(∇·V) − ∇²V`
- `Even f: bₙ = 0  |  Odd f: a₀ = aₙ = 0  |  zⁿ = rⁿ(cos nθ + i sin nθ)`
- `Z = AᵃBᵇ/Cᶜ ⇒ ΔZ/Z = |a|ΔA/A + |b|ΔB/B + |c|ΔC/C`

---
→ Practice solved questions for this module: [Math Methods Question Bank](../question-bank/04_mathematical_methods.md) | [1,250 Verified Drills](../drills-md/04_mathematical_methods_drills.md)