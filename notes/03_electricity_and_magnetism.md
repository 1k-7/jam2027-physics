# Priority #3: Electricity & Magnetism

> **Weightage:** 15.0% (81 Q across 2018–2026, ~9.0 Q/paper) &nbsp;|&nbsp; **Difficulty:** Med–Hard &nbsp;|&nbsp; **Trend:** Growing &nbsp;|&nbsp; **Best Textbook:** D.J. Griffiths — Intro to Electrodynamics

**Official Syllabus (Section 4):** Coulomb's law, Gauss's law, electric field and potential, electrostatic boundary conditions, solution of Laplace's equation for simple cases (up to 2D); Conductors, capacitors, dielectrics, dielectric polarization, volume and surface bound charges, electrostatic energy; Biot-Savart law, Ampere's law, Faraday's law of electromagnetic induction, self and mutual inductance; Alternating currents, simple DC and AC circuits with R, L and C components; Displacement current, Maxwell's equations and plane EM waves, Poynting's theorem, reflection and refraction at a dielectric interface (normal incidence); Lorentz Force and motion of charged particles in E and B fields.

Top mark-scoring pillar (15.0%, ~9.0 Q/paper; surged to 18 M in JAM 2025!). Electrostatics alone is the #2 most-asked chapter in ALL of JAM Physics (31 Q, 5.7%). Master Griffiths Ch. 1–9 essentials.

![em_bc](../assets/svg/em_bc.svg)

![gauss_sphere](../assets/svg/gauss_sphere.svg)

![rlc_phasor](../assets/svg/rlc_phasor.svg)

## 1. Electrostatics: Gauss's Law, Potential, Energy & Laplace

- **🟢 Ultra-Simple Intuition:** Gauss's law is flux accounting: count how many field lines poke out of a closed balloon — it depends ONLY on the total charge trapped inside (Q_enc/ε₀), never on charges outside or how the balloon is shaped! Electrostatic field is always conservative (curl = 0), so closed-loop work is ALWAYS zero.
- **🔵 Standard Exam Explanation:** ∇·E = ρ/ε₀, ∇×E = 0, E = −∇V, ∇²V = −ρ/ε₀ (Poisson; = 0 Laplace). Line integral ∫_A^B E·dr = V(A) − V(B) (path-independent!). Solid sphere (radius R, uniform charge Q): E_in = Qr/(4πε₀R³), E_out = Q/(4πε₀r²); Energy U_in = Q²/(40πε₀R), U_out = Q²/(8πε₀R) ⇒ ratio U_in/U_out = 1/5 = 0.2 (in dielectric ε_r: U_in drops by ε_r, ratio = 1/(5ε_r)!). Uniqueness theorem: V is unique once specified on all boundaries.
- **⚠️ JAM Trap / Edge Case:** In concentric spherical shells with outer shell grounded (V(2R) = 0, JAM 2026 Q39), potential in R < r < 2R is NOT Q/(4πε₀r)! Subtract the constant from the −Q induced on outer shell: V(r) = (Q/4πε₀)(1/r − 1/(2R)).

## 2. Dielectrics, Polarization & Bound Charges

- **🟢 Ultra-Simple Intuition:** Put an insulator in an electric field and its molecules stretch into tiny dipoles. The opposing tips cancel inside, leaving surface bound charge (σ_b) on the skin and volume bound charge (ρ_b) wherever stretching varies. D tracks ONLY free charges you put there yourself!
- **🔵 Standard Exam Explanation:** P = ε₀χ_e E, D = ε₀E + P = εE, ε = ε₀(1 + χ_e). Free charge: ∇·D = ρ_f. Bound charges: ρ_b = −∇·P, σ_b = P·n̂ (n̂ points OUT of the dielectric!). Always check total bound charge ∫ρ_b dV + ∮σ_b dS = 0. Boundary conditions across interface (no σ_f): E₁∥ = E₂∥ and D₁⊥ = D₂⊥ (note: P⊥ is discontinuous!).
- **⚠️ JAM Trap / Edge Case:** At a dielectric interface with σ_f = 0, it is D⊥ and E∥ that are continuous — NOT E⊥ or P⊥! And in a cylindrical/spherical shell, check the sign of n̂ (inward at inner surface r = a, outward at outer surface r = b).

## 3. Magnetostatics, Ampere's Law & Lorentz Force

- **🟢 Ultra-Simple Intuition:** Electric currents make swirling magnetic loops (∇·B = 0 means no magnetic monopoles!). A magnetic field pushes a moving charge sideways (F = q v×B), so it does ZERO work — it curves the path without changing speed! For a uniformly charged spinning body, μ/L = q/(2m) always!
- **🔵 Standard Exam Explanation:** Biot-Savart: B = (μ₀/4π)∫(I dl × r̂)/r². Ampere's law: ∮B·dl = μ₀I_enc, ∇×B = μ₀J. Long wire (radius a, uniform I): B_in = μ₀Ir/(2πa²), B_out = μ₀I/(2πr). Magnetic dipole on-axis (z ≫ R): B = (μ₀/4π)(2μ_m/z³) where μ_m = IA. Gyromagnetic ratio of any uniform q/m rotating body: μ_m/L = q/(2m). Cyclotron radius r = mv⊥/(qB). Boundary condition: B₁⊥ = B₂⊥, B₁∥ − B₂∥ = μ₀(K × n̂).
- **⚠️ JAM Trap / Edge Case:** Surface current boundary condition: |B₂∥ − B₁∥| = μ₀K (direction K̂ satisfies B₂ − B₁ = μ₀K×n̂). Don't forget the factor of 2 in dipole B-field on axis: B ∝ 1/s³, so flux ∝ 1/s³, and induced emf = −dΦ/dt ∝ v/s⁴ (JAM 2026 Q38!).

