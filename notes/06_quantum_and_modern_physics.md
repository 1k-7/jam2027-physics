# Priority #6: Quantum Mechanics & Modern Physics

> **Weightage:** 10.6% (57 Q across 2018–2026, ~6.3 Q/paper) &nbsp;|&nbsp; **Difficulty:** Medium &nbsp;|&nbsp; **Trend:** Surging &nbsp;|&nbsp; **Best Textbook:** D.J. Griffiths (QM); Arthur Beiser; K. Krane

**Official Syllabus (Section 6):** Inertial frames and Galilean invariance, postulates of special relativity, Lorentz transformations, length contraction, time dilation, velocity addition, mass-energy equivalence; Blackbody radiation, photoelectric effect, Compton effect, Bohr's atomic model, X-rays; Wave-particle duality, uncertainty principle, superposition principle, expectation values; Schrödinger equation for 1D, 2D and 3D boxes, 1D harmonic oscillator, reflection and transmission at a step potential, Pauli exclusion principle; Atomic nucleus, mass and binding energy, radioactivity & decay laws.

Fastest-growing unit! Exploded to 13 Q / 21 marks in JAM 2026 alone! Covers Special Relativity, Early Quantum (Photoelectric, Compton, Bohr, X-rays), Schrödinger equation (1D/2D/3D Box, SHO, Step), and Nuclear Physics.

![inf_well](../assets/svg/inf_well.svg)

![sho_qc](../assets/svg/sho_qc.svg)

![step_pot](../assets/svg/step_pot.svg)

![minkowski](../assets/svg/minkowski.svg)

![step_above](../assets/svg/step_above.svg)

![binding_curve](../assets/svg/binding_curve.svg)

## 1. Special Relativity & Lorentz Transformations

