# Priority #8: Solid State Physics

> **Weightage:** 7.0% (38 Q across 2018–2026, ~4.2 Q/paper) &nbsp;|&nbsp; **Difficulty:** Easy &nbsp;|&nbsp; **Trend:** Growing &nbsp;|&nbsp; **Best Textbook:** Charles Kittel / S.O. Pillai / M.A. Wahab

**Official Syllabus (Section 7 (Part A)):** Crystal structure, Bravais lattices and basis; Miller indices (planes & directions), interplanar spacing, packing fraction & coordination number; X-ray diffraction and Bragg's law, systematic absences (SC/BCC/FCC); Intrinsic and extrinsic semiconductors, mass-action law, variation of resistivity/conductivity with temperature; Fermi level position and temperature dependence.

Shortest syllabus in ALL of JAM (7.0%, ~4.2 Q/paper), and Crystal Structure & XRD jumped 3.9% → 6.1% recently! Master this in 2 days for guaranteed marks.

![bragg](../assets/svg/bragg.svg)

![fermi_p](../assets/svg/fermi_p.svg)

![miller_planes](../assets/svg/miller_planes.svg)

![ln_sigma_inv_t](../assets/svg/ln_sigma_inv_t.svg)

## 1. Crystal Structures, Bravais Lattices & Packing Fraction

- **Simple explanation:** A crystal is wallpaper in 3D: Lattice (empty grid dots) + Basis (the group of atoms stamped on every dot). Remember the 'Big 3' cubic packing numbers: SC = 52%, BCC = 68%, FCC/HCP = 74%!
- **🔵 Standard Exam Explanation:** Density ρ = nM/(N_A V_cell) where n = effective atoms/cell (SC=1, BCC=2, FCC=4, Diamond=8, NaCl=4 Na⁺ + 4 Cl⁻ = 8 ions!). Unit cell volumes: Cubic a³; Orthorhombic abc; Monoclinic abc sin β. HCP primitive basis = 2 atoms, c/a = √(8/3) ≈ 1.633. Nearest-neighbor distance: SC = a, BCC = a√3/2, FCC = a/√2.
- **⚠️ JAM Trap / Edge Case:** Read carefully whether a question asks for NaCl 'formula units' (4) vs 'TOTAL ions (Na⁺ + Cl⁻)' (8 — JAM 2024 Q1!). Also HCP primitive cell has 2 atoms in basis (JAM 2024 Q12), NOT 1 or 6!

## 2. Miller Indices, Interplanar Spacing & Bragg XRD

- **Simple explanation:** To name a crystal plane (hkl): find where it cuts the x, y, z axes → flip them upside down → clear fractions! For directions [uvw], do NOT flip — just take the vector and clear fractions. X-rays bounce brightly only when extra path 2d sin θ fits a whole number of wavelengths (nλ)!
- **🔵 Standard Exam Explanation:** Interplanar spacing: Orthorhombic 1/d² = h²/a² + k²/b² + l²/c²; Cubic d = a/√(h²+k²+l²). Angle between cubic planes/directions: cos φ = (h₁h₂+k₁k₂+l₁l₂)/[√(h₁²+k₁²+l₁²)√(h₂²+k₂²+l₂²)] (perpendicular iff dot product = 0!). Bragg law: 2d sin θ = nλ (max order n_max = ⌊2d/λ⌋). Systematic absences (allowed reflections): SC = all (hkl); BCC = h+k+l even (h²+k²+l² = 2,4,6,8…); FCC = h,k,l all even or all odd (3,4,8,11,12…).
- **⚠️ JAM Trap / Edge Case:** For Miller indices of planes (hkl) take RECIPROCALS of intercepts; for directions [uvw] do NOT take reciprocals! Notice plane planar density in SC: σ_100 : σ_110 : σ_111 = 1 : 1/√2 : 1/√3.

## 3. Semiconductors, Mass-Action Law & Fermi Energy

- **Simple explanation:** In a pure semiconductor, heating knocks electrons into the conduction band leaving holes behind (n = p = n_i). Dope it with extra electrons (n-type) and holes drop drastically because n·p = n_i² stays locked! Conductivity vs 1/T has 3 steps: freeze-out (steep), saturation (flat!), intrinsic (steep again!).
- **🔵 Standard Exam Explanation:** Mass-action law: np = n_i² (equilibrium). For n-type with N_d ≫ n_i: n ≈ N_d, p = n_i²/N_d. Free electron Fermi energy (3D): E_F = (ℏ²/2m)(3π²n)^{2/3} ∝ n^{2/3}! Intrinsic E_F = (E_c + E_v)/2 + (3/4)k_BT ln(m_h*/m_e*). Conductivity: σ = nqμ_e + pqμ_h; intrinsic ln σ ≈ const − E_g/(2k_BT) (slope magnitude = E_g/(2k_B)); freeze-out slope ∝ E_d/(2k_B).
- **⚠️ JAM Trap / Edge Case:** In ln σ vs 1/T for n-type Si (JAM 2022 Q40), slope in intrinsic region gives E_g/(2k_B), slope in freeze-out gives E_d/(2k_B), and in saturation region σ is nearly flat (n ≈ N_d)!