## 4. Faraday's Law, Inductance & AC LCR Circuits

- **🟢 Ultra-Simple Intuition:** Nature hates changing magnetic flux — push a magnet in or pull a loop out, and a current wakes up to fight the change. In an AC circuit, inductors hold current back (voltage leads +90°), capacitors push current ahead (voltage lags −90°), and at resonance they cancel perfectly leaving pure R!
- **🔵 Standard Exam Explanation:** Faraday: ε = −dΦ_B/dt, ∇×E = −∂B/∂t. Motional emf: ε = ∮(v × B)·dl. Mutual inductance M = Φ₂₁/I₁ = M₁₂. Series LCR: Z = √[R² + (ωL − 1/(ωC))²], X_L = ωL, X_C = 1/(ωC), tan φ = (X_L − X_C)/R. Resonance: ω₀ = 1/√(LC). Avg power ⟨P⟩ = I_rms² R = V_rms I_rms cos φ. Transient RL: i(t) = (ε/R)(1 − e^{-Rt/L}); RC charge: q(t) = Cε(1 − e^{-t/RC}).
- **⚠️ JAM Trap / Edge Case:** Voltage across L or C in a series LCR circuit CAN exceed the source voltage V_0 (by factor Q)! Only the vector sum √(V_R² + (V_L − V_C)²) equals V_0.

## 5. Maxwell's Equations, EM Waves, Poynting & Fresnel

- **🟢 Ultra-Simple Intuition:** A changing E makes a B (Maxwell's displacement current fix!), and a changing B makes an E — they leapfrog forward together at speed c = 1/√(μ₀ε₀)! The Poynting vector S = (E×B)/μ₀ points where energy flows (even straight INTO a resistor wire to heat it!).
- **🔵 Standard Exam Explanation:** Displacement current: J_d = ε₀ ∂E/∂t. Wave propagation: k̂ × E = ωB, |B| = |E|/c (in vacuum), c = 1/√(μ₀ε₀). Time-averaged intensity I = ⟨|S|⟩ = ½cε₀E₀² = ½(c/μ₀)B₀² = E_rms²/(μ₀c). Normal incidence between n₁, n₂: reflection R = [(n₁−n₂)/(n₁+n₂)]², transmission T = 4n₁n₂/(n₁+n₂)², R + T = 1. Conduction vs displacement current equality: σ = ωε₀ε_r.
- **⚠️ JAM Trap / Edge Case:** Remember the ½ factor in time-averaged intensity I = ½cε₀E₀²! When a problem asks for peak electric field E₀ from laser power P/A, solve E₀ = √(2I/(cε₀)), NOT √(I/(cε₀))!

## 6. Laplace's Equation, Uniqueness & Method of Images

- **🟢 Ultra-Simple Intuition:** Laplace's equation (∇²V = 0) says the voltage at any empty point equals the AVERAGE of its neighbors — so voltage can NEVER have a floating peak or valley inside empty space! For a charge +q near a flat metal mirror, just replace the metal with a fake mirror charge −q!
- **🔵 Standard Exam Explanation:** Earnshaw's theorem: no stable static equilibrium with electrostatic forces alone (no local extrema of V in charge-free space). Method of images (point charge q at distance d above grounded conducting plane): image −q at −d; attractive force F = −q²/(16πε₀d²); energy stored U = −q²/(16πε₀d) (HALF the dipole pair energy because fields exist only in half-space!); total induced charge = −q.
- **⚠️ JAM Trap / Edge Case:** Energy of charge q above a grounded conducting plane is −q²/(16πε₀d) — HALF of −q²/(8πε₀d) because E = 0 inside the conductor!

### Maxwell's Equations (Differential & Integral Forms)

| Law | Differential | Integral | Physical Meaning |
|---|---|---|---|
| Gauss (E) | ∇·E = ρ/ε₀ | ∯ E·dS = Q_enc/ε₀ | Charges make diverging E |
| Gauss (B) | ∇·B = 0 | ∯ B·dS = 0 | No magnetic monopoles |
| Faraday | ∇×E = −∂B/∂t | ∮ E·dl = −dΦ_B/dt | Changing B curls E |
| Ampère–Maxwell | ∇×B = μ₀J + μ₀ε₀∂E/∂t | ∮ B·dl = μ₀(I_enc + I_d) | Current & changing E curl B |

## ⚡ Formula Lock Card

- `U_in/U_out (uniform dielectric sphere) = 1/(5ε_r)`
- `ρ_b = −∇·P,  σ_b = P·n̂  |  E₁∥ = E₂∥,  D₁⊥ = D₂⊥ (σ_f = 0)`
- `μ_m/L = q/(2m)  |  |B₂∥ − B₁∥| = μ₀K  |  σ = ωε₀ε_r (J_c = J_d)`
- `Z = √(R² + (ωL − 1/ωC)²),  ω₀ = 1/√(LC),  ⟨P⟩ = V_rms² R / Z²`
- `I = ½cε₀E₀² = ½(c/μ₀)B₀²  |  R_normal = [(n₁−n₂)/(n₁+n₂)]²`

---
→ Practice solved questions for this module: [E&M Question Bank](../question-bank/03_electricity_and_magnetism.md) | [1,250 Verified Drills](../drills-md/03_electricity_and_magnetism_drills.md)