- **🟢 Ultra-Simple Intuition:** Moving clocks tick slowly (time dilation), moving rulers look shorter along motion (length contraction), and two events that look simultaneous to you DON'T look simultaneous to someone flying past! Speeds never simply add up — nothing beats c.
- **🔵 Standard Exam Explanation:** γ = 1/√(1 − β²), β = v/c. Lorentz (S' moving +v along x): x' = γ(x − vt), t' = γ(t − vx/c²), y' = y, z' = z. Proper time Δτ: Δt = γΔτ (dilated). Proper length L₀: L = L₀/γ (contracted, ONLY parallel component!). Velocity addition: u'_x = (u_x − v)/(1 − u_x v/c²). Relativistic energy: E = γmc², K = (γ − 1)mc², E² = p²c² + m²c⁴. Spacetime interval Δs² = c²Δt² − Δr² is invariant (>0 timelike, =0 lightlike, <0 spacelike).
- **⚠️ JAM Trap / Edge Case:** In inelastic relativistic collisions (JAM 2025 Q26, 2023 Q58), TOTAL ENERGY E and MOMENTUM p are conserved — rest mass M is NOT conserved (M ≠ ∑m_i)! Always use M²c⁴ = E_tot² − p_tot²c².

## 2. Early Quantum: Blackbody, Photoelectric, Compton, Bohr & X-rays

- **🟢 Ultra-Simple Intuition:** Light travels in energy packets (photons, E = hc/λ). Knocking an electron out of metal needs enough energy per photon (not just bright dim-red light!). X-ray photons bouncing off electrons lose energy and come out with a longer wavelength — max shift at 180° back-bounce!
- **🔵 Standard Exam Explanation:** Photoelectric: K_max = eV_s = hc/λ − φ₀ (doubling power doubles photocurrent, leaves V_s unchanged!). Compton: Δλ = λ_c(1 − cos θ), λ_c = h/(m_e c) = 0.0243 Å; max shift at θ = 180° is 2λ_c. de Broglie: λ = h/p = h/√(2mK) (electron: 12.27/√V Å). Bohr atom: E_n = −13.6 Z²/n² eV, r_n = 0.529 n²/Z Å, v_n = 2.18×10⁶ Z/n m/s. X-ray cutoff: λ_min = hc/(eV) ≈ 12400/V(V) Å. Moseley's K_α law: 1/λ = R(Z − 1)²(1/1² − 1/2²).
- **⚠️ JAM Trap / Edge Case:** For K_α X-rays (n=2→1), use screening Z_eff = Z − 1 (NOT Z!). Also distinguish de Broglie λ of an accelerated electron vs shortest X-ray λ_min = hc/(eV) (JAM 2023 Q51).

## 3. Wavefunctions, Operators, Superposition & Uncertainty

- **🟢 Ultra-Simple Intuition:** A quantum state can be a cocktail of energy states: |ψ⟩ = c₁|ψ₁⟩ + c₂|ψ₂⟩. Measuring energy snaps it to E_n with probability |c_n|², so the average energy is just ∑|c_n|² E_n. The tighter you squeeze a particle into a tiny box (small Δx), the wilder its momentum jitters (large Δp)!
- **🔵 Standard Exam Explanation:** Normalization: ∫|ψ|²dx = 1 ⇒ ∑|c_n|² = 1. Expectation value: ⟨A⟩ = ⟨ψ|Â|ψ⟩; for Hermitian Â, ⟨A⟩ is always real. Commutator: [x̂, p̂] = iℏ. Generalized uncertainty: Δx Δp ≥ ℏ/2. Minimum energy via uncertainty: set Δx ~ a, Δp ~ ℏ/(2a), minimize E = (Δp)²/(2m) + V(a). Note: parity symmetry makes ⟨x⟩ = ⟨p⟩ = 0 for ANY stationary state of a symmetric well!
- **⚠️ JAM Trap / Edge Case:** Watch JAM 2026 Q6: if c₀, c₁ are both purely imaginary, c₀*c₁ is REAL! And check whether the question gives ΔxΔp ≈ ℏ/2 or ΔxΔp ≈ ℏ (read the bracketed hint carefully!).

## 4. 1D/2D/3D Boxes, Harmonic Oscillator & Step Potential

- **🟢 Ultra-Simple Intuition:** Trapping a wave forces it to fit half-waves inside the box — so only discrete energies E_n ∝ n² survive! In a 3D cube, different combinations of (n_x, n_y, n_z) give the SAME total energy (degeneracy). In a harmonic oscillator, energy rungs are equally spaced like a ladder (½, 3/2, 5/2 ... ℏω).
- **🔵 Standard Exam Explanation:** 1D Box [0, L]: ψ_n = √(2/L)sin(nπx/L), E_n = n²π²ℏ²/(2mL²), n = 1,2,3…; ⟨x⟩ = L/2, ⟨p⟩ = 0, Δp = nπℏ/L. 3D Cube: E = (n_x²+n_y²+n_z²)E₁ (degeneracies: sum=3→1, 6→3, 9→3, 11→3, 12→1, 14→6 [5th excited state!]). 1D SHO: E_n = (n + ½)ℏω, n = 0,1,2…; ladder operators x = √(ℏ/2mω)(a+a†), p = i√(mωℏ/2)(a†−a). Step potential V₀: if E < V₀, R = 1, T = 0, ψ(x>0) = Be^{−κx} with κ = √[2m(V₀−E)]/ℏ; if E > V₀, R = [(k₁−k₂)/(k₁+k₂)]², T = 4k₁k₂/(k₁+k₂)².
- **⚠️ JAM Trap / Edge Case:** In probability decay past a step potential (JAM 2025 Q47), probability density is |ψ|² ∝ e^{−2κx} — DON'T forget the factor of 2 in the exponent! Also count ground state as n=0 for SHO, n=1 for box!

## 5. Nuclear Physics: Binding Energy, Radioactivity & Decay Chains

- **🟢 Ultra-Simple Intuition:** Nuclear radius grows gently like A^{1/3}, so nuclear density is almost constant for ALL atoms (iron, gold, uranium!). Radioactive decay is exponential — half disappears every T_{1/2}. When parent A decays to daughter B, equilibrium is reached when B's count rate matches A's.
- **🔵 Standard Exam Explanation:** R = R₀ A^{1/3} (R₀ ≈ 1.2 fm), Volume ∝ A. Mass defect & binding energy B = [Zm_p + (A−Z)m_n − M]c²; peak B/A ≈ 8.8 MeV near ⁵⁶Fe/⁶²Ni. Decay law: N(t) = N₀ e^{−λt}, T_{1/2} = ln 2 / λ, mean life τ = 1/λ, Activity A = λN. Distance of closest approach (α-particle): r_min = (1/4πε₀)(2Ze²/K). Bateman chain A → B → C: N_B(t) = [λ_A/(λ_B−λ_A)]N₀(e^{−λ_At} − e^{−λ_Bt}); if λ_B ≫ λ_A (secular eq.): N_B/N_A → λ_A/λ_B; for small t: N_B ≈ λ_A N₀ t.
- **⚠️ JAM Trap / Edge Case:** Remember for mirror nuclei (Z and N swapped at constant A, JAM 2025 Q29), volume, surface, and asymmetry terms are identical — only the Coulomb term −a₃Z²/A^{1/3} differs, so ΔB ∝ (Z² − N²)!

## 6. Angular Momentum, Pauli Matrices & Identical Particles

- **🟢 Ultra-Simple Intuition:** Quantum spin acts like a tiny locked compass needle: measuring S_z on an electron can only ever snap to +ℏ/2 or −ℏ/2! Pauli matrices are the 2×2 building blocks of spin — they square to I, have trace 0, det −1, and anti-commute!
- **🔵 Standard Exam Explanation:** Orbital angular momentum: L²|l,m⟩ = l(l+1)ℏ²|l,m⟩, L_z|l,m⟩ = mℏ|l,m⟩ (m = −l…+l), [L_x, L_y] = iℏL_z. Pauli matrices: σ_i² = I, Tr(σ_i) = 0, det(σ_i) = −1, σ_xσ_y = iσ_z, {σ_i, σ_j} = 2δ_ij I. Filling N non-interacting spin-½ fermions at T = 0: max 2 per orbital level (spin ↑ and ↓) — e.g., 5 electrons in 1D box fill n=1 (2), n=2 (2), n=3 (1) ⇒ E_F = 9E₁! (JAM 2020 Q27!).
- **⚠️ JAM Trap / Edge Case:** In a 3D isotropic harmonic oscillator, level N = n_x+n_y+n_z has orbital degeneracy g_N = (N+1)(N+2)/2 (so 2 × g_N for spin-½: N=0→2, N=1→6, N=2→12, total = 20 fermions! Directly solves JAM 2021 Q52!).

### 3D Cubic Box Energy Levels & Degeneracy (Order Check!)

| Level | (nₓ, nᵧ, n_z) | nₓ²+nᵧ²+n_z² | Degeneracy |
|---|---|---|---|
| Ground (0th) | (1,1,1) | 3 | 1 |
| 1st excited | (2,1,1) perms | 6 | 3 |
| 2nd excited | (2,2,1) perms | 9 | 3 |
| 3rd excited | (3,1,1) perms | 11 | 3 |
| 4th excited | (2,2,2) | 12 | 1 |
| 5th excited | (3,2,1) perms | 14 | 6  ← JAM 2022 Q6! |

## ⚡ Formula Lock Card

- `γ = 1/√(1−β²),  E² = p²c² + m²c⁴,  Δs² = c²Δt² − Δr²`
- `Δλ = (h/m_e c)(1 − cos θ)  |  K_α: 1/λ = R(Z−1)²(3/4)`
- `1D Box: Eₙ = n²π²ℏ²/(2mL²)  |  SHO: Eₙ = (n + ½)ℏω`
- `Step E>V₀: R = [(k₁−k₂)/(k₁+k₂)]²  |  E<V₀: |ψ|² ∝ e^{−2κx}`
- `R = R₀A^{1/3}  |  N = N₀e^{−λt}, T_{1/2} = ln2/λ  |  Secular: N_B/N_A = λ_A/λ_B`

---
→ Practice solved questions for this module: [Quantum & Modern Question Bank](../question-bank/06_quantum_and_modern_physics.md) | [1,250 Verified Drills](../drills-md/06_quantum_and_modern_physics_drills.md)