## 4. Low-T Specific Heat, Drude Model & 2D Packing Fraction

- **Simple explanation:** At super-cold temperatures, a metal stores heat in TWO ways: free electrons (linear in T!) and crystal vibrations/phonons (T³ in 3D, T² in 2D!). In 2D, circles packed in a honeycomb/hexagonal grid fill ~90.7% of the area — the tightest circle packing possible!
- **🔵 Standard Exam Explanation:** Specific heat of metals at low T: C_V = γT + βT^d (in 3D: γT + βT³; in 2D: γT + βT² — JAM 2023 Q6!). 2D hexagonal close packing: unit hexagon (side 2r, area 6√3 r²) contains 1 center + 6×(1/3) vertices = 3 circles ⇒ APF_2D = 3πr² / (6√3 r²) = π/(2√3) ≈ 0.9069 ≈ 0.91! (JAM 2025 Q50!). Monoclinic unit cell volume: V = abc sin β (JAM 2021 Q47!).
- **⚠️ JAM Trap / Edge Case:** Always check dimensionality in Debye T^d law AND in Fermi energy (1D: E_F ∝ n², 2D: E_F ∝ n, 3D: E_F ∝ n^{2/3})!

## 5. Hall Effect, Superconductivity & Reciprocal Lattice

- **Simple explanation:** Push a current sideways in a magnetic field and charges pile up on one edge — the SIGN of that sideways voltage tells you whether electrons (−) or holes (+) carry the current! Below T_c, a superconductor has zero resistance AND pushes magnetic fields completely out (Meissner effect). The reciprocal lattice is the 'momentum-space twin' of the real crystal: sparse real grids make wide reciprocal grids, and BCC swaps with FCC!
- **🔵 Standard Exam Explanation:** Hall coefficient: R_H = E_y/(J_x B_z) = 1/(nq) (negative for electrons q = −e, positive for holes q = +e); carrier density n = 1/(|R_H| e). Type-I superconductor critical field: H_c(T) = H_c(0)[1 − (T/T_c)²]; Meissner effect gives B = 0 (χ = −1, perfect diamagnet). Reciprocal lattice vectors: b₁ = 2π(a₂ × a₃)/[a₁·(a₂ × a₃)] (cyclic); volume V* = (2π)³/V. Duals: SC ↔ SC (side 2π/a), BCC ↔ FCC (side 4π/a), HCP ↔ HCP. Diffraction condition: Δk = G (Laue) ⇔ 2d sin θ = nλ (Bragg).
- **⚠️ JAM Trap / Edge Case:** In a superconductor, H_c(T) falls parabolically with (T/T_c)² — NOT linearly with T/T_c! And BCC's reciprocal lattice is FCC (and vice versa), never itself.

### Cubic Crystal Structures Master Table (Guaranteed 2–4 Marks!)

| Structure | Atoms/Cell (n) | Radius r(a) | Coord. # | APF | Allowed XRD (hkl) | h²+k²+l² |
|---|---|---|---|---|---|---|
| Simple Cubic (SC) | 1 | a/2 | 6 | 52.4% (π/6) | All h, k, l | 1, 2, 3, 4, 5, 6… |
| Body-Centered (BCC) | 2 | a√3/4 | 8 | 68.0% (√3π/8) | h+k+l = even | 2, 4, 6, 8, 10… |
| Face-Centered (FCC) | 4 | a√2/4 | 12 | 74.0% (√2π/6) | All even or all odd | 3, 4, 8, 11, 12… |
| Diamond Cubic | 8 | a√3/8 | 4 | 34.0% | FCC & h+k+l≠4n+2 | 3, 8, 11, 16… |

## Formula Reference

- `ρ = nM / (N_A a³)  |  d_hkl = a / √(h²+k²+l²)  |  2d sin θ = nλ`
- `SC: APF 52% | BCC: 68% (h+k+l even) | FCC: 74% (all even/odd)`
- `np = n_i²  |  p ≈ n_i²/N_d  |  E_F(3D metal) ∝ n^{2/3}`
- `Intrinsic ln σ slope = −E_g/(2k_B)  |  n_max = ⌊2d/λ⌋`

---
→ Practice solved questions for this module: [Solid State Question Bank](../question-bank/08_solid_state_physics.md) | [1,250 Verified Drills](../drills-md/08_solid_state_physics_drills.md)