# -*- coding: utf-8 -*-
"""
Deep Addendum to the Dual-Mode Notes Book (extra high-yield concepts, derivations,
and visual SVG keys merged cleanly into NOTES_MODULES by build_all.py).
"""

DEEP_NOTES_ADDENDUM = {
    "mechanics": {
        "extra_svgs": [],
        "extra_concepts": [
            {
                "topic": "Conservation Laws, Work–Energy & Constant-Power Motion",
                "simple": "If a force only depends on position (like gravity or a spring), it stores energy like a bank account — no path ever cheats you! If an engine delivers CONSTANT power P from rest, speed grows as √t and distance grows as t^{3/2}!",
                "standard": "Conservative force: ∇ × F = 0 ⇔ F = −∇U ⇔ ∮ F·dr = 0. Power P = F·v = dK/dt. Constant power from rest: ½mv² = Pt ⇒ v = √(2Pt/m) ⇒ x(t) = (2/3)√(2P/m) t^{3/2} ⇒ P = (9 m x²) / (8 t³)! (Directly solves JAM 2020 Q52!).",
                "trap": "Never use v = u + at for a constant-power car! Acceleration a = P/(mv) decreases as speed rises — always integrate ½mv² = Pt!"
            },
            {
                "topic": "Small Oscillations Around Any Potential Minimum & Anharmonic Scaling",
                "simple": "Zoom in close enough to the bottom of ANY smooth valley U(x) and it looks like a parabola (SHM!) with spring constant k = U''(x₀). For a steeper anharmonic bowl U(x) ∝ x^{2n}, higher energy means a FASTER swing!",
                "standard": "Equilibrium: U'(x₀) = 0, stable iff U''(x₀) > 0; small-oscillation frequency ω = √[U''(x₀)/m]. Scaling law for U(x) = c|x|^α: amplitude x_m ∝ E^{1/α}, speed v ∝ E^{1/2}, period T ∝ x_m / v ∝ E^{(1/α) − (1/2)}! Check α = 2 (SHM): T ∝ E⁰ (independent of E!). Check α = 4 (quartic, JAM 2026 Q51!): T ∝ E^{1/4 − 1/2} = E^{−1/4}!",
                "trap": "In JAM 2026 Q51 (E = ½mẋ² + ¼kx⁴), dimensional scaling instantly gives T ∝ E^{−1/4} (n = 4) without evaluating a single elliptic integral!"
            }
        ]
    },
    "optics_waves": {
        "extra_svgs": ["lissajous", "doppler_shift", "thin_lens_4f"],
        "extra_concepts": [
            {
                "topic": "Doppler Effect & Beat Frequency / Superposition",
                "simple": "Sound waves bunch up in front of a moving siren (shorter λ, higher pitch) and stretch behind it (lower pitch). Unlike light, sound cares about WHO moves relative to the air!",
                "standard": "Sound: f' = f(v ± v_o)/(v ∓ v_s) (top signs = approaching, bottom = receding). Note: moving observer changes wavelength? NO — only f'; moving source changes λ = (v ∓ v_s)/f! Beat frequency = |f₁ − f₂|. Amplitude modulation E = a(1 + cos ω₁t)cos ω₂t contains frequencies ω₂ and ω₂ ± ω₁ (sidebands!).",
                "trap": "In cos ω₁t · cos ω₂t, the original carrier frequencies ω₁, ω₂ vanish unless there is a '1 +' DC term — only ω₂ ± ω₁ survive!"
            }
        ]
    },
    "em": {
        "extra_svgs": ["gauss_sphere", "rlc_phasor"],
        "extra_concepts": [
            {
                "topic": "Laplace's Equation, Uniqueness & Method of Images",
                "simple": "Laplace's equation (∇²V = 0) says the voltage at any empty point equals the AVERAGE of its neighbors — so voltage can NEVER have a floating peak or valley inside empty space! For a charge +q near a flat metal mirror, just replace the metal with a fake mirror charge −q!",
                "standard": "Earnshaw's theorem: no stable static equilibrium with electrostatic forces alone (no local extrema of V in charge-free space). Method of images (point charge q at distance d above grounded conducting plane): image −q at −d; attractive force F = −q²/(16πε₀d²); energy stored U = −q²/(16πε₀d) (HALF the dipole pair energy because fields exist only in half-space!); total induced charge = −q.",
                "trap": "Energy of charge q above a grounded conducting plane is −q²/(16πε₀d) — HALF of −q²/(8πε₀d) because E = 0 inside the conductor!"
            }
        ]
    },
    "math_methods": {
        "extra_svgs": [],
        "extra_concepts": [
            {
                "topic": "Indeterminate Forms, Derivatives of |x| & Series Convergence",
                "simple": "Sharp corners like |x| break the 1st derivative; smoother-looking corners like x|x| keep the 1st derivative continuous but break the 2nd derivative! For 0/0 or ∞/∞ limits, L'Hôpital says take top and bottom derivatives separately.",
                "standard": "f(x) = x|x| = ±x²: f'(x) = 2|x| (continuous at 0!), f''(x) = 2 sgn(x) (JUMP discontinuity at x = 0! — JAM 2020 Q1!). L'Hôpital rule: lim_{x→0⁺} x^x = exp(lim x ln x) = exp(0) = 1 (JAM 2020 Q13!). Taylor of e^{sin x} = 1 + x + x²/2 + 0·x³ − x⁴/8 + …; e^{cos x} = e(1 − x²/2 + …) (JAM 2021 Q1!).",
                "trap": "For f(x) = |x|³, f''(0) = 6|x| is continuous and only f''' jumps! Always differentiate piecewise (x > 0 vs x < 0) carefully!"
            }
        ]
    },
    "thermo": {
        "extra_svgs": ["vdw_isotherm"],
        "extra_concepts": [
            {
                "topic": "Polytropic Processes, Adiabatic Work & Gas Mixtures",
                "simple": "Mix two ideal gases and their heat capacities C_V add by mole fraction — NEVER average their γ values directly! In any cyclic process, the area inside the loop on BOTH P–V and T–S diagrams equals net work done.",
                "standard": "Gas mixture: C_V,mix = (n₁C_V1 + n₂C_V2)/(n₁+n₂), C_P,mix = C_V,mix + R, γ_mix = C_P,mix / C_V,mix. For a gas with γ: C_V = R/(γ − 1), C_P = γR/(γ − 1). Polytropic PVⁿ = const: molar heat capacity C = C_V − R/(n − 1). Notice n = 1 (isothermal, C = ∞), n = γ (adiabatic, C = 0), n = 0 (isobaric, C = C_P), n = ∞ (isochoric, C = C_V).",
                "trap": "When mixing 1 mol (γ = 1.6) + 1 mol (γ = 1.4), C_V1 = R/0.6 = 1.67R and C_V2 = R/0.4 = 2.50R ⇒ C_V,mix = 2.08R, C_P,mix = 3.08R, γ_mix = 1.48 (NOT 1.50! — JAM 2020 Q38!)."
            }
        ]
    },
    "quantum_modern": {
        "extra_svgs": ["step_above", "binding_curve"],
        "extra_concepts": [
            {
                "topic": "Angular Momentum, Pauli Matrices & Identical Particles",
                "simple": "Quantum spin acts like a tiny locked compass needle: measuring S_z on an electron can only ever snap to +ℏ/2 or −ℏ/2! Pauli matrices are the 2×2 building blocks of spin — they square to I, have trace 0, det −1, and anti-commute!",
                "standard": "Orbital angular momentum: L²|l,m⟩ = l(l+1)ℏ²|l,m⟩, L_z|l,m⟩ = mℏ|l,m⟩ (m = −l…+l), [L_x, L_y] = iℏL_z. Pauli matrices: σ_i² = I, Tr(σ_i) = 0, det(σ_i) = −1, σ_xσ_y = iσ_z, {σ_i, σ_j} = 2δ_ij I. Filling N non-interacting spin-½ fermions at T = 0: max 2 per orbital level (spin ↑ and ↓) — e.g., 5 electrons in 1D box fill n=1 (2), n=2 (2), n=3 (1) ⇒ E_F = 9E₁! (JAM 2020 Q27!).",
                "trap": "In a 3D isotropic harmonic oscillator, level N = n_x+n_y+n_z has orbital degeneracy g_N = (N+1)(N+2)/2 (so 2 × g_N for spin-½: N=0→2, N=1→6, N=2→12, total = 20 fermions! Directly solves JAM 2021 Q52!)."
            }
        ]
    },
    "electronics": {
        "extra_svgs": ["pn_junction_e", "bjt_ce"],
        "extra_concepts": [
            {
                "topic": "Diode Clippers, Clampers & Ideal Op-Amp Integrator/Differentiator",
                "simple": "Diodes clip off the top or bottom of a sine wave wherever they turn ON (flat ceiling at V_ref + 0.7 V!). An Op-Amp differentiator turns a rising ramp into a flat negative rectangle; an integrator turns a flat square wave into a ramp triangle!",
                "standard": "Clipping circuit: replace forward-biased Si diode with 0.7 V battery (Ge: 0.3 V), reverse-biased Zener with V_Z battery. Differentiator: V_out = −RC (dV_in/dt) (positive ramp → constant negative DC!). Integrator: V_out = −(1/RC) ∫V_in dt. Two-stage RC-coupled amplifier: midband gain A = A₁·A₂, bandwidth narrows slightly because gain drops at f_L (coupling caps) and f_H (stray/junction caps).",
                "trap": "In JAM 2025 Q10, a positive ramp fed into an inverting Op-Amp differentiator outputs a NEGATIVE constant step (NOT positive, and NOT a parabola!)!"
            }
        ]
    },
    "solid_state": {
        "extra_svgs": ["miller_planes", "ln_sigma_inv_t"],
        "extra_concepts": [
            {
                "topic": "Low-T Specific Heat, Drude Model & 2D Packing Fraction",
                "simple": "At super-cold temperatures, a metal stores heat in TWO ways: free electrons (linear in T!) and crystal vibrations/phonons (T³ in 3D, T² in 2D!). In 2D, circles packed in a honeycomb/hexagonal grid fill ~90.7% of the area — the tightest circle packing possible!",
                "standard": "Specific heat of metals at low T: C_V = γT + βT^d (in 3D: γT + βT³; in 2D: γT + βT² — JAM 2023 Q6!). 2D hexagonal close packing: unit hexagon (side 2r, area 6√3 r²) contains 1 center + 6×(1/3) vertices = 3 circles ⇒ APF_2D = 3πr² / (6√3 r²) = π/(2√3) ≈ 0.9069 ≈ 0.91! (JAM 2025 Q50!). Monoclinic unit cell volume: V = abc sin β (JAM 2021 Q47!).",
                "trap": "Always check dimensionality in Debye T^d law AND in Fermi energy (1D: E_F ∝ n², 2D: E_F ∝ n, 3D: E_F ∝ n^{2/3})!"
            },
            {
                "topic": "Hall Effect, Superconductivity & Reciprocal Lattice",
                "simple": "Push a current sideways in a magnetic field and charges pile up on one edge — the SIGN of that sideways voltage tells you whether electrons (−) or holes (+) carry the current! Below T_c, a superconductor has zero resistance AND pushes magnetic fields completely out (Meissner effect). The reciprocal lattice is the 'momentum-space twin' of the real crystal: sparse real grids make wide reciprocal grids, and BCC swaps with FCC!",
                "standard": "Hall coefficient: R_H = E_y/(J_x B_z) = 1/(nq) (negative for electrons q = −e, positive for holes q = +e); carrier density n = 1/(|R_H| e). Type-I superconductor critical field: H_c(T) = H_c(0)[1 − (T/T_c)²]; Meissner effect gives B = 0 (χ = −1, perfect diamagnet). Reciprocal lattice vectors: b₁ = 2π(a₂ × a₃)/[a₁·(a₂ × a₃)] (cyclic); volume V* = (2π)³/V. Duals: SC ↔ SC (side 2π/a), BCC ↔ FCC (side 4π/a), HCP ↔ HCP. Diffraction condition: Δk = G (Laue) ⇔ 2d sin θ = nλ (Bragg).",
                "trap": "In a superconductor, H_c(T) falls parabolically with (T/T_c)² — NOT linearly with T/T_c! And BCC's reciprocal lattice is FCC (and vice versa), never itself."
            }
        ]
    }
}

if __name__ == "__main__":
    print(f"OK: Deep notes addendum ready for {len(DEEP_NOTES_ADDENDUM)} modules.")
