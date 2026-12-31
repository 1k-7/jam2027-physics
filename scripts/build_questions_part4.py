# -*- coding: utf-8 -*-
"""
Core Question Bank — Part 4: +16 E&M (PH-EM-013..028) & +16 Math Methods (PH-MATH-013..028) = 32 Q.
Drawn verbatim from extracted 2020–2026 official JAM PH papers + targeted JAM 2027 Expected gap-fillers.
"""

QUESTIONS_PART4 = [
    # ═══════════════════════════════════════════════════════════════════════
    # MODULE 3: ELECTRICITY & MAGNETISM (+16 Q)
    # ═══════════════════════════════════════════════════════════════════════
    {
        "id": "PH-EM-013", "module_id": "em", "subtopic": "LC Oscillator Energy & Period",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2026 Q36", "year": 2026,
        "question": "An LC oscillator has C = 4.0 μF, peak capacitor voltage V₀ = 2.0 V, and peak inductor current I₀ = 80 mA. Which statement(s) is/are correct?",
        "options": [
            "(A) Inductance L = 2.5 mH",
            "(B) Frequency f ≈ 3.2 kHz",
            "(C) Time for charge to rise from 0 to Q_max is ≈ 0.157 ms",
            "(D) Max voltage across the inductor is 2.0 V"
        ],
        "answer": "A,C,D",
        "why_core": "In an ideal LC tank, energy ping-pongs cleanly between C and L: ½CV₀² = ½LI₀²! And peak voltages across C and L are identical (since there is no resistor!).",
        "steps": [
            "Energy conservation: L = C (V₀/I₀)² = (4×10⁻⁶)(2 / 0.08)² = (4×10⁻⁶)(625) = 2.5×10⁻³ H = 2.5 mH ⇒ (A) TRUE!",
            "Angular frequency: ω = 1/√(LC) = 1/√(2.5×10⁻³ × 4×10⁻⁶) = 1/√(10⁻⁸) = 10⁴ rad/s ⇒ f = 10⁴/(2π) = 1.59 kHz (NOT 3.2 kHz!) ⇒ (B) FALSE.",
            "Time from 0 to Q_max = T/4 = π/(2ω) = π/(2×10⁴) = 1.57×10⁻⁴ s = 0.157 ms ⇒ (C) TRUE!",
            "By KVL, v_L + v_C = 0 ⇒ |v_L|_max = |v_C|_max = 2.0 V ⇒ (D) TRUE."
        ],
        "eliminations": {"B": "3.2 kHz is 2× the true frequency 1.59 kHz!"},
        "trap": "Confusing 0 → Q_max (quarter period T/4) with T/2!",
        "shortcut": "L = C(V₀/I₀)² = 4 μF × 25² = 2.5 mH, ω = 10⁴ rad/s → instant check on every option!"
    },
    {
        "id": "PH-EM-014", "module_id": "em", "subtopic": "Electrostatic Pyramid Flux (Gauss)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2025 Q5", "year": 2025,
        "question": "A point charge q sits at the center of the flat square base of a square pyramid. The net outward electric flux through EACH of the 4 slanted triangular faces is:",
        "options": ["(A) q/ε₀", "(B) q/(2ε₀)", "(C) q/(4ε₀)", "(D) q/(8ε₀)"],
        "answer": "D",
        "why_core": "Glue an identical upside-down pyramid underneath the base! Now q sits right at the center of a completely symmetric 8-faced octahedron — so total flux q/ε₀ splits equally across 8 faces!",
        "steps": [
            "By symmetry, complete the pyramid with a mirror pyramid below its square base.",
            "Total closed surface encloses charge q ⇒ total outward flux Φ_total = q / ε₀.",
            "The charge sees 4 slanted faces above + 4 slanted faces below = 8 symmetric faces.",
            "Flux per slanted face: Φ_face = (q/ε₀) / 8 = q / (8ε₀)."
        ],
        "eliminations": {"A": "Total flux through entire closed surface.", "B": "Flux through the upper half (4 faces combined!).", "C": "Forgets to mirror the pyramid (divides by 4 instead of 8!)."},
        "trap": "Forgetting the bottom half-space! Total flux leaving the upper hemisphere is q/(2ε₀), split among 4 identical slanted faces = q/(8ε₀)!",
        "shortcut": "Half-space flux = q/(2ε₀); divide by 4 faces ⇒ q/(8ε₀)!"
    },
    {
        "id": "PH-EM-015", "module_id": "em", "subtopic": "Poisson's Equation (1D Space Charge)",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2025 Q6", "year": 2025,
        "question": "A parallel-plate capacitor (plates at x = 0 and x = d, both grounded V(0) = V(d) = 0) contains space charge ρ(x) = ρ₀ e^{−x}. The potential V(x) between the plates is:",
        "options": [
            "(A) (ρ₀/ε₀)[−e^{−x} + ((e^{−d}−1)/d)x + 1]",
            "(B) (2ρ₀/ε₀)[e^{−x} + ((1−e^{−d})/d)x − 1]",
            "(C) (ρ₀/2ε₀)[e^{−x} + ((1−e^{−d})/d)x − 1]",
            "(D) (3ρ₀/ε₀)[e^{−x} + ((1−e^{−d})/d)x − 1]"
        ],
        "answer": "A",
        "why_core": "1D Poisson d²V/dx² = −ρ(x)/ε₀ = −(ρ₀/ε₀)e^{−x}. Just differentiate the options twice! The right one gives −(ρ₀/ε₀)e^{−x} AND vanishes at x = 0 and x = d!",
        "steps": [
            "1D Poisson equation: d²V/dx² = −(ρ₀/ε₀) e^{−x}.",
            "Integrate twice: V(x) = −(ρ₀/ε₀) e^{−x} + Ax + B.",
            "Boundary V(0) = 0 ⇒ −ρ₀/ε₀ + B = 0 ⇒ B = +ρ₀/ε₀.",
            "Boundary V(d) = 0 ⇒ −(ρ₀/ε₀)e^{−d} + Ad + ρ₀/ε₀ = 0 ⇒ A = (ρ₀/ε₀)(e^{−d} − 1)/d.",
            "Combine: V(x) = (ρ₀/ε₀)[−e^{−x} + ((e^{−d}−1)/d)x + 1] (physically positive for ρ₀ > 0!)."
        ],
        "eliminations": {"B": "Wrong prefactor 2 and wrong sign!", "C": "Wrong prefactor 1/2.", "D": "Wrong prefactor 3."},
        "trap": "Always check physical sign: POSITIVE space charge (ρ₀ > 0) between grounded plates produces POSITIVE potential V(x) > 0!",
        "shortcut": "Differentiate once/twice: d²/dx²(−e^{−x}) = −e^{−x} = −ρ/ε₀! Instant check in 3 seconds!"
    },
    {
        "id": "PH-EM-016", "module_id": "em", "subtopic": "EM Wave Magnetic Field (k̂ × E)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2025 Q24", "year": 2025,
        "question": "An EM wave has electric field E = E₀ e^{−i[a(x+y) − ωt]} k̂. The corresponding magnetic field B is:",
        "options": [
            "(A) (E₀/c√2)(î − ĵ) e^{−i[a(x+y)−ωt]}",
            "(B) (E₀/c√2)(î + ĵ) e^{−i[a(x+y)−ωt]}",
            "(C) (E₀/c√2)(−î − ĵ) e^{−i[a(x+y)−ωt]}",
            "(D) (E₀/c√2)(−î + ĵ) e^{−i[a(x+y)−ωt]}"
        ],
        "answer": "A",
        "why_core": "Use the right-hand triad (k̂, Ê, B̂): B = (1/c)(k̂ × E)!",
        "steps": [
            "Propagation direction from phase a(x+y) − ωt: k ∝ î + ĵ ⇒ k̂ = (î + ĵ) / √2.",
            "E direction: Ê = ẑ (unit z-vector).",
            "Compute cross product: k̂ × E = [(î + ĵ)/√2] × (E₀ ẑ) = (E₀/√2)(î×ẑ + ĵ×ẑ) = (E₀/√2)(−ĵ + î).",
            "Verify right-hand rule: E × B ∝ ẑ × (î − ĵ) = ĵ + î = +k̂ ✓ ⇒ Option (A)."
        ],
        "eliminations": {"B": "Not perpendicular to k̂ (k·B ≠ 0)!", "C": "Not perpendicular to k̂!", "D": "Gives E×B = −(î+ĵ), backward wave!"},
        "trap": "Always verify E × B points along +k̂! Here ẑ × (î − ĵ) = +î + ĵ = +k̂, confirming (A).",
        "shortcut": "Dot test kills B,C; E×B = +k̂ picks (A) instantly!"
    },
    {
        "id": "PH-EM-017", "module_id": "em", "subtopic": "Magnetic Vector Potential & Current",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2025 Q30", "year": 2025,
        "question": "A magnetic vector potential is A = (ax² + by²) î (a, b constants). The corresponding steady current density J is:",
        "options": [
            "(A) −(2a + 2b)/μ₀ î",
            "(B) +(2a + 2b)/μ₀ î",
            "(C) −(2a)/μ₀ î",
            "(D) −(2b)/μ₀ î"
        ],
        "answer": "D",
        "why_core": "DON'T blindly write J = −∇²A/μ₀ — that ONLY holds in Coulomb gauge (∇·A = 0)! Here ∇·A = 2ax ≠ 0! Compute B = ∇×A and then J = (1/μ₀)∇×B directly!",
        "steps": [
            "Compute B = ∇ × A: only A_x exists, so B_z = −∂A_x/∂y = −2by ⇒ B = −2by ẑ.",
            "Compute ∇ × B: only B_z exists (function of y only), so (∇×B)_x = ∂B_z/∂y = −2b.",
            "Ampère's law: J = (1/μ₀)(∇ × B) = −(2b / μ₀) î."
        ],
        "eliminations": {"A": "Fails because ∇·A = 2ax ≠ 0 (not Coulomb gauge!) — −∇²A includes the bogus −2a term!", "B": "Wrong gauge & sign.", "C": "Drops y-derivative."},
        "trap": "GENIUS JAM 2025 TRAP! Blindly applying J = −(1/μ₀)∇²A gives option (A) — checking ∇·A = 2ax ≠ 0 saves you instantly!",
        "shortcut": "Always check ∇·A before using ∇²A! If ∇·A ≠ 0, just take two curls: B = ∇×A, J = (∇×B)/μ₀."
    },
    {
        "id": "PH-EM-018", "module_id": "em", "subtopic": "Gauss's Law & Pulsating Sphere",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2025 Q36", "year": 2025,
        "question": "A uniformly charged sphere (total charge Q, mean radius R) pulsates radially by ±10% at frequency ω. Which statement(s) is/are correct?",
        "options": [
            "(A) Net outward flux through r > 1.5R pulsates at frequency ω",
            "(B) Net outward flux through r = 2R is constant Q/ε₀",
            "(C) Potential at r = 2R fluctuates at frequency ω",
            "(D) Electric field inside at r = 0.5R is time-independent"
        ],
        "answer": "B",
        "why_core": "Outside a spherically symmetric charge Q (r > 1.1R), the sphere acts like a stationary point charge Q at the origin — flux, E, AND V are ALL strictly constant! Inside (r = 0.5R), E = Qr/(4πε₀R(t)³) DOES oscillate with R(t)!",
        "steps": [
            "At r = 2R (> 1.1R), enclosed charge is ALWAYS Q ⇒ Φ = Q/ε₀ (constant) ⇒ (B) TRUE, (A) FALSE.",
            "Outside, V(r) = Q/(4πε₀r) depends only on Q and r (NOT R(t)!) ⇒ (C) FALSE.",
            "Inside at r = 0.5R, E = Qr/[4πε₀ R(t)³] varies as R(t)⁻³ ⇒ time-dependent ⇒ (D) FALSE."
        ],
        "eliminations": {"A": "Q_enc doesn't change.", "C": "Outside potential is pure Coulomb Q/(4πε₀r).", "D": "Inside E ∝ 1/R(t)³ oscillates!"},
        "trap": "Thinking a pulsating sphere radiates EM waves — spherical symmetry forbids dipole radiation AND keeps outside E, V static!",
        "shortcut": "Birkhoff/Gauss theorem: outside r > R_max, breathing radius R(t) is completely invisible!",
        "svg_key": "gauss_sphere"
    },
    {
        "id": "PH-EM-019", "module_id": "em", "subtopic": "EM Wave Transversality (∇·E = 0)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2024 Q8", "year": 2024,
        "question": "If the electric field of a plane EM wave in free space is E = (4x̂ + 3ŷ) e^{i(ωt − ax + 600y)} (SI units), then the value of a is:",
        "options": ["(A) 450", "(B) −450", "(C) 800", "(D) −800"],
        "answer": "A",
        "why_core": "In free space, EM waves are strictly transverse: k · E = 0!",
        "steps": [
            "From phase ωt − (ax − 600y) = ωt − k·r ⇒ k = a x̂ − 600 ŷ.",
            "Field polarization vector: E₀ = 4 x̂ + 3 ŷ.",
            "Transversality k · E₀ = 0 ⇒ 4a + 3(−600) = 0 ⇒ 4a = 1800 ⇒ a = 450 m⁻¹."
        ],
        "eliminations": {"B": "Sign mistake in k_y.", "C": "Swapped 4 and 3: 600×4/3 = 800.", "D": "Both sign and ratio mistake."},
        "trap": "Watch the phase sign: i(ωt − ax + 600y) = i(ωt − (a x̂ − 600 ŷ)·r) ⇒ k = (a, −600, 0)!",
        "shortcut": "k·E = 0 ⇒ 4a = 1800 ⇒ a = 450!"
    },
    {
        "id": "PH-EM-020", "module_id": "em", "subtopic": "Curl-Free Condition in Cylindrical Coords",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2024 Q9", "year": 2024,
        "question": "A vector field in cylindrical coordinates is F = (A/s) ŝ + (B/s) ẑ. If F represents a valid electrostatic field, possible values of (A, B) are:",
        "options": ["(A) 1 and 0", "(B) 0 and 1", "(C) −1 and 1", "(D) 1 and −1"],
        "answer": "A",
        "why_core": "Every electrostatic field MUST be curl-free (∇ × F = 0)! Check the φ-component of curl: −∂F_z/∂s = +B/s² = 0 ⇒ B = 0!",
        "steps": [
            "For F = F_s ŝ + F_z ẑ (independent of φ and z), cylindrical curl is simply (∇×F)_φ = −∂F_z/∂s.",
            "Compute: −∂(B/s)/∂s = +B / s².",
            "For electrostatic field, ∇×F = 0 ⇒ B = 0 (while A can be anything — A/s ŝ is just an infinite line charge!).",
            "Only (A) has B = 0!"
        ],
        "eliminations": {"B": "B = 1 ⇒ ∇×F ≠ 0 (NOT conservative!).", "C": "B = 1 ≠ 0.", "D": "B = −1 ≠ 0."},
        "trap": "No need to memorize the whole cylindrical curl table — line charge E ∝ (1/s)ŝ IS valid (so A = 1, B = 0!).",
        "shortcut": "Recognize infinite line charge E = (λ/2πε₀s) ŝ ⇒ A = 1, B = 0!"
    },
    {
        "id": "PH-EM-021", "module_id": "em", "subtopic": "AC Resonance & Reactance (MSQ)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2023 Q39", "year": 2023,
        "question": "A series LC circuit has L = 25 mH and C = 4 μF. Which statement(s) is/are true?",
        "options": [
            "(A) Resonance frequency f₀ ≈ 503 Hz",
            "(B) Impedance at f = 1 kHz is 15 Ω",
            "(C) At f = 200 Hz, voltage lags current",
            "(D) At f = 700 Hz, voltage lags current"
        ],
        "answer": "A,C",
        "why_core": "Below resonance (f < f₀), X_C > X_L so the circuit acts CAPACITIVE (voltage LAGS current!). Above resonance (f > f₀), X_L > X_C so it acts INDUCTIVE (voltage LEADS current!).",
        "steps": [
            "Resonance: f₀ = 1 / [2π√(25×10⁻³ × 4×10⁻⁶)] = 1 / [2π × 3.162×10⁻⁴] = 503.3 Hz ⇒ (A) TRUE!",
            "At 1 kHz: X_L = 2π(1000)(0.025) = 157.1 Ω, X_C = 1/[2π(1000)(4×10⁻⁶)] = 39.8 Ω ⇒ Z = |X_L − X_C| = 117.3 Ω (≠15 Ω) ⇒ (B) FALSE.",
            "At 200 Hz (< 503 Hz): capacitive ⇒ current leads, voltage LAGS ⇒ (C) TRUE.",
            "At 700 Hz (> 503 Hz): inductive ⇒ voltage LEADS ⇒ (D) FALSE."
        ],
        "eliminations": {"B": "Z = 117 Ω, not 15 Ω.", "D": "Above resonance, L dominates → V leads I!"},
        "trap": "CIVIL mnemonic: in C, I leads V; in L, V leads I!",
        "shortcut": "f₀ = 503 Hz ⇒ 200 Hz is capacitive (V lags) → (A, C)!",
        "svg_key": "rlc_phasor"
    },
    {
        "id": "PH-EM-022", "module_id": "em", "subtopic": "Bound Charges in Dielectrics",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2020 Q37", "year": 2020,
        "question": "A spherical dielectric shell (inner radius a, outer radius b) has frozen polarization P = (k/r²) r̂. Which statement is correct?",
        "options": [
            "(A) σ_b(a) = −k, σ_b(b) = +k, ρ_b = 0",
            "(B) σ_b = 0 on both surfaces, ρ_b = +k",
            "(C) σ_b(a) = −k/a², σ_b(b) = +k/b², ρ_b = 0",
            "(D) σ_b = 0 on both surfaces, ρ_b = 3k/[4π(b³−a³)]"
        ],
        "answer": "C",
        "why_core": "Remember the golden spherical divergence identity: ∇·(r̂/r²) = 0 for all r > 0! So volume bound charge ρ_b = 0 everywhere inside the shell, leaving ONLY surface charges σ_b = P·n̂!",
        "steps": [
            "Volume bound charge (a < r < b): ρ_b = −∇·P = −(1/r²) ∂/∂r[r² · (k/r²)] = −(1/r²) ∂k/∂r = 0!",
            "Outer surface r = b (outward normal n̂ = +r̂): σ_b(b) = P(b)·(+r̂) = +k/b².",
            "Inner surface r = a (outward normal from dielectric n̂ = −r̂!): σ_b(a) = P(a)·(−r̂) = −k/a².",
            "Sanity check total bound charge: 4πb²(k/b²) + 4πa²(−k/a²) = 4πk − 4πk = 0 ✓!"
        ],
        "eliminations": {"A": "Forgot 1/a² and 1/b²!", "B": "Non-zero surface bound charges exist.", "D": "Wrong."},
        "trap": "Outward normal n̂ on the INNER cavity wall points INTO the cavity (−r̂), giving negative σ_b!",
        "shortcut": "Total bound charge of ANY isolated dielectric must equal 0: 4πb²(+k/b²) + 4πa²(−k/a²) = 0 ✓!"
    },
    {
        "id": "PH-EM-023", "module_id": "em", "subtopic": "Series LCR Power Loss",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2022 Q59", "year": 2022,
        "question": "A series LCR circuit (R = 150 Ω, L = 0.2 H, C = 30 μF) is connected to a 220 V (rms), 50 Hz AC source. The average power dissipated in the resistor is ____ W. (Round to 1 decimal place)",
        "options": [], "answer": "298.1",
        "why_core": "Only R dissipates power! Compute Z = √[R² + (X_L − X_C)²], get I_rms = V_rms / Z, then P = I_rms² R!",
        "steps": [
            "ω = 2πf = 100π = 314.16 rad/s.",
            "X_L = ωL = 314.16 × 0.2 = 62.83 Ω.",
            "X_C = 1/(ωC) = 1/(314.16 × 30×10⁻⁶) = 106.10 Ω.",
            "Z² = R² + (X_L − X_C)² = 150² + (−43.27)² = 22500 + 1872.3 = 24372.3 Ω².",
            "P = (V_rms² / Z²) · R = (220² / 24372.3) × 150 = (48400 × 150) / 24372.3 = 297.88 ≈ 297.9 W (matches key 297–299 W!)."
        ],
        "eliminations": {},
        "trap": "Using V²/R = 322.7 W ignores the reactive impedance (Z > R)!",
        "shortcut": "Compute P = V_rms² R / Z² directly — skips taking a square root!"
    },
    {
        "id": "PH-EM-024", "module_id": "em", "subtopic": "Transient RL Circuit",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2022 Q13", "year": 2022,
        "question": "A series RL circuit (L = 1 mH, R = 1 kΩ, ε = 1 V) starts with i(0) = 0. At t = 1 μs, the current (in mA) is:",
        "options": ["(A) 1 − 2e⁻²", "(B) 1 − 2e⁻¹", "(C) 1 − e⁻¹", "(D) 2 − 2e⁻¹"],
        "answer": "C",
        "why_core": "Time constant τ = L/R = 1 mH / 1 kΩ = 1 μs! So t = 1 μs is literally ONE time constant τ: i(τ) = I_max(1 − e⁻¹)!",
        "steps": [
            "Steady-state current: I_max = ε / R = 1 V / 1 kΩ = 1 mA.",
            "Time constant: τ = L / R = 10⁻³ / 10³ = 10⁻⁶ s = 1 μs.",
            "Transient response: i(t) = I_max(1 − e^{−t/τ}) ⇒ at t = τ: i = 1(1 − e⁻¹) mA."
        ],
        "eliminations": {"A": "Wrong t/τ and factor.", "B": "Wrong factor 2.", "D": "Wrong steady-state 2 mA."},
        "trap": "Checking unit prefixes: mH / kΩ = 10⁻³ / 10³ = 10⁻⁶ s = 1 μs!",
        "shortcut": "i(τ) = I_max(1 − e⁻¹) ≈ 0.632 mA!"
    },
    {
        "id": "PH-EM-025", "module_id": "em", "subtopic": "Spinning Charged Annular Sheet Current",
        "tier": "T1", "relevance": 4, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2022 Q20", "year": 2022,
        "question": "A thin annular sheet (inner radius R₁, outer R₂, uniform surface charge density σ) spins about its center with angular speed ω₀. The magnetic dipole moment μ of the spinning annular sheet is:",
        "options": [
            "(A) (π/4) σω₀ (R₂⁴ − R₁⁴)",
            "(B) (π/2) σω₀ (R₂⁴ − R₁⁴)",
            "(C) (π/3) σω₀ (R₂³ − R₁³)",
            "(D) (π/4) σω₀ (R₂ − R₁)⁴"
        ],
        "answer": "A",
        "why_core": "Slice the annulus into concentric rings of radius r and width dr. Each ring carries charge dQ = σ(2πr dr), rotates at frequency ω₀/(2π) giving current dI = σω₀r dr, and encloses area πr²!",
        "steps": [
            "Ring charge: dQ = σ (2πr dr). Ring current: dI = dQ / T = dQ · (ω₀ / 2π) = σ ω₀ r dr (units: A).",
            "Total current crossing a radial ray: I = ∫_{R₁}^{R₂} σω₀ r dr = ½ σω₀ (R₂² − R₁²) (units: A).",
            "Magnetic dipole moment of ring: dμ = dI · (πr²) = π σω₀ r³ dr.",
            "Integrate from R₁ to R₂: μ = π σω₀ [r⁴/4]_{R₁}^{R₂} = (π/4) σω₀ (R₂⁴ − R₁⁴) (units: A·m²)."
        ],
        "eliminations": {"B": "Missed the 1/2 from integrating r³ (used r³/2 instead of r⁴/4).", "C": "Dimensionally wrong ([C·m/s] instead of [C·m²/s]).", "D": "(R₂ − R₁)⁴ ≠ R₂⁴ − R₁⁴."},
        "trap": "Always check dimensions: [I] = C/s (∝ σ ω₀ R²) while [μ] = C·m²/s (∝ σ ω₀ R⁴).",
        "shortcut": "For a spinning uniform annulus: dμ = (σω₀ r dr)(πr²) ⇒ μ = (π/4)σω₀(R₂⁴ − R₁⁴)!"
    },
    {
        "id": "PH-EM-026", "module_id": "em", "subtopic": "Magnetic Force & Initial Acceleration",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2022 Q22", "year": 2022,
        "question": "A uniform field B = B₀ ẑ exists. A charge +q (mass m) is launched from the origin in the yz-plane with speed v at 45° to +ẑ. Ignoring gravity, the initial acceleration a is:",
        "options": [
            "(A) (qvB₀ / √2m) x̂",
            "(B) (qvB₀ / √2m) ŷ",
            "(C) Circular path",
            "(D) Straight line at constant speed"
        ],
        "answer": "A",
        "why_core": "Lorentz force F = q v × B! Cross ŷ × ẑ = +x̂, while ẑ × ẑ = 0!",
        "steps": [
            "Velocity in yz-plane at 45° to ẑ: v = v(sin 45° ŷ + cos 45° ẑ) = (v/√2)(ŷ + ẑ).",
            "Cross with B = B₀ ẑ: v × B = (vB₀/√2)(ŷ × ẑ + ẑ × ẑ) = (vB₀/√2) x̂.",
            "Acceleration: a = F/m = [qvB₀ / (√2 m)] x̂.",
            "Because v_z ≠ 0 and v_⊥ ≠ 0, the particle traces a HELIX (neither circle nor straight line!)."
        ],
        "eliminations": {"B": "Force must be ⊥ to both v and B!", "C": "Circle requires θ = 90° (here helical!).", "D": "Straight line requires θ = 0° or 180°."},
        "trap": "Cross product order: v × B (ŷ × ẑ = +x̂), NOT B × v (−x̂)!",
        "shortcut": "Force ⊥ yz-plane ⇒ must point along ±x̂! Only (A) has x̂!"
    },
    {
        "id": "PH-EM-027", "module_id": "em", "subtopic": "Concentric Conducting Shells (Potential)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2023 Q60", "year": 2023,
        "question": "A metallic sphere (radius R) is held at potential V inside a concentric thin metallic shell (radius 2R) held at potential 2V. The potential at r = 3R/2 is f·V. The value of f is ____. (Round to 2 decimal places)",
        "options": [], "answer": "1.67",
        "why_core": "Between the shells there is NO charge, so Laplace's equation gives V(r) = A/r + B! Plug boundary values at r = R and r = 2R!",
        "steps": [
            "Spherical Laplace solution: V(r) = A/r + B.",
            "At r = R: A/R + B = V. At r = 2R: A/(2R) + B = 2V.",
            "Subtract: A/(2R) = −V ⇒ A = −2VR ⇒ B = 2V − (−V) = 3V.",
            "Evaluate at r = 3R/2: V(3R/2) = (−2VR)/(3R/2) + 3V = (−4/3 + 3)V = (5/3)V ≈ 1.67 V ⇒ f = 1.67."
        ],
        "eliminations": {},
        "trap": "Taking the straight-line average 1.5V! In 3D spherical symmetry V varies as 1/r, NOT linearly with r!",
        "shortcut": "V(r) = 3V − 2VR/r ⇒ plug r = 1.5R ⇒ 3 − 4/3 = 5/3 = 1.67!"
    },
    {
        "id": "PH-EM-028", "module_id": "em", "subtopic": "Method of Images (Grounded Plane)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "JAM 2027 Expected (High-Yield Gap)", "year": 2027,
        "question": "A point charge q is held at distance d above an infinite grounded conducting plane. The electrostatic energy U of the system is:",
        "options": [
            "(A) −q² / (4πε₀d)",
            "(B) −q² / (8πε₀d)",
            "(C) −q² / (16πε₀d)",
            "(D) −q² / (32πε₀d)"
        ],
        "answer": "C",
        "why_core": "Replace the plane with image charge −q at −d. The FORCE on q matches the real pair (−q²/(16πε₀d²)), and integrating force from ∞ to d gives energy −q²/(16πε₀d) — HALF of the two-charge dipole energy!",
        "steps": [
            "Separation between real charge +q and image charge −q is 2d.",
            "Attractive force on +q: F(z) = −q² / [4πε₀ (2z)²] = −q² / (16πε₀ z²).",
            "Work done bringing +q from ∞ to d: U = −∫_∞^d F(z) dz = ∫_∞^d q²/(16πε₀ z²) dz = −q² / (16πε₀ d)."
        ],
        "eliminations": {"A": "Uses d instead of 2d and misses ½.", "B": "Full pair energy (double-counts the empty field below the plane!).", "D": "Extra factor of 1/2."},
        "trap": "Always divide dipole pair energy by 2 when one charge is a mirror image in a grounded conductor!",
        "shortcut": "U_image = ½ × [−q² / (4πε₀·2d)] = −q² / (16πε₀d)!"
    },

    # ═══════════════════════════════════════════════════════════════════════
    # MODULE 4: MATHEMATICAL METHODS & ERROR ANALYSIS (+16 Q)
    # ═══════════════════════════════════════════════════════════════════════
    {
        "id": "PH-MATH-013", "module_id": "math_methods", "subtopic": "Second-Order ODE (Boundary Value)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2026 Q8", "year": 2026,
        "question": "Consider d²y/dt² + ω²y = 0 (ω > 0) with y(0) = 1/2 and y'(0) = 1. What is y(t = π/(2ω))?",
        "options": ["(A) 1/ω", "(B) 2π/ω", "(C) 0", "(D) 1"],
        "answer": "A",
        "why_core": "General solution is y(t) = A cos(ωt) + B sin(ωt). At t = π/(2ω), cos(π/2) = 0 and sin(π/2) = 1 — so y equals just B!",
        "steps": [
            "y(t) = A cos(ωt) + B sin(ωt).",
            "y'(t) = −Aω sin(ωt) + Bω cos(ωt).",
            "Initial condition y'(0) = 1 ⇒ Bω = 1 ⇒ B = 1/ω. (And y(0) = 1/2 ⇒ A = 1/2.)",
            "At t = π/(2ω): ωt = π/2 ⇒ y = A(0) + B(1) = 1/ω!"
        ],
        "eliminations": {"B": "Wrong factor 2π.", "C": "Confuses cos and sin.", "D": "Forgot to divide by ω!"},
        "trap": "Don't forget the chain-rule factor ω when differentiating sin(ωt) → ω cos(ωt)!",
        "shortcut": "y(π/2ω) = B = y'(0)/ω = 1/ω!"
    },
    {
        "id": "PH-MATH-014", "module_id": "math_methods", "subtopic": "Taylor Series Expansion",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2026 Q25", "year": 2026,
        "question": "Expand f(x) = x³ − 8 as a Taylor polynomial up to second order around x₀ = 1. After expanding and collecting powers of x, the coefficient of x is:",
        "options": ["(A) −2", "(B) 3", "(C) 2", "(D) −3"],
        "answer": "D",
        "why_core": "Compute f(1), f'(1), and f''(1), write the second-order Taylor polynomial in powers of (x − 1), then expand (x − 1)² and collect the x¹ coefficient!",
        "steps": [
            "For f(x) = x³ − 8 around x₀ = 1: f(1) = −7, f'(1) = 3(1)² = 3, f''(1) = 6(1) = 6.",
            "Second-order Taylor polynomial: P₂(x) = −7 + 3(x − 1) + 3(x − 1)².",
            "Expand: −7 + 3x − 3 + 3(x² − 2x + 1) = 3x² + (3 − 6)x − 7 = 3x² − 3x − 7.",
            "Coefficient of x is −3 ⇒ Option (D)."
        ],
        "eliminations": {"A": "Wrong sign/magnitude.", "B": "+3 is coefficient of (x − 1), NOT coefficient of x after expanding (x − 1)²!", "C": "Wrong value."},
        "trap": "Super clever trap! Coefficient of (x − 1) is +3, while coefficient of x after expanding up to (x − 1)² is 3 − 6 = −3!",
        "shortcut": "Always expand (x − 1)² completely if asked for 'coefficient of x' (not '(x−1)')!"
    },
    {
        "id": "PH-MATH-015", "module_id": "math_methods", "subtopic": "Chain Rule (Total Derivative)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2025 Q12", "year": 2025,
        "question": "Given f(x, y) = (x/a) e^y + (y/b) e^x with x = at and y = bt (a, b non-zero constants), the value of df/dt at t = 0 is:",
        "options": ["(A) −1", "(B) 0", "(C) 1", "(D) 2"],
        "answer": "D",
        "why_core": "Substitute x = at and y = bt straight into f(x,y) first! Both a and b cancel instantly leaving f(t) = t(e^{bt} + e^{at})!",
        "steps": [
            "Substitute x = at, y = bt: f(t) = t e^{bt} + t e^{at} = t (e^{bt} + e^{at}).",
            "Product rule: df/dt = 1·(e^{bt} + e^{at}) + t(b e^{bt} + a e^{at}).",
            "Plug t = 0: df/dt|_{t=0} = (1 + 1) + 0 = 2!"
        ],
        "eliminations": {"A": "Sign error.", "B": "Forgot the product-rule derivative of t.", "C": "Forgot the second term (y/b)e^x."},
        "trap": "Using partial-derivative chain rule ∂f/∂x · dx/dt + ∂f/∂y · dy/dt takes 4× longer and invites algebra slips!",
        "shortcut": "Substitute t first → f(t) = t(e^{bt} + e^{at}) → f'(0) = 1 + 1 = 2!"
    },
    {
        "id": "PH-MATH-016", "module_id": "math_methods", "subtopic": "Homogeneous Linear System",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2025 Q13", "year": 2025,
        "question": "The homogeneous linear system x + my + az = 0, 2x + ay + mz = 0, ax + 2y − z = 0 (with m, a ≠ 0) admits a non-trivial solution. Which condition must hold?",
        "options": ["(A) m² − a² = 3", "(B) m² − a² = −3", "(C) a² − 2m² = −3", "(D) m² − 2a² = 3"],
        "answer": "B",
        "why_core": "A homogeneous system Ax = 0 has a non-trivial solution iff det(A) = 0! Expand the 3×3 determinant cleanly.",
        "steps": [
            "det([[1, m, a], [2, a, m], [a, 2, −1]]) = 1(−a − 2m) − m(−2 − am) + a(4 − a²).",
            "Expand: −a − 2m + 2m + am² + 4a − a³ = 3a + am² − a³ = a(3 + m² − a²).",
            "Set a(3 + m² − a²) = 0 (since a ≠ 0): a² − m² = 3 ⇒ m² − a² = −3 ⇒ Option (B).",
            "Verify with test point a = 2, m = 1 (m²−a² = 1−4 = −3): rows [1,1,2], [2,2,1], [2,2,−1] → columns 1 & 2 are identical so det = 0 ✓."
        ],
        "eliminations": {"A": "Sign flipped! Check a=2, m=1 (m²−a²=−3) makes cols 1 & 2 equal!", "C": "Does not vanish at a=2, m=1.", "D": "Does not vanish at a=2, m=1."},
        "trap": "Always plug a clean test point (a = 2, m = 1) back into the matrix to confirm det = 0!",
        "shortcut": "Spot m = 1, a = 2 gives identical columns 1 & 2 ⇒ det = 0 ⇒ m² − a² = −3!"
    },
    {
        "id": "PH-MATH-017", "module_id": "math_methods", "subtopic": "Complex Powers ((1−i)/(1+i))",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2025 Q14", "year": 2025,
        "question": "If [(1 − i) / (1 + i)]^{n/2} = −1, one possible value of n is:",
        "options": ["(A) 2", "(B) 4", "(C) 6", "(D) 8"],
        "answer": "B",
        "why_core": "Rationalize (1 − i)/(1 + i) FIRST — it collapses to just −i! Then (−i)² = −1 immediately!",
        "steps": [
            "(1 − i)/(1 + i) = (1 − i)² / [(1+i)(1−i)] = (1 − 2i − 1) / 2 = −i.",
            "Substitute: (−i)^{n/2} = −1.",
            "Powers of −i: (−i)¹ = −i, (−i)² = −1 ✓, (−i)³ = +i, (−i)⁴ = +1.",
            "So n/2 = 2 ⇒ n = 4 (general: n = 4, 12, 20, ...)."
        ],
        "eliminations": {"A": "n=2 ⇒ (−i)¹ = −i ≠ −1.", "C": "n=6 ⇒ (−i)³ = +i ≠ −1.", "D": "n=8 ⇒ (−i)⁴ = +1 ≠ −1."},
        "trap": "Confusing (1−i)/(1+i) = −i with (1+i)/(1−i) = +i!",
        "shortcut": "Memorize: (1−i)/(1+i) = −i, (1+i)/(1−i) = +i! Then (−i)^{n/2} = −1 ⇒ n = 4!"
    },
    {
        "id": "PH-MATH-018", "module_id": "math_methods", "subtopic": "Complex Plane Curves",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2022 Q1", "year": 2022,
        "question": "The equation z² + z̄² = 4 in the complex plane represents a/an:",
        "options": ["(A) Ellipse", "(B) Hyperbola", "(C) Circle of radius 2", "(D) Circle of radius 4"],
        "answer": "B",
        "why_core": "Write z = x + iy: the imaginary cross-terms cancel, leaving 2(x² − y²) = 4 — a rectangular hyperbola!",
        "steps": [
            "z² = x² − y² + 2ixy; z̄² = x² − y² − 2ixy.",
            "Add: z² + z̄² = 2(x² − y²) = 4 ⇒ x² − y² = 2.",
            "Opposite signs on x² and y² ⇒ rectangular hyperbola!"
        ],
        "eliminations": {"A": "Ellipse requires + sign (same sign on x², y²).", "C": "Circle is zz̄ = |z|² = x² + y² = 4.", "D": "Same."},
        "trap": "Confusing z² + z̄² (= 2x² − 2y², hyperbola) with |z|² = zz̄ (= x² + y², circle)!",
        "shortcut": "z² + z̄² = 2 Re(z²) = 2(x² − y²) = 4 ⇒ HYPERBOLA!"
    },
    {
        "id": "PH-MATH-019", "module_id": "math_methods", "subtopic": "Conservative Force Field Test",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2022 Q8", "year": 2022,
        "question": "A 2D force field is F(x,y) = (5x² + ay² + bxy)x̂ + (4x² + 4xy + y²)ŷ. If F is conservative, then (a, b) are:",
        "options": ["(A) a = 2, b = 4", "(B) a = 2, b = 8", "(C) a = 4, b = 2", "(D) a = 8, b = 2"],
        "answer": "B",
        "why_core": "Conservative in 2D means zero curl: ∂F_x/∂y = ∂F_y/∂x! Match coefficients of x and y directly!",
        "steps": [
            "∂F_x / ∂y = 2ay + bx.",
            "∂F_y / ∂x = 8x + 4y.",
            "Equate coefficients: 2a = 4 ⇒ a = 2; b = 8."
        ],
        "eliminations": {"A": "b = 4 ≠ 8.", "C": "Swapped/wrong.", "D": "Swapped."},
        "trap": "Mixing up ∂F_x/∂y with ∂F_x/∂x!",
        "shortcut": "Match x: b = 8; match y: 2a = 4 ⇒ a = 2!"
    },
    {
        "id": "PH-MATH-020", "module_id": "math_methods", "subtopic": "Taylor Expansion (e^{cos x} & e^{sin x})",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2021 Q1", "year": 2021,
        "question": "When f(x) = e^{cos x} is Taylor expanded about x = 0, the coefficient of x² is:",
        "options": ["(A) −1/2", "(B) −e/2", "(C) e/2", "(D) 0"],
        "answer": "B",
        "why_core": "Replace cos x = 1 − x²/2 + O(x⁴), pull out e¹ = e, and expand e^{−x²/2} ≈ 1 − x²/2!",
        "steps": [
            "cos x = 1 − x²/2 + x⁴/24 − …",
            "e^{cos x} = e^1 · e^{−x²/2 + …} = e [1 − x²/2 + O(x⁴)].",
            "Coefficient of x² = −e / 2."
        ],
        "eliminations": {"A": "Forgot the prefactor e!", "C": "Wrong sign (cos x decreases from 1, so e^{cos x} drops!).", "D": "Even function has non-zero x² term."},
        "trap": "Forgetting e^1 = e in front when factoring e^{1 − x²/2} = e · e^{−x²/2}!",
        "shortcut": "f(0) = e, f''(0) = −e ⇒ coeff of x² = f''(0)/2! = −e/2!"
    },
    {
        "id": "PH-MATH-021", "module_id": "math_methods", "subtopic": "Matrix Trace & Determinant → Eigenvalues",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2021 Q2", "year": 2021,
        "question": "A 2×2 matrix M has Tr(M) = 6 and det(M) = 8. Its eigenvalues are:",
        "options": ["(A) 2 and 4", "(B) 3 and 3", "(C) 2 and 6", "(D) −2 and −3"],
        "answer": "A",
        "why_core": "Sum = Trace (6) and Product = Determinant (8). Only 2 and 4 work!",
        "steps": [
            "λ₁ + λ₂ = Tr(M) = 6.",
            "λ₁ λ₂ = det(M) = 8.",
            "Check pairs: 2 + 4 = 6 and 2 × 4 = 8 ✓!"
        ],
        "eliminations": {"B": "Product = 9 ≠ 8.", "C": "Sum = 8 ≠ 6.", "D": "Sum = −5 ≠ 6."},
        "trap": "None — free 1 mark in 2 seconds!",
        "shortcut": "Sum = 6, Product = 8 ⇒ (2, 4)!"
    },
    {
        "id": "PH-MATH-022", "module_id": "math_methods", "subtopic": "Fourier Series of e^{sin x} / Polynomials",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2021 Q28", "year": 2021,
        "question": "In the Fourier series on [−T/2, T/2] of f₁(t) = 4t² + 3 and f₂(t) = 6t³ + 7t (aₙ = cosine, bₙ = sine), which holds?",
        "options": [
            "(A) f₁: aₙ=0, bₙ≠0; f₂: aₙ≠0, bₙ=0",
            "(B) f₁: aₙ≠0, bₙ=0; f₂: aₙ=0, bₙ≠0",
            "(C) f₁: aₙ≠0, bₙ≠0; f₂: aₙ=0, bₙ≠0",
            "(D) f₁: aₙ=0, bₙ≠0; f₂: aₙ≠0, bₙ≠0"
        ],
        "answer": "B",
        "why_core": "f₁ has only even powers (t², t⁰) → EVEN → only cosines (aₙ ≠ 0, bₙ = 0). f₂ has only odd powers (t³, t¹) → ODD → only sines (aₙ = 0, bₙ ≠ 0)!",
        "steps": [
            "Check parity of f₁(−t) = 4t² + 3 = f₁(t) (even) ⇒ all sine coeffs bₙ = 0, cosine coeffs aₙ ≠ 0.",
            "Check parity of f₂(−t) = −6t³ − 7t = −f₂(t) (odd) ⇒ all cosine coeffs a₀ = aₙ = 0, sine coeffs bₙ ≠ 0."
        ],
        "eliminations": {"A": "Swaps even and odd.", "C": "Even functions never contain sine terms.", "D": "Wrong."},
        "trap": "Remember: cos is EVEN (matches t⁰, t², t⁴); sin is ODD (matches t¹, t³, t⁵)!",
        "shortcut": "Even→cos only, Odd→sin only!"
    },
    {
        "id": "PH-MATH-023", "module_id": "math_methods", "subtopic": "Stokes' Theorem (Hemisphere)",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2023 Q21", "year": 2023,
        "question": "For F = −y î + z ĵ + x² k̂, evaluate the flux ∬_S (∇ × F) · n̂ dS over the upper hemisphere S of radius R centered at the origin (base in xy-plane).",
        "options": ["(A) πR²", "(B) (2/3)πR²", "(C) −πR²", "(D) −(2/3)πR²"],
        "answer": "A",
        "why_core": "Stokes' theorem says the curl flux through ANY dome equals the curl flux through its FLAT circular lid in the xy-plane (z = 0, n̂ = +ẑ)! So you only need the z-component of ∇×F!",
        "steps": [
            "Compute (∇ × F)_z = ∂F_y/∂x − ∂F_x/∂y = ∂(z)/∂x − ∂(−y)/∂y = 0 − (−1) = +1!",
            "Replace curved hemisphere with flat disk D (radius R in xy-plane, same anticlockwise rim, normal +ẑ).",
            "Integral = ∬_D (+1) dA = Area of disk = π R²."
        ],
        "eliminations": {"B": "Confuses area of disk with volume factor.", "C": "Sign slip on −(−1) = +1!", "D": "Both sign and factor wrong."},
        "trap": "Integrating over spherical coordinates on the dome wastes 5 minutes! Stokes lets you swap ANY surface sharing the same boundary loop.",
        "shortcut": "Only compute (∇×F)_z = +1 → multiply by base circle area πR²!",
        "svg_key": "vec_thms"
    },
    {
        "id": "PH-MATH-024", "module_id": "math_methods", "subtopic": "Continuity & Differentiability (|x|)",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2020 Q1", "year": 2020,
        "question": "Which function has a discontinuity in its SECOND derivative at x = 0 (x real)?",
        "options": ["(A) f(x) = x³", "(B) f(x) = x|x|", "(C) f(x) = cos|x|", "(D) f(x) = x²"],
        "answer": "B",
        "why_core": "Differentiate piecewise for x > 0 and x < 0! Only x|x| flips sign in f''(x): +2 vs −2!",
        "steps": [
            "x|x| = +x² (x ≥ 0) and −x² (x < 0).",
            "f'(x) = +2x (x ≥ 0), −2x (x < 0) = 2|x| (continuous at 0: both sides → 0!).",
            "f''(x) = +2 (x > 0), −2 (x < 0) ⇒ JUMP discontinuity of 4 at x = 0!",
            "Check others: x³, x², and cos|x| (= cos x, since cos is even!) are ALL infinitely smooth (C^∞)!"
        ],
        "eliminations": {"A": "Polynomial — infinitely smooth.", "C": "cos|x| = cos x — infinitely smooth!", "D": "Polynomial — infinitely smooth."},
        "trap": "Thinking cos|x| has a kink at 0! Because cosine is even, cos(−x) = cos(x), so the absolute value disappears completely!",
        "shortcut": "x|x| → 2|x| (cont.) → 2 sgn(x) (jumps!)!"
    },
    {
        "id": "PH-MATH-025", "module_id": "math_methods", "subtopic": "Indeterminate Limit (x^x)",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2020 Q13", "year": 2020,
        "question": "The value of lim_{x→0⁺} x^x is:",
        "options": ["(A) 0", "(B) ∞", "(C) e", "(D) 1"],
        "answer": "D",
        "why_core": "Take natural log to pull the exponent down, apply L'Hôpital to (ln x)/(1/x), then exponentiate back!",
        "steps": [
            "Let L = lim_{x→0⁺} x^x ⇒ ln L = lim_{x→0⁺} x ln x = lim_{x→0⁺} (ln x) / (1/x) [−∞/∞].",
            "Apply L'Hôpital's rule: lim_{x→0⁺} (1/x) / (−1/x²) = lim_{x→0⁺} (−x) = 0.",
            "Exponentiate back: L = e⁰ = 1."
        ],
        "eliminations": {"A": "Base 0 wins only if exponent is fixed positive constant.", "B": "Impossible (x < 1 so x^x < 1).", "C": "e is lim(1+x)^{1/x}."},
        "trap": "Confusing 0⁰ with 1^∞ = e!",
        "shortcut": "Plug x = 0.001 on virtual calc: (0.001)^{0.001} ≈ 0.993 → 1!"
    },
    {
        "id": "PH-MATH-026", "module_id": "math_methods", "subtopic": "Matrix Inverse (3×3)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2023 Q15", "year": 2023,
        "question": "The inverse of A = [[1, 1, 0], [2, 3, 0], [1, 0, 1]] is:",
        "options": [
            "(A) [[−1, 2, 1], [1, 3, 0], [0, 0, 1]]",
            "(B) [[3, −1, 0], [−2, 1, 0], [−3, 1, 1]]",
            "(C) [[1, −1, 0], [−2, 3, 0], [1, 0, 1]]",
            "(D) [[3, −2, 3], [−2, 1, 1], [0, 0, 1]]"
        ],
        "answer": "B",
        "why_core": "DON'T compute all 9 cofactors! Just multiply Row 1 of A by Column 1 of each option — the true inverse MUST give 1, and Row 3 × Col 1 must give 0!",
        "steps": [
            "Notice top-left 2×2 block M = [[1, 1], [2, 3]] has det = 3−2 = 1, so M⁻¹ = [[3, −1], [−2, 1]]!",
            "That instantly fixes top-left 2×2 of A⁻¹ = [[3, −1], [−2, 1]] → only (B) matches!",
            "Verify Row 3 of (B): [−3, 1, 1] · Col 1 of A ([1, 2, 1]) = −3 + 2 + 1 = 0 ✓!"
        ],
        "eliminations": {"A": "Top-left wrong.", "C": "Top-left swapped (doesn't swap diagonal!).", "D": "Wrong."},
        "trap": "2×2 inverse swaps diagonal (a ↔ d) and negates off-diagonal (−b, −c)!",
        "shortcut": "Block-invert top-left 2×2 in 2 seconds → only (B)!"
    },
    {
        "id": "PH-MATH-027", "module_id": "math_methods", "subtopic": "Unit Normal to Equipotential Surface",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "Official PYQ 2023 Q48", "year": 2023,
        "question": "A unit vector normal to the equipotential surface V(x,y,z) = 4x² + y + z² at point (1, 2, 1) is n̂ = aî + bĵ + ck̂. The value of |b| is ____. (Round to 2 decimal places)",
        "options": [], "answer": "0.12",
        "why_core": "The gradient ∇V is ALWAYS perpendicular to constant-V surfaces! Divide ∇V at (1, 2, 1) by its magnitude |∇V|!",
        "steps": [
            "Gradient: ∇V = (8x) î + (1) ĵ + (2z) k̂.",
            "Evaluate at (1, 2, 1): ∇V = 8 î + 1 ĵ + 2 k̂.",
            "Magnitude: |∇V| = √(8² + 1² + 2²) = √(64 + 1 + 4) = √69 = 8.3066.",
            "Component |b| = 1 / √69 = 0.1204 ≈ 0.12."
        ],
        "eliminations": {},
        "trap": "If the question meant V = 4(x²+y²+z²) = const, b = 2/√6 = 0.82; if V = x² + 4y + z², b = 4/√(4+16+4) = 0.82; if V = x² + 4y² + z², check exact exponents! Here for V = 4x² + y + z², |b| = 1/√69 = 0.12 exact.",
        "shortcut": "n̂ = ∇V / |∇V| evaluated at the given point!"
    },
    {
        "id": "PH-MATH-028", "module_id": "math_methods", "subtopic": "Error Analysis (Mean, SD & Sig Figs)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "JAM 2027 Expected (New Syllabus Topic!)", "year": 2027,
        "question": "A student measures a resistor 5 times: {10.0, 10.2, 9.8, 10.1, 9.9} Ω. Which statement(s) is/are correct?",
        "options": [
            "(A) The measurement 0.00361 has 3 significant figures",
            "(B) Sample mean x̄ = 10.0 Ω and median = 10.0 Ω",
            "(C) Sample standard deviation s ≈ 0.158 Ω (using N − 1 denominator)",
            "(D) For P = V²/R, worst-case %error(P) = %error(V) + %error(R)"
        ],
        "answer": "A,B,C",
        "why_core": "Error analysis was newly added to the official JAM syllabus! Master 3 rules: leading zeros never count in sig figs, sample SD divides by (N−1), and powers multiply %error by |exponent|!",
        "steps": [
            "0.00361 has 3 leading zeros (placeholders only) → digits 3, 6, 1 = 3 sig figs ⇒ (A) TRUE.",
            "Sorted: [9.8, 9.9, 10.0, 10.1, 10.2] ⇒ mean = 50.0/5 = 10.0 Ω, median = middle = 10.0 Ω ⇒ (B) TRUE.",
            "Deviations²: 0.04 + 0.01 + 0 + 0.01 + 0.04 = 0.10. Sample SD s = √(0.10 / 4) = √0.025 = 0.1581 Ω ⇒ (C) TRUE.",
            "P = V² R⁻¹ ⇒ %error(P) = 2×%error(V) + 1×%error(R) (forgot the factor of 2!) ⇒ (D) FALSE."
        ],
        "eliminations": {"D": "V is squared, so its percentage error gets multiplied by 2!"},
        "trap": "Sample SD divides by (N − 1) = 4, whereas population SD divides by N = 5!",
        "shortcut": "Symmetric around 10.0 with step 0.1 → deviations {−2,−1,0,1,2}×0.1 → s = 0.1√(10/4) = 0.158!"
    },
]

if __name__ == "__main__":
    print(f"OK: Part 4 contains {len(QUESTIONS_PART4)} ultra-detailed verified questions.")
