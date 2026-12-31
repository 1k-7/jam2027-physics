# 1,250 Verified Mastery Drills — Mathematical Methods & Error Analysis

> **Count:** 1,250 unique Python-verified parametric problems with worked derivations.
> Generated reproducibly by `scripts/generate_drills.py` and clearly labeled separate from Official PYQs.

**DRILL-MATH-0001** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 133 s (least count 0.1 s). If g has error 2.83%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.98</strong> — l = gT²/(4π²), %T = %t = (0.1/133)×100 = 0.08%. %l = 2.83 + 2×0.08 = 2.98%.</details>

**DRILL-MATH-0002** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, 5], [-3, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>2</strong> — Tr(A) = 5, det(A) = 15. Tr(A²) = Tr(A)² − 2det(A) = -5. Tr(B) = 2 + 5 + -5 = 2.</details>

**DRILL-MATH-0003** `[Divergence Theorem · Easy]` — For F = 3(xî + yĵ + zk̂) and any closed surface enclosing volume V = 27 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>243</strong> — ∇·F = 3×3 = 9. By Gauss Divergence theorem, flux = ∭(9)dV = 9×27 = 243.</details>

**DRILL-MATH-0004** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (1x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>150.80</strong> — ∂Q/∂x − ∂P/∂y = 1 − (−2) = 3. Area = π(4²) = 50.27 ⇒ integral = 150.80.</details>

**DRILL-MATH-0005** `[2nd-Order ODEs · Medium]` — Solve y'' + 2y' + 2y = 0 with y(0) = 0, y'(0) = 1. Find y(π/2). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2079</strong> — Roots r = −1 ± 1i ⇒ y(x) = (1/1)e^(−1x)sin(1x). At x = π/2, sin = 1 ⇒ y = 0.2079.</details>

**DRILL-MATH-0006** `[Complex Numbers · Easy]` — For z = 2(cos 45° + i sin 45°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-5.657</strong> — De Moivre: Re(z^3) = 2^3 cos(135°) = 8 × -0.7071 = -5.657.</details>

**DRILL-MATH-0007** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 14, 26, 33, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.21</strong> — Mean x̄ = 25.20. s = √[∑(xᵢ−x̄)² / 4] = 11.21.</details>

**DRILL-MATH-0008** `[Determinants · Easy]` — For A = [[5, 5], [2, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0400</strong> — det(A) = 5(7) − 5(2) = 25 ⇒ det(A⁻¹) = 1/25 = 0.0400.</details>

**DRILL-MATH-0009** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 1.5% and δB/B = 3.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.89</strong> — δZ/Z = √[(3×1.5)² + (1×3.8)²] = √[20.25 + 14.44] = 5.89%.</details>

**DRILL-MATH-0010** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 83 s (least count 0.1 s). If g has error 0.74%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.98</strong> — l = gT²/(4π²), %T = %t = (0.1/83)×100 = 0.12%. %l = 0.74 + 2×0.12 = 0.98%.</details>

**DRILL-MATH-0011** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, 2], [3, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>28</strong> — Tr(A) = -3, det(A) = -10. Tr(A²) = Tr(A)² − 2det(A) = 29. Tr(B) = 2 + -3 + 29 = 28.</details>

**DRILL-MATH-0012** `[Divergence Theorem · Easy]` — For F = 10(xî + yĵ + zk̂) and any closed surface enclosing volume V = 12 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>360</strong> — ∇·F = 3×10 = 30. By Gauss Divergence theorem, flux = ∭(30)dV = 30×12 = 360.</details>

**DRILL-MATH-0013** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>50.27</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−9) = 16. Area = π(1²) = 3.14 ⇒ integral = 50.27.</details>

**DRILL-MATH-0014** `[2nd-Order ODEs · Medium]` — Solve y'' + 4y' + 13y = 0 with y(0) = 0, y'(0) = 1. Find y(π/6). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1170</strong> — Roots r = −2 ± 3i ⇒ y(x) = (1/3)e^(−2x)sin(3x). At x = π/6, sin = 1 ⇒ y = 0.1170.</details>

**DRILL-MATH-0015** `[Complex Numbers · Easy]` — For z = 1(cos 60° + i sin 60°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.500</strong> — De Moivre: Re(z^4) = 1^4 cos(240°) = 1 × -0.5000 = -0.500.</details>

**DRILL-MATH-0016** `[Error Analysis (Stats) · Easy]` — Five lab readings are [16, 18, 31, 31, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.03</strong> — Mean x̄ = 27.20. s = √[∑(xᵢ−x̄)² / 4] = 10.03.</details>

**DRILL-MATH-0017** `[Determinants · Easy]` — For A = [[7, 3], [1, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0400</strong> — det(A) = 7(4) − 3(1) = 25 ⇒ det(A⁻¹) = 1/25 = 0.0400.</details>

**DRILL-MATH-0018** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 1.4% and δB/B = 1.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.25</strong> — δZ/Z = √[(2×1.4)² + (2×1.6)²] = √[7.84 + 10.24] = 4.25%.</details>

**DRILL-MATH-0019** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 40 s (least count 0.2 s). If g has error 2.09%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.09</strong> — l = gT²/(4π²), %T = %t = (0.2/40)×100 = 0.50%. %l = 2.09 + 2×0.50 = 3.09%.</details>

**DRILL-MATH-0020** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, -4], [3, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-14</strong> — Tr(A) = 3, det(A) = 14. Tr(A²) = Tr(A)² − 2det(A) = -19. Tr(B) = 2 + 3 + -19 = -14.</details>

**DRILL-MATH-0021** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 8 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>48</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×8 = 48.</details>

**DRILL-MATH-0022** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1178.10</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−9) = 15. Area = π(5²) = 78.54 ⇒ integral = 1178.10.</details>

**DRILL-MATH-0023** `[2nd-Order ODEs · Medium]` — Solve y'' + 2y' + 10y = 0 with y(0) = 0, y'(0) = 1. Find y(π/6). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1975</strong> — Roots r = −1 ± 3i ⇒ y(x) = (1/3)e^(−1x)sin(3x). At x = π/6, sin = 1 ⇒ y = 0.1975.</details>

**DRILL-MATH-0024** `[Complex Numbers · Easy]` — For z = 3(cos 60° + i sin 60°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>121.500</strong> — De Moivre: Re(z^5) = 3^5 cos(300°) = 243 × 0.5000 = 121.500.</details>

**DRILL-MATH-0025** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 16, 24, 30, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.75</strong> — Mean x̄ = 24.00. s = √[∑(xᵢ−x̄)² / 4] = 11.75.</details>

**DRILL-MATH-0026** `[Determinants · Easy]` — For A = [[3, 4], [4, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.1000</strong> — det(A) = 3(2) − 4(4) = -10 ⇒ det(A⁻¹) = 1/-10 = -0.1000.</details>

**DRILL-MATH-0027** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 2.0% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.44</strong> — δZ/Z = √[(1×2.0)² + (2×1.4)²] = √[4.00 + 7.84] = 3.44%.</details>

**DRILL-MATH-0028** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 62 s (least count 0.2 s). If g has error 1.24%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.89</strong> — l = gT²/(4π²), %T = %t = (0.2/62)×100 = 0.32%. %l = 1.24 + 2×0.32 = 1.89%.</details>

**DRILL-MATH-0029** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, -1], [0, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>50</strong> — Tr(A) = 8, det(A) = 12. Tr(A²) = Tr(A)² − 2det(A) = 40. Tr(B) = 2 + 8 + 40 = 50.</details>

**DRILL-MATH-0030** `[Divergence Theorem · Easy]` — For F = 11(xî + yĵ + zk̂) and any closed surface enclosing volume V = 15 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>495</strong> — ∇·F = 3×11 = 33. By Gauss Divergence theorem, flux = ∭(33)dV = 33×15 = 495.</details>

**DRILL-MATH-0031** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>28.27</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−7) = 9. Area = π(1²) = 3.14 ⇒ integral = 28.27.</details>

**DRILL-MATH-0032** `[2nd-Order ODEs · Medium]` — Solve y'' + 2y' + 5y = 0 with y(0) = 0, y'(0) = 1. Find y(π/4). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2280</strong> — Roots r = −1 ± 2i ⇒ y(x) = (1/2)e^(−1x)sin(2x). At x = π/4, sin = 1 ⇒ y = 0.2280.</details>

**DRILL-MATH-0033** `[Complex Numbers · Easy]` — For z = 4(cos 120° + i sin 120°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>64.000</strong> — De Moivre: Re(z^3) = 4^3 cos(360°) = 64 × 1.0000 = 64.000.</details>

**DRILL-MATH-0034** `[Error Analysis (Stats) · Easy]` — Five lab readings are [23, 28, 35, 36, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.53</strong> — Mean x̄ = 32.20. s = √[∑(xᵢ−x̄)² / 4] = 6.53.</details>

**DRILL-MATH-0035** `[Determinants · Easy]` — For A = [[2, 4], [0, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0625</strong> — det(A) = 2(8) − 4(0) = 16 ⇒ det(A⁻¹) = 1/16 = 0.0625.</details>

**DRILL-MATH-0036** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 2.1% and δB/B = 2.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.74</strong> — δZ/Z = √[(3×2.1)² + (3×2.9)²] = √[39.69 + 75.69] = 10.74%.</details>

**DRILL-MATH-0037** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 152 s (least count 1.0 s). If g has error 1.43%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.75</strong> — l = gT²/(4π²), %T = %t = (1.0/152)×100 = 0.66%. %l = 1.43 + 2×0.66 = 2.75%.</details>

**DRILL-MATH-0038** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, 3], [2, -1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>44</strong> — Tr(A) = 4, det(A) = -11. Tr(A²) = Tr(A)² − 2det(A) = 38. Tr(B) = 2 + 4 + 38 = 44.</details>

**DRILL-MATH-0039** `[Divergence Theorem · Easy]` — For F = 6(xî + yĵ + zk̂) and any closed surface enclosing volume V = 7 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>126</strong> — ∇·F = 3×6 = 18. By Gauss Divergence theorem, flux = ∭(18)dV = 18×7 = 126.</details>

**DRILL-MATH-0040** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>395.84</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−8) = 14. Area = π(3²) = 28.27 ⇒ integral = 395.84.</details>

**DRILL-MATH-0041** `[Complex Numbers · Easy]` — For z = 4(cos 120° + i sin 120°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-128.000</strong> — De Moivre: Re(z^4) = 4^4 cos(480°) = 256 × -0.5000 = -128.000.</details>

**DRILL-MATH-0042** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 11, 14, 28, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.10</strong> — Mean x̄ = 20.40. s = √[∑(xᵢ−x̄)² / 4] = 12.10.</details>

**DRILL-MATH-0043** `[Determinants · Easy]` — For A = [[8, 1], [2, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1667</strong> — det(A) = 8(1) − 1(2) = 6 ⇒ det(A⁻¹) = 1/6 = 0.1667.</details>

**DRILL-MATH-0044** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 3.6% and δB/B = 2.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.15</strong> — δZ/Z = √[(3×3.6)² + (3×2.5)²] = √[116.64 + 56.25] = 13.15%.</details>

**DRILL-MATH-0045** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 165 s (least count 0.1 s). If g has error 4.48%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.60</strong> — l = gT²/(4π²), %T = %t = (0.1/165)×100 = 0.06%. %l = 4.48 + 2×0.06 = 4.60%.</details>

**DRILL-MATH-0046** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, -1], [-3, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>58</strong> — Tr(A) = 0, det(A) = -28. Tr(A²) = Tr(A)² − 2det(A) = 56. Tr(B) = 2 + 0 + 56 = 58.</details>

**DRILL-MATH-0047** `[Divergence Theorem · Easy]` — For F = 4(xî + yĵ + zk̂) and any closed surface enclosing volume V = 23 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>276</strong> — ∇·F = 3×4 = 12. By Gauss Divergence theorem, flux = ∭(12)dV = 12×23 = 276.</details>

**DRILL-MATH-0048** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>150.80</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−1) = 3. Area = π(4²) = 50.27 ⇒ integral = 150.80.</details>

**DRILL-MATH-0049** `[2nd-Order ODEs · Medium]` — Solve y'' + 8y' + 32y = 0 with y(0) = 0, y'(0) = 1. Find y(π/8). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0520</strong> — Roots r = −4 ± 4i ⇒ y(x) = (1/4)e^(−4x)sin(4x). At x = π/8, sin = 1 ⇒ y = 0.0520.</details>

**DRILL-MATH-0050** `[Complex Numbers · Easy]` — For z = 2(cos 150° + i sin 150°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.000</strong> — De Moivre: Re(z^2) = 2^2 cos(300°) = 4 × 0.5000 = 2.000.</details>

**DRILL-MATH-0051** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 10, 25, 33, 34]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.84</strong> — Mean x̄ = 22.40. s = √[∑(xᵢ−x̄)² / 4] = 11.84.</details>

**DRILL-MATH-0052** `[Determinants · Easy]` — For A = [[8, 1], [3, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0345</strong> — det(A) = 8(4) − 1(3) = 29 ⇒ det(A⁻¹) = 1/29 = 0.0345.</details>

**DRILL-MATH-0053** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 3.4% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.58</strong> — δZ/Z = √[(3×3.4)² + (2×1.4)²] = √[104.04 + 7.84] = 10.58%.</details>

**DRILL-MATH-0054** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 153 s (least count 0.5 s). If g has error 0.88%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.53</strong> — l = gT²/(4π²), %T = %t = (0.5/153)×100 = 0.33%. %l = 0.88 + 2×0.33 = 1.53%.</details>

**DRILL-MATH-0055** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, 4], [5, 6]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>90</strong> — Tr(A) = 8, det(A) = -8. Tr(A²) = Tr(A)² − 2det(A) = 80. Tr(B) = 2 + 8 + 80 = 90.</details>

**DRILL-MATH-0056** `[Divergence Theorem · Easy]` — For F = 6(xî + yĵ + zk̂) and any closed surface enclosing volume V = 25 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>450</strong> — ∇·F = 3×6 = 18. By Gauss Divergence theorem, flux = ∭(18)dV = 18×25 = 450.</details>

**DRILL-MATH-0057** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>753.98</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−7) = 15. Area = π(4²) = 50.27 ⇒ integral = 753.98.</details>

**DRILL-MATH-0058** `[2nd-Order ODEs · Medium]` — Solve y'' + 6y' + 25y = 0 with y(0) = 0, y'(0) = 1. Find y(π/8). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0770</strong> — Roots r = −3 ± 4i ⇒ y(x) = (1/4)e^(−3x)sin(4x). At x = π/8, sin = 1 ⇒ y = 0.0770.</details>

**DRILL-MATH-0059** `[Complex Numbers · Easy]` — For z = 1(cos 45° + i sin 45°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.707</strong> — De Moivre: Re(z^5) = 1^5 cos(225°) = 1 × -0.7071 = -0.707.</details>

**DRILL-MATH-0060** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 24, 29, 31, 34]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.44</strong> — Mean x̄ = 26.60. s = √[∑(xᵢ−x̄)² / 4] = 7.44.</details>

**DRILL-MATH-0061** `[Determinants · Easy]` — For A = [[6, 6], [2, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0278</strong> — det(A) = 6(8) − 6(2) = 36 ⇒ det(A⁻¹) = 1/36 = 0.0278.</details>

**DRILL-MATH-0062** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 3.1% and δB/B = 2.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.39</strong> — δZ/Z = √[(1×3.1)² + (3×2.6)²] = √[9.61 + 60.84] = 8.39%.</details>

**DRILL-MATH-0063** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 71 s (least count 1.0 s). If g has error 4.93%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.75</strong> — l = gT²/(4π²), %T = %t = (1.0/71)×100 = 1.41%. %l = 4.93 + 2×1.41 = 7.75%.</details>

**DRILL-MATH-0064** `[Matrices & Eigenvalues · Easy]` — Let A = [[4, 5], [0, 6]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>64</strong> — Tr(A) = 10, det(A) = 24. Tr(A²) = Tr(A)² − 2det(A) = 52. Tr(B) = 2 + 10 + 52 = 64.</details>

**DRILL-MATH-0065** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 33 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>198</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×33 = 198.</details>

**DRILL-MATH-0066** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>301.59</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−2) = 6. Area = π(4²) = 50.27 ⇒ integral = 301.59.</details>

**DRILL-MATH-0067** `[2nd-Order ODEs · Medium]` — Solve y'' + 6y' + 10y = 0 with y(0) = 0, y'(0) = 1. Find y(π/2). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0090</strong> — Roots r = −3 ± 1i ⇒ y(x) = (1/1)e^(−3x)sin(1x). At x = π/2, sin = 1 ⇒ y = 0.0090.</details>

**DRILL-MATH-0068** `[Complex Numbers · Easy]` — For z = 2(cos 45° + i sin 45°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-22.627</strong> — De Moivre: Re(z^5) = 2^5 cos(225°) = 32 × -0.7071 = -22.627.</details>

**DRILL-MATH-0069** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 19, 29, 33, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.21</strong> — Mean x̄ = 26.80. s = √[∑(xᵢ−x̄)² / 4] = 10.21.</details>

**DRILL-MATH-0070** `[Determinants · Easy]` — For A = [[3, 1], [4, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.0000</strong> — det(A) = 3(1) − 1(4) = -1 ⇒ det(A⁻¹) = 1/-1 = -1.0000.</details>

**DRILL-MATH-0071** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 2.3% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.81</strong> — δZ/Z = √[(2×2.3)² + (1×1.4)²] = √[21.16 + 1.96] = 4.81%.</details>

**DRILL-MATH-0072** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 172 s (least count 0.2 s). If g has error 2.31%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.54</strong> — l = gT²/(4π²), %T = %t = (0.2/172)×100 = 0.12%. %l = 2.31 + 2×0.12 = 2.54%.</details>

**DRILL-MATH-0073** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, -4], [2, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>18</strong> — Tr(A) = 3, det(A) = -2. Tr(A²) = Tr(A)² − 2det(A) = 13. Tr(B) = 2 + 3 + 13 = 18.</details>

**DRILL-MATH-0074** `[Divergence Theorem · Easy]` — For F = 12(xî + yĵ + zk̂) and any closed surface enclosing volume V = 36 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1296</strong> — ∇·F = 3×12 = 36. By Gauss Divergence theorem, flux = ∭(36)dV = 36×36 = 1296.</details>

**DRILL-MATH-0075** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>175.93</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−5) = 14. Area = π(2²) = 12.57 ⇒ integral = 175.93.</details>

**DRILL-MATH-0076** `[Complex Numbers · Easy]` — For z = 4(cos 45° + i sin 45°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-724.077</strong> — De Moivre: Re(z^5) = 4^5 cos(225°) = 1024 × -0.7071 = -724.077.</details>

**DRILL-MATH-0077** `[Error Analysis (Stats) · Easy]` — Five lab readings are [19, 20, 28, 30, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.46</strong> — Mean x̄ = 26.80. s = √[∑(xᵢ−x̄)² / 4] = 7.46.</details>

**DRILL-MATH-0078** `[Determinants · Easy]` — For A = [[7, 4], [2, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0244</strong> — det(A) = 7(7) − 4(2) = 41 ⇒ det(A⁻¹) = 1/41 = 0.0244.</details>

**DRILL-MATH-0079** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^1. Independent percentage uncertainties are δA/A = 3.2% and δB/B = 2.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.19</strong> — δZ/Z = √[(1×3.2)² + (1×2.7)²] = √[10.24 + 7.29] = 4.19%.</details>

**DRILL-MATH-0080** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 150 s (least count 0.2 s). If g has error 1.06%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.33</strong> — l = gT²/(4π²), %T = %t = (0.2/150)×100 = 0.13%. %l = 1.06 + 2×0.13 = 1.33%.</details>

**DRILL-MATH-0081** `[Matrices & Eigenvalues · Easy]` — Let A = [[1, -2], [2, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>8</strong> — Tr(A) = -3, det(A) = 0. Tr(A²) = Tr(A)² − 2det(A) = 9. Tr(B) = 2 + -3 + 9 = 8.</details>

**DRILL-MATH-0082** `[Divergence Theorem · Easy]` — For F = 11(xî + yĵ + zk̂) and any closed surface enclosing volume V = 11 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>363</strong> — ∇·F = 3×11 = 33. By Gauss Divergence theorem, flux = ∭(33)dV = 33×11 = 363.</details>

**DRILL-MATH-0083** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>628.32</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−2) = 8. Area = π(5²) = 78.54 ⇒ integral = 628.32.</details>

**DRILL-MATH-0084** `[Complex Numbers · Easy]` — For z = 4(cos 150° + i sin 150°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-128.000</strong> — De Moivre: Re(z^4) = 4^4 cos(600°) = 256 × -0.5000 = -128.000.</details>

**DRILL-MATH-0085** `[Error Analysis (Stats) · Easy]` — Five lab readings are [16, 33, 33, 38, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.26</strong> — Mean x̄ = 31.80. s = √[∑(xᵢ−x̄)² / 4] = 9.26.</details>

**DRILL-MATH-0086** `[Determinants · Easy]` — For A = [[5, 2], [1, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0556</strong> — det(A) = 5(4) − 2(1) = 18 ⇒ det(A⁻¹) = 1/18 = 0.0556.</details>

**DRILL-MATH-0087** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 3.2% and δB/B = 3.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.29</strong> — δZ/Z = √[(3×3.2)² + (1×3.7)²] = √[92.16 + 13.69] = 10.29%.</details>

**DRILL-MATH-0088** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 81 s (least count 0.1 s). If g has error 1.0%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.25</strong> — l = gT²/(4π²), %T = %t = (0.1/81)×100 = 0.12%. %l = 1.0 + 2×0.12 = 1.25%.</details>

**DRILL-MATH-0089** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 1], [1, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>66</strong> — Tr(A) = 1, det(A) = -31. Tr(A²) = Tr(A)² − 2det(A) = 63. Tr(B) = 2 + 1 + 63 = 66.</details>

**DRILL-MATH-0090** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 29 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>174</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×29 = 174.</details>

**DRILL-MATH-0091** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1256.64</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−7) = 16. Area = π(5²) = 78.54 ⇒ integral = 1256.64.</details>

**DRILL-MATH-0092** `[2nd-Order ODEs · Medium]` — Solve y'' + 2y' + 17y = 0 with y(0) = 0, y'(0) = 1. Find y(π/8). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1688</strong> — Roots r = −1 ± 4i ⇒ y(x) = (1/4)e^(−1x)sin(4x). At x = π/8, sin = 1 ⇒ y = 0.1688.</details>

**DRILL-MATH-0093** `[Complex Numbers · Easy]` — For z = 3(cos 120° + i sin 120°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>27.000</strong> — De Moivre: Re(z^3) = 3^3 cos(360°) = 27 × 1.0000 = 27.000.</details>

**DRILL-MATH-0094** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 24, 24, 28, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.29</strong> — Mean x̄ = 25.40. s = √[∑(xᵢ−x̄)² / 4] = 8.29.</details>

**DRILL-MATH-0095** `[Determinants · Easy]` — For A = [[6, 5], [0, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0417</strong> — det(A) = 6(4) − 5(0) = 24 ⇒ det(A⁻¹) = 1/24 = 0.0417.</details>

**DRILL-MATH-0096** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 2.8% and δB/B = 1.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.82</strong> — δZ/Z = √[(2×2.8)² + (1×1.6)²] = √[31.36 + 2.56] = 5.82%.</details>

**DRILL-MATH-0097** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 155 s (least count 0.1 s). If g has error 3.93%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.06</strong> — l = gT²/(4π²), %T = %t = (0.1/155)×100 = 0.06%. %l = 3.93 + 2×0.06 = 4.06%.</details>

**DRILL-MATH-0098** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, -2], [-4, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>32</strong> — Tr(A) = 1, det(A) = -14. Tr(A²) = Tr(A)² − 2det(A) = 29. Tr(B) = 2 + 1 + 29 = 32.</details>

**DRILL-MATH-0099** `[Divergence Theorem · Easy]` — For F = 1(xî + yĵ + zk̂) and any closed surface enclosing volume V = 36 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>108</strong> — ∇·F = 3×1 = 3. By Gauss Divergence theorem, flux = ∭(3)dV = 3×36 = 108.</details>

**DRILL-MATH-0100** `[2nd-Order ODEs · Medium]` — Solve y'' + 6y' + 18y = 0 with y(0) = 0, y'(0) = 1. Find y(π/6). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0693</strong> — Roots r = −3 ± 3i ⇒ y(x) = (1/3)e^(−3x)sin(3x). At x = π/6, sin = 1 ⇒ y = 0.0693.</details>

**DRILL-MATH-0101** `[Complex Numbers · Easy]` — For z = 1(cos 30° + i sin 30°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.500</strong> — De Moivre: Re(z^2) = 1^2 cos(60°) = 1 × 0.5000 = 0.500.</details>

**DRILL-MATH-0102** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 22, 22, 29, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.29</strong> — Mean x̄ = 24.40. s = √[∑(xᵢ−x̄)² / 4] = 9.29.</details>

**DRILL-MATH-0103** `[Determinants · Easy]` — For A = [[8, 6], [4, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0625</strong> — det(A) = 8(5) − 6(4) = 16 ⇒ det(A⁻¹) = 1/16 = 0.0625.</details>

**DRILL-MATH-0104** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 1.0% and δB/B = 3.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.48</strong> — δZ/Z = √[(1×1.0)² + (2×3.2)²] = √[1.00 + 40.96] = 6.48%.</details>

**DRILL-MATH-0105** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 95 s (least count 0.5 s). If g has error 4.57%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.62</strong> — l = gT²/(4π²), %T = %t = (0.5/95)×100 = 0.53%. %l = 4.57 + 2×0.53 = 5.62%.</details>

**DRILL-MATH-0106** `[Matrices & Eigenvalues · Easy]` — Let A = [[-1, -3], [3, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-10</strong> — Tr(A) = 1, det(A) = 7. Tr(A²) = Tr(A)² − 2det(A) = -13. Tr(B) = 2 + 1 + -13 = -10.</details>

**DRILL-MATH-0107** `[Divergence Theorem · Easy]` — For F = 10(xî + yĵ + zk̂) and any closed surface enclosing volume V = 36 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1080</strong> — ∇·F = 3×10 = 30. By Gauss Divergence theorem, flux = ∭(30)dV = 30×36 = 1080.</details>

**DRILL-MATH-0108** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>141.37</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−1) = 5. Area = π(3²) = 28.27 ⇒ integral = 141.37.</details>

**DRILL-MATH-0109** `[Complex Numbers · Easy]` — For z = 3(cos 90° + i sin 90°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^5) = 3^5 cos(450°) = 243 × 0.0000 = 0.000.</details>

**DRILL-MATH-0110** `[Error Analysis (Stats) · Easy]` — Five lab readings are [20, 28, 30, 35, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.23</strong> — Mean x̄ = 30.40. s = √[∑(xᵢ−x̄)² / 4] = 7.23.</details>

**DRILL-MATH-0111** `[Determinants · Easy]` — For A = [[6, 3], [6, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1667</strong> — det(A) = 6(4) − 3(6) = 6 ⇒ det(A⁻¹) = 1/6 = 0.1667.</details>

**DRILL-MATH-0112** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^1. Independent percentage uncertainties are δA/A = 2.9% and δB/B = 1.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.14</strong> — δZ/Z = √[(1×2.9)² + (1×1.2)²] = √[8.41 + 1.44] = 3.14%.</details>

**DRILL-MATH-0113** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 142 s (least count 0.2 s). If g has error 4.26%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.54</strong> — l = gT²/(4π²), %T = %t = (0.2/142)×100 = 0.14%. %l = 4.26 + 2×0.14 = 4.54%.</details>

**DRILL-MATH-0114** `[Matrices & Eigenvalues · Easy]` — Let A = [[1, 2], [-3, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>12</strong> — Tr(A) = -4, det(A) = 1. Tr(A²) = Tr(A)² − 2det(A) = 14. Tr(B) = 2 + -4 + 14 = 12.</details>

**DRILL-MATH-0115** `[Divergence Theorem · Easy]` — For F = 4(xî + yĵ + zk̂) and any closed surface enclosing volume V = 32 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>384</strong> — ∇·F = 3×4 = 12. By Gauss Divergence theorem, flux = ∭(12)dV = 12×32 = 384.</details>

**DRILL-MATH-0116** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>47.12</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−7) = 15. Area = π(1²) = 3.14 ⇒ integral = 47.12.</details>

**DRILL-MATH-0117** `[Complex Numbers · Easy]` — For z = 1(cos 30° + i sin 30°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.866</strong> — De Moivre: Re(z^5) = 1^5 cos(150°) = 1 × -0.8660 = -0.866.</details>

**DRILL-MATH-0118** `[Error Analysis (Stats) · Easy]` — Five lab readings are [24, 27, 32, 32, 32]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.71</strong> — Mean x̄ = 29.40. s = √[∑(xᵢ−x̄)² / 4] = 3.71.</details>

**DRILL-MATH-0119** `[Determinants · Easy]` — For A = [[7, 3], [6, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0909</strong> — det(A) = 7(1) − 3(6) = -11 ⇒ det(A⁻¹) = 1/-11 = -0.0909.</details>

**DRILL-MATH-0120** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 3.9% and δB/B = 0.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.86</strong> — δZ/Z = √[(2×3.9)² + (2×0.5)²] = √[60.84 + 1.00] = 7.86%.</details>

**DRILL-MATH-0121** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 115 s (least count 0.2 s). If g has error 3.02%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.37</strong> — l = gT²/(4π²), %T = %t = (0.2/115)×100 = 0.17%. %l = 3.02 + 2×0.17 = 3.37%.</details>

**DRILL-MATH-0122** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, 4], [5, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>54</strong> — Tr(A) = -1, det(A) = -26. Tr(A²) = Tr(A)² − 2det(A) = 53. Tr(B) = 2 + -1 + 53 = 54.</details>

**DRILL-MATH-0123** `[Divergence Theorem · Easy]` — For F = 15(xî + yĵ + zk̂) and any closed surface enclosing volume V = 22 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>990</strong> — ∇·F = 3×15 = 45. By Gauss Divergence theorem, flux = ∭(45)dV = 45×22 = 990.</details>

**DRILL-MATH-0124** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.56</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−8) = 11. Area = π(1²) = 3.14 ⇒ integral = 34.56.</details>

**DRILL-MATH-0125** `[Complex Numbers · Easy]` — For z = 3(cos 45° + i sin 45°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-19.092</strong> — De Moivre: Re(z^3) = 3^3 cos(135°) = 27 × -0.7071 = -19.092.</details>

**DRILL-MATH-0126** `[Error Analysis (Stats) · Easy]` — Five lab readings are [19, 24, 25, 27, 33]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.08</strong> — Mean x̄ = 25.60. s = √[∑(xᵢ−x̄)² / 4] = 5.08.</details>

**DRILL-MATH-0127** `[Determinants · Easy]` — For A = [[5, 0], [4, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0667</strong> — det(A) = 5(3) − 0(4) = 15 ⇒ det(A⁻¹) = 1/15 = 0.0667.</details>

**DRILL-MATH-0128** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 2.7% and δB/B = 2.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.84</strong> — δZ/Z = √[(3×2.7)² + (3×2.4)²] = √[65.61 + 51.84] = 10.84%.</details>

**DRILL-MATH-0129** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 55 s (least count 0.2 s). If g has error 2.99%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.72</strong> — l = gT²/(4π²), %T = %t = (0.2/55)×100 = 0.36%. %l = 2.99 + 2×0.36 = 3.72%.</details>

**DRILL-MATH-0130** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, 3], [5, 4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>54</strong> — Tr(A) = 2, det(A) = -23. Tr(A²) = Tr(A)² − 2det(A) = 50. Tr(B) = 2 + 2 + 50 = 54.</details>

**DRILL-MATH-0131** `[Divergence Theorem · Easy]` — For F = 9(xî + yĵ + zk̂) and any closed surface enclosing volume V = 21 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>567</strong> — ∇·F = 3×9 = 27. By Gauss Divergence theorem, flux = ∭(27)dV = 27×21 = 567.</details>

**DRILL-MATH-0132** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>113.10</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−2) = 4. Area = π(3²) = 28.27 ⇒ integral = 113.10.</details>

**DRILL-MATH-0133** `[Complex Numbers · Easy]` — For z = 2(cos 120° + i sin 120°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-16.000</strong> — De Moivre: Re(z^5) = 2^5 cos(600°) = 32 × -0.5000 = -16.000.</details>

**DRILL-MATH-0134** `[Error Analysis (Stats) · Easy]` — Five lab readings are [21, 29, 29, 32, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.81</strong> — Mean x̄ = 29.60. s = √[∑(xᵢ−x̄)² / 4] = 5.81.</details>

**DRILL-MATH-0135** `[Determinants · Easy]` — For A = [[2, 1], [1, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1429</strong> — det(A) = 2(4) − 1(1) = 7 ⇒ det(A⁻¹) = 1/7 = 0.1429.</details>

**DRILL-MATH-0136** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 1.1% and δB/B = 3.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.13</strong> — δZ/Z = √[(2×1.1)² + (1×3.5)²] = √[4.84 + 12.25] = 4.13%.</details>

**DRILL-MATH-0137** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 175 s (least count 0.2 s). If g has error 4.12%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.35</strong> — l = gT²/(4π²), %T = %t = (0.2/175)×100 = 0.11%. %l = 4.12 + 2×0.11 = 4.35%.</details>

**DRILL-MATH-0138** `[Matrices & Eigenvalues · Easy]` — Let A = [[0, -2], [-3, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>44</strong> — Tr(A) = 5, det(A) = -6. Tr(A²) = Tr(A)² − 2det(A) = 37. Tr(B) = 2 + 5 + 37 = 44.</details>

**DRILL-MATH-0139** `[Divergence Theorem · Easy]` — For F = 14(xî + yĵ + zk̂) and any closed surface enclosing volume V = 34 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1428</strong> — ∇·F = 3×14 = 42. By Gauss Divergence theorem, flux = ∭(42)dV = 42×34 = 1428.</details>

**DRILL-MATH-0140** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>50.27</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−1) = 4. Area = π(2²) = 12.57 ⇒ integral = 50.27.</details>

**DRILL-MATH-0141** `[Complex Numbers · Easy]` — For z = 1(cos 150° + i sin 150°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.866</strong> — De Moivre: Re(z^5) = 1^5 cos(750°) = 1 × 0.8660 = 0.866.</details>

**DRILL-MATH-0142** `[Error Analysis (Stats) · Easy]` — Five lab readings are [18, 21, 34, 35, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.04</strong> — Mean x̄ = 29.20. s = √[∑(xᵢ−x̄)² / 4] = 9.04.</details>

**DRILL-MATH-0143** `[Determinants · Easy]` — For A = [[8, 0], [5, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0312</strong> — det(A) = 8(4) − 0(5) = 32 ⇒ det(A⁻¹) = 1/32 = 0.0312.</details>

**DRILL-MATH-0144** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 3.6% and δB/B = 3.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.37</strong> — δZ/Z = √[(2×3.6)² + (2×3.0)²] = √[51.84 + 36.00] = 9.37%.</details>

**DRILL-MATH-0145** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 66 s (least count 0.2 s). If g has error 1.13%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.74</strong> — l = gT²/(4π²), %T = %t = (0.2/66)×100 = 0.30%. %l = 1.13 + 2×0.30 = 1.74%.</details>

**DRILL-MATH-0146** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, -1], [-1, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>30</strong> — Tr(A) = -8, det(A) = 14. Tr(A²) = Tr(A)² − 2det(A) = 36. Tr(B) = 2 + -8 + 36 = 30.</details>

**DRILL-MATH-0147** `[Divergence Theorem · Easy]` — For F = 14(xî + yĵ + zk̂) and any closed surface enclosing volume V = 4 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>168</strong> — ∇·F = 3×14 = 42. By Gauss Divergence theorem, flux = ∭(42)dV = 42×4 = 168.</details>

**DRILL-MATH-0148** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>452.39</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−7) = 16. Area = π(3²) = 28.27 ⇒ integral = 452.39.</details>

**DRILL-MATH-0149** `[2nd-Order ODEs · Medium]` — Solve y'' + 4y' + 8y = 0 with y(0) = 0, y'(0) = 1. Find y(π/4). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1039</strong> — Roots r = −2 ± 2i ⇒ y(x) = (1/2)e^(−2x)sin(2x). At x = π/4, sin = 1 ⇒ y = 0.1039.</details>

**DRILL-MATH-0150** `[Complex Numbers · Easy]` — For z = 2(cos 45° + i sin 45°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^2) = 2^2 cos(90°) = 4 × 0.0000 = 0.000.</details>

**DRILL-MATH-0151** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 12, 18, 22, 30]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.80</strong> — Mean x̄ = 18.60. s = √[∑(xᵢ−x̄)² / 4] = 7.80.</details>

**DRILL-MATH-0152** `[Determinants · Easy]` — For A = [[3, 1], [3, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0556</strong> — det(A) = 3(7) − 1(3) = 18 ⇒ det(A⁻¹) = 1/18 = 0.0556.</details>

**DRILL-MATH-0153** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 1.3% and δB/B = 3.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.17</strong> — δZ/Z = √[(3×1.3)² + (1×3.4)²] = √[15.21 + 11.56] = 5.17%.</details>

**DRILL-MATH-0154** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 63 s (least count 1.0 s). If g has error 2.76%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.93</strong> — l = gT²/(4π²), %T = %t = (1.0/63)×100 = 1.59%. %l = 2.76 + 2×1.59 = 5.93%.</details>

**DRILL-MATH-0155** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, -2], [-1, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>30</strong> — Tr(A) = -1, det(A) = -14. Tr(A²) = Tr(A)² − 2det(A) = 29. Tr(B) = 2 + -1 + 29 = 30.</details>

**DRILL-MATH-0156** `[Divergence Theorem · Easy]` — For F = 8(xî + yĵ + zk̂) and any closed surface enclosing volume V = 5 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>120</strong> — ∇·F = 3×8 = 24. By Gauss Divergence theorem, flux = ∭(24)dV = 24×5 = 120.</details>

**DRILL-MATH-0157** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (1x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>201.06</strong> — ∂Q/∂x − ∂P/∂y = 1 − (−3) = 4. Area = π(4²) = 50.27 ⇒ integral = 201.06.</details>

**DRILL-MATH-0158** `[Complex Numbers · Easy]` — For z = 4(cos 120° + i sin 120°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.000</strong> — De Moivre: Re(z^2) = 4^2 cos(240°) = 16 × -0.5000 = -8.000.</details>

**DRILL-MATH-0159** `[Error Analysis (Stats) · Easy]` — Five lab readings are [16, 17, 18, 23, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.98</strong> — Mean x̄ = 22.80. s = √[∑(xᵢ−x̄)² / 4] = 9.98.</details>

**DRILL-MATH-0160** `[Determinants · Easy]` — For A = [[2, 1], [5, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1429</strong> — det(A) = 2(6) − 1(5) = 7 ⇒ det(A⁻¹) = 1/7 = 0.1429.</details>

**DRILL-MATH-0161** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 3.4% and δB/B = 2.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.69</strong> — δZ/Z = √[(1×3.4)² + (3×2.3)²] = √[11.56 + 47.61] = 7.69%.</details>

**DRILL-MATH-0162** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 125 s (least count 0.1 s). If g has error 2.43%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.59</strong> — l = gT²/(4π²), %T = %t = (0.1/125)×100 = 0.08%. %l = 2.43 + 2×0.08 = 2.59%.</details>

**DRILL-MATH-0163** `[Matrices & Eigenvalues · Easy]` — Let A = [[-1, 1], [4, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>12</strong> — Tr(A) = 0, det(A) = -5. Tr(A²) = Tr(A)² − 2det(A) = 10. Tr(B) = 2 + 0 + 10 = 12.</details>

**DRILL-MATH-0164** `[Divergence Theorem · Easy]` — For F = 10(xî + yĵ + zk̂) and any closed surface enclosing volume V = 13 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>390</strong> — ∇·F = 3×10 = 30. By Gauss Divergence theorem, flux = ∭(30)dV = 30×13 = 390.</details>

**DRILL-MATH-0165** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>502.65</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−5) = 10. Area = π(4²) = 50.27 ⇒ integral = 502.65.</details>

**DRILL-MATH-0166** `[Complex Numbers · Easy]` — For z = 4(cos 120° + i sin 120°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-512.000</strong> — De Moivre: Re(z^5) = 4^5 cos(600°) = 1024 × -0.5000 = -512.000.</details>

**DRILL-MATH-0167** `[Error Analysis (Stats) · Easy]` — Five lab readings are [20, 25, 31, 37, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.99</strong> — Mean x̄ = 30.40. s = √[∑(xᵢ−x̄)² / 4] = 7.99.</details>

**DRILL-MATH-0168** `[Determinants · Easy]` — For A = [[4, 0], [0, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0417</strong> — det(A) = 4(6) − 0(0) = 24 ⇒ det(A⁻¹) = 1/24 = 0.0417.</details>

**DRILL-MATH-0169** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 2.0% and δB/B = 1.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.50</strong> — δZ/Z = √[(3×2.0)² + (3×1.5)²] = √[36.00 + 20.25] = 7.50%.</details>

**DRILL-MATH-0170** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 71 s (least count 0.2 s). If g has error 3.36%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.92</strong> — l = gT²/(4π²), %T = %t = (0.2/71)×100 = 0.28%. %l = 3.36 + 2×0.28 = 3.92%.</details>

**DRILL-MATH-0171** `[Matrices & Eigenvalues · Easy]` — Let A = [[4, 3], [-2, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>10</strong> — Tr(A) = 4, det(A) = 6. Tr(A²) = Tr(A)² − 2det(A) = 4. Tr(B) = 2 + 4 + 4 = 10.</details>

**DRILL-MATH-0172** `[Divergence Theorem · Easy]` — For F = 1(xî + yĵ + zk̂) and any closed surface enclosing volume V = 28 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>84</strong> — ∇·F = 3×1 = 3. By Gauss Divergence theorem, flux = ∭(3)dV = 3×28 = 84.</details>

**DRILL-MATH-0173** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>339.29</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−4) = 12. Area = π(3²) = 28.27 ⇒ integral = 339.29.</details>

**DRILL-MATH-0174** `[Complex Numbers · Easy]` — For z = 4(cos 30° + i sin 30°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-128.000</strong> — De Moivre: Re(z^4) = 4^4 cos(120°) = 256 × -0.5000 = -128.000.</details>

**DRILL-MATH-0175** `[Error Analysis (Stats) · Easy]` — Five lab readings are [25, 28, 28, 33, 34]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.78</strong> — Mean x̄ = 29.60. s = √[∑(xᵢ−x̄)² / 4] = 3.78.</details>

**DRILL-MATH-0176** `[Determinants · Easy]` — For A = [[4, 3], [0, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0357</strong> — det(A) = 4(7) − 3(0) = 28 ⇒ det(A⁻¹) = 1/28 = 0.0357.</details>

**DRILL-MATH-0177** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 1.5% and δB/B = 3.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.72</strong> — δZ/Z = √[(1×1.5)² + (3×3.2)²] = √[2.25 + 92.16] = 9.72%.</details>

**DRILL-MATH-0178** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 105 s (least count 0.1 s). If g has error 0.68%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.87</strong> — l = gT²/(4π²), %T = %t = (0.1/105)×100 = 0.10%. %l = 0.68 + 2×0.10 = 0.87%.</details>

**DRILL-MATH-0179** `[Matrices & Eigenvalues · Easy]` — Let A = [[4, -2], [-4, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>50</strong> — Tr(A) = 0, det(A) = -24. Tr(A²) = Tr(A)² − 2det(A) = 48. Tr(B) = 2 + 0 + 48 = 50.</details>

**DRILL-MATH-0180** `[Divergence Theorem · Easy]` — For F = 13(xî + yĵ + zk̂) and any closed surface enclosing volume V = 23 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>897</strong> — ∇·F = 3×13 = 39. By Gauss Divergence theorem, flux = ∭(39)dV = 39×23 = 897.</details>

**DRILL-MATH-0181** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>502.65</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−2) = 10. Area = π(4²) = 50.27 ⇒ integral = 502.65.</details>

**DRILL-MATH-0182** `[Complex Numbers · Easy]` — For z = 2(cos 120° + i sin 120°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.000</strong> — De Moivre: Re(z^4) = 2^4 cos(480°) = 16 × -0.5000 = -8.000.</details>

**DRILL-MATH-0183** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 14, 27, 28, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.01</strong> — Mean x̄ = 23.80. s = √[∑(xᵢ−x̄)² / 4] = 12.01.</details>

**DRILL-MATH-0184** `[Determinants · Easy]` — For A = [[8, 3], [5, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0588</strong> — det(A) = 8(4) − 3(5) = 17 ⇒ det(A⁻¹) = 1/17 = 0.0588.</details>

**DRILL-MATH-0185** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 3.5% and δB/B = 3.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.51</strong> — δZ/Z = √[(3×3.5)² + (2×3.4)²] = √[110.25 + 46.24] = 12.51%.</details>

**DRILL-MATH-0186** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 104 s (least count 0.5 s). If g has error 0.94%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.90</strong> — l = gT²/(4π²), %T = %t = (0.5/104)×100 = 0.48%. %l = 0.94 + 2×0.48 = 1.90%.</details>

**DRILL-MATH-0187** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, -4], [2, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>0</strong> — Tr(A) = -6, det(A) = 16. Tr(A²) = Tr(A)² − 2det(A) = 4. Tr(B) = 2 + -6 + 4 = 0.</details>

**DRILL-MATH-0188** `[Divergence Theorem · Easy]` — For F = 13(xî + yĵ + zk̂) and any closed surface enclosing volume V = 26 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1014</strong> — ∇·F = 3×13 = 39. By Gauss Divergence theorem, flux = ∭(39)dV = 39×26 = 1014.</details>

**DRILL-MATH-0189** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (1x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>87.96</strong> — ∂Q/∂x − ∂P/∂y = 1 − (−6) = 7. Area = π(2²) = 12.57 ⇒ integral = 87.96.</details>

**DRILL-MATH-0190** `[Complex Numbers · Easy]` — For z = 4(cos 45° + i sin 45°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^2) = 4^2 cos(90°) = 16 × 0.0000 = 0.000.</details>

**DRILL-MATH-0191** `[Error Analysis (Stats) · Easy]` — Five lab readings are [17, 17, 24, 26, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.62</strong> — Mean x̄ = 24.40. s = √[∑(xᵢ−x̄)² / 4] = 8.62.</details>

**DRILL-MATH-0192** `[Determinants · Easy]` — For A = [[4, 5], [4, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0833</strong> — det(A) = 4(2) − 5(4) = -12 ⇒ det(A⁻¹) = 1/-12 = -0.0833.</details>

**DRILL-MATH-0193** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 1.5% and δB/B = 3.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.92</strong> — δZ/Z = √[(2×1.5)² + (3×3.5)²] = √[9.00 + 110.25] = 10.92%.</details>

**DRILL-MATH-0194** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 79 s (least count 0.2 s). If g has error 1.3%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.81</strong> — l = gT²/(4π²), %T = %t = (0.2/79)×100 = 0.25%. %l = 1.3 + 2×0.25 = 1.81%.</details>

**DRILL-MATH-0195** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, 2], [-3, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>2</strong> — Tr(A) = -6, det(A) = 15. Tr(A²) = Tr(A)² − 2det(A) = 6. Tr(B) = 2 + -6 + 6 = 2.</details>

**DRILL-MATH-0196** `[Divergence Theorem · Easy]` — For F = 8(xî + yĵ + zk̂) and any closed surface enclosing volume V = 36 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>864</strong> — ∇·F = 3×8 = 24. By Gauss Divergence theorem, flux = ∭(24)dV = 24×36 = 864.</details>

**DRILL-MATH-0197** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>653.45</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−6) = 13. Area = π(4²) = 50.27 ⇒ integral = 653.45.</details>

**DRILL-MATH-0198** `[2nd-Order ODEs · Medium]` — Solve y'' + 8y' + 25y = 0 with y(0) = 0, y'(0) = 1. Find y(π/6). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0410</strong> — Roots r = −4 ± 3i ⇒ y(x) = (1/3)e^(−4x)sin(3x). At x = π/6, sin = 1 ⇒ y = 0.0410.</details>

**DRILL-MATH-0199** `[Complex Numbers · Easy]` — For z = 3(cos 120° + i sin 120°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-121.500</strong> — De Moivre: Re(z^5) = 3^5 cos(600°) = 243 × -0.5000 = -121.500.</details>

**DRILL-MATH-0200** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 33, 37, 38, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.86</strong> — Mean x̄ = 32.00. s = √[∑(xᵢ−x̄)² / 4] = 10.86.</details>

**DRILL-MATH-0201** `[Determinants · Easy]` — For A = [[5, 6], [0, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0667</strong> — det(A) = 5(3) − 6(0) = 15 ⇒ det(A⁻¹) = 1/15 = 0.0667.</details>

**DRILL-MATH-0202** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 0.6% and δB/B = 3.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.89</strong> — δZ/Z = √[(2×0.6)² + (2×3.9)²] = √[1.44 + 60.84] = 7.89%.</details>

**DRILL-MATH-0203** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 150 s (least count 0.2 s). If g has error 4.13%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.40</strong> — l = gT²/(4π²), %T = %t = (0.2/150)×100 = 0.13%. %l = 4.13 + 2×0.13 = 4.40%.</details>

**DRILL-MATH-0204** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, 4], [1, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>52</strong> — Tr(A) = 1, det(A) = -24. Tr(A²) = Tr(A)² − 2det(A) = 49. Tr(B) = 2 + 1 + 49 = 52.</details>

**DRILL-MATH-0205** `[Divergence Theorem · Easy]` — For F = 7(xî + yĵ + zk̂) and any closed surface enclosing volume V = 12 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>252</strong> — ∇·F = 3×7 = 21. By Gauss Divergence theorem, flux = ∭(21)dV = 21×12 = 252.</details>

**DRILL-MATH-0206** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>452.39</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−6) = 9. Area = π(4²) = 50.27 ⇒ integral = 452.39.</details>

**DRILL-MATH-0207** `[2nd-Order ODEs · Medium]` — Solve y'' + 4y' + 5y = 0 with y(0) = 0, y'(0) = 1. Find y(π/2). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0432</strong> — Roots r = −2 ± 1i ⇒ y(x) = (1/1)e^(−2x)sin(1x). At x = π/2, sin = 1 ⇒ y = 0.0432.</details>

**DRILL-MATH-0208** `[Complex Numbers · Easy]` — For z = 1(cos 120° + i sin 120°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.500</strong> — De Moivre: Re(z^2) = 1^2 cos(240°) = 1 × -0.5000 = -0.500.</details>

**DRILL-MATH-0209** `[Error Analysis (Stats) · Easy]` — Five lab readings are [19, 21, 25, 35, 36]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.89</strong> — Mean x̄ = 27.20. s = √[∑(xᵢ−x̄)² / 4] = 7.89.</details>

**DRILL-MATH-0210** `[Determinants · Easy]` — For A = [[5, 1], [0, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2000</strong> — det(A) = 5(1) − 1(0) = 5 ⇒ det(A⁻¹) = 1/5 = 0.2000.</details>

**DRILL-MATH-0211** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 2.3% and δB/B = 3.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.83</strong> — δZ/Z = √[(3×2.3)² + (1×3.7)²] = √[47.61 + 13.69] = 7.83%.</details>

**DRILL-MATH-0212** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 90 s (least count 0.2 s). If g has error 2.33%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.77</strong> — l = gT²/(4π²), %T = %t = (0.2/90)×100 = 0.22%. %l = 2.33 + 2×0.22 = 2.77%.</details>

**DRILL-MATH-0213** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, -2], [0, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>20</strong> — Tr(A) = 0, det(A) = -9. Tr(A²) = Tr(A)² − 2det(A) = 18. Tr(B) = 2 + 0 + 18 = 20.</details>

**DRILL-MATH-0214** `[Divergence Theorem · Easy]` — For F = 11(xî + yĵ + zk̂) and any closed surface enclosing volume V = 5 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>165</strong> — ∇·F = 3×11 = 33. By Gauss Divergence theorem, flux = ∭(33)dV = 33×5 = 165.</details>

**DRILL-MATH-0215** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.56</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−6) = 11. Area = π(1²) = 3.14 ⇒ integral = 34.56.</details>

**DRILL-MATH-0216** `[Complex Numbers · Easy]` — For z = 2(cos 60° + i sin 60°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.000</strong> — De Moivre: Re(z^4) = 2^4 cos(240°) = 16 × -0.5000 = -8.000.</details>

**DRILL-MATH-0217** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 18, 22, 25, 34]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.51</strong> — Mean x̄ = 22.00. s = √[∑(xᵢ−x̄)² / 4] = 8.51.</details>

**DRILL-MATH-0218** `[Determinants · Easy]` — For A = [[3, 5], [6, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0833</strong> — det(A) = 3(6) − 5(6) = -12 ⇒ det(A⁻¹) = 1/-12 = -0.0833.</details>

**DRILL-MATH-0219** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 3.0% and δB/B = 2.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.40</strong> — δZ/Z = √[(3×3.0)² + (1×2.7)²] = √[81.00 + 7.29] = 9.40%.</details>

**DRILL-MATH-0220** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 104 s (least count 0.2 s). If g has error 4.47%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.85</strong> — l = gT²/(4π²), %T = %t = (0.2/104)×100 = 0.19%. %l = 4.47 + 2×0.19 = 4.85%.</details>

**DRILL-MATH-0221** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, 1], [-4, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>34</strong> — Tr(A) = -10, det(A) = 29. Tr(A²) = Tr(A)² − 2det(A) = 42. Tr(B) = 2 + -10 + 42 = 34.</details>

**DRILL-MATH-0222** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 21 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>126</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×21 = 126.</details>

**DRILL-MATH-0223** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>100.53</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−3) = 8. Area = π(2²) = 12.57 ⇒ integral = 100.53.</details>

**DRILL-MATH-0224** `[Complex Numbers · Easy]` — For z = 2(cos 90° + i sin 90°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^5) = 2^5 cos(450°) = 32 × 0.0000 = 0.000.</details>

**DRILL-MATH-0225** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 14, 17, 17, 21]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.13</strong> — Mean x̄ = 16.40. s = √[∑(xᵢ−x̄)² / 4] = 3.13.</details>

**DRILL-MATH-0226** `[Determinants · Easy]` — For A = [[8, 3], [5, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0400</strong> — det(A) = 8(5) − 3(5) = 25 ⇒ det(A⁻¹) = 1/25 = 0.0400.</details>

**DRILL-MATH-0227** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 2.5% and δB/B = 1.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.63</strong> — δZ/Z = √[(1×2.5)² + (3×1.3)²] = √[6.25 + 15.21] = 4.63%.</details>

**DRILL-MATH-0228** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 68 s (least count 1.0 s). If g has error 4.24%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.18</strong> — l = gT²/(4π²), %T = %t = (1.0/68)×100 = 1.47%. %l = 4.24 + 2×1.47 = 7.18%.</details>

**DRILL-MATH-0229** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, 1], [-1, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>4</strong> — Tr(A) = -1, det(A) = -1. Tr(A²) = Tr(A)² − 2det(A) = 3. Tr(B) = 2 + -1 + 3 = 4.</details>

**DRILL-MATH-0230** `[Divergence Theorem · Easy]` — For F = 14(xî + yĵ + zk̂) and any closed surface enclosing volume V = 39 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1638</strong> — ∇·F = 3×14 = 42. By Gauss Divergence theorem, flux = ∭(42)dV = 42×39 = 1638.</details>

**DRILL-MATH-0231** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>628.32</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−5) = 8. Area = π(5²) = 78.54 ⇒ integral = 628.32.</details>

**DRILL-MATH-0232** `[Complex Numbers · Easy]` — For z = 4(cos 90° + i sin 90°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.000</strong> — De Moivre: Re(z^3) = 4^3 cos(270°) = 64 × -0.0000 = -0.000.</details>

**DRILL-MATH-0233** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 17, 26, 31, 35]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.90</strong> — Mean x̄ = 24.00. s = √[∑(xᵢ−x̄)² / 4] = 9.90.</details>

**DRILL-MATH-0234** `[Determinants · Easy]` — For A = [[1, 5], [5, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0500</strong> — det(A) = 1(5) − 5(5) = -20 ⇒ det(A⁻¹) = 1/-20 = -0.0500.</details>

**DRILL-MATH-0235** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 0.7% and δB/B = 2.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.42</strong> — δZ/Z = √[(3×0.7)² + (2×2.5)²] = √[4.41 + 25.00] = 5.42%.</details>

**DRILL-MATH-0236** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 45 s (least count 0.2 s). If g has error 4.25%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.14</strong> — l = gT²/(4π²), %T = %t = (0.2/45)×100 = 0.44%. %l = 4.25 + 2×0.44 = 5.14%.</details>

**DRILL-MATH-0237** `[Matrices & Eigenvalues · Easy]` — Let A = [[-1, 2], [-1, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-2</strong> — Tr(A) = -1, det(A) = 2. Tr(A²) = Tr(A)² − 2det(A) = -3. Tr(B) = 2 + -1 + -3 = -2.</details>

**DRILL-MATH-0238** `[Divergence Theorem · Easy]` — For F = 5(xî + yĵ + zk̂) and any closed surface enclosing volume V = 8 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>120</strong> — ∇·F = 3×5 = 15. By Gauss Divergence theorem, flux = ∭(15)dV = 15×8 = 120.</details>

**DRILL-MATH-0239** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>785.40</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−3) = 10. Area = π(5²) = 78.54 ⇒ integral = 785.40.</details>

**DRILL-MATH-0240** `[2nd-Order ODEs · Medium]` — Solve y'' + 6y' + 13y = 0 with y(0) = 0, y'(0) = 1. Find y(π/4). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0474</strong> — Roots r = −3 ± 2i ⇒ y(x) = (1/2)e^(−3x)sin(2x). At x = π/4, sin = 1 ⇒ y = 0.0474.</details>

**DRILL-MATH-0241** `[Complex Numbers · Easy]` — For z = 4(cos 30° + i sin 30°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^3) = 4^3 cos(90°) = 64 × 0.0000 = 0.000.</details>

**DRILL-MATH-0242** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 17, 17, 26, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.43</strong> — Mean x̄ = 22.40. s = √[∑(xᵢ−x̄)² / 4] = 10.43.</details>

**DRILL-MATH-0243** `[Determinants · Easy]` — For A = [[3, 0], [4, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0417</strong> — det(A) = 3(8) − 0(4) = 24 ⇒ det(A⁻¹) = 1/24 = 0.0417.</details>

**DRILL-MATH-0244** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 3.2% and δB/B = 3.1%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.09</strong> — δZ/Z = √[(3×3.2)² + (1×3.1)²] = √[92.16 + 9.61] = 10.09%.</details>

**DRILL-MATH-0245** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 65 s (least count 1.0 s). If g has error 2.69%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.77</strong> — l = gT²/(4π²), %T = %t = (1.0/65)×100 = 1.54%. %l = 2.69 + 2×1.54 = 5.77%.</details>

**DRILL-MATH-0246** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 4], [2, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>72</strong> — Tr(A) = 2, det(A) = -32. Tr(A²) = Tr(A)² − 2det(A) = 68. Tr(B) = 2 + 2 + 68 = 72.</details>

**DRILL-MATH-0247** `[Divergence Theorem · Easy]` — For F = 7(xî + yĵ + zk̂) and any closed surface enclosing volume V = 34 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>714</strong> — ∇·F = 3×7 = 21. By Gauss Divergence theorem, flux = ∭(21)dV = 21×34 = 714.</details>

**DRILL-MATH-0248** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>452.39</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−3) = 9. Area = π(4²) = 50.27 ⇒ integral = 452.39.</details>

**DRILL-MATH-0249** `[Complex Numbers · Easy]` — For z = 4(cos 30° + i sin 30°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-886.810</strong> — De Moivre: Re(z^5) = 4^5 cos(150°) = 1024 × -0.8660 = -886.810.</details>

**DRILL-MATH-0250** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 17, 18, 27, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.40</strong> — Mean x̄ = 22.60. s = √[∑(xᵢ−x̄)² / 4] = 9.40.</details>

**DRILL-MATH-0251** `[Determinants · Easy]` — For A = [[7, 4], [1, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1000</strong> — det(A) = 7(2) − 4(1) = 10 ⇒ det(A⁻¹) = 1/10 = 0.1000.</details>

**DRILL-MATH-0252** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 2.1% and δB/B = 1.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.24</strong> — δZ/Z = √[(1×2.1)² + (3×1.6)²] = √[4.41 + 23.04] = 5.24%.</details>

**DRILL-MATH-0253** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 138 s (least count 0.2 s). If g has error 4.33%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.62</strong> — l = gT²/(4π²), %T = %t = (0.2/138)×100 = 0.14%. %l = 4.33 + 2×0.14 = 4.62%.</details>

**DRILL-MATH-0254** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, -3], [5, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>8</strong> — Tr(A) = 7, det(A) = 25. Tr(A²) = Tr(A)² − 2det(A) = -1. Tr(B) = 2 + 7 + -1 = 8.</details>

**DRILL-MATH-0255** `[Divergence Theorem · Easy]` — For F = 12(xî + yĵ + zk̂) and any closed surface enclosing volume V = 21 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>756</strong> — ∇·F = 3×12 = 36. By Gauss Divergence theorem, flux = ∭(36)dV = 36×21 = 756.</details>

**DRILL-MATH-0256** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>169.65</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−3) = 6. Area = π(3²) = 28.27 ⇒ integral = 169.65.</details>

**DRILL-MATH-0257** `[Complex Numbers · Easy]` — For z = 3(cos 30° + i sin 30°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-210.444</strong> — De Moivre: Re(z^5) = 3^5 cos(150°) = 243 × -0.8660 = -210.444.</details>

**DRILL-MATH-0258** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 13, 35, 37, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.57</strong> — Mean x̄ = 26.80. s = √[∑(xᵢ−x̄)² / 4] = 13.57.</details>

**DRILL-MATH-0259** `[Determinants · Easy]` — For A = [[1, 3], [1, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.0000</strong> — det(A) = 1(4) − 3(1) = 1 ⇒ det(A⁻¹) = 1/1 = 1.0000.</details>

**DRILL-MATH-0260** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 0.9% and δB/B = 1.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.50</strong> — δZ/Z = √[(3×0.9)² + (2×1.8)²] = √[7.29 + 12.96] = 4.50%.</details>

**DRILL-MATH-0261** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 90 s (least count 0.1 s). If g has error 3.46%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.68</strong> — l = gT²/(4π²), %T = %t = (0.1/90)×100 = 0.11%. %l = 3.46 + 2×0.11 = 3.68%.</details>

**DRILL-MATH-0262** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, 1], [-3, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>10</strong> — Tr(A) = 1, det(A) = -3. Tr(A²) = Tr(A)² − 2det(A) = 7. Tr(B) = 2 + 1 + 7 = 10.</details>

**DRILL-MATH-0263** `[Divergence Theorem · Easy]` — For F = 15(xî + yĵ + zk̂) and any closed surface enclosing volume V = 11 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>495</strong> — ∇·F = 3×15 = 45. By Gauss Divergence theorem, flux = ∭(45)dV = 45×11 = 495.</details>

**DRILL-MATH-0264** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>395.84</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−7) = 14. Area = π(3²) = 28.27 ⇒ integral = 395.84.</details>

**DRILL-MATH-0265** `[Complex Numbers · Easy]` — For z = 4(cos 60° + i sin 60°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-128.000</strong> — De Moivre: Re(z^4) = 4^4 cos(240°) = 256 × -0.5000 = -128.000.</details>

**DRILL-MATH-0266** `[Error Analysis (Stats) · Easy]` — Five lab readings are [16, 19, 33, 36, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.66</strong> — Mean x̄ = 28.80. s = √[∑(xᵢ−x̄)² / 4] = 10.66.</details>

**DRILL-MATH-0267** `[Determinants · Easy]` — For A = [[4, 2], [2, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0500</strong> — det(A) = 4(6) − 2(2) = 20 ⇒ det(A⁻¹) = 1/20 = 0.0500.</details>

**DRILL-MATH-0268** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 1.6% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.28</strong> — δZ/Z = √[(2×1.6)² + (3×1.4)²] = √[10.24 + 17.64] = 5.28%.</details>

**DRILL-MATH-0269** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 63 s (least count 0.1 s). If g has error 1.28%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.60</strong> — l = gT²/(4π²), %T = %t = (0.1/63)×100 = 0.16%. %l = 1.28 + 2×0.16 = 1.60%.</details>

**DRILL-MATH-0270** `[Matrices & Eigenvalues · Easy]` — Let A = [[4, -1], [-1, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>24</strong> — Tr(A) = 4, det(A) = -1. Tr(A²) = Tr(A)² − 2det(A) = 18. Tr(B) = 2 + 4 + 18 = 24.</details>

**DRILL-MATH-0271** `[Divergence Theorem · Easy]` — For F = 3(xî + yĵ + zk̂) and any closed surface enclosing volume V = 7 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>63</strong> — ∇·F = 3×3 = 9. By Gauss Divergence theorem, flux = ∭(9)dV = 9×7 = 63.</details>

**DRILL-MATH-0272** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>706.86</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−3) = 9. Area = π(5²) = 78.54 ⇒ integral = 706.86.</details>

**DRILL-MATH-0273** `[Complex Numbers · Easy]` — For z = 1(cos 90° + i sin 90°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.000</strong> — De Moivre: Re(z^3) = 1^3 cos(270°) = 1 × -0.0000 = -0.000.</details>

**DRILL-MATH-0274** `[Error Analysis (Stats) · Easy]` — Five lab readings are [20, 24, 26, 28, 32]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.47</strong> — Mean x̄ = 26.00. s = √[∑(xᵢ−x̄)² / 4] = 4.47.</details>

**DRILL-MATH-0275** `[Determinants · Easy]` — For A = [[8, 2], [5, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.5000</strong> — det(A) = 8(1) − 2(5) = -2 ⇒ det(A⁻¹) = 1/-2 = -0.5000.</details>

**DRILL-MATH-0276** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 3.7% and δB/B = 2.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.45</strong> — δZ/Z = √[(1×3.7)² + (2×2.0)²] = √[13.69 + 16.00] = 5.45%.</details>

**DRILL-MATH-0277** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 63 s (least count 1.0 s). If g has error 4.57%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.74</strong> — l = gT²/(4π²), %T = %t = (1.0/63)×100 = 1.59%. %l = 4.57 + 2×1.59 = 7.74%.</details>

**DRILL-MATH-0278** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, 0], [-3, 6]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>64</strong> — Tr(A) = 1, det(A) = -30. Tr(A²) = Tr(A)² − 2det(A) = 61. Tr(B) = 2 + 1 + 61 = 64.</details>

**DRILL-MATH-0279** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>804.25</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−9) = 16. Area = π(4²) = 50.27 ⇒ integral = 804.25.</details>

**DRILL-MATH-0280** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 25, 31, 32, 33]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.91</strong> — Mean x̄ = 27.00. s = √[∑(xᵢ−x̄)² / 4] = 7.91.</details>

**DRILL-MATH-0281** `[Determinants · Easy]` — For A = [[2, 5], [0, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2500</strong> — det(A) = 2(2) − 5(0) = 4 ⇒ det(A⁻¹) = 1/4 = 0.2500.</details>

**DRILL-MATH-0282** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 1.3% and δB/B = 1.1%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.05</strong> — δZ/Z = √[(3×1.3)² + (1×1.1)²] = √[15.21 + 1.21] = 4.05%.</details>

**DRILL-MATH-0283** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 110 s (least count 1.0 s). If g has error 3.57%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.39</strong> — l = gT²/(4π²), %T = %t = (1.0/110)×100 = 0.91%. %l = 3.57 + 2×0.91 = 5.39%.</details>

**DRILL-MATH-0284** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, 3], [5, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>46</strong> — Tr(A) = -3, det(A) = -19. Tr(A²) = Tr(A)² − 2det(A) = 47. Tr(B) = 2 + -3 + 47 = 46.</details>

**DRILL-MATH-0285** `[Divergence Theorem · Easy]` — For F = 9(xî + yĵ + zk̂) and any closed surface enclosing volume V = 2 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>54</strong> — ∇·F = 3×9 = 27. By Gauss Divergence theorem, flux = ∭(27)dV = 27×2 = 54.</details>

**DRILL-MATH-0286** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>452.39</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−4) = 9. Area = π(4²) = 50.27 ⇒ integral = 452.39.</details>

**DRILL-MATH-0287** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 32, 34, 38, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.53</strong> — Mean x̄ = 31.40. s = √[∑(xᵢ−x̄)² / 4] = 9.53.</details>

**DRILL-MATH-0288** `[Determinants · Easy]` — For A = [[5, 2], [3, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.0000</strong> — det(A) = 5(1) − 2(3) = -1 ⇒ det(A⁻¹) = 1/-1 = -1.0000.</details>

**DRILL-MATH-0289** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 2.5% and δB/B = 3.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.36</strong> — δZ/Z = √[(3×2.5)² + (1×3.7)²] = √[56.25 + 13.69] = 8.36%.</details>

**DRILL-MATH-0290** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 75 s (least count 1.0 s). If g has error 4.02%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.69</strong> — l = gT²/(4π²), %T = %t = (1.0/75)×100 = 1.33%. %l = 4.02 + 2×1.33 = 6.69%.</details>

**DRILL-MATH-0291** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, -4], [0, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>16</strong> — Tr(A) = 1, det(A) = -6. Tr(A²) = Tr(A)² − 2det(A) = 13. Tr(B) = 2 + 1 + 13 = 16.</details>

**DRILL-MATH-0292** `[Divergence Theorem · Easy]` — For F = 6(xî + yĵ + zk̂) and any closed surface enclosing volume V = 6 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>108</strong> — ∇·F = 3×6 = 18. By Gauss Divergence theorem, flux = ∭(18)dV = 18×6 = 108.</details>

**DRILL-MATH-0293** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>863.94</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−3) = 11. Area = π(5²) = 78.54 ⇒ integral = 863.94.</details>

**DRILL-MATH-0294** `[Complex Numbers · Easy]` — For z = 2(cos 150° + i sin 150°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>27.713</strong> — De Moivre: Re(z^5) = 2^5 cos(750°) = 32 × 0.8660 = 27.713.</details>

**DRILL-MATH-0295** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 19, 26, 30, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.99</strong> — Mean x̄ = 24.80. s = √[∑(xᵢ−x̄)² / 4] = 10.99.</details>

**DRILL-MATH-0296** `[Determinants · Easy]` — For A = [[5, 1], [2, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0435</strong> — det(A) = 5(5) − 1(2) = 23 ⇒ det(A⁻¹) = 1/23 = 0.0435.</details>

**DRILL-MATH-0297** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^1. Independent percentage uncertainties are δA/A = 1.3% and δB/B = 3.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.55</strong> — δZ/Z = √[(1×1.3)² + (1×3.3)²] = √[1.69 + 10.89] = 3.55%.</details>

**DRILL-MATH-0298** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 103 s (least count 0.1 s). If g has error 1.39%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.58</strong> — l = gT²/(4π²), %T = %t = (0.1/103)×100 = 0.10%. %l = 1.39 + 2×0.10 = 1.58%.</details>

**DRILL-MATH-0299** `[Matrices & Eigenvalues · Easy]` — Let A = [[-1, 3], [-4, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-10</strong> — Tr(A) = 2, det(A) = 9. Tr(A²) = Tr(A)² − 2det(A) = -14. Tr(B) = 2 + 2 + -14 = -10.</details>

**DRILL-MATH-0300** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 31 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>186</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×31 = 186.</details>

**DRILL-MATH-0301** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>31.42</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−5) = 10. Area = π(1²) = 3.14 ⇒ integral = 31.42.</details>

**DRILL-MATH-0302** `[Complex Numbers · Easy]` — For z = 2(cos 90° + i sin 90°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-4.000</strong> — De Moivre: Re(z^2) = 2^2 cos(180°) = 4 × -1.0000 = -4.000.</details>

**DRILL-MATH-0303** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 20, 24, 24, 28]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.92</strong> — Mean x̄ = 22.20. s = √[∑(xᵢ−x̄)² / 4] = 4.92.</details>

**DRILL-MATH-0304** `[Determinants · Easy]` — For A = [[4, 6], [0, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0417</strong> — det(A) = 4(6) − 6(0) = 24 ⇒ det(A⁻¹) = 1/24 = 0.0417.</details>

**DRILL-MATH-0305** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 1.7% and δB/B = 3.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.42</strong> — δZ/Z = √[(2×1.7)² + (2×3.3)²] = √[11.56 + 43.56] = 7.42%.</details>

**DRILL-MATH-0306** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 44 s (least count 1.0 s). If g has error 1.3%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.85</strong> — l = gT²/(4π²), %T = %t = (1.0/44)×100 = 2.27%. %l = 1.3 + 2×2.27 = 5.85%.</details>

**DRILL-MATH-0307** `[Matrices & Eigenvalues · Easy]` — Let A = [[0, 3], [2, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>44</strong> — Tr(A) = 5, det(A) = -6. Tr(A²) = Tr(A)² − 2det(A) = 37. Tr(B) = 2 + 5 + 37 = 44.</details>

**DRILL-MATH-0308** `[Divergence Theorem · Easy]` — For F = 7(xî + yĵ + zk̂) and any closed surface enclosing volume V = 16 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>336</strong> — ∇·F = 3×7 = 21. By Gauss Divergence theorem, flux = ∭(21)dV = 21×16 = 336.</details>

**DRILL-MATH-0309** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>552.92</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−6) = 11. Area = π(4²) = 50.27 ⇒ integral = 552.92.</details>

**DRILL-MATH-0310** `[Complex Numbers · Easy]` — For z = 2(cos 150° + i sin 150°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.000</strong> — De Moivre: Re(z^4) = 2^4 cos(600°) = 16 × -0.5000 = -8.000.</details>

**DRILL-MATH-0311** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 12, 12, 26, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.50</strong> — Mean x̄ = 19.80. s = √[∑(xᵢ−x̄)² / 4] = 12.50.</details>

**DRILL-MATH-0312** `[Determinants · Easy]` — For A = [[1, 0], [2, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.0000</strong> — det(A) = 1(1) − 0(2) = 1 ⇒ det(A⁻¹) = 1/1 = 1.0000.</details>

**DRILL-MATH-0313** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 2.2% and δB/B = 3.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.43</strong> — δZ/Z = √[(3×2.2)² + (3×3.9)²] = √[43.56 + 136.89] = 13.43%.</details>

**DRILL-MATH-0314** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 156 s (least count 1.0 s). If g has error 2.01%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.29</strong> — l = gT²/(4π²), %T = %t = (1.0/156)×100 = 0.64%. %l = 2.01 + 2×0.64 = 3.29%.</details>

**DRILL-MATH-0315** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, -4], [2, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>26</strong> — Tr(A) = -10, det(A) = 33. Tr(A²) = Tr(A)² − 2det(A) = 34. Tr(B) = 2 + -10 + 34 = 26.</details>

**DRILL-MATH-0316** `[Divergence Theorem · Easy]` — For F = 11(xî + yĵ + zk̂) and any closed surface enclosing volume V = 33 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1089</strong> — ∇·F = 3×11 = 33. By Gauss Divergence theorem, flux = ∭(33)dV = 33×33 = 1089.</details>

**DRILL-MATH-0317** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>480.66</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−9) = 17. Area = π(3²) = 28.27 ⇒ integral = 480.66.</details>

**DRILL-MATH-0318** `[Error Analysis (Stats) · Easy]` — Five lab readings are [16, 24, 35, 35, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.29</strong> — Mean x̄ = 29.60. s = √[∑(xᵢ−x̄)² / 4] = 9.29.</details>

**DRILL-MATH-0319** `[Determinants · Easy]` — For A = [[1, 3], [3, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.2000</strong> — det(A) = 1(4) − 3(3) = -5 ⇒ det(A⁻¹) = 1/-5 = -0.2000.</details>

**DRILL-MATH-0320** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 3.7% and δB/B = 2.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.55</strong> — δZ/Z = √[(1×3.7)² + (2×2.7)²] = √[13.69 + 29.16] = 6.55%.</details>

**DRILL-MATH-0321** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 81 s (least count 0.2 s). If g has error 1.2%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.69</strong> — l = gT²/(4π²), %T = %t = (0.2/81)×100 = 0.25%. %l = 1.2 + 2×0.25 = 1.69%.</details>

**DRILL-MATH-0322** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, 0], [-1, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>44</strong> — Tr(A) = 1, det(A) = -20. Tr(A²) = Tr(A)² − 2det(A) = 41. Tr(B) = 2 + 1 + 41 = 44.</details>

**DRILL-MATH-0323** `[Divergence Theorem · Easy]` — For F = 14(xî + yĵ + zk̂) and any closed surface enclosing volume V = 18 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>756</strong> — ∇·F = 3×14 = 42. By Gauss Divergence theorem, flux = ∭(42)dV = 42×18 = 756.</details>

**DRILL-MATH-0324** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>311.02</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−9) = 11. Area = π(3²) = 28.27 ⇒ integral = 311.02.</details>

**DRILL-MATH-0325** `[Complex Numbers · Easy]` — For z = 3(cos 45° + i sin 45°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-81.000</strong> — De Moivre: Re(z^4) = 3^4 cos(180°) = 81 × -1.0000 = -81.000.</details>

**DRILL-MATH-0326** `[Error Analysis (Stats) · Easy]` — Five lab readings are [16, 19, 23, 37, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.84</strong> — Mean x̄ = 27.00. s = √[∑(xᵢ−x̄)² / 4] = 10.84.</details>

**DRILL-MATH-0327** `[Determinants · Easy]` — For A = [[6, 4], [4, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.1000</strong> — det(A) = 6(1) − 4(4) = -10 ⇒ det(A⁻¹) = 1/-10 = -0.1000.</details>

**DRILL-MATH-0328** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 2.3% and δB/B = 1.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.52</strong> — δZ/Z = √[(3×2.3)² + (2×1.5)²] = √[47.61 + 9.00] = 7.52%.</details>

**DRILL-MATH-0329** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 159 s (least count 1.0 s). If g has error 3.01%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.27</strong> — l = gT²/(4π²), %T = %t = (1.0/159)×100 = 0.63%. %l = 3.01 + 2×0.63 = 4.27%.</details>

**DRILL-MATH-0330** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, -3], [2, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>22</strong> — Tr(A) = -9, det(A) = 26. Tr(A²) = Tr(A)² − 2det(A) = 29. Tr(B) = 2 + -9 + 29 = 22.</details>

**DRILL-MATH-0331** `[Divergence Theorem · Easy]` — For F = 14(xî + yĵ + zk̂) and any closed surface enclosing volume V = 3 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>126</strong> — ∇·F = 3×14 = 42. By Gauss Divergence theorem, flux = ∭(42)dV = 42×3 = 126.</details>

**DRILL-MATH-0332** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.13</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−2) = 8. Area = π(1²) = 3.14 ⇒ integral = 25.13.</details>

**DRILL-MATH-0333** `[2nd-Order ODEs · Medium]` — Solve y'' + 4y' + 20y = 0 with y(0) = 0, y'(0) = 1. Find y(π/8). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1140</strong> — Roots r = −2 ± 4i ⇒ y(x) = (1/4)e^(−2x)sin(4x). At x = π/8, sin = 1 ⇒ y = 0.1140.</details>

**DRILL-MATH-0334** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 26, 33, 34, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.43</strong> — Mean x̄ = 29.00. s = √[∑(xᵢ−x̄)² / 4] = 9.43.</details>

**DRILL-MATH-0335** `[Determinants · Easy]` — For A = [[5, 5], [2, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1000</strong> — det(A) = 5(4) − 5(2) = 10 ⇒ det(A⁻¹) = 1/10 = 0.1000.</details>

**DRILL-MATH-0336** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 3.2% and δB/B = 2.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.55</strong> — δZ/Z = √[(2×3.2)² + (2×2.0)²] = √[40.96 + 16.00] = 7.55%.</details>

**DRILL-MATH-0337** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 75 s (least count 0.2 s). If g has error 4.03%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.56</strong> — l = gT²/(4π²), %T = %t = (0.2/75)×100 = 0.27%. %l = 4.03 + 2×0.27 = 4.56%.</details>

**DRILL-MATH-0338** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, -1], [3, 4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>22</strong> — Tr(A) = 1, det(A) = -9. Tr(A²) = Tr(A)² − 2det(A) = 19. Tr(B) = 2 + 1 + 19 = 22.</details>

**DRILL-MATH-0339** `[Divergence Theorem · Easy]` — For F = 7(xî + yĵ + zk̂) and any closed surface enclosing volume V = 11 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>231</strong> — ∇·F = 3×7 = 21. By Gauss Divergence theorem, flux = ∭(21)dV = 21×11 = 231.</details>

**DRILL-MATH-0340** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>502.65</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−1) = 10. Area = π(4²) = 50.27 ⇒ integral = 502.65.</details>

**DRILL-MATH-0341** `[Complex Numbers · Easy]` — For z = 1(cos 120° + i sin 120°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.500</strong> — De Moivre: Re(z^5) = 1^5 cos(600°) = 1 × -0.5000 = -0.500.</details>

**DRILL-MATH-0342** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 13, 19, 19, 30]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.94</strong> — Mean x̄ = 18.80. s = √[∑(xᵢ−x̄)² / 4] = 6.94.</details>

**DRILL-MATH-0343** `[Determinants · Easy]` — For A = [[8, 0], [4, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0250</strong> — det(A) = 8(5) − 0(4) = 40 ⇒ det(A⁻¹) = 1/40 = 0.0250.</details>

**DRILL-MATH-0344** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 3.3% and δB/B = 1.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.42</strong> — δZ/Z = √[(2×3.3)² + (2×1.7)²] = √[43.56 + 11.56] = 7.42%.</details>

**DRILL-MATH-0345** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 169 s (least count 0.2 s). If g has error 2.69%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.93</strong> — l = gT²/(4π²), %T = %t = (0.2/169)×100 = 0.12%. %l = 2.69 + 2×0.12 = 2.93%.</details>

**DRILL-MATH-0346** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, 5], [3, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>92</strong> — Tr(A) = 10, det(A) = 10. Tr(A²) = Tr(A)² − 2det(A) = 80. Tr(B) = 2 + 10 + 80 = 92.</details>

**DRILL-MATH-0347** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 38 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>228</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×38 = 228.</details>

**DRILL-MATH-0348** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>351.86</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−1) = 7. Area = π(4²) = 50.27 ⇒ integral = 351.86.</details>

**DRILL-MATH-0349** `[Error Analysis (Stats) · Easy]` — Five lab readings are [21, 24, 29, 31, 36]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.89</strong> — Mean x̄ = 28.20. s = √[∑(xᵢ−x̄)² / 4] = 5.89.</details>

**DRILL-MATH-0350** `[Determinants · Easy]` — For A = [[1, 5], [2, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.1250</strong> — det(A) = 1(2) − 5(2) = -8 ⇒ det(A⁻¹) = 1/-8 = -0.1250.</details>

**DRILL-MATH-0351** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 3.6% and δB/B = 1.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.18</strong> — δZ/Z = √[(2×3.6)² + (3×1.9)²] = √[51.84 + 32.49] = 9.18%.</details>

**DRILL-MATH-0352** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 39 s (least count 1.0 s). If g has error 3.46%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.59</strong> — l = gT²/(4π²), %T = %t = (1.0/39)×100 = 2.56%. %l = 3.46 + 2×2.56 = 8.59%.</details>

**DRILL-MATH-0353** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, 2], [5, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>46</strong> — Tr(A) = -1, det(A) = -22. Tr(A²) = Tr(A)² − 2det(A) = 45. Tr(B) = 2 + -1 + 45 = 46.</details>

**DRILL-MATH-0354** `[Divergence Theorem · Easy]` — For F = 5(xî + yĵ + zk̂) and any closed surface enclosing volume V = 31 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>465</strong> — ∇·F = 3×5 = 15. By Gauss Divergence theorem, flux = ∭(15)dV = 15×31 = 465.</details>

**DRILL-MATH-0355** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>28.27</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−2) = 9. Area = π(1²) = 3.14 ⇒ integral = 28.27.</details>

**DRILL-MATH-0356** `[2nd-Order ODEs · Medium]` — Solve y'' + 8y' + 20y = 0 with y(0) = 0, y'(0) = 1. Find y(π/4). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0216</strong> — Roots r = −4 ± 2i ⇒ y(x) = (1/2)e^(−4x)sin(2x). At x = π/4, sin = 1 ⇒ y = 0.0216.</details>

**DRILL-MATH-0357** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 19, 29, 29, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.74</strong> — Mean x̄ = 25.60. s = √[∑(xᵢ−x̄)² / 4] = 9.74.</details>

**DRILL-MATH-0358** `[Determinants · Easy]` — For A = [[5, 1], [6, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.0000</strong> — det(A) = 5(1) − 1(6) = -1 ⇒ det(A⁻¹) = 1/-1 = -1.0000.</details>

**DRILL-MATH-0359** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 3.9% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.43</strong> — δZ/Z = √[(3×3.9)² + (3×1.4)²] = √[136.89 + 17.64] = 12.43%.</details>

**DRILL-MATH-0360** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 58 s (least count 1.0 s). If g has error 1.51%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.96</strong> — l = gT²/(4π²), %T = %t = (1.0/58)×100 = 1.72%. %l = 1.51 + 2×1.72 = 4.96%.</details>

**DRILL-MATH-0361** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, -3], [0, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>34</strong> — Tr(A) = 3, det(A) = -10. Tr(A²) = Tr(A)² − 2det(A) = 29. Tr(B) = 2 + 3 + 29 = 34.</details>

**DRILL-MATH-0362** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 9 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>54</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×9 = 54.</details>

**DRILL-MATH-0363** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>367.57</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−6) = 13. Area = π(3²) = 28.27 ⇒ integral = 367.57.</details>

**DRILL-MATH-0364** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 16, 18, 20, 33]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.71</strong> — Mean x̄ = 20.00. s = √[∑(xᵢ−x̄)² / 4] = 7.71.</details>

**DRILL-MATH-0365** `[Determinants · Easy]` — For A = [[3, 3], [6, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.1667</strong> — det(A) = 3(4) − 3(6) = -6 ⇒ det(A⁻¹) = 1/-6 = -0.1667.</details>

**DRILL-MATH-0366** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 1.3% and δB/B = 1.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.92</strong> — δZ/Z = √[(3×1.3)² + (3×1.0)²] = √[15.21 + 9.00] = 4.92%.</details>

**DRILL-MATH-0367** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 153 s (least count 0.2 s). If g has error 2.55%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.81</strong> — l = gT²/(4π²), %T = %t = (0.2/153)×100 = 0.13%. %l = 2.55 + 2×0.13 = 2.81%.</details>

**DRILL-MATH-0368** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, 0], [-4, 4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>34</strong> — Tr(A) = 7, det(A) = 12. Tr(A²) = Tr(A)² − 2det(A) = 25. Tr(B) = 2 + 7 + 25 = 34.</details>

**DRILL-MATH-0369** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 32 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>192</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×32 = 192.</details>

**DRILL-MATH-0370** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>424.12</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−9) = 15. Area = π(3²) = 28.27 ⇒ integral = 424.12.</details>

**DRILL-MATH-0371** `[Complex Numbers · Easy]` — For z = 2(cos 120° + i sin 120°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.000</strong> — De Moivre: Re(z^3) = 2^3 cos(360°) = 8 × 1.0000 = 8.000.</details>

**DRILL-MATH-0372** `[Error Analysis (Stats) · Easy]` — Five lab readings are [22, 26, 34, 35, 36]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.23</strong> — Mean x̄ = 30.60. s = √[∑(xᵢ−x̄)² / 4] = 6.23.</details>

**DRILL-MATH-0373** `[Determinants · Easy]` — For A = [[1, 0], [0, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2000</strong> — det(A) = 1(5) − 0(0) = 5 ⇒ det(A⁻¹) = 1/5 = 0.2000.</details>

**DRILL-MATH-0374** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 1.6% and δB/B = 1.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.52</strong> — δZ/Z = √[(2×1.6)² + (3×1.5)²] = √[10.24 + 20.25] = 5.52%.</details>

**DRILL-MATH-0375** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 160 s (least count 0.2 s). If g has error 3.91%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.16</strong> — l = gT²/(4π²), %T = %t = (0.2/160)×100 = 0.12%. %l = 3.91 + 2×0.12 = 4.16%.</details>

**DRILL-MATH-0376** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 4], [3, -1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>68</strong> — Tr(A) = 5, det(A) = -18. Tr(A²) = Tr(A)² − 2det(A) = 61. Tr(B) = 2 + 5 + 61 = 68.</details>

**DRILL-MATH-0377** `[Divergence Theorem · Easy]` — For F = 9(xî + yĵ + zk̂) and any closed surface enclosing volume V = 3 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>81</strong> — ∇·F = 3×9 = 27. By Gauss Divergence theorem, flux = ∭(27)dV = 27×3 = 81.</details>

**DRILL-MATH-0378** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>50.27</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−7) = 16. Area = π(1²) = 3.14 ⇒ integral = 50.27.</details>

**DRILL-MATH-0379** `[Complex Numbers · Easy]` — For z = 1(cos 45° + i sin 45°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.707</strong> — De Moivre: Re(z^3) = 1^3 cos(135°) = 1 × -0.7071 = -0.707.</details>

**DRILL-MATH-0380** `[Error Analysis (Stats) · Easy]` — Five lab readings are [20, 27, 28, 35, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.40</strong> — Mean x̄ = 29.80. s = √[∑(xᵢ−x̄)² / 4] = 7.40.</details>

**DRILL-MATH-0381** `[Determinants · Easy]` — For A = [[6, 5], [2, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0714</strong> — det(A) = 6(4) − 5(2) = 14 ⇒ det(A⁻¹) = 1/14 = 0.0714.</details>

**DRILL-MATH-0382** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 3.5% and δB/B = 0.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.31</strong> — δZ/Z = √[(2×3.5)² + (3×0.7)²] = √[49.00 + 4.41] = 7.31%.</details>

**DRILL-MATH-0383** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 81 s (least count 0.1 s). If g has error 1.95%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.20</strong> — l = gT²/(4π²), %T = %t = (0.1/81)×100 = 0.12%. %l = 1.95 + 2×0.12 = 2.20%.</details>

**DRILL-MATH-0384** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, 3], [0, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>14</strong> — Tr(A) = 3, det(A) = 0. Tr(A²) = Tr(A)² − 2det(A) = 9. Tr(B) = 2 + 3 + 9 = 14.</details>

**DRILL-MATH-0385** `[Divergence Theorem · Easy]` — For F = 10(xî + yĵ + zk̂) and any closed surface enclosing volume V = 15 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>450</strong> — ∇·F = 3×10 = 30. By Gauss Divergence theorem, flux = ∭(30)dV = 30×15 = 450.</details>

**DRILL-MATH-0386** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1099.56</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−9) = 14. Area = π(5²) = 78.54 ⇒ integral = 1099.56.</details>

**DRILL-MATH-0387** `[Complex Numbers · Easy]` — For z = 2(cos 30° + i sin 30°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^3) = 2^3 cos(90°) = 8 × 0.0000 = 0.000.</details>

**DRILL-MATH-0388** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 11, 24, 38, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.01</strong> — Mean x̄ = 24.40. s = √[∑(xᵢ−x̄)² / 4] = 14.01.</details>

**DRILL-MATH-0389** `[Determinants · Easy]` — For A = [[3, 3], [3, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.3333</strong> — det(A) = 3(4) − 3(3) = 3 ⇒ det(A⁻¹) = 1/3 = 0.3333.</details>

**DRILL-MATH-0390** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 3.9% and δB/B = 1.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.42</strong> — δZ/Z = √[(1×3.9)² + (3×1.7)²] = √[15.21 + 26.01] = 6.42%.</details>

**DRILL-MATH-0391** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 178 s (least count 0.1 s). If g has error 4.24%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.35</strong> — l = gT²/(4π²), %T = %t = (0.1/178)×100 = 0.06%. %l = 4.24 + 2×0.06 = 4.35%.</details>

**DRILL-MATH-0392** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, -4], [4, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>2</strong> — Tr(A) = 3, det(A) = 6. Tr(A²) = Tr(A)² − 2det(A) = -3. Tr(B) = 2 + 3 + -3 = 2.</details>

**DRILL-MATH-0393** `[Divergence Theorem · Easy]` — For F = 8(xî + yĵ + zk̂) and any closed surface enclosing volume V = 29 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>696</strong> — ∇·F = 3×8 = 24. By Gauss Divergence theorem, flux = ∭(24)dV = 24×29 = 696.</details>

**DRILL-MATH-0394** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>251.33</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−2) = 5. Area = π(4²) = 50.27 ⇒ integral = 251.33.</details>

**DRILL-MATH-0395** `[Complex Numbers · Easy]` — For z = 2(cos 30° + i sin 30°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.000</strong> — De Moivre: Re(z^4) = 2^4 cos(120°) = 16 × -0.5000 = -8.000.</details>

**DRILL-MATH-0396** `[Error Analysis (Stats) · Easy]` — Five lab readings are [19, 24, 27, 37, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.56</strong> — Mean x̄ = 29.20. s = √[∑(xᵢ−x̄)² / 4] = 8.56.</details>

**DRILL-MATH-0397** `[Determinants · Easy]` — For A = [[3, 5], [2, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0714</strong> — det(A) = 3(8) − 5(2) = 14 ⇒ det(A⁻¹) = 1/14 = 0.0714.</details>

**DRILL-MATH-0398** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 3.2% and δB/B = 2.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.99</strong> — δZ/Z = √[(2×3.2)² + (1×2.8)²] = √[40.96 + 7.84] = 6.99%.</details>

**DRILL-MATH-0399** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 83 s (least count 1.0 s). If g has error 3.29%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.70</strong> — l = gT²/(4π²), %T = %t = (1.0/83)×100 = 1.20%. %l = 3.29 + 2×1.20 = 5.70%.</details>

**DRILL-MATH-0400** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, -1], [4, 6]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>66</strong> — Tr(A) = 11, det(A) = 34. Tr(A²) = Tr(A)² − 2det(A) = 53. Tr(B) = 2 + 11 + 53 = 66.</details>

**DRILL-MATH-0401** `[Divergence Theorem · Easy]` — For F = 14(xî + yĵ + zk̂) and any closed surface enclosing volume V = 11 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>462</strong> — ∇·F = 3×14 = 42. By Gauss Divergence theorem, flux = ∭(42)dV = 42×11 = 462.</details>

**DRILL-MATH-0402** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1178.10</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−6) = 15. Area = π(5²) = 78.54 ⇒ integral = 1178.10.</details>

**DRILL-MATH-0403** `[Complex Numbers · Easy]` — For z = 2(cos 30° + i sin 30°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.000</strong> — De Moivre: Re(z^2) = 2^2 cos(60°) = 4 × 0.5000 = 2.000.</details>

**DRILL-MATH-0404** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 12, 22, 39, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.59</strong> — Mean x̄ = 24.80. s = √[∑(xᵢ−x̄)² / 4] = 13.59.</details>

**DRILL-MATH-0405** `[Determinants · Easy]` — For A = [[7, 3], [3, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0303</strong> — det(A) = 7(6) − 3(3) = 33 ⇒ det(A⁻¹) = 1/33 = 0.0303.</details>

**DRILL-MATH-0406** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 2.2% and δB/B = 1.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.22</strong> — δZ/Z = √[(1×2.2)² + (2×1.8)²] = √[4.84 + 12.96] = 4.22%.</details>

**DRILL-MATH-0407** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 103 s (least count 0.2 s). If g has error 4.07%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.46</strong> — l = gT²/(4π²), %T = %t = (0.2/103)×100 = 0.19%. %l = 4.07 + 2×0.19 = 4.46%.</details>

**DRILL-MATH-0408** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, 0], [-3, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>28</strong> — Tr(A) = -8, det(A) = 15. Tr(A²) = Tr(A)² − 2det(A) = 34. Tr(B) = 2 + -8 + 34 = 28.</details>

**DRILL-MATH-0409** `[Divergence Theorem · Easy]` — For F = 4(xî + yĵ + zk̂) and any closed surface enclosing volume V = 22 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>264</strong> — ∇·F = 3×4 = 12. By Gauss Divergence theorem, flux = ∭(12)dV = 12×22 = 264.</details>

**DRILL-MATH-0410** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1256.64</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−8) = 16. Area = π(5²) = 78.54 ⇒ integral = 1256.64.</details>

**DRILL-MATH-0411** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 19, 23, 35, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.14</strong> — Mean x̄ = 25.40. s = √[∑(xᵢ−x̄)² / 4] = 12.14.</details>

**DRILL-MATH-0412** `[Determinants · Easy]` — For A = [[3, 4], [2, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.2000</strong> — det(A) = 3(1) − 4(2) = -5 ⇒ det(A⁻¹) = 1/-5 = -0.2000.</details>

**DRILL-MATH-0413** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 0.5% and δB/B = 4.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.09</strong> — δZ/Z = √[(3×0.5)² + (3×4.0)²] = √[2.25 + 144.00] = 12.09%.</details>

**DRILL-MATH-0414** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 122 s (least count 1.0 s). If g has error 1.13%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.77</strong> — l = gT²/(4π²), %T = %t = (1.0/122)×100 = 0.82%. %l = 1.13 + 2×0.82 = 2.77%.</details>

**DRILL-MATH-0415** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 1], [-1, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>48</strong> — Tr(A) = 8, det(A) = 13. Tr(A²) = Tr(A)² − 2det(A) = 38. Tr(B) = 2 + 8 + 38 = 48.</details>

**DRILL-MATH-0416** `[Divergence Theorem · Easy]` — For F = 15(xî + yĵ + zk̂) and any closed surface enclosing volume V = 29 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1305</strong> — ∇·F = 3×15 = 45. By Gauss Divergence theorem, flux = ∭(45)dV = 45×29 = 1305.</details>

**DRILL-MATH-0417** `[Complex Numbers · Easy]` — For z = 4(cos 150° + i sin 150°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>886.810</strong> — De Moivre: Re(z^5) = 4^5 cos(750°) = 1024 × 0.8660 = 886.810.</details>

**DRILL-MATH-0418** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 15, 15, 20, 32]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.38</strong> — Mean x̄ = 18.40. s = √[∑(xᵢ−x̄)² / 4] = 8.38.</details>

**DRILL-MATH-0419** `[Determinants · Easy]` — For A = [[4, 1], [6, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0556</strong> — det(A) = 4(6) − 1(6) = 18 ⇒ det(A⁻¹) = 1/18 = 0.0556.</details>

**DRILL-MATH-0420** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 0.6% and δB/B = 3.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.08</strong> — δZ/Z = √[(2×0.6)² + (1×3.9)²] = √[1.44 + 15.21] = 4.08%.</details>

**DRILL-MATH-0421** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 60 s (least count 0.1 s). If g has error 3.29%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.62</strong> — l = gT²/(4π²), %T = %t = (0.1/60)×100 = 0.17%. %l = 3.29 + 2×0.17 = 3.62%.</details>

**DRILL-MATH-0422** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, 0], [3, 4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>24</strong> — Tr(A) = 2, det(A) = -8. Tr(A²) = Tr(A)² − 2det(A) = 20. Tr(B) = 2 + 2 + 20 = 24.</details>

**DRILL-MATH-0423** `[Divergence Theorem · Easy]` — For F = 14(xî + yĵ + zk̂) and any closed surface enclosing volume V = 33 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1386</strong> — ∇·F = 3×14 = 42. By Gauss Divergence theorem, flux = ∭(42)dV = 42×33 = 1386.</details>

**DRILL-MATH-0424** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 16, 19, 20, 24]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.16</strong> — Mean x̄ = 18.40. s = √[∑(xᵢ−x̄)² / 4] = 4.16.</details>

**DRILL-MATH-0425** `[Determinants · Easy]` — For A = [[4, 5], [3, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0909</strong> — det(A) = 4(1) − 5(3) = -11 ⇒ det(A⁻¹) = 1/-11 = -0.0909.</details>

**DRILL-MATH-0426** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 1.0% and δB/B = 1.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.94</strong> — δZ/Z = √[(2×1.0)² + (2×1.7)²] = √[4.00 + 11.56] = 3.94%.</details>

**DRILL-MATH-0427** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 141 s (least count 1.0 s). If g has error 2.72%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.14</strong> — l = gT²/(4π²), %T = %t = (1.0/141)×100 = 0.71%. %l = 2.72 + 2×0.71 = 4.14%.</details>

**DRILL-MATH-0428** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, -1], [4, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>2</strong> — Tr(A) = 0, det(A) = 0. Tr(A²) = Tr(A)² − 2det(A) = 0. Tr(B) = 2 + 0 + 0 = 2.</details>

**DRILL-MATH-0429** `[Divergence Theorem · Easy]` — For F = 9(xî + yĵ + zk̂) and any closed surface enclosing volume V = 33 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>891</strong> — ∇·F = 3×9 = 27. By Gauss Divergence theorem, flux = ∭(27)dV = 27×33 = 891.</details>

**DRILL-MATH-0430** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>628.32</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−6) = 8. Area = π(5²) = 78.54 ⇒ integral = 628.32.</details>

**DRILL-MATH-0431** `[Error Analysis (Stats) · Easy]` — Five lab readings are [16, 18, 28, 34, 34]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.60</strong> — Mean x̄ = 26.00. s = √[∑(xᵢ−x̄)² / 4] = 8.60.</details>

**DRILL-MATH-0432** `[Determinants · Easy]` — For A = [[2, 0], [5, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.5000</strong> — det(A) = 2(1) − 0(5) = 2 ⇒ det(A⁻¹) = 1/2 = 0.5000.</details>

**DRILL-MATH-0433** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 1.8% and δB/B = 1.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.99</strong> — δZ/Z = √[(3×1.8)² + (2×1.3)²] = √[29.16 + 6.76] = 5.99%.</details>

**DRILL-MATH-0434** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 35 s (least count 0.5 s). If g has error 4.84%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.70</strong> — l = gT²/(4π²), %T = %t = (0.5/35)×100 = 1.43%. %l = 4.84 + 2×1.43 = 7.70%.</details>

**DRILL-MATH-0435** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, -1], [3, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>58</strong> — Tr(A) = 1, det(A) = -27. Tr(A²) = Tr(A)² − 2det(A) = 55. Tr(B) = 2 + 1 + 55 = 58.</details>

**DRILL-MATH-0436** `[Divergence Theorem · Easy]` — For F = 6(xî + yĵ + zk̂) and any closed surface enclosing volume V = 4 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>72</strong> — ∇·F = 3×6 = 18. By Gauss Divergence theorem, flux = ∭(18)dV = 18×4 = 72.</details>

**DRILL-MATH-0437** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>282.74</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−2) = 10. Area = π(3²) = 28.27 ⇒ integral = 282.74.</details>

**DRILL-MATH-0438** `[Complex Numbers · Easy]` — For z = 4(cos 90° + i sin 90°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>256.000</strong> — De Moivre: Re(z^4) = 4^4 cos(360°) = 256 × 1.0000 = 256.000.</details>

**DRILL-MATH-0439** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 14, 17, 34, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.56</strong> — Mean x̄ = 22.60. s = √[∑(xᵢ−x̄)² / 4] = 12.56.</details>

**DRILL-MATH-0440** `[Determinants · Easy]` — For A = [[6, 1], [0, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0278</strong> — det(A) = 6(6) − 1(0) = 36 ⇒ det(A⁻¹) = 1/36 = 0.0278.</details>

**DRILL-MATH-0441** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 1.2% and δB/B = 1.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.33</strong> — δZ/Z = √[(2×1.2)² + (2×1.8)²] = √[5.76 + 12.96] = 4.33%.</details>

**DRILL-MATH-0442** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 179 s (least count 0.5 s). If g has error 4.66%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.22</strong> — l = gT²/(4π²), %T = %t = (0.5/179)×100 = 0.28%. %l = 4.66 + 2×0.28 = 5.22%.</details>

**DRILL-MATH-0443** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, 4], [5, 4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>64</strong> — Tr(A) = 2, det(A) = -28. Tr(A²) = Tr(A)² − 2det(A) = 60. Tr(B) = 2 + 2 + 60 = 64.</details>

**DRILL-MATH-0444** `[Divergence Theorem · Easy]` — For F = 15(xî + yĵ + zk̂) and any closed surface enclosing volume V = 6 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>270</strong> — ∇·F = 3×15 = 45. By Gauss Divergence theorem, flux = ∭(45)dV = 45×6 = 270.</details>

**DRILL-MATH-0445** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>254.47</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−1) = 9. Area = π(3²) = 28.27 ⇒ integral = 254.47.</details>

**DRILL-MATH-0446** `[Complex Numbers · Easy]` — For z = 3(cos 120° + i sin 120°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-4.500</strong> — De Moivre: Re(z^2) = 3^2 cos(240°) = 9 × -0.5000 = -4.500.</details>

**DRILL-MATH-0447** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 13, 21, 33, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.72</strong> — Mean x̄ = 23.40. s = √[∑(xᵢ−x̄)² / 4] = 11.72.</details>

**DRILL-MATH-0448** `[Determinants · Easy]` — For A = [[1, 6], [1, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.0000</strong> — det(A) = 1(7) − 6(1) = 1 ⇒ det(A⁻¹) = 1/1 = 1.0000.</details>

**DRILL-MATH-0449** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 1.1% and δB/B = 2.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.17</strong> — δZ/Z = √[(1×1.1)² + (3×2.7)²] = √[1.21 + 65.61] = 8.17%.</details>

**DRILL-MATH-0450** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 114 s (least count 0.5 s). If g has error 4.63%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.51</strong> — l = gT²/(4π²), %T = %t = (0.5/114)×100 = 0.44%. %l = 4.63 + 2×0.44 = 5.51%.</details>

**DRILL-MATH-0451** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, 2], [-3, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>26</strong> — Tr(A) = 2, det(A) = -9. Tr(A²) = Tr(A)² − 2det(A) = 22. Tr(B) = 2 + 2 + 22 = 26.</details>

**DRILL-MATH-0452** `[Divergence Theorem · Easy]` — For F = 5(xî + yĵ + zk̂) and any closed surface enclosing volume V = 9 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>135</strong> — ∇·F = 3×5 = 15. By Gauss Divergence theorem, flux = ∭(15)dV = 15×9 = 135.</details>

**DRILL-MATH-0453** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>40.84</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−6) = 13. Area = π(1²) = 3.14 ⇒ integral = 40.84.</details>

**DRILL-MATH-0454** `[Complex Numbers · Easy]` — For z = 4(cos 45° + i sin 45°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-45.255</strong> — De Moivre: Re(z^3) = 4^3 cos(135°) = 64 × -0.7071 = -45.255.</details>

**DRILL-MATH-0455** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 19, 21, 30, 33]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.84</strong> — Mean x̄ = 22.80. s = √[∑(xᵢ−x̄)² / 4] = 8.84.</details>

**DRILL-MATH-0456** `[Determinants · Easy]` — For A = [[6, 2], [4, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0294</strong> — det(A) = 6(7) − 2(4) = 34 ⇒ det(A⁻¹) = 1/34 = 0.0294.</details>

**DRILL-MATH-0457** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^1. Independent percentage uncertainties are δA/A = 1.0% and δB/B = 2.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.51</strong> — δZ/Z = √[(1×1.0)² + (1×2.3)²] = √[1.00 + 5.29] = 2.51%.</details>

**DRILL-MATH-0458** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 172 s (least count 1.0 s). If g has error 3.18%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.34</strong> — l = gT²/(4π²), %T = %t = (1.0/172)×100 = 0.58%. %l = 3.18 + 2×0.58 = 4.34%.</details>

**DRILL-MATH-0459** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, 2], [3, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>46</strong> — Tr(A) = -9, det(A) = 14. Tr(A²) = Tr(A)² − 2det(A) = 53. Tr(B) = 2 + -9 + 53 = 46.</details>

**DRILL-MATH-0460** `[Divergence Theorem · Easy]` — For F = 5(xî + yĵ + zk̂) and any closed surface enclosing volume V = 26 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>390</strong> — ∇·F = 3×5 = 15. By Gauss Divergence theorem, flux = ∭(15)dV = 15×26 = 390.</details>

**DRILL-MATH-0461** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 19, 23, 35, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.22</strong> — Mean x̄ = 26.00. s = √[∑(xᵢ−x̄)² / 4] = 11.22.</details>

**DRILL-MATH-0462** `[Determinants · Easy]` — For A = [[5, 2], [6, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.5000</strong> — det(A) = 5(2) − 2(6) = -2 ⇒ det(A⁻¹) = 1/-2 = -0.5000.</details>

**DRILL-MATH-0463** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 3.9% and δB/B = 3.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.48</strong> — δZ/Z = √[(1×3.9)² + (3×3.6)²] = √[15.21 + 116.64] = 11.48%.</details>

**DRILL-MATH-0464** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 35 s (least count 0.5 s). If g has error 3.86%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.72</strong> — l = gT²/(4π²), %T = %t = (0.5/35)×100 = 1.43%. %l = 3.86 + 2×1.43 = 6.72%.</details>

**DRILL-MATH-0465** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, -4], [3, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>22</strong> — Tr(A) = 7, det(A) = 18. Tr(A²) = Tr(A)² − 2det(A) = 13. Tr(B) = 2 + 7 + 13 = 22.</details>

**DRILL-MATH-0466** `[Divergence Theorem · Easy]` — For F = 13(xî + yĵ + zk̂) and any closed surface enclosing volume V = 34 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1326</strong> — ∇·F = 3×13 = 39. By Gauss Divergence theorem, flux = ∭(39)dV = 39×34 = 1326.</details>

**DRILL-MATH-0467** `[Complex Numbers · Easy]` — For z = 3(cos 150° + i sin 150°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>210.444</strong> — De Moivre: Re(z^5) = 3^5 cos(750°) = 243 × 0.8660 = 210.444.</details>

**DRILL-MATH-0468** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 20, 27, 31, 32]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.66</strong> — Mean x̄ = 24.80. s = √[∑(xᵢ−x̄)² / 4] = 7.66.</details>

**DRILL-MATH-0469** `[Determinants · Easy]` — For A = [[5, 5], [6, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2000</strong> — det(A) = 5(7) − 5(6) = 5 ⇒ det(A⁻¹) = 1/5 = 0.2000.</details>

**DRILL-MATH-0470** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 2.2% and δB/B = 0.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.44</strong> — δZ/Z = √[(2×2.2)² + (1×0.6)²] = √[19.36 + 0.36] = 4.44%.</details>

**DRILL-MATH-0471** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 150 s (least count 1.0 s). If g has error 2.53%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.86</strong> — l = gT²/(4π²), %T = %t = (1.0/150)×100 = 0.67%. %l = 2.53 + 2×0.67 = 3.86%.</details>

**DRILL-MATH-0472** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, 2], [-1, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>10</strong> — Tr(A) = -6, det(A) = 11. Tr(A²) = Tr(A)² − 2det(A) = 14. Tr(B) = 2 + -6 + 14 = 10.</details>

**DRILL-MATH-0473** `[Divergence Theorem · Easy]` — For F = 9(xî + yĵ + zk̂) and any closed surface enclosing volume V = 27 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>729</strong> — ∇·F = 3×9 = 27. By Gauss Divergence theorem, flux = ∭(27)dV = 27×27 = 729.</details>

**DRILL-MATH-0474** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1021.02</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−8) = 13. Area = π(5²) = 78.54 ⇒ integral = 1021.02.</details>

**DRILL-MATH-0475** `[Complex Numbers · Easy]` — For z = 1(cos 90° + i sin 90°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.000</strong> — De Moivre: Re(z^4) = 1^4 cos(360°) = 1 × 1.0000 = 1.000.</details>

**DRILL-MATH-0476** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 12, 14, 25, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.93</strong> — Mean x̄ = 20.00. s = √[∑(xᵢ−x̄)² / 4] = 10.93.</details>

**DRILL-MATH-0477** `[Determinants · Easy]` — For A = [[2, 1], [4, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.5000</strong> — det(A) = 2(3) − 1(4) = 2 ⇒ det(A⁻¹) = 1/2 = 0.5000.</details>

**DRILL-MATH-0478** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 3.2% and δB/B = 1.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.69</strong> — δZ/Z = √[(3×3.2)² + (1×1.3)²] = √[92.16 + 1.69] = 9.69%.</details>

**DRILL-MATH-0479** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 89 s (least count 0.5 s). If g has error 2.04%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.16</strong> — l = gT²/(4π²), %T = %t = (0.5/89)×100 = 0.56%. %l = 2.04 + 2×0.56 = 3.16%.</details>

**DRILL-MATH-0480** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, -2], [1, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>30</strong> — Tr(A) = -2, det(A) = -13. Tr(A²) = Tr(A)² − 2det(A) = 30. Tr(B) = 2 + -2 + 30 = 30.</details>

**DRILL-MATH-0481** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>706.86</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−6) = 9. Area = π(5²) = 78.54 ⇒ integral = 706.86.</details>

**DRILL-MATH-0482** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 13, 30, 30, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.68</strong> — Mean x̄ = 24.60. s = √[∑(xᵢ−x̄)² / 4] = 12.68.</details>

**DRILL-MATH-0483** `[Determinants · Easy]` — For A = [[4, 1], [1, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0323</strong> — det(A) = 4(8) − 1(1) = 31 ⇒ det(A⁻¹) = 1/31 = 0.0323.</details>

**DRILL-MATH-0484** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 2.3% and δB/B = 2.1%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.71</strong> — δZ/Z = √[(1×2.3)² + (3×2.1)²] = √[5.29 + 39.69] = 6.71%.</details>

**DRILL-MATH-0485** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 91 s (least count 0.1 s). If g has error 4.14%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.36</strong> — l = gT²/(4π²), %T = %t = (0.1/91)×100 = 0.11%. %l = 4.14 + 2×0.11 = 4.36%.</details>

**DRILL-MATH-0486** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, -4], [-4, -1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>64</strong> — Tr(A) = 4, det(A) = -21. Tr(A²) = Tr(A)² − 2det(A) = 58. Tr(B) = 2 + 4 + 58 = 64.</details>

**DRILL-MATH-0487** `[Divergence Theorem · Easy]` — For F = 10(xî + yĵ + zk̂) and any closed surface enclosing volume V = 3 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>90</strong> — ∇·F = 3×10 = 30. By Gauss Divergence theorem, flux = ∭(30)dV = 30×3 = 90.</details>

**DRILL-MATH-0488** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>201.06</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−2) = 4. Area = π(4²) = 50.27 ⇒ integral = 201.06.</details>

**DRILL-MATH-0489** `[2nd-Order ODEs · Medium]` — Solve y'' + 8y' + 17y = 0 with y(0) = 0, y'(0) = 1. Find y(π/2). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0019</strong> — Roots r = −4 ± 1i ⇒ y(x) = (1/1)e^(−4x)sin(1x). At x = π/2, sin = 1 ⇒ y = 0.0019.</details>

**DRILL-MATH-0490** `[Complex Numbers · Easy]` — For z = 1(cos 150° + i sin 150°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.500</strong> — De Moivre: Re(z^4) = 1^4 cos(600°) = 1 × -0.5000 = -0.500.</details>

**DRILL-MATH-0491** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 22, 25, 36, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.76</strong> — Mean x̄ = 26.20. s = √[∑(xᵢ−x̄)² / 4] = 10.76.</details>

**DRILL-MATH-0492** `[Determinants · Easy]` — For A = [[6, 4], [4, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0312</strong> — det(A) = 6(8) − 4(4) = 32 ⇒ det(A⁻¹) = 1/32 = 0.0312.</details>

**DRILL-MATH-0493** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 2.0% and δB/B = 1.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.80</strong> — δZ/Z = √[(3×2.0)² + (2×1.6)²] = √[36.00 + 10.24] = 6.80%.</details>

**DRILL-MATH-0494** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 71 s (least count 0.2 s). If g has error 1.12%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.68</strong> — l = gT²/(4π²), %T = %t = (0.2/71)×100 = 0.28%. %l = 1.12 + 2×0.28 = 1.68%.</details>

**DRILL-MATH-0495** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, -3], [1, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>40</strong> — Tr(A) = 7, det(A) = 9. Tr(A²) = Tr(A)² − 2det(A) = 31. Tr(B) = 2 + 7 + 31 = 40.</details>

**DRILL-MATH-0496** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>942.48</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−5) = 12. Area = π(5²) = 78.54 ⇒ integral = 942.48.</details>

**DRILL-MATH-0497** `[Complex Numbers · Easy]` — For z = 4(cos 150° + i sin 150°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^3) = 4^3 cos(450°) = 64 × 0.0000 = 0.000.</details>

**DRILL-MATH-0498** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 20, 28, 32, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.81</strong> — Mean x̄ = 26.40. s = √[∑(xᵢ−x̄)² / 4] = 10.81.</details>

**DRILL-MATH-0499** `[Determinants · Easy]` — For A = [[3, 6], [3, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0833</strong> — det(A) = 3(2) − 6(3) = -12 ⇒ det(A⁻¹) = 1/-12 = -0.0833.</details>

**DRILL-MATH-0500** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 3.3% and δB/B = 1.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.09</strong> — δZ/Z = √[(2×3.3)² + (2×1.3)²] = √[43.56 + 6.76] = 7.09%.</details>

**DRILL-MATH-0501** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 110 s (least count 0.5 s). If g has error 3.83%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.74</strong> — l = gT²/(4π²), %T = %t = (0.5/110)×100 = 0.45%. %l = 3.83 + 2×0.45 = 4.74%.</details>

**DRILL-MATH-0502** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, 2], [5, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>36</strong> — Tr(A) = -6, det(A) = -2. Tr(A²) = Tr(A)² − 2det(A) = 40. Tr(B) = 2 + -6 + 40 = 36.</details>

**DRILL-MATH-0503** `[Divergence Theorem · Easy]` — For F = 8(xî + yĵ + zk̂) and any closed surface enclosing volume V = 18 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>432</strong> — ∇·F = 3×8 = 24. By Gauss Divergence theorem, flux = ∭(24)dV = 24×18 = 432.</details>

**DRILL-MATH-0504** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 12, 20, 35, 36]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.11</strong> — Mean x̄ = 22.80. s = √[∑(xᵢ−x̄)² / 4] = 12.11.</details>

**DRILL-MATH-0505** `[Determinants · Easy]` — For A = [[8, 3], [4, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0833</strong> — det(A) = 8(3) − 3(4) = 12 ⇒ det(A⁻¹) = 1/12 = 0.0833.</details>

**DRILL-MATH-0506** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 3.9% and δB/B = 2.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.05</strong> — δZ/Z = √[(2×3.9)² + (1×2.0)²] = √[60.84 + 4.00] = 8.05%.</details>

**DRILL-MATH-0507** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 158 s (least count 1.0 s). If g has error 2.74%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.01</strong> — l = gT²/(4π²), %T = %t = (1.0/158)×100 = 0.63%. %l = 2.74 + 2×0.63 = 4.01%.</details>

**DRILL-MATH-0508** `[Matrices & Eigenvalues · Easy]` — Let A = [[-1, -4], [-2, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>48</strong> — Tr(A) = 4, det(A) = -13. Tr(A²) = Tr(A)² − 2det(A) = 42. Tr(B) = 2 + 4 + 42 = 48.</details>

**DRILL-MATH-0509** `[Divergence Theorem · Easy]` — For F = 1(xî + yĵ + zk̂) and any closed surface enclosing volume V = 40 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>120</strong> — ∇·F = 3×1 = 3. By Gauss Divergence theorem, flux = ∭(3)dV = 3×40 = 120.</details>

**DRILL-MATH-0510** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (1x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>50.27</strong> — ∂Q/∂x − ∂P/∂y = 1 − (−3) = 4. Area = π(2²) = 12.57 ⇒ integral = 50.27.</details>

**DRILL-MATH-0511** `[Complex Numbers · Easy]` — For z = 1(cos 90° + i sin 90°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^5) = 1^5 cos(450°) = 1 × 0.0000 = 0.000.</details>

**DRILL-MATH-0512** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 20, 29, 34, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.96</strong> — Mean x̄ = 26.60. s = √[∑(xᵢ−x̄)² / 4] = 9.96.</details>

**DRILL-MATH-0513** `[Determinants · Easy]` — For A = [[1, 2], [4, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.2500</strong> — det(A) = 1(4) − 2(4) = -4 ⇒ det(A⁻¹) = 1/-4 = -0.2500.</details>

**DRILL-MATH-0514** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 2.8% and δB/B = 3.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.99</strong> — δZ/Z = √[(1×2.8)² + (2×3.2)²] = √[7.84 + 40.96] = 6.99%.</details>

**DRILL-MATH-0515** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 46 s (least count 0.5 s). If g has error 4.41%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.58</strong> — l = gT²/(4π²), %T = %t = (0.5/46)×100 = 1.09%. %l = 4.41 + 2×1.09 = 6.58%.</details>

**DRILL-MATH-0516** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, -4], [2, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>22</strong> — Tr(A) = 2, det(A) = -7. Tr(A²) = Tr(A)² − 2det(A) = 18. Tr(B) = 2 + 2 + 18 = 22.</details>

**DRILL-MATH-0517** `[Divergence Theorem · Easy]` — For F = 13(xî + yĵ + zk̂) and any closed surface enclosing volume V = 7 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>273</strong> — ∇·F = 3×13 = 39. By Gauss Divergence theorem, flux = ∭(39)dV = 39×7 = 273.</details>

**DRILL-MATH-0518** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>226.19</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−3) = 8. Area = π(3²) = 28.27 ⇒ integral = 226.19.</details>

**DRILL-MATH-0519** `[Complex Numbers · Easy]` — For z = 2(cos 150° + i sin 150°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^3) = 2^3 cos(450°) = 8 × 0.0000 = 0.000.</details>

**DRILL-MATH-0520** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 18, 28, 32, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.21</strong> — Mean x̄ = 26.20. s = √[∑(xᵢ−x̄)² / 4] = 10.21.</details>

**DRILL-MATH-0521** `[Determinants · Easy]` — For A = [[2, 6], [1, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1667</strong> — det(A) = 2(6) − 6(1) = 6 ⇒ det(A⁻¹) = 1/6 = 0.1667.</details>

**DRILL-MATH-0522** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 3.1% and δB/B = 1.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.97</strong> — δZ/Z = √[(3×3.1)² + (2×1.8)²] = √[86.49 + 12.96] = 9.97%.</details>

**DRILL-MATH-0523** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 177 s (least count 0.1 s). If g has error 4.78%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.89</strong> — l = gT²/(4π²), %T = %t = (0.1/177)×100 = 0.06%. %l = 4.78 + 2×0.06 = 4.89%.</details>

**DRILL-MATH-0524** `[Matrices & Eigenvalues · Easy]` — Let A = [[0, 3], [5, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>44</strong> — Tr(A) = -4, det(A) = -15. Tr(A²) = Tr(A)² − 2det(A) = 46. Tr(B) = 2 + -4 + 46 = 44.</details>

**DRILL-MATH-0525** `[Divergence Theorem · Easy]` — For F = 12(xî + yĵ + zk̂) and any closed surface enclosing volume V = 32 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1152</strong> — ∇·F = 3×12 = 36. By Gauss Divergence theorem, flux = ∭(36)dV = 36×32 = 1152.</details>

**DRILL-MATH-0526** `[Complex Numbers · Easy]` — For z = 3(cos 60° + i sin 60°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-40.500</strong> — De Moivre: Re(z^4) = 3^4 cos(240°) = 81 × -0.5000 = -40.500.</details>

**DRILL-MATH-0527** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 22, 25, 29, 36]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.83</strong> — Mean x̄ = 25.40. s = √[∑(xᵢ−x̄)² / 4] = 7.83.</details>

**DRILL-MATH-0528** `[Determinants · Easy]` — For A = [[6, 2], [4, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2500</strong> — det(A) = 6(2) − 2(4) = 4 ⇒ det(A⁻¹) = 1/4 = 0.2500.</details>

**DRILL-MATH-0529** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 2.0% and δB/B = 1.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.43</strong> — δZ/Z = √[(2×2.0)² + (1×1.9)²] = √[16.00 + 3.61] = 4.43%.</details>

**DRILL-MATH-0530** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 138 s (least count 0.2 s). If g has error 4.39%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.68</strong> — l = gT²/(4π²), %T = %t = (0.2/138)×100 = 0.14%. %l = 4.39 + 2×0.14 = 4.68%.</details>

**DRILL-MATH-0531** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, 3], [-3, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>2</strong> — Tr(A) = 5, det(A) = 15. Tr(A²) = Tr(A)² − 2det(A) = -5. Tr(B) = 2 + 5 + -5 = 2.</details>

**DRILL-MATH-0532** `[Divergence Theorem · Easy]` — For F = 13(xî + yĵ + zk̂) and any closed surface enclosing volume V = 33 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1287</strong> — ∇·F = 3×13 = 39. By Gauss Divergence theorem, flux = ∭(39)dV = 39×33 = 1287.</details>

**DRILL-MATH-0533** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>282.74</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−5) = 10. Area = π(3²) = 28.27 ⇒ integral = 282.74.</details>

**DRILL-MATH-0534** `[Complex Numbers · Easy]` — For z = 3(cos 90° + i sin 90°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-9.000</strong> — De Moivre: Re(z^2) = 3^2 cos(180°) = 9 × -1.0000 = -9.000.</details>

**DRILL-MATH-0535** `[Error Analysis (Stats) · Easy]` — Five lab readings are [23, 24, 29, 34, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.76</strong> — Mean x̄ = 29.80. s = √[∑(xᵢ−x̄)² / 4] = 6.76.</details>

**DRILL-MATH-0536** `[Determinants · Easy]` — For A = [[5, 5], [6, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0500</strong> — det(A) = 5(2) − 5(6) = -20 ⇒ det(A⁻¹) = 1/-20 = -0.0500.</details>

**DRILL-MATH-0537** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 2.7% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.58</strong> — δZ/Z = √[(2×2.7)² + (1×1.4)²] = √[29.16 + 1.96] = 5.58%.</details>

**DRILL-MATH-0538** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 119 s (least count 0.5 s). If g has error 4.74%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.58</strong> — l = gT²/(4π²), %T = %t = (0.5/119)×100 = 0.42%. %l = 4.74 + 2×0.42 = 5.58%.</details>

**DRILL-MATH-0539** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, 2], [-4, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>8</strong> — Tr(A) = -7, det(A) = 18. Tr(A²) = Tr(A)² − 2det(A) = 13. Tr(B) = 2 + -7 + 13 = 8.</details>

**DRILL-MATH-0540** `[Divergence Theorem · Easy]` — For F = 11(xî + yĵ + zk̂) and any closed surface enclosing volume V = 3 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>99</strong> — ∇·F = 3×11 = 33. By Gauss Divergence theorem, flux = ∭(33)dV = 33×3 = 99.</details>

**DRILL-MATH-0541** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>31.42</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−8) = 10. Area = π(1²) = 3.14 ⇒ integral = 31.42.</details>

**DRILL-MATH-0542** `[Error Analysis (Stats) · Easy]` — Five lab readings are [24, 25, 28, 30, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.57</strong> — Mean x̄ = 29.00. s = √[∑(xᵢ−x̄)² / 4] = 5.57.</details>

**DRILL-MATH-0543** `[Determinants · Easy]` — For A = [[5, 1], [3, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0370</strong> — det(A) = 5(6) − 1(3) = 27 ⇒ det(A⁻¹) = 1/27 = 0.0370.</details>

**DRILL-MATH-0544** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 1.5% and δB/B = 0.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.08</strong> — δZ/Z = √[(2×1.5)² + (1×0.7)²] = √[9.00 + 0.49] = 3.08%.</details>

**DRILL-MATH-0545** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 43 s (least count 1.0 s). If g has error 3.86%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.51</strong> — l = gT²/(4π²), %T = %t = (1.0/43)×100 = 2.33%. %l = 3.86 + 2×2.33 = 8.51%.</details>

**DRILL-MATH-0546** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 3], [4, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>80</strong> — Tr(A) = 2, det(A) = -36. Tr(A²) = Tr(A)² − 2det(A) = 76. Tr(B) = 2 + 2 + 76 = 80.</details>

**DRILL-MATH-0547** `[Divergence Theorem · Easy]` — For F = 14(xî + yĵ + zk̂) and any closed surface enclosing volume V = 31 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1302</strong> — ∇·F = 3×14 = 42. By Gauss Divergence theorem, flux = ∭(42)dV = 42×31 = 1302.</details>

**DRILL-MATH-0548** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>703.72</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−6) = 14. Area = π(4²) = 50.27 ⇒ integral = 703.72.</details>

**DRILL-MATH-0549** `[Complex Numbers · Easy]` — For z = 1(cos 150° + i sin 150°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^3) = 1^3 cos(450°) = 1 × 0.0000 = 0.000.</details>

**DRILL-MATH-0550** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 30, 31, 36, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.94</strong> — Mean x̄ = 28.80. s = √[∑(xᵢ−x̄)² / 4] = 10.94.</details>

**DRILL-MATH-0551** `[Determinants · Easy]` — For A = [[4, 1], [2, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1667</strong> — det(A) = 4(2) − 1(2) = 6 ⇒ det(A⁻¹) = 1/6 = 0.1667.</details>

**DRILL-MATH-0552** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 4.0% and δB/B = 3.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.79</strong> — δZ/Z = √[(3×4.0)² + (2×3.4)²] = √[144.00 + 46.24] = 13.79%.</details>

**DRILL-MATH-0553** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 138 s (least count 0.5 s). If g has error 4.46%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.18</strong> — l = gT²/(4π²), %T = %t = (0.5/138)×100 = 0.36%. %l = 4.46 + 2×0.36 = 5.18%.</details>

**DRILL-MATH-0554** `[Matrices & Eigenvalues · Easy]` — Let A = [[0, 4], [1, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>22</strong> — Tr(A) = -4, det(A) = -4. Tr(A²) = Tr(A)² − 2det(A) = 24. Tr(B) = 2 + -4 + 24 = 22.</details>

**DRILL-MATH-0555** `[Divergence Theorem · Easy]` — For F = 12(xî + yĵ + zk̂) and any closed surface enclosing volume V = 3 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>108</strong> — ∇·F = 3×12 = 36. By Gauss Divergence theorem, flux = ∭(36)dV = 36×3 = 108.</details>

**DRILL-MATH-0556** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>201.06</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−9) = 16. Area = π(2²) = 12.57 ⇒ integral = 201.06.</details>

**DRILL-MATH-0557** `[Error Analysis (Stats) · Easy]` — Five lab readings are [19, 27, 30, 34, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.23</strong> — Mean x̄ = 29.60. s = √[∑(xᵢ−x̄)² / 4] = 7.23.</details>

**DRILL-MATH-0558** `[Determinants · Easy]` — For A = [[6, 1], [1, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0588</strong> — det(A) = 6(3) − 1(1) = 17 ⇒ det(A⁻¹) = 1/17 = 0.0588.</details>

**DRILL-MATH-0559** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 0.7% and δB/B = 4.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.18</strong> — δZ/Z = √[(3×0.7)² + (3×4.0)²] = √[4.41 + 144.00] = 12.18%.</details>

**DRILL-MATH-0560** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 55 s (least count 0.2 s). If g has error 2.65%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.38</strong> — l = gT²/(4π²), %T = %t = (0.2/55)×100 = 0.36%. %l = 2.65 + 2×0.36 = 3.38%.</details>

**DRILL-MATH-0561** `[Matrices & Eigenvalues · Easy]` — Let A = [[1, 3], [-4, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-14</strong> — Tr(A) = 3, det(A) = 14. Tr(A²) = Tr(A)² − 2det(A) = -19. Tr(B) = 2 + 3 + -19 = -14.</details>

**DRILL-MATH-0562** `[Divergence Theorem · Easy]` — For F = 12(xî + yĵ + zk̂) and any closed surface enclosing volume V = 24 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>864</strong> — ∇·F = 3×12 = 36. By Gauss Divergence theorem, flux = ∭(36)dV = 36×24 = 864.</details>

**DRILL-MATH-0563** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (1x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>28.27</strong> — ∂Q/∂x − ∂P/∂y = 1 − (−8) = 9. Area = π(1²) = 3.14 ⇒ integral = 28.27.</details>

**DRILL-MATH-0564** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 32, 35, 37, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.45</strong> — Mean x̄ = 31.40. s = √[∑(xᵢ−x̄)² / 4] = 9.45.</details>

**DRILL-MATH-0565** `[Determinants · Easy]` — For A = [[4, 0], [0, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0357</strong> — det(A) = 4(7) − 0(0) = 28 ⇒ det(A⁻¹) = 1/28 = 0.0357.</details>

**DRILL-MATH-0566** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 0.6% and δB/B = 1.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.33</strong> — δZ/Z = √[(2×0.6)² + (2×1.0)²] = √[1.44 + 4.00] = 2.33%.</details>

**DRILL-MATH-0567** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 106 s (least count 0.1 s). If g has error 2.19%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.38</strong> — l = gT²/(4π²), %T = %t = (0.1/106)×100 = 0.09%. %l = 2.19 + 2×0.09 = 2.38%.</details>

**DRILL-MATH-0568** `[Matrices & Eigenvalues · Easy]` — Let A = [[4, -1], [-3, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>58</strong> — Tr(A) = 9, det(A) = 17. Tr(A²) = Tr(A)² − 2det(A) = 47. Tr(B) = 2 + 9 + 47 = 58.</details>

**DRILL-MATH-0569** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 27 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>162</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×27 = 162.</details>

**DRILL-MATH-0570** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>226.19</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−4) = 8. Area = π(3²) = 28.27 ⇒ integral = 226.19.</details>

**DRILL-MATH-0571** `[Complex Numbers · Easy]` — For z = 3(cos 45° + i sin 45°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^2) = 3^2 cos(90°) = 9 × 0.0000 = 0.000.</details>

**DRILL-MATH-0572** `[Error Analysis (Stats) · Easy]` — Five lab readings are [23, 28, 31, 36, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.35</strong> — Mean x̄ = 31.40. s = √[∑(xᵢ−x̄)² / 4] = 6.35.</details>

**DRILL-MATH-0573** `[Determinants · Easy]` — For A = [[4, 4], [1, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0357</strong> — det(A) = 4(8) − 4(1) = 28 ⇒ det(A⁻¹) = 1/28 = 0.0357.</details>

**DRILL-MATH-0574** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 2.1% and δB/B = 3.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.31</strong> — δZ/Z = √[(2×2.1)² + (3×3.5)²] = √[17.64 + 110.25] = 11.31%.</details>

**DRILL-MATH-0575** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 102 s (least count 0.5 s). If g has error 3.94%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.92</strong> — l = gT²/(4π²), %T = %t = (0.5/102)×100 = 0.49%. %l = 3.94 + 2×0.49 = 4.92%.</details>

**DRILL-MATH-0576** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, 4], [-1, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>26</strong> — Tr(A) = 3, det(A) = -6. Tr(A²) = Tr(A)² − 2det(A) = 21. Tr(B) = 2 + 3 + 21 = 26.</details>

**DRILL-MATH-0577** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 20 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>120</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×20 = 120.</details>

**DRILL-MATH-0578** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>351.86</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−4) = 7. Area = π(4²) = 50.27 ⇒ integral = 351.86.</details>

**DRILL-MATH-0579** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 13, 23, 25, 29]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.12</strong> — Mean x̄ = 20.00. s = √[∑(xᵢ−x̄)² / 4] = 8.12.</details>

**DRILL-MATH-0580** `[Determinants · Easy]` — For A = [[6, 2], [4, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0357</strong> — det(A) = 6(6) − 2(4) = 28 ⇒ det(A⁻¹) = 1/28 = 0.0357.</details>

**DRILL-MATH-0581** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 2.1% and δB/B = 0.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.57</strong> — δZ/Z = √[(2×2.1)² + (2×0.9)²] = √[17.64 + 3.24] = 4.57%.</details>

**DRILL-MATH-0582** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 143 s (least count 1.0 s). If g has error 3.8%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.20</strong> — l = gT²/(4π²), %T = %t = (1.0/143)×100 = 0.70%. %l = 3.8 + 2×0.70 = 5.20%.</details>

**DRILL-MATH-0583** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, 5], [-3, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-10</strong> — Tr(A) = 0, det(A) = 6. Tr(A²) = Tr(A)² − 2det(A) = -12. Tr(B) = 2 + 0 + -12 = -10.</details>

**DRILL-MATH-0584** `[Divergence Theorem · Easy]` — For F = 3(xî + yĵ + zk̂) and any closed surface enclosing volume V = 4 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>36</strong> — ∇·F = 3×3 = 9. By Gauss Divergence theorem, flux = ∭(9)dV = 9×4 = 36.</details>

**DRILL-MATH-0585** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>549.78</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−5) = 7. Area = π(5²) = 78.54 ⇒ integral = 549.78.</details>

**DRILL-MATH-0586** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 22, 28, 39, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.88</strong> — Mean x̄ = 28.40. s = √[∑(xᵢ−x̄)² / 4] = 10.88.</details>

**DRILL-MATH-0587** `[Determinants · Easy]` — For A = [[3, 4], [4, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.5000</strong> — det(A) = 3(6) − 4(4) = 2 ⇒ det(A⁻¹) = 1/2 = 0.5000.</details>

**DRILL-MATH-0588** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 2.7% and δB/B = 1.1%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.17</strong> — δZ/Z = √[(3×2.7)² + (1×1.1)²] = √[65.61 + 1.21] = 8.17%.</details>

**DRILL-MATH-0589** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 104 s (least count 0.5 s). If g has error 0.68%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.64</strong> — l = gT²/(4π²), %T = %t = (0.5/104)×100 = 0.48%. %l = 0.68 + 2×0.48 = 1.64%.</details>

**DRILL-MATH-0590** `[Matrices & Eigenvalues · Easy]` — Let A = [[0, -3], [-3, 6]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>62</strong> — Tr(A) = 6, det(A) = -9. Tr(A²) = Tr(A)² − 2det(A) = 54. Tr(B) = 2 + 6 + 54 = 62.</details>

**DRILL-MATH-0591** `[Divergence Theorem · Easy]` — For F = 7(xî + yĵ + zk̂) and any closed surface enclosing volume V = 4 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>84</strong> — ∇·F = 3×7 = 21. By Gauss Divergence theorem, flux = ∭(21)dV = 21×4 = 84.</details>

**DRILL-MATH-0592** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>351.86</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−3) = 7. Area = π(4²) = 50.27 ⇒ integral = 351.86.</details>

**DRILL-MATH-0593** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 20, 24, 26, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.81</strong> — Mean x̄ = 23.80. s = √[∑(xᵢ−x̄)² / 4] = 9.81.</details>

**DRILL-MATH-0594** `[Determinants · Easy]` — For A = [[2, 3], [6, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.1000</strong> — det(A) = 2(4) − 3(6) = -10 ⇒ det(A⁻¹) = 1/-10 = -0.1000.</details>

**DRILL-MATH-0595** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 2.8% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.00</strong> — δZ/Z = √[(2×2.8)² + (3×1.4)²] = √[31.36 + 17.64] = 7.00%.</details>

**DRILL-MATH-0596** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 92 s (least count 0.5 s). If g has error 3.41%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.50</strong> — l = gT²/(4π²), %T = %t = (0.5/92)×100 = 0.54%. %l = 3.41 + 2×0.54 = 4.50%.</details>

**DRILL-MATH-0597** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, -4], [3, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-18</strong> — Tr(A) = -4, det(A) = 16. Tr(A²) = Tr(A)² − 2det(A) = -16. Tr(B) = 2 + -4 + -16 = -18.</details>

**DRILL-MATH-0598** `[Divergence Theorem · Easy]` — For F = 8(xî + yĵ + zk̂) and any closed surface enclosing volume V = 3 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>72</strong> — ∇·F = 3×8 = 24. By Gauss Divergence theorem, flux = ∭(24)dV = 24×3 = 72.</details>

**DRILL-MATH-0599** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>125.66</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−5) = 10. Area = π(2²) = 12.57 ⇒ integral = 125.66.</details>

**DRILL-MATH-0600** `[Complex Numbers · Easy]` — For z = 3(cos 60° + i sin 60°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-27.000</strong> — De Moivre: Re(z^3) = 3^3 cos(180°) = 27 × -1.0000 = -27.000.</details>

**DRILL-MATH-0601** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 16, 20, 24, 35]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.56</strong> — Mean x̄ = 21.60. s = √[∑(xᵢ−x̄)² / 4] = 8.56.</details>

**DRILL-MATH-0602** `[Determinants · Easy]` — For A = [[6, 3], [0, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0417</strong> — det(A) = 6(4) − 3(0) = 24 ⇒ det(A⁻¹) = 1/24 = 0.0417.</details>

**DRILL-MATH-0603** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 1.9% and δB/B = 3.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.17</strong> — δZ/Z = √[(2×1.9)² + (1×3.5)²] = √[14.44 + 12.25] = 5.17%.</details>

**DRILL-MATH-0604** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 64 s (least count 1.0 s). If g has error 4.74%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.87</strong> — l = gT²/(4π²), %T = %t = (1.0/64)×100 = 1.56%. %l = 4.74 + 2×1.56 = 7.87%.</details>

**DRILL-MATH-0605** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, 1], [4, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>14</strong> — Tr(A) = -1, det(A) = -6. Tr(A²) = Tr(A)² − 2det(A) = 13. Tr(B) = 2 + -1 + 13 = 14.</details>

**DRILL-MATH-0606** `[Divergence Theorem · Easy]` — For F = 13(xî + yĵ + zk̂) and any closed surface enclosing volume V = 18 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>702</strong> — ∇·F = 3×13 = 39. By Gauss Divergence theorem, flux = ∭(39)dV = 39×18 = 702.</details>

**DRILL-MATH-0607** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>113.10</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−1) = 9. Area = π(2²) = 12.57 ⇒ integral = 113.10.</details>

**DRILL-MATH-0608** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 13, 14, 15, 22]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.96</strong> — Mean x̄ = 15.20. s = √[∑(xᵢ−x̄)² / 4] = 3.96.</details>

**DRILL-MATH-0609** `[Determinants · Easy]` — For A = [[6, 5], [5, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.0000</strong> — det(A) = 6(4) − 5(5) = -1 ⇒ det(A⁻¹) = 1/-1 = -1.0000.</details>

**DRILL-MATH-0610** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^1. Independent percentage uncertainties are δA/A = 1.7% and δB/B = 2.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.02</strong> — δZ/Z = √[(1×1.7)² + (1×2.5)²] = √[2.89 + 6.25] = 3.02%.</details>

**DRILL-MATH-0611** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 177 s (least count 1.0 s). If g has error 4.18%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.31</strong> — l = gT²/(4π²), %T = %t = (1.0/177)×100 = 0.56%. %l = 4.18 + 2×0.56 = 5.31%.</details>

**DRILL-MATH-0612** `[Matrices & Eigenvalues · Easy]` — Let A = [[1, -1], [0, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>24</strong> — Tr(A) = -4, det(A) = -5. Tr(A²) = Tr(A)² − 2det(A) = 26. Tr(B) = 2 + -4 + 26 = 24.</details>

**DRILL-MATH-0613** `[Divergence Theorem · Easy]` — For F = 7(xî + yĵ + zk̂) and any closed surface enclosing volume V = 9 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>189</strong> — ∇·F = 3×7 = 21. By Gauss Divergence theorem, flux = ∭(21)dV = 21×9 = 189.</details>

**DRILL-MATH-0614** `[Error Analysis (Stats) · Easy]` — Five lab readings are [21, 25, 28, 32, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.19</strong> — Mean x̄ = 28.60. s = √[∑(xᵢ−x̄)² / 4] = 6.19.</details>

**DRILL-MATH-0615** `[Determinants · Easy]` — For A = [[6, 1], [0, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0556</strong> — det(A) = 6(3) − 1(0) = 18 ⇒ det(A⁻¹) = 1/18 = 0.0556.</details>

**DRILL-MATH-0616** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^1. Independent percentage uncertainties are δA/A = 1.5% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.05</strong> — δZ/Z = √[(1×1.5)² + (1×1.4)²] = √[2.25 + 1.96] = 2.05%.</details>

**DRILL-MATH-0617** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 62 s (least count 1.0 s). If g has error 4.3%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.53</strong> — l = gT²/(4π²), %T = %t = (1.0/62)×100 = 1.61%. %l = 4.3 + 2×1.61 = 7.53%.</details>

**DRILL-MATH-0618** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, 4], [3, -1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>32</strong> — Tr(A) = -4, det(A) = -9. Tr(A²) = Tr(A)² − 2det(A) = 34. Tr(B) = 2 + -4 + 34 = 32.</details>

**DRILL-MATH-0619** `[Divergence Theorem · Easy]` — For F = 12(xî + yĵ + zk̂) and any closed surface enclosing volume V = 39 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1404</strong> — ∇·F = 3×12 = 36. By Gauss Divergence theorem, flux = ∭(36)dV = 36×39 = 1404.</details>

**DRILL-MATH-0620** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>311.02</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−4) = 11. Area = π(3²) = 28.27 ⇒ integral = 311.02.</details>

**DRILL-MATH-0621** `[Error Analysis (Stats) · Easy]` — Five lab readings are [19, 38, 40, 40, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.21</strong> — Mean x̄ = 35.40. s = √[∑(xᵢ−x̄)² / 4] = 9.21.</details>

**DRILL-MATH-0622** `[Determinants · Easy]` — For A = [[4, 6], [4, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0500</strong> — det(A) = 4(1) − 6(4) = -20 ⇒ det(A⁻¹) = 1/-20 = -0.0500.</details>

**DRILL-MATH-0623** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 2.4% and δB/B = 1.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.42</strong> — δZ/Z = √[(3×2.4)² + (1×1.8)²] = √[51.84 + 3.24] = 7.42%.</details>

**DRILL-MATH-0624** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 130 s (least count 1.0 s). If g has error 1.12%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.66</strong> — l = gT²/(4π²), %T = %t = (1.0/130)×100 = 0.77%. %l = 1.12 + 2×0.77 = 2.66%.</details>

**DRILL-MATH-0625** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, 4], [1, 6]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>58</strong> — Tr(A) = 8, det(A) = 8. Tr(A²) = Tr(A)² − 2det(A) = 48. Tr(B) = 2 + 8 + 48 = 58.</details>

**DRILL-MATH-0626** `[Divergence Theorem · Easy]` — For F = 10(xî + yĵ + zk̂) and any closed surface enclosing volume V = 30 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>900</strong> — ∇·F = 3×10 = 30. By Gauss Divergence theorem, flux = ∭(30)dV = 30×30 = 900.</details>

**DRILL-MATH-0627** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.56</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−2) = 11. Area = π(1²) = 3.14 ⇒ integral = 34.56.</details>

**DRILL-MATH-0628** `[Complex Numbers · Easy]` — For z = 1(cos 60° + i sin 60°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.000</strong> — De Moivre: Re(z^3) = 1^3 cos(180°) = 1 × -1.0000 = -1.000.</details>

**DRILL-MATH-0629** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 19, 20, 27, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.17</strong> — Mean x̄ = 23.20. s = √[∑(xᵢ−x̄)² / 4] = 11.17.</details>

**DRILL-MATH-0630** `[Determinants · Easy]` — For A = [[8, 2], [1, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0185</strong> — det(A) = 8(7) − 2(1) = 54 ⇒ det(A⁻¹) = 1/54 = 0.0185.</details>

**DRILL-MATH-0631** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 3.1% and δB/B = 3.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.95</strong> — δZ/Z = √[(1×3.1)² + (3×3.5)²] = √[9.61 + 110.25] = 10.95%.</details>

**DRILL-MATH-0632** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 134 s (least count 0.5 s). If g has error 4.19%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.94</strong> — l = gT²/(4π²), %T = %t = (0.5/134)×100 = 0.37%. %l = 4.19 + 2×0.37 = 4.94%.</details>

**DRILL-MATH-0633** `[Matrices & Eigenvalues · Easy]` — Let A = [[4, 0], [4, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>28</strong> — Tr(A) = 6, det(A) = 8. Tr(A²) = Tr(A)² − 2det(A) = 20. Tr(B) = 2 + 6 + 20 = 28.</details>

**DRILL-MATH-0634** `[Divergence Theorem · Easy]` — For F = 13(xî + yĵ + zk̂) and any closed surface enclosing volume V = 35 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1365</strong> — ∇·F = 3×13 = 39. By Gauss Divergence theorem, flux = ∭(39)dV = 39×35 = 1365.</details>

**DRILL-MATH-0635** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>863.94</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−8) = 11. Area = π(5²) = 78.54 ⇒ integral = 863.94.</details>

**DRILL-MATH-0636** `[Error Analysis (Stats) · Easy]` — Five lab readings are [18, 20, 23, 37, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.16</strong> — Mean x̄ = 27.60. s = √[∑(xᵢ−x̄)² / 4] = 10.16.</details>

**DRILL-MATH-0637** `[Determinants · Easy]` — For A = [[8, 0], [4, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0312</strong> — det(A) = 8(4) − 0(4) = 32 ⇒ det(A⁻¹) = 1/32 = 0.0312.</details>

**DRILL-MATH-0638** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 1.4% and δB/B = 0.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.94</strong> — δZ/Z = √[(2×1.4)² + (1×0.9)²] = √[7.84 + 0.81] = 2.94%.</details>

**DRILL-MATH-0639** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 113 s (least count 0.2 s). If g has error 2.23%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.58</strong> — l = gT²/(4π²), %T = %t = (0.2/113)×100 = 0.18%. %l = 2.23 + 2×0.18 = 2.58%.</details>

**DRILL-MATH-0640** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, 3], [0, 4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>42</strong> — Tr(A) = -1, det(A) = -20. Tr(A²) = Tr(A)² − 2det(A) = 41. Tr(B) = 2 + -1 + 41 = 42.</details>

**DRILL-MATH-0641** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 5 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>30</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×5 = 30.</details>

**DRILL-MATH-0642** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>75.40</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−1) = 6. Area = π(2²) = 12.57 ⇒ integral = 75.40.</details>

**DRILL-MATH-0643** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 30, 31, 35, 36]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.16</strong> — Mean x̄ = 28.60. s = √[∑(xᵢ−x̄)² / 4] = 10.16.</details>

**DRILL-MATH-0644** `[Determinants · Easy]` — For A = [[4, 3], [1, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.0000</strong> — det(A) = 4(1) − 3(1) = 1 ⇒ det(A⁻¹) = 1/1 = 1.0000.</details>

**DRILL-MATH-0645** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^1. Independent percentage uncertainties are δA/A = 0.9% and δB/B = 3.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.71</strong> — δZ/Z = √[(1×0.9)² + (1×3.6)²] = √[0.81 + 12.96] = 3.71%.</details>

**DRILL-MATH-0646** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 126 s (least count 1.0 s). If g has error 1.95%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.54</strong> — l = gT²/(4π²), %T = %t = (1.0/126)×100 = 0.79%. %l = 1.95 + 2×0.79 = 3.54%.</details>

**DRILL-MATH-0647** `[Matrices & Eigenvalues · Easy]` — Let A = [[-1, 0], [1, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>2</strong> — Tr(A) = -1, det(A) = 0. Tr(A²) = Tr(A)² − 2det(A) = 1. Tr(B) = 2 + -1 + 1 = 2.</details>

**DRILL-MATH-0648** `[Divergence Theorem · Easy]` — For F = 4(xî + yĵ + zk̂) and any closed surface enclosing volume V = 27 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>324</strong> — ∇·F = 3×4 = 12. By Gauss Divergence theorem, flux = ∭(12)dV = 12×27 = 324.</details>

**DRILL-MATH-0649** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>854.51</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−9) = 17. Area = π(4²) = 50.27 ⇒ integral = 854.51.</details>

**DRILL-MATH-0650** `[Complex Numbers · Easy]` — For z = 2(cos 60° + i sin 60°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.000</strong> — De Moivre: Re(z^5) = 2^5 cos(300°) = 32 × 0.5000 = 16.000.</details>

**DRILL-MATH-0651** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 14, 27, 31, 32]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.96</strong> — Mean x̄ = 23.60. s = √[∑(xᵢ−x̄)² / 4] = 8.96.</details>

**DRILL-MATH-0652** `[Determinants · Easy]` — For A = [[3, 2], [0, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1111</strong> — det(A) = 3(3) − 2(0) = 9 ⇒ det(A⁻¹) = 1/9 = 0.1111.</details>

**DRILL-MATH-0653** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 1.3% and δB/B = 1.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.85</strong> — δZ/Z = √[(1×1.3)² + (3×1.9)²] = √[1.69 + 32.49] = 5.85%.</details>

**DRILL-MATH-0654** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 130 s (least count 0.2 s). If g has error 0.65%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.96</strong> — l = gT²/(4π²), %T = %t = (0.2/130)×100 = 0.15%. %l = 0.65 + 2×0.15 = 0.96%.</details>

**DRILL-MATH-0655** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, -3], [1, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>10</strong> — Tr(A) = -6, det(A) = 11. Tr(A²) = Tr(A)² − 2det(A) = 14. Tr(B) = 2 + -6 + 14 = 10.</details>

**DRILL-MATH-0656** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>424.12</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−6) = 15. Area = π(3²) = 28.27 ⇒ integral = 424.12.</details>

**DRILL-MATH-0657** `[Complex Numbers · Easy]` — For z = 3(cos 90° + i sin 90°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>81.000</strong> — De Moivre: Re(z^4) = 3^4 cos(360°) = 81 × 1.0000 = 81.000.</details>

**DRILL-MATH-0658** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 23, 26, 28, 29]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.04</strong> — Mean x̄ = 24.00. s = √[∑(xᵢ−x̄)² / 4] = 6.04.</details>

**DRILL-MATH-0659** `[Determinants · Easy]` — For A = [[8, 0], [5, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0625</strong> — det(A) = 8(2) − 0(5) = 16 ⇒ det(A⁻¹) = 1/16 = 0.0625.</details>

**DRILL-MATH-0660** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 3.1% and δB/B = 2.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.84</strong> — δZ/Z = √[(1×3.1)² + (3×2.4)²] = √[9.61 + 51.84] = 7.84%.</details>

**DRILL-MATH-0661** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 102 s (least count 0.1 s). If g has error 4.51%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.71</strong> — l = gT²/(4π²), %T = %t = (0.1/102)×100 = 0.10%. %l = 4.51 + 2×0.10 = 4.71%.</details>

**DRILL-MATH-0662** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, -3], [-1, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>16</strong> — Tr(A) = -5, det(A) = 3. Tr(A²) = Tr(A)² − 2det(A) = 19. Tr(B) = 2 + -5 + 19 = 16.</details>

**DRILL-MATH-0663** `[Divergence Theorem · Easy]` — For F = 13(xî + yĵ + zk̂) and any closed surface enclosing volume V = 32 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1248</strong> — ∇·F = 3×13 = 39. By Gauss Divergence theorem, flux = ∭(39)dV = 39×32 = 1248.</details>

**DRILL-MATH-0664** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>706.86</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−5) = 9. Area = π(5²) = 78.54 ⇒ integral = 706.86.</details>

**DRILL-MATH-0665** `[Complex Numbers · Easy]` — For z = 3(cos 30° + i sin 30°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^3) = 3^3 cos(90°) = 27 × 0.0000 = 0.000.</details>

**DRILL-MATH-0666** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 16, 23, 29, 32]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.44</strong> — Mean x̄ = 22.40. s = √[∑(xᵢ−x̄)² / 4] = 8.44.</details>

**DRILL-MATH-0667** `[Determinants · Easy]` — For A = [[7, 0], [2, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0238</strong> — det(A) = 7(6) − 0(2) = 42 ⇒ det(A⁻¹) = 1/42 = 0.0238.</details>

**DRILL-MATH-0668** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 3.4% and δB/B = 1.1%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.05</strong> — δZ/Z = √[(1×3.4)² + (2×1.1)²] = √[11.56 + 4.84] = 4.05%.</details>

**DRILL-MATH-0669** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 104 s (least count 0.1 s). If g has error 0.85%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.04</strong> — l = gT²/(4π²), %T = %t = (0.1/104)×100 = 0.10%. %l = 0.85 + 2×0.10 = 1.04%.</details>

**DRILL-MATH-0670** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, -1], [5, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>28</strong> — Tr(A) = 7, det(A) = 15. Tr(A²) = Tr(A)² − 2det(A) = 19. Tr(B) = 2 + 7 + 19 = 28.</details>

**DRILL-MATH-0671** `[Divergence Theorem · Easy]` — For F = 1(xî + yĵ + zk̂) and any closed surface enclosing volume V = 12 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>36</strong> — ∇·F = 3×1 = 3. By Gauss Divergence theorem, flux = ∭(3)dV = 3×12 = 36.</details>

**DRILL-MATH-0672** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>188.50</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−9) = 15. Area = π(2²) = 12.57 ⇒ integral = 188.50.</details>

**DRILL-MATH-0673** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 19, 20, 40, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.25</strong> — Mean x̄ = 26.00. s = √[∑(xᵢ−x̄)² / 4] = 13.25.</details>

**DRILL-MATH-0674** `[Determinants · Easy]` — For A = [[6, 0], [5, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0238</strong> — det(A) = 6(7) − 0(5) = 42 ⇒ det(A⁻¹) = 1/42 = 0.0238.</details>

**DRILL-MATH-0675** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 3.1% and δB/B = 1.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.39</strong> — δZ/Z = √[(3×3.1)² + (1×1.3)²] = √[86.49 + 1.69] = 9.39%.</details>

**DRILL-MATH-0676** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 146 s (least count 0.1 s). If g has error 4.97%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.11</strong> — l = gT²/(4π²), %T = %t = (0.1/146)×100 = 0.07%. %l = 4.97 + 2×0.07 = 5.11%.</details>

**DRILL-MATH-0677** `[Matrices & Eigenvalues · Easy]` — Let A = [[1, 2], [4, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>22</strong> — Tr(A) = -1, det(A) = -10. Tr(A²) = Tr(A)² − 2det(A) = 21. Tr(B) = 2 + -1 + 21 = 22.</details>

**DRILL-MATH-0678** `[Divergence Theorem · Easy]` — For F = 7(xî + yĵ + zk̂) and any closed surface enclosing volume V = 17 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>357</strong> — ∇·F = 3×7 = 21. By Gauss Divergence theorem, flux = ∭(21)dV = 21×17 = 357.</details>

**DRILL-MATH-0679** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>113.10</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−3) = 9. Area = π(2²) = 12.57 ⇒ integral = 113.10.</details>

**DRILL-MATH-0680** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 13, 18, 26, 33]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.20</strong> — Mean x̄ = 20.20. s = √[∑(xᵢ−x̄)² / 4] = 9.20.</details>

**DRILL-MATH-0681** `[Determinants · Easy]` — For A = [[5, 2], [4, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0833</strong> — det(A) = 5(4) − 2(4) = 12 ⇒ det(A⁻¹) = 1/12 = 0.0833.</details>

**DRILL-MATH-0682** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 1.4% and δB/B = 1.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.31</strong> — δZ/Z = √[(1×1.4)² + (3×1.0)²] = √[1.96 + 9.00] = 3.31%.</details>

**DRILL-MATH-0683** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 64 s (least count 1.0 s). If g has error 0.94%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.06</strong> — l = gT²/(4π²), %T = %t = (1.0/64)×100 = 1.56%. %l = 0.94 + 2×1.56 = 4.06%.</details>

**DRILL-MATH-0684** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, -2], [-3, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>22</strong> — Tr(A) = -2, det(A) = -9. Tr(A²) = Tr(A)² − 2det(A) = 22. Tr(B) = 2 + -2 + 22 = 22.</details>

**DRILL-MATH-0685** `[Divergence Theorem · Easy]` — For F = 10(xî + yĵ + zk̂) and any closed surface enclosing volume V = 19 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>570</strong> — ∇·F = 3×10 = 30. By Gauss Divergence theorem, flux = ∭(30)dV = 30×19 = 570.</details>

**DRILL-MATH-0686** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 16, 24, 36, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.08</strong> — Mean x̄ = 25.60. s = √[∑(xᵢ−x̄)² / 4] = 11.08.</details>

**DRILL-MATH-0687** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 119 s (least count 0.2 s). If g has error 2.78%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.12</strong> — l = gT²/(4π²), %T = %t = (0.2/119)×100 = 0.17%. %l = 2.78 + 2×0.17 = 3.12%.</details>

**DRILL-MATH-0688** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, 5], [3, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>64</strong> — Tr(A) = 3, det(A) = -25. Tr(A²) = Tr(A)² − 2det(A) = 59. Tr(B) = 2 + 3 + 59 = 64.</details>

**DRILL-MATH-0689** `[Divergence Theorem · Easy]` — For F = 4(xî + yĵ + zk̂) and any closed surface enclosing volume V = 15 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>180</strong> — ∇·F = 3×4 = 12. By Gauss Divergence theorem, flux = ∭(12)dV = 12×15 = 180.</details>

**DRILL-MATH-0690** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>703.72</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−5) = 14. Area = π(4²) = 50.27 ⇒ integral = 703.72.</details>

**DRILL-MATH-0691** `[Error Analysis (Stats) · Easy]` — Five lab readings are [22, 25, 25, 30, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.69</strong> — Mean x̄ = 28.20. s = √[∑(xᵢ−x̄)² / 4] = 6.69.</details>

**DRILL-MATH-0692** `[Determinants · Easy]` — For A = [[4, 2], [5, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.1667</strong> — det(A) = 4(1) − 2(5) = -6 ⇒ det(A⁻¹) = 1/-6 = -0.1667.</details>

**DRILL-MATH-0693** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 2.0% and δB/B = 1.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.12</strong> — δZ/Z = √[(2×2.0)² + (1×1.0)²] = √[16.00 + 1.00] = 4.12%.</details>

**DRILL-MATH-0694** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 49 s (least count 0.2 s). If g has error 1.09%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.91</strong> — l = gT²/(4π²), %T = %t = (0.2/49)×100 = 0.41%. %l = 1.09 + 2×0.41 = 1.91%.</details>

**DRILL-MATH-0695** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, 3], [-1, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>4</strong> — Tr(A) = 0, det(A) = -1. Tr(A²) = Tr(A)² − 2det(A) = 2. Tr(B) = 2 + 0 + 2 = 4.</details>

**DRILL-MATH-0696** `[Divergence Theorem · Easy]` — For F = 15(xî + yĵ + zk̂) and any closed surface enclosing volume V = 35 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1575</strong> — ∇·F = 3×15 = 45. By Gauss Divergence theorem, flux = ∭(45)dV = 45×35 = 1575.</details>

**DRILL-MATH-0697** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>471.24</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−3) = 6. Area = π(5²) = 78.54 ⇒ integral = 471.24.</details>

**DRILL-MATH-0698** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 16, 23, 34, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.10</strong> — Mean x̄ = 24.40. s = √[∑(xᵢ−x̄)² / 4] = 12.10.</details>

**DRILL-MATH-0699** `[Determinants · Easy]` — For A = [[8, 4], [4, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1250</strong> — det(A) = 8(3) − 4(4) = 8 ⇒ det(A⁻¹) = 1/8 = 0.1250.</details>

**DRILL-MATH-0700** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 3.2% and δB/B = 1.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.07</strong> — δZ/Z = √[(2×3.2)² + (3×1.0)²] = √[40.96 + 9.00] = 7.07%.</details>

**DRILL-MATH-0701** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 97 s (least count 0.1 s). If g has error 3.39%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.60</strong> — l = gT²/(4π²), %T = %t = (0.1/97)×100 = 0.10%. %l = 3.39 + 2×0.10 = 3.60%.</details>

**DRILL-MATH-0702** `[Matrices & Eigenvalues · Easy]` — Let A = [[4, -2], [-4, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>44</strong> — Tr(A) = 6, det(A) = 0. Tr(A²) = Tr(A)² − 2det(A) = 36. Tr(B) = 2 + 6 + 36 = 44.</details>

**DRILL-MATH-0703** `[Divergence Theorem · Easy]` — For F = 8(xî + yĵ + zk̂) and any closed surface enclosing volume V = 30 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>720</strong> — ∇·F = 3×8 = 24. By Gauss Divergence theorem, flux = ∭(24)dV = 24×30 = 720.</details>

**DRILL-MATH-0704** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.99</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−1) = 7. Area = π(1²) = 3.14 ⇒ integral = 21.99.</details>

**DRILL-MATH-0705** `[Error Analysis (Stats) · Easy]` — Five lab readings are [18, 28, 30, 38, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.79</strong> — Mean x̄ = 30.80. s = √[∑(xᵢ−x̄)² / 4] = 8.79.</details>

**DRILL-MATH-0706** `[Determinants · Easy]` — For A = [[6, 1], [3, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0370</strong> — det(A) = 6(5) − 1(3) = 27 ⇒ det(A⁻¹) = 1/27 = 0.0370.</details>

**DRILL-MATH-0707** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 2.3% and δB/B = 2.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.79</strong> — δZ/Z = √[(2×2.3)² + (2×2.5)²] = √[21.16 + 25.00] = 6.79%.</details>

**DRILL-MATH-0708** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 108 s (least count 1.0 s). If g has error 0.85%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.70</strong> — l = gT²/(4π²), %T = %t = (1.0/108)×100 = 0.93%. %l = 0.85 + 2×0.93 = 2.70%.</details>

**DRILL-MATH-0709** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, 1], [-1, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>26</strong> — Tr(A) = -3, det(A) = -9. Tr(A²) = Tr(A)² − 2det(A) = 27. Tr(B) = 2 + -3 + 27 = 26.</details>

**DRILL-MATH-0710** `[Complex Numbers · Easy]` — For z = 3(cos 150° + i sin 150°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.500</strong> — De Moivre: Re(z^2) = 3^2 cos(300°) = 9 × 0.5000 = 4.500.</details>

**DRILL-MATH-0711** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 14, 19, 37, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.87</strong> — Mean x̄ = 24.20. s = √[∑(xᵢ−x̄)² / 4] = 12.87.</details>

**DRILL-MATH-0712** `[Determinants · Easy]` — For A = [[1, 5], [4, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0667</strong> — det(A) = 1(5) − 5(4) = -15 ⇒ det(A⁻¹) = 1/-15 = -0.0667.</details>

**DRILL-MATH-0713** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 1.9% and δB/B = 3.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.23</strong> — δZ/Z = √[(2×1.9)² + (1×3.6)²] = √[14.44 + 12.96] = 5.23%.</details>

**DRILL-MATH-0714** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 160 s (least count 0.5 s). If g has error 1.97%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.59</strong> — l = gT²/(4π²), %T = %t = (0.5/160)×100 = 0.31%. %l = 1.97 + 2×0.31 = 2.59%.</details>

**DRILL-MATH-0715** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, -2], [3, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-4</strong> — Tr(A) = -3, det(A) = 6. Tr(A²) = Tr(A)² − 2det(A) = -3. Tr(B) = 2 + -3 + -3 = -4.</details>

**DRILL-MATH-0716** `[Divergence Theorem · Easy]` — For F = 8(xî + yĵ + zk̂) and any closed surface enclosing volume V = 25 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>600</strong> — ∇·F = 3×8 = 24. By Gauss Divergence theorem, flux = ∭(24)dV = 24×25 = 600.</details>

**DRILL-MATH-0717** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (1x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>226.19</strong> — ∂Q/∂x − ∂P/∂y = 1 − (−7) = 8. Area = π(3²) = 28.27 ⇒ integral = 226.19.</details>

**DRILL-MATH-0718** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 24, 25, 28, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.01</strong> — Mean x̄ = 25.40. s = √[∑(xᵢ−x̄)² / 4] = 10.01.</details>

**DRILL-MATH-0719** `[Determinants · Easy]` — For A = [[3, 4], [0, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.3333</strong> — det(A) = 3(1) − 4(0) = 3 ⇒ det(A⁻¹) = 1/3 = 0.3333.</details>

**DRILL-MATH-0720** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 0.8% and δB/B = 3.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.77</strong> — δZ/Z = √[(3×0.8)² + (3×3.5)²] = √[5.76 + 110.25] = 10.77%.</details>

**DRILL-MATH-0721** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 176 s (least count 0.1 s). If g has error 3.34%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.45</strong> — l = gT²/(4π²), %T = %t = (0.1/176)×100 = 0.06%. %l = 3.34 + 2×0.06 = 3.45%.</details>

**DRILL-MATH-0722** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, 3], [3, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>28</strong> — Tr(A) = 0, det(A) = -13. Tr(A²) = Tr(A)² − 2det(A) = 26. Tr(B) = 2 + 0 + 26 = 28.</details>

**DRILL-MATH-0723** `[Divergence Theorem · Easy]` — For F = 8(xî + yĵ + zk̂) and any closed surface enclosing volume V = 12 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>288</strong> — ∇·F = 3×8 = 24. By Gauss Divergence theorem, flux = ∭(24)dV = 24×12 = 288.</details>

**DRILL-MATH-0724** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>28.27</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−4) = 9. Area = π(1²) = 3.14 ⇒ integral = 28.27.</details>

**DRILL-MATH-0725** `[Complex Numbers · Easy]` — For z = 1(cos 90° + i sin 90°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.000</strong> — De Moivre: Re(z^2) = 1^2 cos(180°) = 1 × -1.0000 = -1.000.</details>

**DRILL-MATH-0726** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 17, 27, 28, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.01</strong> — Mean x̄ = 25.40. s = √[∑(xᵢ−x̄)² / 4] = 10.01.</details>

**DRILL-MATH-0727** `[Determinants · Easy]` — For A = [[2, 0], [6, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0625</strong> — det(A) = 2(8) − 0(6) = 16 ⇒ det(A⁻¹) = 1/16 = 0.0625.</details>

**DRILL-MATH-0728** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 2.8% and δB/B = 3.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.26</strong> — δZ/Z = √[(3×2.8)² + (1×3.9)²] = √[70.56 + 15.21] = 9.26%.</details>

**DRILL-MATH-0729** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 110 s (least count 0.2 s). If g has error 2.23%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.59</strong> — l = gT²/(4π²), %T = %t = (0.2/110)×100 = 0.18%. %l = 2.23 + 2×0.18 = 2.59%.</details>

**DRILL-MATH-0730** `[Matrices & Eigenvalues · Easy]` — Let A = [[-1, 1], [-2, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>10</strong> — Tr(A) = -5, det(A) = 6. Tr(A²) = Tr(A)² − 2det(A) = 13. Tr(B) = 2 + -5 + 13 = 10.</details>

**DRILL-MATH-0731** `[Divergence Theorem · Easy]` — For F = 5(xî + yĵ + zk̂) and any closed surface enclosing volume V = 22 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>330</strong> — ∇·F = 3×5 = 15. By Gauss Divergence theorem, flux = ∭(15)dV = 15×22 = 330.</details>

**DRILL-MATH-0732** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>552.92</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−8) = 11. Area = π(4²) = 50.27 ⇒ integral = 552.92.</details>

**DRILL-MATH-0733** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 20, 20, 21, 21]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.39</strong> — Mean x̄ = 19.00. s = √[∑(xᵢ−x̄)² / 4] = 3.39.</details>

**DRILL-MATH-0734** `[Determinants · Easy]` — For A = [[8, 1], [5, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0526</strong> — det(A) = 8(3) − 1(5) = 19 ⇒ det(A⁻¹) = 1/19 = 0.0526.</details>

**DRILL-MATH-0735** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 1.0% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.97</strong> — δZ/Z = √[(1×1.0)² + (2×1.4)²] = √[1.00 + 7.84] = 2.97%.</details>

**DRILL-MATH-0736** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 71 s (least count 0.2 s). If g has error 3.07%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.63</strong> — l = gT²/(4π²), %T = %t = (0.2/71)×100 = 0.28%. %l = 3.07 + 2×0.28 = 3.63%.</details>

**DRILL-MATH-0737** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 2], [3, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>62</strong> — Tr(A) = 8, det(A) = 6. Tr(A²) = Tr(A)² − 2det(A) = 52. Tr(B) = 2 + 8 + 52 = 62.</details>

**DRILL-MATH-0738** `[Divergence Theorem · Easy]` — For F = 11(xî + yĵ + zk̂) and any closed surface enclosing volume V = 8 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>264</strong> — ∇·F = 3×11 = 33. By Gauss Divergence theorem, flux = ∭(33)dV = 33×8 = 264.</details>

**DRILL-MATH-0739** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 28, 28, 29, 35]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.14</strong> — Mean x̄ = 26.60. s = √[∑(xᵢ−x̄)² / 4] = 8.14.</details>

**DRILL-MATH-0740** `[Determinants · Easy]` — For A = [[6, 5], [3, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0370</strong> — det(A) = 6(7) − 5(3) = 27 ⇒ det(A⁻¹) = 1/27 = 0.0370.</details>

**DRILL-MATH-0741** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 1.1% and δB/B = 2.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.28</strong> — δZ/Z = √[(1×1.1)² + (3×2.4)²] = √[1.21 + 51.84] = 7.28%.</details>

**DRILL-MATH-0742** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 64 s (least count 0.2 s). If g has error 3.5%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.12</strong> — l = gT²/(4π²), %T = %t = (0.2/64)×100 = 0.31%. %l = 3.5 + 2×0.31 = 4.12%.</details>

**DRILL-MATH-0743** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, -1], [-2, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>14</strong> — Tr(A) = 0, det(A) = -6. Tr(A²) = Tr(A)² − 2det(A) = 12. Tr(B) = 2 + 0 + 12 = 14.</details>

**DRILL-MATH-0744** `[Divergence Theorem · Easy]` — For F = 11(xî + yĵ + zk̂) and any closed surface enclosing volume V = 25 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>825</strong> — ∇·F = 3×11 = 33. By Gauss Divergence theorem, flux = ∭(33)dV = 33×25 = 825.</details>

**DRILL-MATH-0745** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 20, 29, 29, 36]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.67</strong> — Mean x̄ = 25.00. s = √[∑(xᵢ−x̄)² / 4] = 9.67.</details>

**DRILL-MATH-0746** `[Determinants · Easy]` — For A = [[4, 3], [6, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1000</strong> — det(A) = 4(7) − 3(6) = 10 ⇒ det(A⁻¹) = 1/10 = 0.1000.</details>

**DRILL-MATH-0747** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 2.4% and δB/B = 1.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.09</strong> — δZ/Z = √[(2×2.4)² + (1×1.7)²] = √[23.04 + 2.89] = 5.09%.</details>

**DRILL-MATH-0748** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 88 s (least count 0.1 s). If g has error 4.59%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.82</strong> — l = gT²/(4π²), %T = %t = (0.1/88)×100 = 0.11%. %l = 4.59 + 2×0.11 = 4.82%.</details>

**DRILL-MATH-0749** `[Matrices & Eigenvalues · Easy]` — Let A = [[-1, -2], [4, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-2</strong> — Tr(A) = 2, det(A) = 5. Tr(A²) = Tr(A)² − 2det(A) = -6. Tr(B) = 2 + 2 + -6 = -2.</details>

**DRILL-MATH-0750** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>502.65</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−4) = 10. Area = π(4²) = 50.27 ⇒ integral = 502.65.</details>

**DRILL-MATH-0751** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 22, 28, 32, 33]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.52</strong> — Mean x̄ = 26.00. s = √[∑(xᵢ−x̄)² / 4] = 7.52.</details>

**DRILL-MATH-0752** `[Determinants · Easy]` — For A = [[6, 3], [4, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0417</strong> — det(A) = 6(6) − 3(4) = 24 ⇒ det(A⁻¹) = 1/24 = 0.0417.</details>

**DRILL-MATH-0753** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 3.6% and δB/B = 3.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.74</strong> — δZ/Z = √[(2×3.6)² + (3×3.9)²] = √[51.84 + 136.89] = 13.74%.</details>

**DRILL-MATH-0754** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 31 s (least count 0.2 s). If g has error 0.68%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.97</strong> — l = gT²/(4π²), %T = %t = (0.2/31)×100 = 0.65%. %l = 0.68 + 2×0.65 = 1.97%.</details>

**DRILL-MATH-0755** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, 2], [-3, -1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>2</strong> — Tr(A) = -5, det(A) = 10. Tr(A²) = Tr(A)² − 2det(A) = 5. Tr(B) = 2 + -5 + 5 = 2.</details>

**DRILL-MATH-0756** `[Divergence Theorem · Easy]` — For F = 4(xî + yĵ + zk̂) and any closed surface enclosing volume V = 9 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>108</strong> — ∇·F = 3×4 = 12. By Gauss Divergence theorem, flux = ∭(12)dV = 12×9 = 108.</details>

**DRILL-MATH-0757** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (1x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>452.39</strong> — ∂Q/∂x − ∂P/∂y = 1 − (−8) = 9. Area = π(4²) = 50.27 ⇒ integral = 452.39.</details>

**DRILL-MATH-0758** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 16, 19, 21, 22]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.36</strong> — Mean x̄ = 18.40. s = √[∑(xᵢ−x̄)² / 4] = 3.36.</details>

**DRILL-MATH-0759** `[Determinants · Easy]` — For A = [[8, 3], [3, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1429</strong> — det(A) = 8(2) − 3(3) = 7 ⇒ det(A⁻¹) = 1/7 = 0.1429.</details>

**DRILL-MATH-0760** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 1.1% and δB/B = 2.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.57</strong> — δZ/Z = √[(2×1.1)² + (2×2.0)²] = √[4.84 + 16.00] = 4.57%.</details>

**DRILL-MATH-0761** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 82 s (least count 0.1 s). If g has error 3.43%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.67</strong> — l = gT²/(4π²), %T = %t = (0.1/82)×100 = 0.12%. %l = 3.43 + 2×0.12 = 3.67%.</details>

**DRILL-MATH-0762** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 5], [-1, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>34</strong> — Tr(A) = 6, det(A) = 5. Tr(A²) = Tr(A)² − 2det(A) = 26. Tr(B) = 2 + 6 + 26 = 34.</details>

**DRILL-MATH-0763** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>138.23</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−5) = 11. Area = π(2²) = 12.57 ⇒ integral = 138.23.</details>

**DRILL-MATH-0764** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 23, 34, 37, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.47</strong> — Mean x̄ = 29.80. s = √[∑(xᵢ−x̄)² / 4] = 10.47.</details>

**DRILL-MATH-0765** `[Determinants · Easy]` — For A = [[4, 5], [6, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.1667</strong> — det(A) = 4(6) − 5(6) = -6 ⇒ det(A⁻¹) = 1/-6 = -0.1667.</details>

**DRILL-MATH-0766** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 1.1% and δB/B = 2.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.97</strong> — δZ/Z = √[(2×1.1)² + (3×2.9)²] = √[4.84 + 75.69] = 8.97%.</details>

**DRILL-MATH-0767** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 119 s (least count 0.1 s). If g has error 4.77%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.94</strong> — l = gT²/(4π²), %T = %t = (0.1/119)×100 = 0.08%. %l = 4.77 + 2×0.08 = 4.94%.</details>

**DRILL-MATH-0768** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, 5], [-4, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-2</strong> — Tr(A) = 7, det(A) = 30. Tr(A²) = Tr(A)² − 2det(A) = -11. Tr(B) = 2 + 7 + -11 = -2.</details>

**DRILL-MATH-0769** `[Divergence Theorem · Easy]` — For F = 12(xî + yĵ + zk̂) and any closed surface enclosing volume V = 40 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1440</strong> — ∇·F = 3×12 = 36. By Gauss Divergence theorem, flux = ∭(36)dV = 36×40 = 1440.</details>

**DRILL-MATH-0770** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 15, 15, 17, 27]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.37</strong> — Mean x̄ = 17.60. s = √[∑(xᵢ−x̄)² / 4] = 5.37.</details>

**DRILL-MATH-0771** `[Determinants · Easy]` — For A = [[6, 1], [0, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0833</strong> — det(A) = 6(2) − 1(0) = 12 ⇒ det(A⁻¹) = 1/12 = 0.0833.</details>

**DRILL-MATH-0772** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 0.7% and δB/B = 3.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.42</strong> — δZ/Z = √[(1×0.7)² + (3×3.8)²] = √[0.49 + 129.96] = 11.42%.</details>

**DRILL-MATH-0773** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 97 s (least count 0.1 s). If g has error 2.82%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.03</strong> — l = gT²/(4π²), %T = %t = (0.1/97)×100 = 0.10%. %l = 2.82 + 2×0.10 = 3.03%.</details>

**DRILL-MATH-0774** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, 3], [-2, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>2</strong> — Tr(A) = -4, det(A) = 6. Tr(A²) = Tr(A)² − 2det(A) = 4. Tr(B) = 2 + -4 + 4 = 2.</details>

**DRILL-MATH-0775** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 13, 15, 18, 28]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.67</strong> — Mean x̄ = 17.00. s = √[∑(xᵢ−x̄)² / 4] = 6.67.</details>

**DRILL-MATH-0776** `[Determinants · Easy]` — For A = [[4, 1], [1, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0370</strong> — det(A) = 4(7) − 1(1) = 27 ⇒ det(A⁻¹) = 1/27 = 0.0370.</details>

**DRILL-MATH-0777** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 0.9% and δB/B = 3.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.54</strong> — δZ/Z = √[(2×0.9)² + (3×3.8)²] = √[3.24 + 129.96] = 11.54%.</details>

**DRILL-MATH-0778** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 77 s (least count 0.5 s). If g has error 1.79%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.09</strong> — l = gT²/(4π²), %T = %t = (0.5/77)×100 = 0.65%. %l = 1.79 + 2×0.65 = 3.09%.</details>

**DRILL-MATH-0779** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, -3], [3, 4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>10</strong> — Tr(A) = 6, det(A) = 17. Tr(A²) = Tr(A)² − 2det(A) = 2. Tr(B) = 2 + 6 + 2 = 10.</details>

**DRILL-MATH-0780** `[Divergence Theorem · Easy]` — For F = 3(xî + yĵ + zk̂) and any closed surface enclosing volume V = 3 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>27</strong> — ∇·F = 3×3 = 9. By Gauss Divergence theorem, flux = ∭(9)dV = 9×3 = 27.</details>

**DRILL-MATH-0781** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>552.92</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−2) = 11. Area = π(4²) = 50.27 ⇒ integral = 552.92.</details>

**DRILL-MATH-0782** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 17, 18, 37, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.69</strong> — Mean x̄ = 24.80. s = √[∑(xᵢ−x̄)² / 4] = 11.69.</details>

**DRILL-MATH-0783** `[Determinants · Easy]` — For A = [[3, 0], [2, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0667</strong> — det(A) = 3(5) − 0(2) = 15 ⇒ det(A⁻¹) = 1/15 = 0.0667.</details>

**DRILL-MATH-0784** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 3.6% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.34</strong> — δZ/Z = √[(2×3.6)² + (3×1.4)²] = √[51.84 + 17.64] = 8.34%.</details>

**DRILL-MATH-0785** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 107 s (least count 0.1 s). If g has error 0.54%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.73</strong> — l = gT²/(4π²), %T = %t = (0.1/107)×100 = 0.09%. %l = 0.54 + 2×0.09 = 0.73%.</details>

**DRILL-MATH-0786** `[Matrices & Eigenvalues · Easy]` — Let A = [[0, -1], [3, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-2</strong> — Tr(A) = 1, det(A) = 3. Tr(A²) = Tr(A)² − 2det(A) = -5. Tr(B) = 2 + 1 + -5 = -2.</details>

**DRILL-MATH-0787** `[Divergence Theorem · Easy]` — For F = 1(xî + yĵ + zk̂) and any closed surface enclosing volume V = 38 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>114</strong> — ∇·F = 3×1 = 3. By Gauss Divergence theorem, flux = ∭(3)dV = 3×38 = 114.</details>

**DRILL-MATH-0788** `[Error Analysis (Stats) · Easy]` — Five lab readings are [17, 17, 27, 39, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.01</strong> — Mean x̄ = 27.80. s = √[∑(xᵢ−x̄)² / 4] = 11.01.</details>

**DRILL-MATH-0789** `[Determinants · Easy]` — For A = [[5, 3], [2, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0526</strong> — det(A) = 5(5) − 3(2) = 19 ⇒ det(A⁻¹) = 1/19 = 0.0526.</details>

**DRILL-MATH-0790** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 3.6% and δB/B = 3.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.18</strong> — δZ/Z = √[(2×3.6)² + (2×3.6)²] = √[51.84 + 51.84] = 10.18%.</details>

**DRILL-MATH-0791** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 94 s (least count 0.5 s). If g has error 1.38%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.44</strong> — l = gT²/(4π²), %T = %t = (0.5/94)×100 = 0.53%. %l = 1.38 + 2×0.53 = 2.44%.</details>

**DRILL-MATH-0792** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, -2], [-4, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>50</strong> — Tr(A) = -2, det(A) = -23. Tr(A²) = Tr(A)² − 2det(A) = 50. Tr(B) = 2 + -2 + 50 = 50.</details>

**DRILL-MATH-0793** `[Divergence Theorem · Easy]` — For F = 10(xî + yĵ + zk̂) and any closed surface enclosing volume V = 16 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>480</strong> — ∇·F = 3×10 = 30. By Gauss Divergence theorem, flux = ∭(30)dV = 30×16 = 480.</details>

**DRILL-MATH-0794** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>87.96</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−5) = 7. Area = π(2²) = 12.57 ⇒ integral = 87.96.</details>

**DRILL-MATH-0795** `[Error Analysis (Stats) · Easy]` — Five lab readings are [21, 24, 29, 34, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.64</strong> — Mean x̄ = 29.60. s = √[∑(xᵢ−x̄)² / 4] = 7.64.</details>

**DRILL-MATH-0796** `[Determinants · Easy]` — For A = [[1, 3], [4, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.1667</strong> — det(A) = 1(6) − 3(4) = -6 ⇒ det(A⁻¹) = 1/-6 = -0.1667.</details>

**DRILL-MATH-0797** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 3.5% and δB/B = 0.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.23</strong> — δZ/Z = √[(2×3.5)² + (2×0.9)²] = √[49.00 + 3.24] = 7.23%.</details>

**DRILL-MATH-0798** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 54 s (least count 0.2 s). If g has error 0.67%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.41</strong> — l = gT²/(4π²), %T = %t = (0.2/54)×100 = 0.37%. %l = 0.67 + 2×0.37 = 1.41%.</details>

**DRILL-MATH-0799** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, -1], [2, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>10</strong> — Tr(A) = -1, det(A) = -4. Tr(A²) = Tr(A)² − 2det(A) = 9. Tr(B) = 2 + -1 + 9 = 10.</details>

**DRILL-MATH-0800** `[Divergence Theorem · Easy]` — For F = 10(xî + yĵ + zk̂) and any closed surface enclosing volume V = 7 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>210</strong> — ∇·F = 3×10 = 30. By Gauss Divergence theorem, flux = ∭(30)dV = 30×7 = 210.</details>

**DRILL-MATH-0801** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 20, 21, 29, 31]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.96</strong> — Mean x̄ = 23.00. s = √[∑(xᵢ−x̄)² / 4] = 6.96.</details>

**DRILL-MATH-0802** `[Determinants · Easy]` — For A = [[7, 3], [4, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0270</strong> — det(A) = 7(7) − 3(4) = 37 ⇒ det(A⁻¹) = 1/37 = 0.0270.</details>

**DRILL-MATH-0803** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 2.6% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.91</strong> — δZ/Z = √[(2×2.6)² + (2×1.4)²] = √[27.04 + 7.84] = 5.91%.</details>

**DRILL-MATH-0804** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 178 s (least count 1.0 s). If g has error 1.5%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.62</strong> — l = gT²/(4π²), %T = %t = (1.0/178)×100 = 0.56%. %l = 1.5 + 2×0.56 = 2.62%.</details>

**DRILL-MATH-0805** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, -1], [3, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>50</strong> — Tr(A) = 9, det(A) = 21. Tr(A²) = Tr(A)² − 2det(A) = 39. Tr(B) = 2 + 9 + 39 = 50.</details>

**DRILL-MATH-0806** `[Divergence Theorem · Easy]` — For F = 14(xî + yĵ + zk̂) and any closed surface enclosing volume V = 14 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>588</strong> — ∇·F = 3×14 = 42. By Gauss Divergence theorem, flux = ∭(42)dV = 42×14 = 588.</details>

**DRILL-MATH-0807** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>138.23</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−8) = 11. Area = π(2²) = 12.57 ⇒ integral = 138.23.</details>

**DRILL-MATH-0808** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 18, 34, 36, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.25</strong> — Mean x̄ = 28.00. s = √[∑(xᵢ−x̄)² / 4] = 12.25.</details>

**DRILL-MATH-0809** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 1.1% and δB/B = 3.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.49</strong> — δZ/Z = √[(1×1.1)² + (2×3.2)²] = √[1.21 + 40.96] = 6.49%.</details>

**DRILL-MATH-0810** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 114 s (least count 0.2 s). If g has error 0.71%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.06</strong> — l = gT²/(4π²), %T = %t = (0.2/114)×100 = 0.18%. %l = 0.71 + 2×0.18 = 1.06%.</details>

**DRILL-MATH-0811** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, 3], [-1, -1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>8</strong> — Tr(A) = 2, det(A) = 0. Tr(A²) = Tr(A)² − 2det(A) = 4. Tr(B) = 2 + 2 + 4 = 8.</details>

**DRILL-MATH-0812** `[Divergence Theorem · Easy]` — For F = 12(xî + yĵ + zk̂) and any closed surface enclosing volume V = 5 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>180</strong> — ∇·F = 3×12 = 36. By Gauss Divergence theorem, flux = ∭(36)dV = 36×5 = 180.</details>

**DRILL-MATH-0813** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (1x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>628.32</strong> — ∂Q/∂x − ∂P/∂y = 1 − (−7) = 8. Area = π(5²) = 78.54 ⇒ integral = 628.32.</details>

**DRILL-MATH-0814** `[Complex Numbers · Easy]` — For z = 4(cos 150° + i sin 150°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.000</strong> — De Moivre: Re(z^2) = 4^2 cos(300°) = 16 × 0.5000 = 8.000.</details>

**DRILL-MATH-0815** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 20, 26, 28, 34]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.67</strong> — Mean x̄ = 24.40. s = √[∑(xᵢ−x̄)² / 4] = 7.67.</details>

**DRILL-MATH-0816** `[Determinants · Easy]` — For A = [[2, 3], [1, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2000</strong> — det(A) = 2(4) − 3(1) = 5 ⇒ det(A⁻¹) = 1/5 = 0.2000.</details>

**DRILL-MATH-0817** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^1. Independent percentage uncertainties are δA/A = 3.4% and δB/B = 0.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.45</strong> — δZ/Z = √[(1×3.4)² + (1×0.6)²] = √[11.56 + 0.36] = 3.45%.</details>

**DRILL-MATH-0818** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 38 s (least count 1.0 s). If g has error 3.46%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.72</strong> — l = gT²/(4π²), %T = %t = (1.0/38)×100 = 2.63%. %l = 3.46 + 2×2.63 = 8.72%.</details>

**DRILL-MATH-0819** `[Matrices & Eigenvalues · Easy]` — Let A = [[0, 5], [4, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>62</strong> — Tr(A) = -5, det(A) = -20. Tr(A²) = Tr(A)² − 2det(A) = 65. Tr(B) = 2 + -5 + 65 = 62.</details>

**DRILL-MATH-0820** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>87.96</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−1) = 7. Area = π(2²) = 12.57 ⇒ integral = 87.96.</details>

**DRILL-MATH-0821** `[Complex Numbers · Easy]` — For z = 2(cos 90° + i sin 90°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.000</strong> — De Moivre: Re(z^4) = 2^4 cos(360°) = 16 × 1.0000 = 16.000.</details>

**DRILL-MATH-0822** `[Error Analysis (Stats) · Easy]` — Five lab readings are [22, 31, 34, 34, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.57</strong> — Mean x̄ = 32.20. s = √[∑(xᵢ−x̄)² / 4] = 6.57.</details>

**DRILL-MATH-0823** `[Determinants · Easy]` — For A = [[7, 3], [2, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0278</strong> — det(A) = 7(6) − 3(2) = 36 ⇒ det(A⁻¹) = 1/36 = 0.0278.</details>

**DRILL-MATH-0824** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 1.8% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.58</strong> — δZ/Z = √[(3×1.8)² + (1×1.4)²] = √[29.16 + 1.96] = 5.58%.</details>

**DRILL-MATH-0825** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 30 s (least count 0.2 s). If g has error 0.61%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.94</strong> — l = gT²/(4π²), %T = %t = (0.2/30)×100 = 0.67%. %l = 0.61 + 2×0.67 = 1.94%.</details>

**DRILL-MATH-0826** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, 2], [-1, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>34</strong> — Tr(A) = 7, det(A) = 12. Tr(A²) = Tr(A)² − 2det(A) = 25. Tr(B) = 2 + 7 + 25 = 34.</details>

**DRILL-MATH-0827** `[Divergence Theorem · Easy]` — For F = 10(xî + yĵ + zk̂) and any closed surface enclosing volume V = 9 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>270</strong> — ∇·F = 3×10 = 30. By Gauss Divergence theorem, flux = ∭(30)dV = 30×9 = 270.</details>

**DRILL-MATH-0828** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 19, 34, 35, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.41</strong> — Mean x̄ = 27.60. s = √[∑(xᵢ−x̄)² / 4] = 11.41.</details>

**DRILL-MATH-0829** `[Determinants · Easy]` — For A = [[6, 0], [5, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0208</strong> — det(A) = 6(8) − 0(5) = 48 ⇒ det(A⁻¹) = 1/48 = 0.0208.</details>

**DRILL-MATH-0830** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 1.1% and δB/B = 1.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.20</strong> — δZ/Z = √[(1×1.1)² + (2×1.5)²] = √[1.21 + 9.00] = 3.20%.</details>

**DRILL-MATH-0831** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 170 s (least count 0.2 s). If g has error 3.34%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.58</strong> — l = gT²/(4π²), %T = %t = (0.2/170)×100 = 0.12%. %l = 3.34 + 2×0.12 = 3.58%.</details>

**DRILL-MATH-0832** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, -4], [3, -1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-16</strong> — Tr(A) = 1, det(A) = 10. Tr(A²) = Tr(A)² − 2det(A) = -19. Tr(B) = 2 + 1 + -19 = -16.</details>

**DRILL-MATH-0833** `[Divergence Theorem · Easy]` — For F = 11(xî + yĵ + zk̂) and any closed surface enclosing volume V = 6 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>198</strong> — ∇·F = 3×11 = 33. By Gauss Divergence theorem, flux = ∭(33)dV = 33×6 = 198.</details>

**DRILL-MATH-0834** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−2y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>452.39</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−2) = 9. Area = π(4²) = 50.27 ⇒ integral = 452.39.</details>

**DRILL-MATH-0835** `[Error Analysis (Stats) · Easy]` — Five lab readings are [22, 30, 33, 34, 36]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.48</strong> — Mean x̄ = 31.00. s = √[∑(xᵢ−x̄)² / 4] = 5.48.</details>

**DRILL-MATH-0836** `[Determinants · Easy]` — For A = [[6, 5], [4, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2500</strong> — det(A) = 6(4) − 5(4) = 4 ⇒ det(A⁻¹) = 1/4 = 0.2500.</details>

**DRILL-MATH-0837** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 2.4% and δB/B = 2.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.90</strong> — δZ/Z = √[(2×2.4)² + (3×2.5)²] = √[23.04 + 56.25] = 8.90%.</details>

**DRILL-MATH-0838** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 64 s (least count 0.2 s). If g has error 4.8%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.42</strong> — l = gT²/(4π²), %T = %t = (0.2/64)×100 = 0.31%. %l = 4.8 + 2×0.31 = 5.42%.</details>

**DRILL-MATH-0839** `[Matrices & Eigenvalues · Easy]` — Let A = [[1, 0], [3, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>24</strong> — Tr(A) = -4, det(A) = -5. Tr(A²) = Tr(A)² − 2det(A) = 26. Tr(B) = 2 + -4 + 26 = 24.</details>

**DRILL-MATH-0840** `[Divergence Theorem · Easy]` — For F = 8(xî + yĵ + zk̂) and any closed surface enclosing volume V = 31 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>744</strong> — ∇·F = 3×8 = 24. By Gauss Divergence theorem, flux = ∭(24)dV = 24×31 = 744.</details>

**DRILL-MATH-0841** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>31.42</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−7) = 10. Area = π(1²) = 3.14 ⇒ integral = 31.42.</details>

**DRILL-MATH-0842** `[Complex Numbers · Easy]` — For z = 4(cos 30° + i sin 30°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.000</strong> — De Moivre: Re(z^2) = 4^2 cos(60°) = 16 × 0.5000 = 8.000.</details>

**DRILL-MATH-0843** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 15, 17, 21, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.30</strong> — Mean x̄ = 20.00. s = √[∑(xᵢ−x̄)² / 4] = 10.30.</details>

**DRILL-MATH-0844** `[Determinants · Easy]` — For A = [[7, 4], [4, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.5000</strong> — det(A) = 7(2) − 4(4) = -2 ⇒ det(A⁻¹) = 1/-2 = -0.5000.</details>

**DRILL-MATH-0845** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 2.9% and δB/B = 3.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.03</strong> — δZ/Z = √[(1×2.9)² + (3×3.2)²] = √[8.41 + 92.16] = 10.03%.</details>

**DRILL-MATH-0846** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 157 s (least count 0.2 s). If g has error 1.6%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.85</strong> — l = gT²/(4π²), %T = %t = (0.2/157)×100 = 0.13%. %l = 1.6 + 2×0.13 = 1.85%.</details>

**DRILL-MATH-0847** `[Matrices & Eigenvalues · Easy]` — Let A = [[-1, 4], [-1, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>14</strong> — Tr(A) = -6, det(A) = 9. Tr(A²) = Tr(A)² − 2det(A) = 18. Tr(B) = 2 + -6 + 18 = 14.</details>

**DRILL-MATH-0848** `[Divergence Theorem · Easy]` — For F = 15(xî + yĵ + zk̂) and any closed surface enclosing volume V = 31 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1395</strong> — ∇·F = 3×15 = 45. By Gauss Divergence theorem, flux = ∭(45)dV = 45×31 = 1395.</details>

**DRILL-MATH-0849** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 18, 21, 27, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.11</strong> — Mean x̄ = 22.60. s = √[∑(xᵢ−x̄)² / 4] = 10.11.</details>

**DRILL-MATH-0850** `[Determinants · Easy]` — For A = [[1, 4], [6, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0625</strong> — det(A) = 1(8) − 4(6) = -16 ⇒ det(A⁻¹) = 1/-16 = -0.0625.</details>

**DRILL-MATH-0851** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 1.1% and δB/B = 2.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.90</strong> — δZ/Z = √[(1×1.1)² + (2×2.9)²] = √[1.21 + 33.64] = 5.90%.</details>

**DRILL-MATH-0852** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 157 s (least count 1.0 s). If g has error 1.0%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.27</strong> — l = gT²/(4π²), %T = %t = (1.0/157)×100 = 0.64%. %l = 1.0 + 2×0.64 = 2.27%.</details>

**DRILL-MATH-0853** `[Matrices & Eigenvalues · Easy]` — Let A = [[0, -1], [-3, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>10</strong> — Tr(A) = -2, det(A) = -3. Tr(A²) = Tr(A)² − 2det(A) = 10. Tr(B) = 2 + -2 + 10 = 10.</details>

**DRILL-MATH-0854** `[Divergence Theorem · Easy]` — For F = 8(xî + yĵ + zk̂) and any closed surface enclosing volume V = 26 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>624</strong> — ∇·F = 3×8 = 24. By Gauss Divergence theorem, flux = ∭(24)dV = 24×26 = 624.</details>

**DRILL-MATH-0855** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>549.78</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−3) = 7. Area = π(5²) = 78.54 ⇒ integral = 549.78.</details>

**DRILL-MATH-0856** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 13, 15, 21, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.61</strong> — Mean x̄ = 20.20. s = √[∑(xᵢ−x̄)² / 4] = 11.61.</details>

**DRILL-MATH-0857** `[Determinants · Easy]` — For A = [[1, 2], [5, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.1667</strong> — det(A) = 1(4) − 2(5) = -6 ⇒ det(A⁻¹) = 1/-6 = -0.1667.</details>

**DRILL-MATH-0858** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 0.7% and δB/B = 2.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.77</strong> — δZ/Z = √[(2×0.7)² + (2×2.8)²] = √[1.96 + 31.36] = 5.77%.</details>

**DRILL-MATH-0859** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 132 s (least count 0.1 s). If g has error 1.28%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.43</strong> — l = gT²/(4π²), %T = %t = (0.1/132)×100 = 0.08%. %l = 1.28 + 2×0.08 = 1.43%.</details>

**DRILL-MATH-0860** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 1], [2, 6]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>90</strong> — Tr(A) = 12, det(A) = 34. Tr(A²) = Tr(A)² − 2det(A) = 76. Tr(B) = 2 + 12 + 76 = 90.</details>

**DRILL-MATH-0861** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.13</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−4) = 8. Area = π(1²) = 3.14 ⇒ integral = 25.13.</details>

**DRILL-MATH-0862** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 11, 22, 25, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.61</strong> — Mean x̄ = 21.60. s = √[∑(xᵢ−x̄)² / 4] = 11.61.</details>

**DRILL-MATH-0863** `[Determinants · Easy]` — For A = [[5, 1], [5, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0286</strong> — det(A) = 5(8) − 1(5) = 35 ⇒ det(A⁻¹) = 1/35 = 0.0286.</details>

**DRILL-MATH-0864** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 0.9% and δB/B = 2.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.07</strong> — δZ/Z = √[(2×0.9)² + (2×2.9)²] = √[3.24 + 33.64] = 6.07%.</details>

**DRILL-MATH-0865** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 82 s (least count 1.0 s). If g has error 0.56%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.00</strong> — l = gT²/(4π²), %T = %t = (1.0/82)×100 = 1.22%. %l = 0.56 + 2×1.22 = 3.00%.</details>

**DRILL-MATH-0866** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, 1], [-1, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>14</strong> — Tr(A) = -6, det(A) = 9. Tr(A²) = Tr(A)² − 2det(A) = 18. Tr(B) = 2 + -6 + 18 = 14.</details>

**DRILL-MATH-0867** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 22 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>132</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×22 = 132.</details>

**DRILL-MATH-0868** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>603.19</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−4) = 12. Area = π(4²) = 50.27 ⇒ integral = 603.19.</details>

**DRILL-MATH-0869** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 19, 23, 26, 34]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.23</strong> — Mean x̄ = 23.40. s = √[∑(xᵢ−x̄)² / 4] = 7.23.</details>

**DRILL-MATH-0870** `[Determinants · Easy]` — For A = [[5, 1], [6, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0714</strong> — det(A) = 5(4) − 1(6) = 14 ⇒ det(A⁻¹) = 1/14 = 0.0714.</details>

**DRILL-MATH-0871** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 2.3% and δB/B = 0.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.31</strong> — δZ/Z = √[(3×2.3)² + (3×0.8)²] = √[47.61 + 5.76] = 7.31%.</details>

**DRILL-MATH-0872** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 42 s (least count 0.1 s). If g has error 3.75%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.23</strong> — l = gT²/(4π²), %T = %t = (0.1/42)×100 = 0.24%. %l = 3.75 + 2×0.24 = 4.23%.</details>

**DRILL-MATH-0873** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, -1], [5, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>34</strong> — Tr(A) = 8, det(A) = 20. Tr(A²) = Tr(A)² − 2det(A) = 24. Tr(B) = 2 + 8 + 24 = 34.</details>

**DRILL-MATH-0874** `[Divergence Theorem · Easy]` — For F = 12(xî + yĵ + zk̂) and any closed surface enclosing volume V = 12 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>432</strong> — ∇·F = 3×12 = 36. By Gauss Divergence theorem, flux = ∭(36)dV = 36×12 = 432.</details>

**DRILL-MATH-0875** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>552.92</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−9) = 11. Area = π(4²) = 50.27 ⇒ integral = 552.92.</details>

**DRILL-MATH-0876** `[Error Analysis (Stats) · Easy]` — Five lab readings are [17, 18, 20, 33, 33]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.11</strong> — Mean x̄ = 24.20. s = √[∑(xᵢ−x̄)² / 4] = 8.11.</details>

**DRILL-MATH-0877** `[Determinants · Easy]` — For A = [[5, 6], [3, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.3333</strong> — det(A) = 5(3) − 6(3) = -3 ⇒ det(A⁻¹) = 1/-3 = -0.3333.</details>

**DRILL-MATH-0878** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 1.4% and δB/B = 0.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.52</strong> — δZ/Z = √[(1×1.4)² + (3×0.7)²] = √[1.96 + 4.41] = 2.52%.</details>

**DRILL-MATH-0879** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 53 s (least count 0.2 s). If g has error 4.99%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.74</strong> — l = gT²/(4π²), %T = %t = (0.2/53)×100 = 0.38%. %l = 4.99 + 2×0.38 = 5.74%.</details>

**DRILL-MATH-0880** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, 2], [-2, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>12</strong> — Tr(A) = -2, det(A) = -4. Tr(A²) = Tr(A)² − 2det(A) = 12. Tr(B) = 2 + -2 + 12 = 12.</details>

**DRILL-MATH-0881** `[Divergence Theorem · Easy]` — For F = 6(xî + yĵ + zk̂) and any closed surface enclosing volume V = 12 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>216</strong> — ∇·F = 3×6 = 18. By Gauss Divergence theorem, flux = ∭(18)dV = 18×12 = 216.</details>

**DRILL-MATH-0882** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>753.98</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−9) = 15. Area = π(4²) = 50.27 ⇒ integral = 753.98.</details>

**DRILL-MATH-0883** `[Complex Numbers · Easy]` — For z = 3(cos 150° + i sin 150°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^3) = 3^3 cos(450°) = 27 × 0.0000 = 0.000.</details>

**DRILL-MATH-0884** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 13, 21, 33, 36]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.87</strong> — Mean x̄ = 23.20. s = √[∑(xᵢ−x̄)² / 4] = 10.87.</details>

**DRILL-MATH-0885** `[Determinants · Easy]` — For A = [[8, 5], [2, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0263</strong> — det(A) = 8(6) − 5(2) = 38 ⇒ det(A⁻¹) = 1/38 = 0.0263.</details>

**DRILL-MATH-0886** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 2.4% and δB/B = 0.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.38</strong> — δZ/Z = √[(3×2.4)² + (2×0.8)²] = √[51.84 + 2.56] = 7.38%.</details>

**DRILL-MATH-0887** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 169 s (least count 0.1 s). If g has error 4.47%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.59</strong> — l = gT²/(4π²), %T = %t = (0.1/169)×100 = 0.06%. %l = 4.47 + 2×0.06 = 4.59%.</details>

**DRILL-MATH-0888** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, 0], [3, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>24</strong> — Tr(A) = -4, det(A) = -5. Tr(A²) = Tr(A)² − 2det(A) = 26. Tr(B) = 2 + -4 + 26 = 24.</details>

**DRILL-MATH-0889** `[Divergence Theorem · Easy]` — For F = 10(xî + yĵ + zk̂) and any closed surface enclosing volume V = 25 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>750</strong> — ∇·F = 3×10 = 30. By Gauss Divergence theorem, flux = ∭(30)dV = 30×25 = 750.</details>

**DRILL-MATH-0890** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>311.02</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−6) = 11. Area = π(3²) = 28.27 ⇒ integral = 311.02.</details>

**DRILL-MATH-0891** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 20, 22, 36, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.92</strong> — Mean x̄ = 26.00. s = √[∑(xᵢ−x̄)² / 4] = 9.92.</details>

**DRILL-MATH-0892** `[Determinants · Easy]` — For A = [[4, 0], [1, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0500</strong> — det(A) = 4(5) − 0(1) = 20 ⇒ det(A⁻¹) = 1/20 = 0.0500.</details>

**DRILL-MATH-0893** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 2.1% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.50</strong> — δZ/Z = √[(1×2.1)² + (2×1.4)²] = √[4.41 + 7.84] = 3.50%.</details>

**DRILL-MATH-0894** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 77 s (least count 0.1 s). If g has error 0.77%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.03</strong> — l = gT²/(4π²), %T = %t = (0.1/77)×100 = 0.13%. %l = 0.77 + 2×0.13 = 1.03%.</details>

**DRILL-MATH-0895** `[Matrices & Eigenvalues · Easy]` — Let A = [[0, 4], [-2, 4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>6</strong> — Tr(A) = 4, det(A) = 8. Tr(A²) = Tr(A)² − 2det(A) = 0. Tr(B) = 2 + 4 + 0 = 6.</details>

**DRILL-MATH-0896** `[Divergence Theorem · Easy]` — For F = 3(xî + yĵ + zk̂) and any closed surface enclosing volume V = 15 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>135</strong> — ∇·F = 3×3 = 9. By Gauss Divergence theorem, flux = ∭(9)dV = 9×15 = 135.</details>

**DRILL-MATH-0897** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>53.41</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−9) = 17. Area = π(1²) = 3.14 ⇒ integral = 53.41.</details>

**DRILL-MATH-0898** `[Complex Numbers · Easy]` — For z = 2(cos 120° + i sin 120°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-2.000</strong> — De Moivre: Re(z^2) = 2^2 cos(240°) = 4 × -0.5000 = -2.000.</details>

**DRILL-MATH-0899** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 15, 23, 24, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.65</strong> — Mean x̄ = 22.00. s = √[∑(xᵢ−x̄)² / 4] = 10.65.</details>

**DRILL-MATH-0900** `[Determinants · Easy]` — For A = [[5, 2], [2, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0476</strong> — det(A) = 5(5) − 2(2) = 21 ⇒ det(A⁻¹) = 1/21 = 0.0476.</details>

**DRILL-MATH-0901** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 3.8% and δB/B = 2.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.81</strong> — δZ/Z = √[(3×3.8)² + (3×2.6)²] = √[129.96 + 60.84] = 13.81%.</details>

**DRILL-MATH-0902** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 127 s (least count 0.1 s). If g has error 4.72%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.88</strong> — l = gT²/(4π²), %T = %t = (0.1/127)×100 = 0.08%. %l = 4.72 + 2×0.08 = 4.88%.</details>

**DRILL-MATH-0903** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, -1], [-1, 6]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>58</strong> — Tr(A) = 2, det(A) = -25. Tr(A²) = Tr(A)² − 2det(A) = 54. Tr(B) = 2 + 2 + 54 = 58.</details>

**DRILL-MATH-0904** `[Divergence Theorem · Easy]` — For F = 1(xî + yĵ + zk̂) and any closed surface enclosing volume V = 34 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>102</strong> — ∇·F = 3×1 = 3. By Gauss Divergence theorem, flux = ∭(3)dV = 3×34 = 102.</details>

**DRILL-MATH-0905** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>552.92</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−3) = 11. Area = π(4²) = 50.27 ⇒ integral = 552.92.</details>

**DRILL-MATH-0906** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 15, 18, 29, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.81</strong> — Mean x̄ = 22.80. s = √[∑(xᵢ−x̄)² / 4] = 9.81.</details>

**DRILL-MATH-0907** `[Determinants · Easy]` — For A = [[6, 2], [2, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0714</strong> — det(A) = 6(3) − 2(2) = 14 ⇒ det(A⁻¹) = 1/14 = 0.0714.</details>

**DRILL-MATH-0908** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 58 s (least count 1.0 s). If g has error 2.34%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.79</strong> — l = gT²/(4π²), %T = %t = (1.0/58)×100 = 1.72%. %l = 2.34 + 2×1.72 = 5.79%.</details>

**DRILL-MATH-0909** `[Matrices & Eigenvalues · Easy]` — Let A = [[0, 0], [2, 6]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>44</strong> — Tr(A) = 6, det(A) = 0. Tr(A²) = Tr(A)² − 2det(A) = 36. Tr(B) = 2 + 6 + 36 = 44.</details>

**DRILL-MATH-0910** `[Divergence Theorem · Easy]` — For F = 4(xî + yĵ + zk̂) and any closed surface enclosing volume V = 4 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>48</strong> — ∇·F = 3×4 = 12. By Gauss Divergence theorem, flux = ∭(12)dV = 12×4 = 48.</details>

**DRILL-MATH-0911** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>311.02</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−7) = 11. Area = π(3²) = 28.27 ⇒ integral = 311.02.</details>

**DRILL-MATH-0912** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 11, 26, 29, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.07</strong> — Mean x̄ = 22.80. s = √[∑(xᵢ−x̄)² / 4] = 12.07.</details>

**DRILL-MATH-0913** `[Determinants · Easy]` — For A = [[2, 2], [1, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2500</strong> — det(A) = 2(3) − 2(1) = 4 ⇒ det(A⁻¹) = 1/4 = 0.2500.</details>

**DRILL-MATH-0914** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 1.7% and δB/B = 3.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.75</strong> — δZ/Z = √[(1×1.7)² + (3×3.2)²] = √[2.89 + 92.16] = 9.75%.</details>

**DRILL-MATH-0915** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 107 s (least count 1.0 s). If g has error 2.18%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.05</strong> — l = gT²/(4π²), %T = %t = (1.0/107)×100 = 0.93%. %l = 2.18 + 2×0.93 = 4.05%.</details>

**DRILL-MATH-0916** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 3], [5, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>86</strong> — Tr(A) = 9, det(A) = 3. Tr(A²) = Tr(A)² − 2det(A) = 75. Tr(B) = 2 + 9 + 75 = 86.</details>

**DRILL-MATH-0917** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>213.63</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−8) = 17. Area = π(2²) = 12.57 ⇒ integral = 213.63.</details>

**DRILL-MATH-0918** `[Error Analysis (Stats) · Easy]` — Five lab readings are [17, 19, 33, 34, 35]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.82</strong> — Mean x̄ = 27.60. s = √[∑(xᵢ−x̄)² / 4] = 8.82.</details>

**DRILL-MATH-0919** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 1.3% and δB/B = 3.1%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.33</strong> — δZ/Z = √[(1×1.3)² + (2×3.1)²] = √[1.69 + 38.44] = 6.33%.</details>

**DRILL-MATH-0920** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 65 s (least count 0.1 s). If g has error 3.87%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.18</strong> — l = gT²/(4π²), %T = %t = (0.1/65)×100 = 0.15%. %l = 3.87 + 2×0.15 = 4.18%.</details>

**DRILL-MATH-0921** `[Matrices & Eigenvalues · Easy]` — Let A = [[1, -2], [5, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-4</strong> — Tr(A) = 4, det(A) = 13. Tr(A²) = Tr(A)² − 2det(A) = -10. Tr(B) = 2 + 4 + -10 = -4.</details>

**DRILL-MATH-0922** `[Divergence Theorem · Easy]` — For F = 5(xî + yĵ + zk̂) and any closed surface enclosing volume V = 33 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>495</strong> — ∇·F = 3×5 = 15. By Gauss Divergence theorem, flux = ∭(15)dV = 15×33 = 495.</details>

**DRILL-MATH-0923** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 23, 23, 24, 35]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.46</strong> — Mean x̄ = 23.80. s = √[∑(xᵢ−x̄)² / 4] = 7.46.</details>

**DRILL-MATH-0924** `[Determinants · Easy]` — For A = [[6, 6], [6, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1667</strong> — det(A) = 6(7) − 6(6) = 6 ⇒ det(A⁻¹) = 1/6 = 0.1667.</details>

**DRILL-MATH-0925** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 2.1% and δB/B = 1.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.17</strong> — δZ/Z = √[(1×2.1)² + (3×1.2)²] = √[4.41 + 12.96] = 4.17%.</details>

**DRILL-MATH-0926** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 54 s (least count 0.5 s). If g has error 2.63%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.48</strong> — l = gT²/(4π²), %T = %t = (0.5/54)×100 = 0.93%. %l = 2.63 + 2×0.93 = 4.48%.</details>

**DRILL-MATH-0927** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, -3], [-3, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>70</strong> — Tr(A) = 0, det(A) = -34. Tr(A²) = Tr(A)² − 2det(A) = 68. Tr(B) = 2 + 0 + 68 = 70.</details>

**DRILL-MATH-0928** `[Divergence Theorem · Easy]` — For F = 11(xî + yĵ + zk̂) and any closed surface enclosing volume V = 18 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>594</strong> — ∇·F = 3×11 = 33. By Gauss Divergence theorem, flux = ∭(33)dV = 33×18 = 594.</details>

**DRILL-MATH-0929** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 11, 17, 30, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.01</strong> — Mean x̄ = 21.60. s = √[∑(xᵢ−x̄)² / 4] = 13.01.</details>

**DRILL-MATH-0930** `[Determinants · Easy]` — For A = [[5, 4], [3, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0357</strong> — det(A) = 5(8) − 4(3) = 28 ⇒ det(A⁻¹) = 1/28 = 0.0357.</details>

**DRILL-MATH-0931** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 2.4% and δB/B = 2.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.53</strong> — δZ/Z = √[(3×2.4)² + (1×2.2)²] = √[51.84 + 4.84] = 7.53%.</details>

**DRILL-MATH-0932** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 36 s (least count 0.1 s). If g has error 4.68%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.24</strong> — l = gT²/(4π²), %T = %t = (0.1/36)×100 = 0.28%. %l = 4.68 + 2×0.28 = 5.24%.</details>

**DRILL-MATH-0933** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, 3], [-1, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>0</strong> — Tr(A) = -4, det(A) = 7. Tr(A²) = Tr(A)² − 2det(A) = 2. Tr(B) = 2 + -4 + 2 = 0.</details>

**DRILL-MATH-0934** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 36 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>216</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×36 = 216.</details>

**DRILL-MATH-0935** `[Error Analysis (Stats) · Easy]` — Five lab readings are [23, 31, 31, 31, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.98</strong> — Mean x̄ = 30.60. s = √[∑(xᵢ−x̄)² / 4] = 4.98.</details>

**DRILL-MATH-0936** `[Determinants · Easy]` — For A = [[2, 6], [4, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0455</strong> — det(A) = 2(1) − 6(4) = -22 ⇒ det(A⁻¹) = 1/-22 = -0.0455.</details>

**DRILL-MATH-0937** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 3.8% and δB/B = 0.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.81</strong> — δZ/Z = √[(2×3.8)² + (3×0.6)²] = √[57.76 + 3.24] = 7.81%.</details>

**DRILL-MATH-0938** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 104 s (least count 1.0 s). If g has error 3.25%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.17</strong> — l = gT²/(4π²), %T = %t = (1.0/104)×100 = 0.96%. %l = 3.25 + 2×0.96 = 5.17%.</details>

**DRILL-MATH-0939** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, -3], [-2, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>46</strong> — Tr(A) = -9, det(A) = 14. Tr(A²) = Tr(A)² − 2det(A) = 53. Tr(B) = 2 + -9 + 53 = 46.</details>

**DRILL-MATH-0940** `[Divergence Theorem · Easy]` — For F = 6(xî + yĵ + zk̂) and any closed surface enclosing volume V = 27 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>486</strong> — ∇·F = 3×6 = 18. By Gauss Divergence theorem, flux = ∭(18)dV = 18×27 = 486.</details>

**DRILL-MATH-0941** `[Error Analysis (Stats) · Easy]` — Five lab readings are [27, 27, 28, 35, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.15</strong> — Mean x̄ = 31.00. s = √[∑(xᵢ−x̄)² / 4] = 5.15.</details>

**DRILL-MATH-0942** `[Determinants · Easy]` — For A = [[4, 1], [1, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0909</strong> — det(A) = 4(3) − 1(1) = 11 ⇒ det(A⁻¹) = 1/11 = 0.0909.</details>

**DRILL-MATH-0943** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 0.8% and δB/B = 1.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.39</strong> — δZ/Z = √[(3×0.8)² + (2×1.2)²] = √[5.76 + 5.76] = 3.39%.</details>

**DRILL-MATH-0944** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 169 s (least count 0.1 s). If g has error 0.91%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.03</strong> — l = gT²/(4π²), %T = %t = (0.1/169)×100 = 0.06%. %l = 0.91 + 2×0.06 = 1.03%.</details>

**DRILL-MATH-0945** `[Matrices & Eigenvalues · Easy]` — Let A = [[4, 3], [4, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>46</strong> — Tr(A) = 4, det(A) = -12. Tr(A²) = Tr(A)² − 2det(A) = 40. Tr(B) = 2 + 4 + 40 = 46.</details>

**DRILL-MATH-0946** `[Divergence Theorem · Easy]` — For F = 3(xî + yĵ + zk̂) and any closed surface enclosing volume V = 32 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>288</strong> — ∇·F = 3×3 = 9. By Gauss Divergence theorem, flux = ∭(9)dV = 9×32 = 288.</details>

**DRILL-MATH-0947** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>628.32</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−4) = 8. Area = π(5²) = 78.54 ⇒ integral = 628.32.</details>

**DRILL-MATH-0948** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 28, 28, 36, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.21</strong> — Mean x̄ = 28.60. s = √[∑(xᵢ−x̄)² / 4] = 9.21.</details>

**DRILL-MATH-0949** `[Determinants · Easy]` — For A = [[8, 4], [1, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0833</strong> — det(A) = 8(2) − 4(1) = 12 ⇒ det(A⁻¹) = 1/12 = 0.0833.</details>

**DRILL-MATH-0950** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 3.0% and δB/B = 3.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.84</strong> — δZ/Z = √[(2×3.0)² + (2×3.9)²] = √[36.00 + 60.84] = 9.84%.</details>

**DRILL-MATH-0951** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 38 s (least count 0.2 s). If g has error 0.63%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.68</strong> — l = gT²/(4π²), %T = %t = (0.2/38)×100 = 0.53%. %l = 0.63 + 2×0.53 = 1.68%.</details>

**DRILL-MATH-0952** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, 0], [0, 5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>44</strong> — Tr(A) = 8, det(A) = 15. Tr(A²) = Tr(A)² − 2det(A) = 34. Tr(B) = 2 + 8 + 34 = 44.</details>

**DRILL-MATH-0953** `[Divergence Theorem · Easy]` — For F = 4(xî + yĵ + zk̂) and any closed surface enclosing volume V = 31 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>372</strong> — ∇·F = 3×4 = 12. By Gauss Divergence theorem, flux = ∭(12)dV = 12×31 = 372.</details>

**DRILL-MATH-0954** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 12, 20, 38, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.69</strong> — Mean x̄ = 24.00. s = √[∑(xᵢ−x̄)² / 4] = 13.69.</details>

**DRILL-MATH-0955** `[Determinants · Easy]` — For A = [[2, 2], [2, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1000</strong> — det(A) = 2(7) − 2(2) = 10 ⇒ det(A⁻¹) = 1/10 = 0.1000.</details>

**DRILL-MATH-0956** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 1.8% and δB/B = 0.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.58</strong> — δZ/Z = √[(3×1.8)² + (2×0.7)²] = √[29.16 + 1.96] = 5.58%.</details>

**DRILL-MATH-0957** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 84 s (least count 1.0 s). If g has error 4.64%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.02</strong> — l = gT²/(4π²), %T = %t = (1.0/84)×100 = 1.19%. %l = 4.64 + 2×1.19 = 7.02%.</details>

**DRILL-MATH-0958** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, -2], [2, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>18</strong> — Tr(A) = -1, det(A) = -8. Tr(A²) = Tr(A)² − 2det(A) = 17. Tr(B) = 2 + -1 + 17 = 18.</details>

**DRILL-MATH-0959** `[Divergence Theorem · Easy]` — For F = 10(xî + yĵ + zk̂) and any closed surface enclosing volume V = 14 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>420</strong> — ∇·F = 3×10 = 30. By Gauss Divergence theorem, flux = ∭(30)dV = 30×14 = 420.</details>

**DRILL-MATH-0960** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>603.19</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−7) = 12. Area = π(4²) = 50.27 ⇒ integral = 603.19.</details>

**DRILL-MATH-0961** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 22, 27, 28, 29]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.44</strong> — Mean x̄ = 23.40. s = √[∑(xᵢ−x̄)² / 4] = 7.44.</details>

**DRILL-MATH-0962** `[Determinants · Easy]` — For A = [[6, 3], [6, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.1667</strong> — det(A) = 6(2) − 3(6) = -6 ⇒ det(A⁻¹) = 1/-6 = -0.1667.</details>

**DRILL-MATH-0963** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 1.2% and δB/B = 0.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.92</strong> — δZ/Z = √[(1×1.2)² + (3×0.5)²] = √[1.44 + 2.25] = 1.92%.</details>

**DRILL-MATH-0964** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 168 s (least count 0.1 s). If g has error 2.16%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.28</strong> — l = gT²/(4π²), %T = %t = (0.1/168)×100 = 0.06%. %l = 2.16 + 2×0.06 = 2.28%.</details>

**DRILL-MATH-0965** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, 5], [-2, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-4</strong> — Tr(A) = -3, det(A) = 6. Tr(A²) = Tr(A)² − 2det(A) = -3. Tr(B) = 2 + -3 + -3 = -4.</details>

**DRILL-MATH-0966** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 37 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>222</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×37 = 222.</details>

**DRILL-MATH-0967** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>201.06</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−1) = 4. Area = π(4²) = 50.27 ⇒ integral = 201.06.</details>

**DRILL-MATH-0968** `[Complex Numbers · Easy]` — For z = 2(cos 30° + i sin 30°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-27.713</strong> — De Moivre: Re(z^5) = 2^5 cos(150°) = 32 × -0.8660 = -27.713.</details>

**DRILL-MATH-0969** `[Error Analysis (Stats) · Easy]` — Five lab readings are [16, 26, 26, 27, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.17</strong> — Mean x̄ = 26.80. s = √[∑(xᵢ−x̄)² / 4] = 8.17.</details>

**DRILL-MATH-0970** `[Determinants · Easy]` — For A = [[2, 5], [6, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0357</strong> — det(A) = 2(1) − 5(6) = -28 ⇒ det(A⁻¹) = 1/-28 = -0.0357.</details>

**DRILL-MATH-0971** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 3.0% and δB/B = 3.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.04</strong> — δZ/Z = √[(3×3.0)² + (2×3.2)²] = √[81.00 + 40.96] = 11.04%.</details>

**DRILL-MATH-0972** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 142 s (least count 0.2 s). If g has error 1.47%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.75</strong> — l = gT²/(4π²), %T = %t = (0.2/142)×100 = 0.14%. %l = 1.47 + 2×0.14 = 1.75%.</details>

**DRILL-MATH-0973** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, 3], [0, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>34</strong> — Tr(A) = 3, det(A) = -10. Tr(A²) = Tr(A)² − 2det(A) = 29. Tr(B) = 2 + 3 + 29 = 34.</details>

**DRILL-MATH-0974** `[Divergence Theorem · Easy]` — For F = 1(xî + yĵ + zk̂) and any closed surface enclosing volume V = 35 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>105</strong> — ∇·F = 3×1 = 3. By Gauss Divergence theorem, flux = ∭(3)dV = 3×35 = 105.</details>

**DRILL-MATH-0975** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>603.19</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−5) = 12. Area = π(4²) = 50.27 ⇒ integral = 603.19.</details>

**DRILL-MATH-0976** `[Error Analysis (Stats) · Easy]` — Five lab readings are [25, 27, 33, 35, 35]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.69</strong> — Mean x̄ = 31.00. s = √[∑(xᵢ−x̄)² / 4] = 4.69.</details>

**DRILL-MATH-0977** `[Determinants · Easy]` — For A = [[8, 2], [1, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0455</strong> — det(A) = 8(3) − 2(1) = 22 ⇒ det(A⁻¹) = 1/22 = 0.0455.</details>

**DRILL-MATH-0978** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 3.8% and δB/B = 3.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.68</strong> — δZ/Z = √[(2×3.8)² + (2×3.0)²] = √[57.76 + 36.00] = 9.68%.</details>

**DRILL-MATH-0979** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 50 s (least count 0.5 s). If g has error 2.86%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.86</strong> — l = gT²/(4π²), %T = %t = (0.5/50)×100 = 1.00%. %l = 2.86 + 2×1.00 = 4.86%.</details>

**DRILL-MATH-0980** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 3], [1, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>70</strong> — Tr(A) = 1, det(A) = -33. Tr(A²) = Tr(A)² − 2det(A) = 67. Tr(B) = 2 + 1 + 67 = 70.</details>

**DRILL-MATH-0981** `[Divergence Theorem · Easy]` — For F = 5(xî + yĵ + zk̂) and any closed surface enclosing volume V = 13 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>195</strong> — ∇·F = 3×5 = 15. By Gauss Divergence theorem, flux = ∭(15)dV = 15×13 = 195.</details>

**DRILL-MATH-0982** `[Complex Numbers · Easy]` — For z = 3(cos 90° + i sin 90°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.000</strong> — De Moivre: Re(z^3) = 3^3 cos(270°) = 27 × -0.0000 = -0.000.</details>

**DRILL-MATH-0983** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 13, 27, 31, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.44</strong> — Mean x̄ = 24.60. s = √[∑(xᵢ−x̄)² / 4] = 11.44.</details>

**DRILL-MATH-0984** `[Determinants · Easy]` — For A = [[6, 1], [0, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0208</strong> — det(A) = 6(8) − 1(0) = 48 ⇒ det(A⁻¹) = 1/48 = 0.0208.</details>

**DRILL-MATH-0985** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 0.6% and δB/B = 3.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.46</strong> — δZ/Z = √[(2×0.6)² + (3×3.8)²] = √[1.44 + 129.96] = 11.46%.</details>

**DRILL-MATH-0986** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 140 s (least count 0.1 s). If g has error 2.22%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.36</strong> — l = gT²/(4π²), %T = %t = (0.1/140)×100 = 0.07%. %l = 2.22 + 2×0.07 = 2.36%.</details>

**DRILL-MATH-0987** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, -2], [-1, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>24</strong> — Tr(A) = 0, det(A) = -11. Tr(A²) = Tr(A)² − 2det(A) = 22. Tr(B) = 2 + 0 + 22 = 24.</details>

**DRILL-MATH-0988** `[Divergence Theorem · Easy]` — For F = 14(xî + yĵ + zk̂) and any closed surface enclosing volume V = 22 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>924</strong> — ∇·F = 3×14 = 42. By Gauss Divergence theorem, flux = ∭(42)dV = 42×22 = 924.</details>

**DRILL-MATH-0989** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 24, 29, 29, 31]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.29</strong> — Mean x̄ = 25.20. s = √[∑(xᵢ−x̄)² / 4] = 7.29.</details>

**DRILL-MATH-0990** `[Determinants · Easy]` — For A = [[3, 6], [2, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.3333</strong> — det(A) = 3(5) − 6(2) = 3 ⇒ det(A⁻¹) = 1/3 = 0.3333.</details>

**DRILL-MATH-0991** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 0.7% and δB/B = 3.1%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.24</strong> — δZ/Z = √[(1×0.7)² + (2×3.1)²] = √[0.49 + 38.44] = 6.24%.</details>

**DRILL-MATH-0992** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 104 s (least count 0.1 s). If g has error 2.25%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.44</strong> — l = gT²/(4π²), %T = %t = (0.1/104)×100 = 0.10%. %l = 2.25 + 2×0.10 = 2.44%.</details>

**DRILL-MATH-0993** `[Matrices & Eigenvalues · Easy]` — Let A = [[-1, 0], [-2, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>8</strong> — Tr(A) = -4, det(A) = 3. Tr(A²) = Tr(A)² − 2det(A) = 10. Tr(B) = 2 + -4 + 10 = 8.</details>

**DRILL-MATH-0994** `[Divergence Theorem · Easy]` — For F = 1(xî + yĵ + zk̂) and any closed surface enclosing volume V = 25 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>75</strong> — ∇·F = 3×1 = 3. By Gauss Divergence theorem, flux = ∭(3)dV = 3×25 = 75.</details>

**DRILL-MATH-0995** `[Error Analysis (Stats) · Easy]` — Five lab readings are [16, 25, 32, 40, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.29</strong> — Mean x̄ = 30.60. s = √[∑(xᵢ−x̄)² / 4] = 10.29.</details>

**DRILL-MATH-0996** `[Determinants · Easy]` — For A = [[2, 1], [5, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.0000</strong> — det(A) = 2(3) − 1(5) = 1 ⇒ det(A⁻¹) = 1/1 = 1.0000.</details>

**DRILL-MATH-0997** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 2.6% and δB/B = 2.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.08</strong> — δZ/Z = √[(1×2.6)² + (3×2.9)²] = √[6.76 + 75.69] = 9.08%.</details>

**DRILL-MATH-0998** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 88 s (least count 0.5 s). If g has error 3.83%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.97</strong> — l = gT²/(4π²), %T = %t = (0.5/88)×100 = 0.57%. %l = 3.83 + 2×0.57 = 4.97%.</details>

**DRILL-MATH-0999** `[Matrices & Eigenvalues · Easy]` — Let A = [[4, 4], [-2, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>18</strong> — Tr(A) = 0, det(A) = -8. Tr(A²) = Tr(A)² − 2det(A) = 16. Tr(B) = 2 + 0 + 16 = 18.</details>

**DRILL-MATH-1000** `[Divergence Theorem · Easy]` — For F = 13(xî + yĵ + zk̂) and any closed surface enclosing volume V = 30 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1170</strong> — ∇·F = 3×13 = 39. By Gauss Divergence theorem, flux = ∭(39)dV = 39×30 = 1170.</details>

**DRILL-MATH-1001** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>452.39</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−8) = 16. Area = π(3²) = 28.27 ⇒ integral = 452.39.</details>

**DRILL-MATH-1002** `[Error Analysis (Stats) · Easy]` — Five lab readings are [17, 18, 20, 31, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.98</strong> — Mean x̄ = 25.20. s = √[∑(xᵢ−x̄)² / 4] = 9.98.</details>

**DRILL-MATH-1003** `[Determinants · Easy]` — For A = [[5, 1], [4, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0278</strong> — det(A) = 5(8) − 1(4) = 36 ⇒ det(A⁻¹) = 1/36 = 0.0278.</details>

**DRILL-MATH-1004** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 0.7% and δB/B = 0.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.93</strong> — δZ/Z = √[(1×0.7)² + (2×0.9)²] = √[0.49 + 3.24] = 1.93%.</details>

**DRILL-MATH-1005** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 97 s (least count 0.1 s). If g has error 3.72%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.93</strong> — l = gT²/(4π²), %T = %t = (0.1/97)×100 = 0.10%. %l = 3.72 + 2×0.10 = 3.93%.</details>

**DRILL-MATH-1006** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, 2], [4, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>26</strong> — Tr(A) = 3, det(A) = -6. Tr(A²) = Tr(A)² − 2det(A) = 21. Tr(B) = 2 + 3 + 21 = 26.</details>

**DRILL-MATH-1007** `[Divergence Theorem · Easy]` — For F = 7(xî + yĵ + zk̂) and any closed surface enclosing volume V = 8 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>168</strong> — ∇·F = 3×7 = 21. By Gauss Divergence theorem, flux = ∭(21)dV = 21×8 = 168.</details>

**DRILL-MATH-1008** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>150.80</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−5) = 12. Area = π(2²) = 12.57 ⇒ integral = 150.80.</details>

**DRILL-MATH-1009** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 20, 26, 37, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.80</strong> — Mean x̄ = 26.20. s = √[∑(xᵢ−x̄)² / 4] = 11.80.</details>

**DRILL-MATH-1010** `[Determinants · Easy]` — For A = [[8, 2], [2, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0357</strong> — det(A) = 8(4) − 2(2) = 28 ⇒ det(A⁻¹) = 1/28 = 0.0357.</details>

**DRILL-MATH-1011** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^1. Independent percentage uncertainties are δA/A = 3.3% and δB/B = 1.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.76</strong> — δZ/Z = √[(1×3.3)² + (1×1.8)²] = √[10.89 + 3.24] = 3.76%.</details>

**DRILL-MATH-1012** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 55 s (least count 0.5 s). If g has error 2.48%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.30</strong> — l = gT²/(4π²), %T = %t = (0.5/55)×100 = 0.91%. %l = 2.48 + 2×0.91 = 4.30%.</details>

**DRILL-MATH-1013** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, 5], [2, 6]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>84</strong> — Tr(A) = 1, det(A) = -40. Tr(A²) = Tr(A)² − 2det(A) = 81. Tr(B) = 2 + 1 + 81 = 84.</details>

**DRILL-MATH-1014** `[Divergence Theorem · Easy]` — For F = 8(xî + yĵ + zk̂) and any closed surface enclosing volume V = 27 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>648</strong> — ∇·F = 3×8 = 24. By Gauss Divergence theorem, flux = ∭(24)dV = 24×27 = 648.</details>

**DRILL-MATH-1015** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>282.74</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−6) = 10. Area = π(3²) = 28.27 ⇒ integral = 282.74.</details>

**DRILL-MATH-1016** `[Error Analysis (Stats) · Easy]` — Five lab readings are [21, 21, 32, 37, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.60</strong> — Mean x̄ = 30.00. s = √[∑(xᵢ−x̄)² / 4] = 8.60.</details>

**DRILL-MATH-1017** `[Determinants · Easy]` — For A = [[1, 0], [1, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.3333</strong> — det(A) = 1(3) − 0(1) = 3 ⇒ det(A⁻¹) = 1/3 = 0.3333.</details>

**DRILL-MATH-1018** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 3.0% and δB/B = 1.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.34</strong> — δZ/Z = √[(3×3.0)² + (3×1.7)²] = √[81.00 + 26.01] = 10.34%.</details>

**DRILL-MATH-1019** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 116 s (least count 1.0 s). If g has error 1.86%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.58</strong> — l = gT²/(4π²), %T = %t = (1.0/116)×100 = 0.86%. %l = 1.86 + 2×0.86 = 3.58%.</details>

**DRILL-MATH-1020** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, -1], [-1, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>16</strong> — Tr(A) = -1, det(A) = -7. Tr(A²) = Tr(A)² − 2det(A) = 15. Tr(B) = 2 + -1 + 15 = 16.</details>

**DRILL-MATH-1021** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>653.45</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−9) = 13. Area = π(4²) = 50.27 ⇒ integral = 653.45.</details>

**DRILL-MATH-1022** `[Complex Numbers · Easy]` — For z = 1(cos 120° + i sin 120°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.500</strong> — De Moivre: Re(z^4) = 1^4 cos(480°) = 1 × -0.5000 = -0.500.</details>

**DRILL-MATH-1023** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 18, 20, 35, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.74</strong> — Mean x̄ = 24.60. s = √[∑(xᵢ−x̄)² / 4] = 10.74.</details>

**DRILL-MATH-1024** `[Determinants · Easy]` — For A = [[1, 4], [6, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0455</strong> — det(A) = 1(2) − 4(6) = -22 ⇒ det(A⁻¹) = 1/-22 = -0.0455.</details>

**DRILL-MATH-1025** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 3.4% and δB/B = 1.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.48</strong> — δZ/Z = √[(3×3.4)² + (2×1.2)²] = √[104.04 + 5.76] = 10.48%.</details>

**DRILL-MATH-1026** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 154 s (least count 0.5 s). If g has error 3.29%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.94</strong> — l = gT²/(4π²), %T = %t = (0.5/154)×100 = 0.32%. %l = 3.29 + 2×0.32 = 3.94%.</details>

**DRILL-MATH-1027** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, 3], [-2, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>32</strong> — Tr(A) = 8, det(A) = 21. Tr(A²) = Tr(A)² − 2det(A) = 22. Tr(B) = 2 + 8 + 22 = 32.</details>

**DRILL-MATH-1028** `[Divergence Theorem · Easy]` — For F = 1(xî + yĵ + zk̂) and any closed surface enclosing volume V = 22 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>66</strong> — ∇·F = 3×1 = 3. By Gauss Divergence theorem, flux = ∭(3)dV = 3×22 = 66.</details>

**DRILL-MATH-1029** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (3x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>402.12</strong> — ∂Q/∂x − ∂P/∂y = 3 − (−5) = 8. Area = π(4²) = 50.27 ⇒ integral = 402.12.</details>

**DRILL-MATH-1030** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 16, 18, 25, 31]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.30</strong> — Mean x̄ = 20.60. s = √[∑(xᵢ−x̄)² / 4] = 7.30.</details>

**DRILL-MATH-1031** `[Determinants · Easy]` — For A = [[5, 2], [2, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0625</strong> — det(A) = 5(4) − 2(2) = 16 ⇒ det(A⁻¹) = 1/16 = 0.0625.</details>

**DRILL-MATH-1032** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 1.5% and δB/B = 2.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.58</strong> — δZ/Z = √[(3×1.5)² + (2×2.4)²] = √[20.25 + 23.04] = 6.58%.</details>

**DRILL-MATH-1033** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 30 s (least count 1.0 s). If g has error 1.87%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.54</strong> — l = gT²/(4π²), %T = %t = (1.0/30)×100 = 3.33%. %l = 1.87 + 2×3.33 = 8.54%.</details>

**DRILL-MATH-1034** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 5], [-4, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>6</strong> — Tr(A) = 4, det(A) = 8. Tr(A²) = Tr(A)² − 2det(A) = 0. Tr(B) = 2 + 4 + 0 = 6.</details>

**DRILL-MATH-1035** `[Divergence Theorem · Easy]` — For F = 5(xî + yĵ + zk̂) and any closed surface enclosing volume V = 3 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>45</strong> — ∇·F = 3×5 = 15. By Gauss Divergence theorem, flux = ∭(15)dV = 15×3 = 45.</details>

**DRILL-MATH-1036** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>18.85</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−4) = 6. Area = π(1²) = 3.14 ⇒ integral = 18.85.</details>

**DRILL-MATH-1037** `[Complex Numbers · Easy]` — For z = 4(cos 60° + i sin 60°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.000</strong> — De Moivre: Re(z^2) = 4^2 cos(120°) = 16 × -0.5000 = -8.000.</details>

**DRILL-MATH-1038** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 14, 28, 31, 33]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.30</strong> — Mean x̄ = 24.00. s = √[∑(xᵢ−x̄)² / 4] = 9.30.</details>

**DRILL-MATH-1039** `[Determinants · Easy]` — For A = [[8, 3], [0, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0312</strong> — det(A) = 8(4) − 3(0) = 32 ⇒ det(A⁻¹) = 1/32 = 0.0312.</details>

**DRILL-MATH-1040** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 1.1% and δB/B = 0.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.42</strong> — δZ/Z = √[(3×1.1)² + (1×0.9)²] = √[10.89 + 0.81] = 3.42%.</details>

**DRILL-MATH-1041** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 82 s (least count 0.1 s). If g has error 1.66%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.90</strong> — l = gT²/(4π²), %T = %t = (0.1/82)×100 = 0.12%. %l = 1.66 + 2×0.12 = 1.90%.</details>

**DRILL-MATH-1042** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, -1], [1, 6]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>48</strong> — Tr(A) = 8, det(A) = 13. Tr(A²) = Tr(A)² − 2det(A) = 38. Tr(B) = 2 + 8 + 38 = 48.</details>

**DRILL-MATH-1043** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>235.62</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−1) = 3. Area = π(5²) = 78.54 ⇒ integral = 235.62.</details>

**DRILL-MATH-1044** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 16, 21, 22, 23]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.66</strong> — Mean x̄ = 18.80. s = √[∑(xᵢ−x̄)² / 4] = 4.66.</details>

**DRILL-MATH-1045** `[Determinants · Easy]` — For A = [[7, 5], [3, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.0000</strong> — det(A) = 7(2) − 5(3) = -1 ⇒ det(A⁻¹) = 1/-1 = -1.0000.</details>

**DRILL-MATH-1046** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 1.4% and δB/B = 0.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.89</strong> — δZ/Z = √[(2×1.4)² + (1×0.7)²] = √[7.84 + 0.49] = 2.89%.</details>

**DRILL-MATH-1047** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 91 s (least count 0.1 s). If g has error 1.33%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.55</strong> — l = gT²/(4π²), %T = %t = (0.1/91)×100 = 0.11%. %l = 1.33 + 2×0.11 = 1.55%.</details>

**DRILL-MATH-1048** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, 3], [3, -1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>50</strong> — Tr(A) = 4, det(A) = -14. Tr(A²) = Tr(A)² − 2det(A) = 44. Tr(B) = 2 + 4 + 44 = 50.</details>

**DRILL-MATH-1049** `[Divergence Theorem · Easy]` — For F = 13(xî + yĵ + zk̂) and any closed surface enclosing volume V = 25 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>975</strong> — ∇·F = 3×13 = 39. By Gauss Divergence theorem, flux = ∭(39)dV = 39×25 = 975.</details>

**DRILL-MATH-1050** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>367.57</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−9) = 13. Area = π(3²) = 28.27 ⇒ integral = 367.57.</details>

**DRILL-MATH-1051** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 16, 21, 38, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.84</strong> — Mean x̄ = 25.40. s = √[∑(xᵢ−x̄)² / 4] = 12.84.</details>

**DRILL-MATH-1052** `[Determinants · Easy]` — For A = [[7, 1], [3, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0556</strong> — det(A) = 7(3) − 1(3) = 18 ⇒ det(A⁻¹) = 1/18 = 0.0556.</details>

**DRILL-MATH-1053** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 2.9% and δB/B = 2.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.14</strong> — δZ/Z = √[(2×2.9)² + (1×2.0)²] = √[33.64 + 4.00] = 6.14%.</details>

**DRILL-MATH-1054** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 94 s (least count 0.2 s). If g has error 0.98%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.41</strong> — l = gT²/(4π²), %T = %t = (0.2/94)×100 = 0.21%. %l = 0.98 + 2×0.21 = 1.41%.</details>

**DRILL-MATH-1055** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, -4], [2, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-8</strong> — Tr(A) = -3, det(A) = 8. Tr(A²) = Tr(A)² − 2det(A) = -7. Tr(B) = 2 + -3 + -7 = -8.</details>

**DRILL-MATH-1056** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (1x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.57</strong> — ∂Q/∂x − ∂P/∂y = 1 − (−3) = 4. Area = π(1²) = 3.14 ⇒ integral = 12.57.</details>

**DRILL-MATH-1057** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 16, 26, 29, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.58</strong> — Mean x̄ = 24.80. s = √[∑(xᵢ−x̄)² / 4] = 9.58.</details>

**DRILL-MATH-1058** `[Determinants · Easy]` — For A = [[3, 6], [0, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0667</strong> — det(A) = 3(5) − 6(0) = 15 ⇒ det(A⁻¹) = 1/15 = 0.0667.</details>

**DRILL-MATH-1059** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 1.6% and δB/B = 1.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.00</strong> — δZ/Z = √[(3×1.6)² + (2×1.8)²] = √[23.04 + 12.96] = 6.00%.</details>

**DRILL-MATH-1060** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 128 s (least count 0.2 s). If g has error 2.09%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.40</strong> — l = gT²/(4π²), %T = %t = (0.2/128)×100 = 0.16%. %l = 2.09 + 2×0.16 = 2.40%.</details>

**DRILL-MATH-1061** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 3], [5, 1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>76</strong> — Tr(A) = 7, det(A) = -9. Tr(A²) = Tr(A)² − 2det(A) = 67. Tr(B) = 2 + 7 + 67 = 76.</details>

**DRILL-MATH-1062** `[Divergence Theorem · Easy]` — For F = 13(xî + yĵ + zk̂) and any closed surface enclosing volume V = 5 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>195</strong> — ∇·F = 3×13 = 39. By Gauss Divergence theorem, flux = ∭(39)dV = 39×5 = 195.</details>

**DRILL-MATH-1063** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>804.25</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−8) = 16. Area = π(4²) = 50.27 ⇒ integral = 804.25.</details>

**DRILL-MATH-1064** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 15, 18, 30, 31]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.26</strong> — Mean x̄ = 21.60. s = √[∑(xᵢ−x̄)² / 4] = 8.26.</details>

**DRILL-MATH-1065** `[Determinants · Easy]` — For A = [[1, 3], [0, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2000</strong> — det(A) = 1(5) − 3(0) = 5 ⇒ det(A⁻¹) = 1/5 = 0.2000.</details>

**DRILL-MATH-1066** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^1. Independent percentage uncertainties are δA/A = 2.4% and δB/B = 1.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.94</strong> — δZ/Z = √[(1×2.4)² + (1×1.7)²] = √[5.76 + 2.89] = 2.94%.</details>

**DRILL-MATH-1067** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 176 s (least count 0.1 s). If g has error 1.5%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.61</strong> — l = gT²/(4π²), %T = %t = (0.1/176)×100 = 0.06%. %l = 1.5 + 2×0.06 = 1.61%.</details>

**DRILL-MATH-1068** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, 4], [3, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>68</strong> — Tr(A) = 6, det(A) = -12. Tr(A²) = Tr(A)² − 2det(A) = 60. Tr(B) = 2 + 6 + 60 = 68.</details>

**DRILL-MATH-1069** `[Error Analysis (Stats) · Easy]` — Five lab readings are [25, 31, 33, 34, 34]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.78</strong> — Mean x̄ = 31.40. s = √[∑(xᵢ−x̄)² / 4] = 3.78.</details>

**DRILL-MATH-1070** `[Determinants · Easy]` — For A = [[5, 1], [0, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1000</strong> — det(A) = 5(2) − 1(0) = 10 ⇒ det(A⁻¹) = 1/10 = 0.1000.</details>

**DRILL-MATH-1071** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 3.5% and δB/B = 2.6%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.27</strong> — δZ/Z = √[(1×3.5)² + (2×2.6)²] = √[12.25 + 27.04] = 6.27%.</details>

**DRILL-MATH-1072** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 109 s (least count 0.1 s). If g has error 1.33%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.51</strong> — l = gT²/(4π²), %T = %t = (0.1/109)×100 = 0.09%. %l = 1.33 + 2×0.09 = 1.51%.</details>

**DRILL-MATH-1073** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, -1], [-3, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>26</strong> — Tr(A) = 5, det(A) = 3. Tr(A²) = Tr(A)² − 2det(A) = 19. Tr(B) = 2 + 5 + 19 = 26.</details>

**DRILL-MATH-1074** `[Divergence Theorem · Easy]` — For F = 1(xî + yĵ + zk̂) and any closed surface enclosing volume V = 21 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>63</strong> — ∇·F = 3×1 = 3. By Gauss Divergence theorem, flux = ∭(3)dV = 3×21 = 63.</details>

**DRILL-MATH-1075** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 13, 20, 31, 32]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.81</strong> — Mean x̄ = 21.40. s = √[∑(xᵢ−x̄)² / 4] = 9.81.</details>

**DRILL-MATH-1076** `[Determinants · Easy]` — For A = [[1, 6], [6, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0345</strong> — det(A) = 1(7) − 6(6) = -29 ⇒ det(A⁻¹) = 1/-29 = -0.0345.</details>

**DRILL-MATH-1077** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 3.7% and δB/B = 1.5%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.98</strong> — δZ/Z = √[(2×3.7)² + (2×1.5)²] = √[54.76 + 9.00] = 7.98%.</details>

**DRILL-MATH-1078** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 149 s (least count 0.1 s). If g has error 2.61%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.74</strong> — l = gT²/(4π²), %T = %t = (0.1/149)×100 = 0.07%. %l = 2.61 + 2×0.07 = 2.74%.</details>

**DRILL-MATH-1079** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, -2], [5, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>24</strong> — Tr(A) = 1, det(A) = -10. Tr(A²) = Tr(A)² − 2det(A) = 21. Tr(B) = 2 + 1 + 21 = 24.</details>

**DRILL-MATH-1080** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>125.66</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−8) = 10. Area = π(2²) = 12.57 ⇒ integral = 125.66.</details>

**DRILL-MATH-1081** `[Error Analysis (Stats) · Easy]` — Five lab readings are [16, 25, 26, 29, 33]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.30</strong> — Mean x̄ = 25.80. s = √[∑(xᵢ−x̄)² / 4] = 6.30.</details>

**DRILL-MATH-1082** `[Determinants · Easy]` — For A = [[1, 2], [1, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.3333</strong> — det(A) = 1(5) − 2(1) = 3 ⇒ det(A⁻¹) = 1/3 = 0.3333.</details>

**DRILL-MATH-1083** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 2.4% and δB/B = 2.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.37</strong> — δZ/Z = √[(2×2.4)² + (1×2.4)²] = √[23.04 + 5.76] = 5.37%.</details>

**DRILL-MATH-1084** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 47 s (least count 0.1 s). If g has error 4.15%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.58</strong> — l = gT²/(4π²), %T = %t = (0.1/47)×100 = 0.21%. %l = 4.15 + 2×0.21 = 4.58%.</details>

**DRILL-MATH-1085** `[Matrices & Eigenvalues · Easy]` — Let A = [[-2, -2], [3, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>4</strong> — Tr(A) = -6, det(A) = 14. Tr(A²) = Tr(A)² − 2det(A) = 8. Tr(B) = 2 + -6 + 8 = 4.</details>

**DRILL-MATH-1086** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 11 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>66</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×11 = 66.</details>

**DRILL-MATH-1087** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (6x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1021.02</strong> — ∂Q/∂x − ∂P/∂y = 6 − (−7) = 13. Area = π(5²) = 78.54 ⇒ integral = 1021.02.</details>

**DRILL-MATH-1088** `[Complex Numbers · Easy]` — For z = 1(cos 60° + i sin 60°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.500</strong> — De Moivre: Re(z^5) = 1^5 cos(300°) = 1 × 0.5000 = 0.500.</details>

**DRILL-MATH-1089** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 11, 12, 16, 30]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.26</strong> — Mean x̄ = 15.80. s = √[∑(xᵢ−x̄)² / 4] = 8.26.</details>

**DRILL-MATH-1090** `[Determinants · Easy]` — For A = [[4, 1], [3, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0400</strong> — det(A) = 4(7) − 1(3) = 25 ⇒ det(A⁻¹) = 1/25 = 0.0400.</details>

**DRILL-MATH-1091** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 0.7% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.43</strong> — δZ/Z = √[(2×0.7)² + (3×1.4)²] = √[1.96 + 17.64] = 4.43%.</details>

**DRILL-MATH-1092** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 175 s (least count 1.0 s). If g has error 1.9%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.04</strong> — l = gT²/(4π²), %T = %t = (1.0/175)×100 = 0.57%. %l = 1.9 + 2×0.57 = 3.04%.</details>

**DRILL-MATH-1093** `[Matrices & Eigenvalues · Easy]` — Let A = [[1, -3], [-1, -4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>22</strong> — Tr(A) = -3, det(A) = -7. Tr(A²) = Tr(A)² − 2det(A) = 23. Tr(B) = 2 + -3 + 23 = 22.</details>

**DRILL-MATH-1094** `[Divergence Theorem · Easy]` — For F = 3(xî + yĵ + zk̂) and any closed surface enclosing volume V = 38 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>342</strong> — ∇·F = 3×3 = 9. By Gauss Divergence theorem, flux = ∭(9)dV = 9×38 = 342.</details>

**DRILL-MATH-1095** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>150.80</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−8) = 12. Area = π(2²) = 12.57 ⇒ integral = 150.80.</details>

**DRILL-MATH-1096** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 11, 12, 13, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.90</strong> — Mean x̄ = 16.80. s = √[∑(xᵢ−x̄)² / 4] = 11.90.</details>

**DRILL-MATH-1097** `[Determinants · Easy]` — For A = [[1, 4], [6, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0435</strong> — det(A) = 1(1) − 4(6) = -23 ⇒ det(A⁻¹) = 1/-23 = -0.0435.</details>

**DRILL-MATH-1098** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 2.5% and δB/B = 1.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.53</strong> — δZ/Z = √[(2×2.5)² + (3×1.4)²] = √[25.00 + 17.64] = 6.53%.</details>

**DRILL-MATH-1099** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 51 s (least count 1.0 s). If g has error 4.25%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.17</strong> — l = gT²/(4π²), %T = %t = (1.0/51)×100 = 1.96%. %l = 4.25 + 2×1.96 = 8.17%.</details>

**DRILL-MATH-1100** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, 1], [-3, -1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>8</strong> — Tr(A) = 2, det(A) = 0. Tr(A²) = Tr(A)² − 2det(A) = 4. Tr(B) = 2 + 2 + 4 = 8.</details>

**DRILL-MATH-1101** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 16, 31, 40, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.81</strong> — Mean x̄ = 27.40. s = √[∑(xᵢ−x̄)² / 4] = 13.81.</details>

**DRILL-MATH-1102** `[Determinants · Easy]` — For A = [[5, 6], [2, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.3333</strong> — det(A) = 5(3) − 6(2) = 3 ⇒ det(A⁻¹) = 1/3 = 0.3333.</details>

**DRILL-MATH-1103** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 2.6% and δB/B = 1.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.50</strong> — δZ/Z = √[(2×2.6)² + (1×1.8)²] = √[27.04 + 3.24] = 5.50%.</details>

**DRILL-MATH-1104** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 150 s (least count 1.0 s). If g has error 1.74%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.07</strong> — l = gT²/(4π²), %T = %t = (1.0/150)×100 = 0.67%. %l = 1.74 + 2×0.67 = 3.07%.</details>

**DRILL-MATH-1105** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, -2], [-2, 4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>36</strong> — Tr(A) = 6, det(A) = 4. Tr(A²) = Tr(A)² − 2det(A) = 28. Tr(B) = 2 + 6 + 28 = 36.</details>

**DRILL-MATH-1106** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−7y + sin x)dx + (1x + cos y)dy] around the circle x² + y² = 1. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.13</strong> — ∂Q/∂x − ∂P/∂y = 1 − (−7) = 8. Area = π(1²) = 3.14 ⇒ integral = 25.13.</details>

**DRILL-MATH-1107** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 19, 23, 30, 32]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.83</strong> — Mean x̄ = 23.40. s = √[∑(xᵢ−x̄)² / 4] = 7.83.</details>

**DRILL-MATH-1108** `[Determinants · Easy]` — For A = [[5, 4], [4, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2500</strong> — det(A) = 5(4) − 4(4) = 4 ⇒ det(A⁻¹) = 1/4 = 0.2500.</details>

**DRILL-MATH-1109** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 1.4% and δB/B = 2.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.44</strong> — δZ/Z = √[(2×1.4)² + (2×2.9)²] = √[7.84 + 33.64] = 6.44%.</details>

**DRILL-MATH-1110** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 87 s (least count 0.2 s). If g has error 3.41%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.87</strong> — l = gT²/(4π²), %T = %t = (0.2/87)×100 = 0.23%. %l = 3.41 + 2×0.23 = 3.87%.</details>

**DRILL-MATH-1111** `[Matrices & Eigenvalues · Easy]` — Let A = [[1, 5], [0, 4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>24</strong> — Tr(A) = 5, det(A) = 4. Tr(A²) = Tr(A)² − 2det(A) = 17. Tr(B) = 2 + 5 + 17 = 24.</details>

**DRILL-MATH-1112** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (1x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>254.47</strong> — ∂Q/∂x − ∂P/∂y = 1 − (−8) = 9. Area = π(3²) = 28.27 ⇒ integral = 254.47.</details>

**DRILL-MATH-1113** `[Complex Numbers · Easy]` — For z = 1(cos 60° + i sin 60°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.500</strong> — De Moivre: Re(z^2) = 1^2 cos(120°) = 1 × -0.5000 = -0.500.</details>

**DRILL-MATH-1114** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 23, 31, 35, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.24</strong> — Mean x̄ = 27.40. s = √[∑(xᵢ−x̄)² / 4] = 11.24.</details>

**DRILL-MATH-1115** `[Determinants · Easy]` — For A = [[5, 1], [3, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1429</strong> — det(A) = 5(2) − 1(3) = 7 ⇒ det(A⁻¹) = 1/7 = 0.1429.</details>

**DRILL-MATH-1116** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^2. Independent percentage uncertainties are δA/A = 2.0% and δB/B = 0.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.24</strong> — δZ/Z = √[(2×2.0)² + (2×0.7)²] = √[16.00 + 1.96] = 4.24%.</details>

**DRILL-MATH-1117** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 109 s (least count 0.2 s). If g has error 1.55%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.92</strong> — l = gT²/(4π²), %T = %t = (0.2/109)×100 = 0.18%. %l = 1.55 + 2×0.18 = 1.92%.</details>

**DRILL-MATH-1118** `[Matrices & Eigenvalues · Easy]` — Let A = [[1, 5], [1, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>16</strong> — Tr(A) = -1, det(A) = -7. Tr(A²) = Tr(A)² − 2det(A) = 15. Tr(B) = 2 + -1 + 15 = 16.</details>

**DRILL-MATH-1119** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 20, 25, 30, 32]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.36</strong> — Mean x̄ = 24.20. s = √[∑(xᵢ−x̄)² / 4] = 7.36.</details>

**DRILL-MATH-1120** `[Determinants · Easy]` — For A = [[3, 6], [1, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0556</strong> — det(A) = 3(8) − 6(1) = 18 ⇒ det(A⁻¹) = 1/18 = 0.0556.</details>

**DRILL-MATH-1121** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 0.7% and δB/B = 0.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.52</strong> — δZ/Z = √[(2×0.7)² + (3×0.7)²] = √[1.96 + 4.41] = 2.52%.</details>

**DRILL-MATH-1122** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 96 s (least count 0.2 s). If g has error 3.73%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.15</strong> — l = gT²/(4π²), %T = %t = (0.2/96)×100 = 0.21%. %l = 3.73 + 2×0.21 = 4.15%.</details>

**DRILL-MATH-1123** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, -1], [-1, -1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>46</strong> — Tr(A) = 5, det(A) = -7. Tr(A²) = Tr(A)² − 2det(A) = 39. Tr(B) = 2 + 5 + 39 = 46.</details>

**DRILL-MATH-1124** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>138.23</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−4) = 11. Area = π(2²) = 12.57 ⇒ integral = 138.23.</details>

**DRILL-MATH-1125** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 13, 22, 31, 34]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.06</strong> — Mean x̄ = 22.40. s = √[∑(xᵢ−x̄)² / 4] = 10.06.</details>

**DRILL-MATH-1126** `[Determinants · Easy]` — For A = [[8, 1], [2, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0714</strong> — det(A) = 8(2) − 1(2) = 14 ⇒ det(A⁻¹) = 1/14 = 0.0714.</details>

**DRILL-MATH-1127** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 1.8% and δB/B = 4.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.53</strong> — δZ/Z = √[(2×1.8)² + (3×4.0)²] = √[12.96 + 144.00] = 12.53%.</details>

**DRILL-MATH-1128** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 132 s (least count 0.1 s). If g has error 2.23%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.38</strong> — l = gT²/(4π²), %T = %t = (0.1/132)×100 = 0.08%. %l = 2.23 + 2×0.08 = 2.38%.</details>

**DRILL-MATH-1129** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, -4], [-4, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>66</strong> — Tr(A) = -2, det(A) = -31. Tr(A²) = Tr(A)² − 2det(A) = 66. Tr(B) = 2 + -2 + 66 = 66.</details>

**DRILL-MATH-1130** `[Divergence Theorem · Easy]` — For F = 4(xî + yĵ + zk̂) and any closed surface enclosing volume V = 5 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>60</strong> — ∇·F = 3×4 = 12. By Gauss Divergence theorem, flux = ∭(12)dV = 12×5 = 60.</details>

**DRILL-MATH-1131** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 22, 34, 34, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.93</strong> — Mean x̄ = 28.80. s = √[∑(xᵢ−x̄)² / 4] = 9.93.</details>

**DRILL-MATH-1132** `[Determinants · Easy]` — For A = [[4, 6], [4, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.2500</strong> — det(A) = 4(7) − 6(4) = 4 ⇒ det(A⁻¹) = 1/4 = 0.2500.</details>

**DRILL-MATH-1133** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 2.8% and δB/B = 0.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.55</strong> — δZ/Z = √[(3×2.8)² + (2×0.8)²] = √[70.56 + 2.56] = 8.55%.</details>

**DRILL-MATH-1134** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 179 s (least count 0.2 s). If g has error 0.79%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.01</strong> — l = gT²/(4π²), %T = %t = (0.2/179)×100 = 0.11%. %l = 0.79 + 2×0.11 = 1.01%.</details>

**DRILL-MATH-1135** `[Matrices & Eigenvalues · Easy]` — Let A = [[0, 3], [1, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>14</strong> — Tr(A) = -3, det(A) = -3. Tr(A²) = Tr(A)² − 2det(A) = 15. Tr(B) = 2 + -3 + 15 = 14.</details>

**DRILL-MATH-1136** `[Divergence Theorem · Easy]` — For F = 4(xî + yĵ + zk̂) and any closed surface enclosing volume V = 12 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>144</strong> — ∇·F = 3×4 = 12. By Gauss Divergence theorem, flux = ∭(12)dV = 12×12 = 144.</details>

**DRILL-MATH-1137** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−8y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>188.50</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−8) = 15. Area = π(2²) = 12.57 ⇒ integral = 188.50.</details>

**DRILL-MATH-1138** `[Complex Numbers · Easy]` — For z = 1(cos 30° + i sin 30°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^3) = 1^3 cos(90°) = 1 × 0.0000 = 0.000.</details>

**DRILL-MATH-1139** `[Error Analysis (Stats) · Easy]` — Five lab readings are [15, 19, 20, 26, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.56</strong> — Mean x̄ = 23.40. s = √[∑(xᵢ−x̄)² / 4] = 8.56.</details>

**DRILL-MATH-1140** `[Determinants · Easy]` — For A = [[7, 5], [4, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0278</strong> — det(A) = 7(8) − 5(4) = 36 ⇒ det(A⁻¹) = 1/36 = 0.0278.</details>

**DRILL-MATH-1141** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 1.7% and δB/B = 1.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.72</strong> — δZ/Z = √[(3×1.7)² + (2×1.3)²] = √[26.01 + 6.76] = 5.72%.</details>

**DRILL-MATH-1142** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 155 s (least count 0.2 s). If g has error 2.28%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.54</strong> — l = gT²/(4π²), %T = %t = (0.2/155)×100 = 0.13%. %l = 2.28 + 2×0.13 = 2.54%.</details>

**DRILL-MATH-1143** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, -1], [-2, 4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>32</strong> — Tr(A) = 1, det(A) = -14. Tr(A²) = Tr(A)² − 2det(A) = 29. Tr(B) = 2 + 1 + 29 = 32.</details>

**DRILL-MATH-1144** `[Divergence Theorem · Easy]` — For F = 9(xî + yĵ + zk̂) and any closed surface enclosing volume V = 23 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>621</strong> — ∇·F = 3×9 = 27. By Gauss Divergence theorem, flux = ∭(27)dV = 27×23 = 621.</details>

**DRILL-MATH-1145** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−1y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>785.40</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−1) = 10. Area = π(5²) = 78.54 ⇒ integral = 785.40.</details>

**DRILL-MATH-1146** `[Complex Numbers · Easy]` — For z = 3(cos 150° + i sin 150°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-40.500</strong> — De Moivre: Re(z^4) = 3^4 cos(600°) = 81 × -0.5000 = -40.500.</details>

**DRILL-MATH-1147** `[Error Analysis (Stats) · Easy]` — Five lab readings are [12, 21, 22, 27, 33]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.78</strong> — Mean x̄ = 23.00. s = √[∑(xᵢ−x̄)² / 4] = 7.78.</details>

**DRILL-MATH-1148** `[Determinants · Easy]` — For A = [[1, 5], [1, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.3333</strong> — det(A) = 1(8) − 5(1) = 3 ⇒ det(A⁻¹) = 1/3 = 0.3333.</details>

**DRILL-MATH-1149** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 3.3% and δB/B = 2.1%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.12</strong> — δZ/Z = √[(2×3.3)² + (3×2.1)²] = √[43.56 + 39.69] = 9.12%.</details>

**DRILL-MATH-1150** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 140 s (least count 0.2 s). If g has error 3.3%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.59</strong> — l = gT²/(4π²), %T = %t = (0.2/140)×100 = 0.14%. %l = 3.3 + 2×0.14 = 3.59%.</details>

**DRILL-MATH-1151** `[Matrices & Eigenvalues · Easy]` — Let A = [[-3, -2], [5, 3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>0</strong> — Tr(A) = 0, det(A) = 1. Tr(A²) = Tr(A)² − 2det(A) = -2. Tr(B) = 2 + 0 + -2 = 0.</details>

**DRILL-MATH-1152** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1021.02</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−9) = 13. Area = π(5²) = 78.54 ⇒ integral = 1021.02.</details>

**DRILL-MATH-1153** `[Error Analysis (Stats) · Easy]` — Five lab readings are [18, 20, 34, 35, 40]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.79</strong> — Mean x̄ = 29.40. s = √[∑(xᵢ−x̄)² / 4] = 9.79.</details>

**DRILL-MATH-1154** `[Determinants · Easy]` — For A = [[8, 2], [3, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0294</strong> — det(A) = 8(5) − 2(3) = 34 ⇒ det(A⁻¹) = 1/34 = 0.0294.</details>

**DRILL-MATH-1155** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 0.8% and δB/B = 1.0%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.12</strong> — δZ/Z = √[(3×0.8)² + (2×1.0)²] = √[5.76 + 4.00] = 3.12%.</details>

**DRILL-MATH-1156** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 75 s (least count 0.1 s). If g has error 0.88%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.15</strong> — l = gT²/(4π²), %T = %t = (0.1/75)×100 = 0.13%. %l = 0.88 + 2×0.13 = 1.15%.</details>

**DRILL-MATH-1157** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 18 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>108</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×18 = 108.</details>

**DRILL-MATH-1158** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 21, 26, 37, 38]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.33</strong> — Mean x̄ = 27.20. s = √[∑(xᵢ−x̄)² / 4] = 10.33.</details>

**DRILL-MATH-1159** `[Determinants · Easy]` — For A = [[5, 0], [2, 5]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0400</strong> — det(A) = 5(5) − 0(2) = 25 ⇒ det(A⁻¹) = 1/25 = 0.0400.</details>

**DRILL-MATH-1160** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 1.7% and δB/B = 3.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.10</strong> — δZ/Z = √[(2×1.7)² + (1×3.8)²] = √[11.56 + 14.44] = 5.10%.</details>

**DRILL-MATH-1161** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 113 s (least count 1.0 s). If g has error 1.87%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.64</strong> — l = gT²/(4π²), %T = %t = (1.0/113)×100 = 0.88%. %l = 1.87 + 2×0.88 = 3.64%.</details>

**DRILL-MATH-1162** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, -4], [1, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>42</strong> — Tr(A) = 3, det(A) = -14. Tr(A²) = Tr(A)² − 2det(A) = 37. Tr(B) = 2 + 3 + 37 = 42.</details>

**DRILL-MATH-1163** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (1x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>251.33</strong> — ∂Q/∂x − ∂P/∂y = 1 − (−4) = 5. Area = π(4²) = 50.27 ⇒ integral = 251.33.</details>

**DRILL-MATH-1164** `[Error Analysis (Stats) · Easy]` — Five lab readings are [18, 24, 26, 26, 28]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.85</strong> — Mean x̄ = 24.40. s = √[∑(xᵢ−x̄)² / 4] = 3.85.</details>

**DRILL-MATH-1165** `[Determinants · Easy]` — For A = [[8, 4], [5, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.2500</strong> — det(A) = 8(2) − 4(5) = -4 ⇒ det(A⁻¹) = 1/-4 = -0.2500.</details>

**DRILL-MATH-1166** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 2.0% and δB/B = 3.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.09</strong> — δZ/Z = √[(1×2.0)² + (2×3.4)²] = √[4.00 + 46.24] = 7.09%.</details>

**DRILL-MATH-1167** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 154 s (least count 0.2 s). If g has error 2.42%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.68</strong> — l = gT²/(4π²), %T = %t = (0.2/154)×100 = 0.13%. %l = 2.42 + 2×0.13 = 2.68%.</details>

**DRILL-MATH-1168** `[Matrices & Eigenvalues · Easy]` — Let A = [[-1, -1], [4, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>14</strong> — Tr(A) = -6, det(A) = 9. Tr(A²) = Tr(A)² − 2det(A) = 18. Tr(B) = 2 + -6 + 18 = 14.</details>

**DRILL-MATH-1169** `[Divergence Theorem · Easy]` — For F = 4(xî + yĵ + zk̂) and any closed surface enclosing volume V = 29 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>348</strong> — ∇·F = 3×4 = 12. By Gauss Divergence theorem, flux = ∭(12)dV = 12×29 = 348.</details>

**DRILL-MATH-1170** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−9y + sin x)dx + (7x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>452.39</strong> — ∂Q/∂x − ∂P/∂y = 7 − (−9) = 16. Area = π(3²) = 28.27 ⇒ integral = 452.39.</details>

**DRILL-MATH-1171** `[Error Analysis (Stats) · Easy]` — Five lab readings are [18, 23, 28, 31, 35]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.67</strong> — Mean x̄ = 27.00. s = √[∑(xᵢ−x̄)² / 4] = 6.67.</details>

**DRILL-MATH-1172** `[Determinants · Easy]` — For A = [[6, 3], [3, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1111</strong> — det(A) = 6(3) − 3(3) = 9 ⇒ det(A⁻¹) = 1/9 = 0.1111.</details>

**DRILL-MATH-1173** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^2. Independent percentage uncertainties are δA/A = 3.0% and δB/B = 1.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.37</strong> — δZ/Z = √[(3×3.0)² + (2×1.3)²] = √[81.00 + 6.76] = 9.37%.</details>

**DRILL-MATH-1174** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 154 s (least count 0.5 s). If g has error 4.12%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.77</strong> — l = gT²/(4π²), %T = %t = (0.5/154)×100 = 0.32%. %l = 4.12 + 2×0.32 = 4.77%.</details>

**DRILL-MATH-1175** `[Matrices & Eigenvalues · Easy]` — Let A = [[5, 5], [-4, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-8</strong> — Tr(A) = 5, det(A) = 20. Tr(A²) = Tr(A)² − 2det(A) = -15. Tr(B) = 2 + 5 + -15 = -8.</details>

**DRILL-MATH-1176** `[Divergence Theorem · Easy]` — For F = 6(xî + yĵ + zk̂) and any closed surface enclosing volume V = 20 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>360</strong> — ∇·F = 3×6 = 18. By Gauss Divergence theorem, flux = ∭(18)dV = 18×20 = 360.</details>

**DRILL-MATH-1177** `[Complex Numbers · Easy]` — For z = 3(cos 45° + i sin 45°), what is the real part Re(z^5)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-171.827</strong> — De Moivre: Re(z^5) = 3^5 cos(225°) = 243 × -0.7071 = -171.827.</details>

**DRILL-MATH-1178** `[Error Analysis (Stats) · Easy]` — Five lab readings are [18, 22, 25, 33, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.50</strong> — Mean x̄ = 27.40. s = √[∑(xᵢ−x̄)² / 4] = 8.50.</details>

**DRILL-MATH-1179** `[Determinants · Easy]` — For A = [[2, 4], [4, 4]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.1250</strong> — det(A) = 2(4) − 4(4) = -8 ⇒ det(A⁻¹) = 1/-8 = -0.1250.</details>

**DRILL-MATH-1180** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 3.8% and δB/B = 3.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.10</strong> — δZ/Z = √[(3×3.8)² + (3×3.3)²] = √[129.96 + 98.01] = 15.10%.</details>

**DRILL-MATH-1181** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 109 s (least count 0.2 s). If g has error 4.39%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.76</strong> — l = gT²/(4π²), %T = %t = (0.2/109)×100 = 0.18%. %l = 4.39 + 2×0.18 = 4.76%.</details>

**DRILL-MATH-1182** `[Matrices & Eigenvalues · Easy]` — Let A = [[0, 4], [0, -1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>2</strong> — Tr(A) = -1, det(A) = 0. Tr(A²) = Tr(A)² − 2det(A) = 1. Tr(B) = 2 + -1 + 1 = 2.</details>

**DRILL-MATH-1183** `[Divergence Theorem · Easy]` — For F = 2(xî + yĵ + zk̂) and any closed surface enclosing volume V = 23 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>138</strong> — ∇·F = 3×2 = 6. By Gauss Divergence theorem, flux = ∭(6)dV = 6×23 = 138.</details>

**DRILL-MATH-1184** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1099.56</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−6) = 14. Area = π(5²) = 78.54 ⇒ integral = 1099.56.</details>

**DRILL-MATH-1185** `[Error Analysis (Stats) · Easy]` — Five lab readings are [17, 23, 34, 36, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.36</strong> — Mean x̄ = 29.80. s = √[∑(xᵢ−x̄)² / 4] = 9.36.</details>

**DRILL-MATH-1186** `[Determinants · Easy]` — For A = [[7, 3], [4, 6]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0333</strong> — det(A) = 7(6) − 3(4) = 30 ⇒ det(A⁻¹) = 1/30 = 0.0333.</details>

**DRILL-MATH-1187** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 0.7% and δB/B = 0.9%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.28</strong> — δZ/Z = √[(3×0.7)² + (1×0.9)²] = √[4.41 + 0.81] = 2.28%.</details>

**DRILL-MATH-1188** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 114 s (least count 0.1 s). If g has error 4.7%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.88</strong> — l = gT²/(4π²), %T = %t = (0.1/114)×100 = 0.09%. %l = 4.7 + 2×0.09 = 4.88%.</details>

**DRILL-MATH-1189** `[Matrices & Eigenvalues · Easy]` — Let A = [[-1, 1], [-4, -1]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-6</strong> — Tr(A) = -2, det(A) = 5. Tr(A²) = Tr(A)² − 2det(A) = -6. Tr(B) = 2 + -2 + -6 = -6.</details>

**DRILL-MATH-1190** `[Divergence Theorem · Easy]` — For F = 3(xî + yĵ + zk̂) and any closed surface enclosing volume V = 11 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>99</strong> — ∇·F = 3×3 = 9. By Gauss Divergence theorem, flux = ∭(9)dV = 9×11 = 99.</details>

**DRILL-MATH-1191** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−4y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>75.40</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−4) = 6. Area = π(2²) = 12.57 ⇒ integral = 75.40.</details>

**DRILL-MATH-1192** `[Error Analysis (Stats) · Easy]` — Five lab readings are [11, 25, 26, 29, 31]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.86</strong> — Mean x̄ = 24.40. s = √[∑(xᵢ−x̄)² / 4] = 7.86.</details>

**DRILL-MATH-1193** `[Determinants · Easy]` — For A = [[8, 3], [3, 3]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0667</strong> — det(A) = 8(3) − 3(3) = 15 ⇒ det(A⁻¹) = 1/15 = 0.0667.</details>

**DRILL-MATH-1194** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^1. Independent percentage uncertainties are δA/A = 1.4% and δB/B = 0.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.91</strong> — δZ/Z = √[(2×1.4)² + (1×0.8)²] = √[7.84 + 0.64] = 2.91%.</details>

**DRILL-MATH-1195** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 92 s (least count 1.0 s). If g has error 2.91%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.08</strong> — l = gT²/(4π²), %T = %t = (1.0/92)×100 = 1.09%. %l = 2.91 + 2×1.09 = 5.08%.</details>

**DRILL-MATH-1196** `[Matrices & Eigenvalues · Easy]` — Let A = [[6, -2], [4, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>34</strong> — Tr(A) = 8, det(A) = 20. Tr(A²) = Tr(A)² − 2det(A) = 24. Tr(B) = 2 + 8 + 24 = 34.</details>

**DRILL-MATH-1197** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−6y + sin x)dx + (2x + cos y)dy] around the circle x² + y² = 4. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>100.53</strong> — ∂Q/∂x − ∂P/∂y = 2 − (−6) = 8. Area = π(2²) = 12.57 ⇒ integral = 100.53.</details>

**DRILL-MATH-1198** `[Error Analysis (Stats) · Easy]` — Five lab readings are [17, 24, 25, 30, 36]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.09</strong> — Mean x̄ = 26.40. s = √[∑(xᵢ−x̄)² / 4] = 7.09.</details>

**DRILL-MATH-1199** `[Determinants · Easy]` — For A = [[4, 3], [6, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.1000</strong> — det(A) = 4(2) − 3(6) = -10 ⇒ det(A⁻¹) = 1/-10 = -0.1000.</details>

**DRILL-MATH-1200** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 3.5% and δB/B = 3.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.47</strong> — δZ/Z = √[(1×3.5)² + (2×3.3)²] = √[12.25 + 43.56] = 7.47%.</details>

**DRILL-MATH-1201** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 126 s (least count 0.5 s). If g has error 1.82%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.61</strong> — l = gT²/(4π²), %T = %t = (0.5/126)×100 = 0.40%. %l = 1.82 + 2×0.40 = 2.61%.</details>

**DRILL-MATH-1202** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, -2], [4, -2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-6</strong> — Tr(A) = 0, det(A) = 4. Tr(A²) = Tr(A)² − 2det(A) = -8. Tr(B) = 2 + 0 + -8 = -6.</details>

**DRILL-MATH-1203** `[Divergence Theorem · Easy]` — For F = 9(xî + yĵ + zk̂) and any closed surface enclosing volume V = 14 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>378</strong> — ∇·F = 3×9 = 27. By Gauss Divergence theorem, flux = ∭(27)dV = 27×14 = 378.</details>

**DRILL-MATH-1204** `[Complex Numbers · Easy]` — For z = 1(cos 45° + i sin 45°), what is the real part Re(z^2)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.000</strong> — De Moivre: Re(z^2) = 1^2 cos(90°) = 1 × 0.0000 = 0.000.</details>

**DRILL-MATH-1205** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 15, 22, 24, 33]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.81</strong> — Mean x̄ = 20.80. s = √[∑(xᵢ−x̄)² / 4] = 8.81.</details>

**DRILL-MATH-1206** `[Determinants · Easy]` — For A = [[3, 5], [4, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0714</strong> — det(A) = 3(2) − 5(4) = -14 ⇒ det(A⁻¹) = 1/-14 = -0.0714.</details>

**DRILL-MATH-1207** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^1. Independent percentage uncertainties are δA/A = 2.2% and δB/B = 2.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.56</strong> — δZ/Z = √[(1×2.2)² + (1×2.8)²] = √[4.84 + 7.84] = 3.56%.</details>

**DRILL-MATH-1208** `[Error Analysis · Easy]` — For 100 pendulum swings, total time is t = 171 s (least count 0.1 s). If g has error 2.57%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.69</strong> — l = gT²/(4π²), %T = %t = (0.1/171)×100 = 0.06%. %l = 2.57 + 2×0.06 = 2.69%.</details>

**DRILL-MATH-1209** `[Matrices & Eigenvalues · Easy]` — Let A = [[4, 2], [3, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>54</strong> — Tr(A) = -1, det(A) = -26. Tr(A²) = Tr(A)² − 2det(A) = 53. Tr(B) = 2 + -1 + 53 = 54.</details>

**DRILL-MATH-1210** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−3y + sin x)dx + (9x + cos y)dy] around the circle x² + y² = 9. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>339.29</strong> — ∂Q/∂x − ∂P/∂y = 9 − (−3) = 12. Area = π(3²) = 28.27 ⇒ integral = 339.29.</details>

**DRILL-MATH-1211** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 17, 18, 33, 34]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.77</strong> — Mean x̄ = 23.00. s = √[∑(xᵢ−x̄)² / 4] = 9.77.</details>

**DRILL-MATH-1212** `[Determinants · Easy]` — For A = [[1, 2], [0, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1429</strong> — det(A) = 1(7) − 2(0) = 7 ⇒ det(A⁻¹) = 1/7 = 0.1429.</details>

**DRILL-MATH-1213** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^3. Independent percentage uncertainties are δA/A = 1.7% and δB/B = 2.1%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.11</strong> — δZ/Z = √[(3×1.7)² + (3×2.1)²] = √[26.01 + 39.69] = 8.11%.</details>

**DRILL-MATH-1214** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 106 s (least count 1.0 s). If g has error 3.68%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.57</strong> — l = gT²/(4π²), %T = %t = (1.0/106)×100 = 0.94%. %l = 3.68 + 2×0.94 = 5.57%.</details>

**DRILL-MATH-1215** `[Matrices & Eigenvalues · Easy]` — Let A = [[3, 2], [-2, -3]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>12</strong> — Tr(A) = 0, det(A) = -5. Tr(A²) = Tr(A)² − 2det(A) = 10. Tr(B) = 2 + 0 + 10 = 12.</details>

**DRILL-MATH-1216** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (8x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>653.45</strong> — ∂Q/∂x − ∂P/∂y = 8 − (−5) = 13. Area = π(4²) = 50.27 ⇒ integral = 653.45.</details>

**DRILL-MATH-1217** `[Complex Numbers · Easy]` — For z = 2(cos 90° + i sin 90°), what is the real part Re(z^3)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.000</strong> — De Moivre: Re(z^3) = 2^3 cos(270°) = 8 × -0.0000 = -0.000.</details>

**DRILL-MATH-1218** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 20, 22, 23, 30]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.21</strong> — Mean x̄ = 21.00. s = √[∑(xᵢ−x̄)² / 4] = 7.21.</details>

**DRILL-MATH-1219** `[Determinants · Easy]` — For A = [[7, 0], [0, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.0714</strong> — det(A) = 7(2) − 0(0) = 14 ⇒ det(A⁻¹) = 1/14 = 0.0714.</details>

**DRILL-MATH-1220** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^2. Independent percentage uncertainties are δA/A = 0.6% and δB/B = 2.4%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.84</strong> — δZ/Z = √[(1×0.6)² + (2×2.4)²] = √[0.36 + 23.04] = 4.84%.</details>

**DRILL-MATH-1221** `[Error Analysis · Easy]` — For 50 pendulum swings, total time is t = 166 s (least count 0.5 s). If g has error 1.68%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.28</strong> — l = gT²/(4π²), %T = %t = (0.5/166)×100 = 0.30%. %l = 1.68 + 2×0.30 = 2.28%.</details>

**DRILL-MATH-1222** `[Matrices & Eigenvalues · Easy]` — Let A = [[-4, 1], [-3, 2]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>14</strong> — Tr(A) = -2, det(A) = -5. Tr(A²) = Tr(A)² − 2det(A) = 14. Tr(B) = 2 + -2 + 14 = 14.</details>

**DRILL-MATH-1223** `[Divergence Theorem · Easy]` — For F = 1(xî + yĵ + zk̂) and any closed surface enclosing volume V = 18 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>54</strong> — ∇·F = 3×1 = 3. By Gauss Divergence theorem, flux = ∭(3)dV = 3×18 = 54.</details>

**DRILL-MATH-1224** `[Complex Numbers · Easy]` — For z = 2(cos 45° + i sin 45°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-16.000</strong> — De Moivre: Re(z^4) = 2^4 cos(180°) = 16 × -1.0000 = -16.000.</details>

**DRILL-MATH-1225** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 17, 29, 31, 32]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.78</strong> — Mean x̄ = 23.80. s = √[∑(xᵢ−x̄)² / 4] = 9.78.</details>

**DRILL-MATH-1226** `[Determinants · Easy]` — For A = [[1, 0], [3, 8]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.1250</strong> — det(A) = 1(8) − 0(3) = 8 ⇒ det(A⁻¹) = 1/8 = 0.1250.</details>

**DRILL-MATH-1227** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^1. Independent percentage uncertainties are δA/A = 1.9% and δB/B = 2.7%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.30</strong> — δZ/Z = √[(1×1.9)² + (1×2.7)²] = √[3.61 + 7.29] = 3.30%.</details>

**DRILL-MATH-1228** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 160 s (least count 0.2 s). If g has error 3.82%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.07</strong> — l = gT²/(4π²), %T = %t = (0.2/160)×100 = 0.12%. %l = 3.82 + 2×0.12 = 4.07%.</details>

**DRILL-MATH-1229** `[Matrices & Eigenvalues · Easy]` — Let A = [[2, -4], [-3, -5]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>52</strong> — Tr(A) = -3, det(A) = -22. Tr(A²) = Tr(A)² − 2det(A) = 53. Tr(B) = 2 + -3 + 53 = 52.</details>

**DRILL-MATH-1230** `[Complex Numbers · Easy]` — For z = 1(cos 30° + i sin 30°), what is the real part Re(z^4)? (3 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.500</strong> — De Moivre: Re(z^4) = 1^4 cos(120°) = 1 × -0.5000 = -0.500.</details>

**DRILL-MATH-1231** `[Error Analysis (Stats) · Easy]` — Five lab readings are [21, 22, 25, 27, 35]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.57</strong> — Mean x̄ = 26.00. s = √[∑(xᵢ−x̄)² / 4] = 5.57.</details>

**DRILL-MATH-1232** `[Determinants · Easy]` — For A = [[1, 1], [1, 2]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.0000</strong> — det(A) = 1(2) − 1(1) = 1 ⇒ det(A⁻¹) = 1/1 = 1.0000.</details>

**DRILL-MATH-1233** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^2 / B^3. Independent percentage uncertainties are δA/A = 2.5% and δB/B = 2.2%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.28</strong> — δZ/Z = √[(2×2.5)² + (3×2.2)²] = √[25.00 + 43.56] = 8.28%.</details>

**DRILL-MATH-1234** `[Error Analysis · Easy]` — For 40 pendulum swings, total time is t = 119 s (least count 0.1 s). If g has error 1.31%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.48</strong> — l = gT²/(4π²), %T = %t = (0.1/119)×100 = 0.08%. %l = 1.31 + 2×0.08 = 1.48%.</details>

**DRILL-MATH-1235** `[Matrices & Eigenvalues · Easy]` — Let A = [[-5, -1], [-2, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>26</strong> — Tr(A) = -5, det(A) = -2. Tr(A²) = Tr(A)² − 2det(A) = 29. Tr(B) = 2 + -5 + 29 = 26.</details>

**DRILL-MATH-1236** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (5x + cos y)dy] around the circle x² + y² = 25. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>785.40</strong> — ∂Q/∂x − ∂P/∂y = 5 − (−5) = 10. Area = π(5²) = 78.54 ⇒ integral = 785.40.</details>

**DRILL-MATH-1237** `[Error Analysis (Stats) · Easy]` — Five lab readings are [14, 15, 19, 19, 29]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.93</strong> — Mean x̄ = 19.20. s = √[∑(xᵢ−x̄)² / 4] = 5.93.</details>

**DRILL-MATH-1238** `[Determinants · Easy]` — For A = [[4, 6], [6, 1]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.0312</strong> — det(A) = 4(1) − 6(6) = -32 ⇒ det(A⁻¹) = 1/-32 = -0.0312.</details>

**DRILL-MATH-1239** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^1 / B^3. Independent percentage uncertainties are δA/A = 1.0% and δB/B = 2.3%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.97</strong> — δZ/Z = √[(1×1.0)² + (3×2.3)²] = √[1.00 + 47.61] = 6.97%.</details>

**DRILL-MATH-1240** `[Error Analysis · Easy]` — For 20 pendulum swings, total time is t = 98 s (least count 0.5 s). If g has error 3.59%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.61</strong> — l = gT²/(4π²), %T = %t = (0.5/98)×100 = 0.51%. %l = 3.59 + 2×0.51 = 4.61%.</details>

**DRILL-MATH-1241** `[Matrices & Eigenvalues · Easy]` — Let A = [[4, 4], [3, 0]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>46</strong> — Tr(A) = 4, det(A) = -12. Tr(A²) = Tr(A)² − 2det(A) = 40. Tr(B) = 2 + 4 + 40 = 46.</details>

**DRILL-MATH-1242** `[Divergence Theorem · Easy]` — For F = 5(xî + yĵ + zk̂) and any closed surface enclosing volume V = 16 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>240</strong> — ∇·F = 3×5 = 15. By Gauss Divergence theorem, flux = ∭(15)dV = 15×16 = 240.</details>

**DRILL-MATH-1243** `[Error Analysis (Stats) · Easy]` — Five lab readings are [13, 26, 29, 32, 37]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.02</strong> — Mean x̄ = 27.40. s = √[∑(xᵢ−x̄)² / 4] = 9.02.</details>

**DRILL-MATH-1244** `[Determinants · Easy]` — For A = [[1, 5], [2, 7]], compute det(A⁻¹). (4 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.3333</strong> — det(A) = 1(7) − 5(2) = -3 ⇒ det(A⁻¹) = 1/-3 = -0.3333.</details>

**DRILL-MATH-1245** `[Error Propagation (Quadrature) · Easy]` — A physical quantity is Z = A^3 / B^1. Independent percentage uncertainties are δA/A = 1.4% and δB/B = 1.8%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.57</strong> — δZ/Z = √[(3×1.4)² + (1×1.8)²] = √[17.64 + 3.24] = 4.57%.</details>

**DRILL-MATH-1246** `[Error Analysis · Easy]` — For 200 pendulum swings, total time is t = 106 s (least count 0.5 s). If g has error 3.71%, max percentage error in length l is ____ %. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.65</strong> — l = gT²/(4π²), %T = %t = (0.5/106)×100 = 0.47%. %l = 3.71 + 2×0.47 = 4.65%.</details>

**DRILL-MATH-1247** `[Matrices & Eigenvalues · Easy]` — Let A = [[4, 0], [4, 4]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>42</strong> — Tr(A) = 8, det(A) = 16. Tr(A²) = Tr(A)² − 2det(A) = 32. Tr(B) = 2 + 8 + 32 = 42.</details>

**DRILL-MATH-1248** `[Divergence Theorem · Easy]` — For F = 5(xî + yĵ + zk̂) and any closed surface enclosing volume V = 37 m³, the outward flux ∯ F · n̂ dS is ____. (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>555</strong> — ∇·F = 3×5 = 15. By Gauss Divergence theorem, flux = ∭(15)dV = 15×37 = 555.</details>

**DRILL-MATH-1249** `[Green's Theorem · Easy]` — Evaluate anticlockwise ∮ [(−5y + sin x)dx + (4x + cos y)dy] around the circle x² + y² = 16. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>452.39</strong> — ∂Q/∂x − ∂P/∂y = 4 − (−5) = 9. Area = π(4²) = 50.27 ⇒ integral = 452.39.</details>

**DRILL-MATH-1250** `[Error Analysis (Stats) · Easy]` — Five lab readings are [10, 19, 31, 38, 39]. Find the sample standard deviation s (using N−1 denominator). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.58</strong> — Mean x̄ = 27.40. s = √[∑(xᵢ−x̄)² / 4] = 12.58.</details>
