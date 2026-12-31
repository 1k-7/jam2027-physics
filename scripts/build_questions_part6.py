# -*- coding: utf-8 -*-
"""
Part 6 of the IIT JAM 2027 Physics Deep Core Question Bank (+32 Q):
- Module 7: Electronics & Devices (PH-EL-013 .. PH-EL-028, +16 Q)
- Module 8: Solid State Physics (PH-SSP-013 .. PH-SSP-028, +16 Q)

All answers verified from first principles in scripts/verify_all.py.
"""

QUESTIONS_PART6 = [
    # ═══════════════════════════════════════════════════════════════════════
    # MODULE 7: ELECTRONICS & DEVICES (+16 Q)
    # ═══════════════════════════════════════════════════════════════════════
    {
        "id": "PH-EL-013", "module_id": "electronics", "subtopic": "BJT Saturation Base Resistor",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2025 Q51", "year": 2025,
        "question": "An NPN silicon transistor (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) drives a collector resistor R_C = 1 kΩ connected to V_CC = 10 V. A base voltage V_BB = 5 V is applied through R_B. The MAXIMUM value of R_B (in kΩ) that keeps the transistor just in saturation is ____. (Round to 1 decimal place)",
        "options": [], "answer": "43.9",
        "why_core": "At the edge of saturation, I_C,sat = (V_CC − V_CE,sat)/R_C and I_B,min = I_C,sat / β. Then R_B,max = (V_BB − V_BE)/I_B,min!",
        "steps": [
            "Saturation collector current: I_C,sat = (10 − 0.2) V / 1 kΩ = 9.8 mA.",
            "Minimum base current required: I_B,min = I_C,sat / β = 9.8 / 100 = 0.098 mA.",
            "Base resistor equation: R_B,max = (V_BB − V_BE) / I_B,min = (5 − 0.7) V / 0.098 mA = 4.3 / 0.098 = 43.88 kΩ ≈ 43.9 kΩ."
        ],
        "eliminations": {},
        "trap": "Using V_CE,sat = 0 gives I_C = 10 mA and R_B = 43.0 kΩ — always subtract V_CE,sat = 0.2 V when provided!",
        "shortcut": "R_B,max = β R_C (V_BB − V_BE) / (V_CC − V_CE,sat) = 100(1)(4.3/9.8) = 43.9 kΩ!",
        "svg_key": "bjt_ce"
    },
    {
        "id": "PH-EL-014", "module_id": "electronics", "subtopic": "Zener Diode Regulation Range",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2025 Q52", "year": 2025,
        "question": "A Zener diode regulator has V_in = 15 V, series resistor R_s = 200 Ω, Zener voltage V_Z = 5 V, minimum Zener current I_Z,min = 10 mA, and maximum Zener current I_Z,max = 40 mA. The ratio of maximum to minimum load resistance R_L,max / R_L,min is ____. (Round to 1 decimal place)",
        "options": [], "answer": "4.0",
        "why_core": "Series current is fixed at I_s = (V_in − V_Z)/R_s = 50 mA! Load current satisfies I_L = I_s − I_Z, so R_L = V_Z / I_L.",
        "steps": [
            "Total series current: I_s = (15 − 5) / 200 = 10 / 200 = 0.050 A = 50 mA.",
            "Maximum load current (at I_Z,min = 10 mA): I_L,max = 50 − 10 = 40 mA ⇒ R_L,min = 5 / 0.040 = 125 Ω.",
            "Minimum load current (at I_Z,max = 40 mA): I_L,min = 50 − 40 = 10 mA ⇒ R_L,max = 5 / 0.010 = 500 Ω.",
            "Ratio: R_L,max / R_L,min = 500 / 125 = 4.0."
        ],
        "eliminations": {},
        "trap": "Swapping min and max: R_L,min corresponds to I_L,max (= I_s − I_Z,min), NOT I_Z,max!",
        "shortcut": "R_L,max / R_L,min = I_L,max / I_L,min = (50 − 10) / (50 − 40) = 40 / 10 = 4.0!"
    },
    {
        "id": "PH-EL-015", "module_id": "electronics", "subtopic": "Op-Amp Differentiator (Ramp Input)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2025 Q10", "year": 2025,
        "question": "An ideal inverting Op-Amp differentiator has input capacitor C = 1 μF and feedback resistor R_f = 100 kΩ. A linear voltage ramp rising at +2 V/s is applied to the input. The steady output voltage V_out is:",
        "options": ["(A) −0.2 V", "(B) +0.2 V", "(C) −2.0 V", "(D) Linearly rising ramp"],
        "answer": "A",
        "why_core": "For an inverting differentiator, V_out = −R_f C (dV_in/dt)! The derivative of a constant-slope ramp is a constant DC level.",
        "steps": [
            "Time constant: R_f C = (100 × 10³ Ω)(1 × 10⁻⁶ F) = 0.1 s.",
            "Input slope: dV_in/dt = +2 V/s.",
            "Output voltage: V_out = −(0.1 s)(+2 V/s) = −0.2 V (constant DC!)."
        ],
        "eliminations": {"B": "Missed the minus sign of the inverting configuration!", "C": "Off by a factor of 10 (misplaced decimal in 10⁵ × 10⁻⁶).", "D": "A ramp output comes from an INTEGRATOR given a DC step, not a differentiator!"},
        "trap": "Check the inverting sign: input rises (+) → V_out is negative (−)!",
        "shortcut": "V_out = −R_f C · slope = −0.1 × 2 = −0.2 V!"
    },
    {
        "id": "PH-EL-016", "module_id": "electronics", "subtopic": "De Morgan's Law & Boolean Simplification",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2025 Q31", "year": 2025,
        "question": "The Boolean expression Y = (A·B)' + A'·B simplifies identically to:",
        "options": ["(A) A' + B'", "(B) A·B", "(C) A'·B'", "(D) A + B"],
        "answer": "A",
        "why_core": "Apply De Morgan's law (A·B)' = A' + B', then use absorption: B' + A'·B = B' + A'!",
        "steps": [
            "De Morgan's law: (A·B)' = A' + B'.",
            "Substitute: Y = A' + B' + A'·B.",
            "Factor A': A' + A'·B = A'(1 + B) = A'.",
            "Therefore Y = A' + B' (= NAND(A, B))!"
        ],
        "eliminations": {"B": "At A=0,B=0: Y = 1 but A·B = 0.", "C": "At A=0,B=1: Y = 1 but A'·B' = 0.", "D": "At A=0,B=0: Y = 1 but A+B = 0."},
        "trap": "Don't forget absorption A' + A'·B = A' — truth-table check at (A,B)=(0,0) and (1,1) takes 5 seconds!",
        "shortcut": "Plug (A,B)=(1,1): Y = 0+0 = 0! Only (A) A'+B' and (C) A'·B' give 0; test (0,1) → Y = 1 picks (A)!"
    },
    {
        "id": "PH-EL-017", "module_id": "electronics", "subtopic": "2-Input XOR from NAND Gates",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2022 Q39", "year": 2022,
        "question": "The MINIMUM number of 2-input NAND gates required to implement a 2-input XOR gate (A ⊕ B) is:",
        "options": ["(A) 3", "(B) 4", "(C) 5", "(D) 6"],
        "answer": "B",
        "why_core": "Standard minimal universal-gate counts are a guaranteed 1-mark JAM gift: NOT=1, AND=2, OR=3, XOR=4, XNOR=5 (with NAND)!",
        "steps": [
            "Gate 1: G₁ = (A·B)'.",
            "Gate 2: G₂ = (A·G₁)' = A' + A·B = A' + B.",
            "Gate 3: G₃ = (B·G₁)' = B' + A·B = B' + A.",
            "Gate 4: Y = (G₂·G₃)' = A·B' + A'·B = A ⊕ B (total: 4 NAND gates!)."
        ],
        "eliminations": {"A": "3 NAND gates make an OR gate, not XOR.", "C": "5 NAND gates make XNOR (or 5 NOR gates make XOR!).", "D": "Not minimal."},
        "trap": "Remember the flipped symmetry: NAND→XOR needs 4, NAND→XNOR needs 5; NOR→XNOR needs 4, NOR→XOR needs 5!",
        "shortcut": "1-2-3-4-5 ladder for NAND: NOT(1), AND(2), OR(3), XOR(4), XNOR(5)!"
    },
    {
        "id": "PH-EL-018", "module_id": "electronics", "subtopic": "Number System Conversion (Hex & Octal)",
        "tier": "T2", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "Official PYQ 2020 Q9", "year": 2020,
        "question": "Convert the hexadecimal number (3A)₁₆ to base 10 (decimal). The integer value is ____.",
        "options": [], "answer": "58",
        "why_core": "Hex digits run 0–9 then A=10, B=11, ..., F=15. Multiply the high digit by 16 and add the low digit!",
        "steps": [
            "A in decimal equals 10.",
            "(3A)₁₆ = 3 × 16¹ + 10 × 16⁰ = 48 + 10 = 58."
        ],
        "eliminations": {},
        "trap": "Confusing A = 10 with A = 11 (or treating base 16 as base 8!).",
        "shortcut": "3 × 16 + 10 = 58!"
    },
    {
        "id": "PH-EL-019", "module_id": "electronics", "subtopic": "Diode Shunt Clipper Waveform",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2023 Q42", "year": 2023,
        "question": "An input V_in = 10 sin(ωt) V passes through a series resistor R to the output terminal. A silicon diode (V_γ = 0.7 V, anode at output) is connected in series with a +3 V DC battery (positive terminal to diode cathode, negative to ground) in shunt to ground. The maximum positive output voltage is:",
        "options": ["(A) +3.7 V", "(B) +3.0 V", "(C) +2.3 V", "(D) +10.0 V"],
        "answer": "A",
        "why_core": "Find the exact threshold where the diode turns ON: anode voltage must exceed cathode voltage (+3 V) by V_γ (0.7 V)!",
        "steps": [
            "Cathode is held at +3.0 V by the DC battery.",
            "Diode conducts when V_out = V_anode ≥ V_cathode + V_γ = 3.0 + 0.7 = +3.7 V.",
            "For V_in > 3.7 V, diode clamps V_out flat at +3.7 V (excess drops across series R).",
            "For V_in < 3.7 V (including all negative half-cycle), diode is reverse-biased (OFF), so V_out = V_in."
        ],
        "eliminations": {"B": "Treats diode as ideal (ignores V_γ = 0.7 V).", "C": "Subtracts V_γ instead of adding (wrong polarity).", "D": "No clipping occurs."},
        "trap": "Always draw the node potentials: V_anode = V_cathode + 0.7 V for a forward-biased Si diode!",
        "shortcut": "V_clip = V_battery + V_γ = 3.0 + 0.7 = +3.7 V!"
    },
    {
        "id": "PH-EL-020", "module_id": "electronics", "subtopic": "Cascaded Inverting Op-Amps",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2020 Q30", "year": 2020,
        "question": "Two ideal inverting Op-Amp stages are cascaded. Stage 1 has R₁ = 2 kΩ, R_f1 = 10 kΩ. Stage 2 has R₂ = 5 kΩ, R_f2 = 15 kΩ. If V_in = +0.5 V, the final output V_out (in V) is ____. (Round to 1 decimal place)",
        "options": [], "answer": "7.5",
        "why_core": "Ideal Op-Amps have zero output impedance, so cascaded gains simply multiply with no loading effect! Two minus signs make a plus!",
        "steps": [
            "Stage 1 gain: A₁ = −R_f1 / R₁ = −10 / 2 = −5.",
            "Stage 2 gain: A₂ = −R_f2 / R₂ = −15 / 5 = −3.",
            "Overall gain: A_tot = A₁ × A₂ = (−5)(−3) = +15.",
            "Output voltage: V_out = (+15)(+0.5 V) = +7.5 V."
        ],
        "eliminations": {},
        "trap": "Leaving a minus sign on the final answer — two cascaded inverting stages yield a POSITIVE gain!",
        "shortcut": "(−5)(−3)(0.5) = +7.5 V!"
    },
    {
        "id": "PH-EL-021", "module_id": "electronics", "subtopic": "Voltage-Divider Bias BJT",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2020 Q59", "year": 2020,
        "question": "A BJT uses voltage-divider bias with V_CC = 12 V, R₁ = 30 kΩ (top), R₂ = 10 kΩ (bottom), R_E = 1.1 kΩ, R_C = 2 kΩ, V_BE = 0.7 V, and very large β (I_B ≈ 0). The collector voltage V_C with respect to ground (in V) is ____. (Round to 1 decimal place)",
        "options": [], "answer": "7.8",
        "why_core": "For very large β, use the stiff divider approximation: V_B = V_CC·R₂/(R₁+R₂), V_E = V_B − V_BE, I_C ≈ I_E = V_E/R_E, then V_C = V_CC − I_C R_C!",
        "steps": [
            "Base voltage: V_B = 12 × 10 / (30 + 10) = 12 × 0.25 = 3.0 V.",
            "Emitter voltage: V_E = V_B − V_BE = 3.0 − 0.7 = 2.3 V.",
            "Emitter/collector current: I_C ≈ I_E = 2.3 V / 1.1 kΩ = 2.0909 mA.",
            "Collector voltage: V_C = 12 − (2.0909)(2) = 12 − 4.1818 = 7.818 V ≈ 7.8 V."
        ],
        "eliminations": {},
        "trap": "Reporting V_CE = V_C − V_E = 5.5 V instead of V_C = 7.8 V! Read 'with respect to ground' carefully!",
        "shortcut": "V_B = 3 V → V_E = 2.3 V → I_C = 2.09 mA → V_C = 12 − 4.18 = 7.8 V!"
    },
    {
        "id": "PH-EL-022", "module_id": "electronics", "subtopic": "Semiconductor Fermi Level vs Temperature",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2023 Q29", "year": 2023,
        "question": "As temperature T is raised from 300 K toward the intrinsic regime (very high T), the Fermi level E_F of an n-type semiconductor:",
        "options": [
            "(A) Moves downward toward the mid-gap E_i",
            "(B) Moves upward into the conduction band",
            "(C) Remains strictly fixed at E_C − 0.05 eV",
            "(D) Moves downward into the valence band"
        ],
        "answer": "A",
        "why_core": "At low T, donor electrons push E_F just below E_C. As T rises, thermally generated intrinsic pairs swamp the dopants (n_i ≫ N_d), so the semiconductor behaves intrinsically and E_F drops to mid-gap E_i!",
        "steps": [
            "In extrinsic n-type regime: E_F = E_i + k_B T ln(n / n_i) ≈ E_i + k_B T ln(N_d / n_i).",
            "Since n_i(T) ∝ T^{3/2} e^{−E_g/(2k_B T)} explodes exponentially with T, the ratio N_d / n_i → 1.",
            "Hence ln(N_d / n_i) → 0, pushing E_F smoothly downward toward E_i (mid-gap)!"
        ],
        "eliminations": {"B": "Only happens in degenerate (heavily doped) n⁺ semiconductors at low T.", "C": "E_F strongly depends on T via n_i(T).", "D": "p-type has E_F below E_i, never n-type."},
        "trap": "Always draw the classic E_F vs T fan diagram: n-type falls to E_i, p-type rises to E_i!",
        "shortcut": "High T = intrinsic = E_F at mid-gap E_i!"
    },
    {
        "id": "PH-EL-023", "module_id": "electronics", "subtopic": "P-N Junction Built-in Potential & Depletion Width",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2022 Q23", "year": 2022,
        "question": "For an abrupt Si p-n junction at room temperature, which of the following statement(s) is/are TRUE?",
        "options": [
            "(A) The depletion width extends farther into the more lightly doped side",
            "(B) Reverse bias increases the depletion width as √(V_bi + V_R)",
            "(C) The peak electric field occurs right at the metallurgical junction x = 0",
            "(D) Built-in potential V_bi increases linearly with doping concentration N_d"
        ],
        "answer": "A,B,C",
        "why_core": "Charge neutrality requires N_a x_p = N_d x_n, so the lighter side takes more width. Gauss's law puts peak E at x = 0, and V_bi grows logarithmically with N_a N_d!",
        "steps": [
            "Charge neutrality: N_a x_p = N_d x_n ⇒ x_p / x_n = N_d / N_a (lighter doping = wider depletion!) ⇒ (A) TRUE.",
            "Width formula: W = √[(2ε/q)(1/N_a + 1/N_d)(V_bi + V_R)] ∝ √(V_bi + V_R) ⇒ (B) TRUE.",
            "Integrating ρ(x) (negative on p-side, positive on n-side) produces a triangular E(x) peaking at x = 0 ⇒ (C) TRUE.",
            "Built-in potential: V_bi = (k_B T / q) ln(N_a N_d / n_i²) — logarithmic, NOT linear! ⇒ (D) FALSE."
        ],
        "eliminations": {"D": "V_bi depends on ln(N_a N_d / n_i²), not linearly on N_d."},
        "trap": "Memorize the triangular E(x) profile and W ∝ √(V_bi + V_R)!",
        "shortcut": "Charge balance ⇒ wide on light side; V_bi = V_T ln(N_aN_d/n_i²)!",
        "svg_key": "pn_junction_e"
    },
    {
        "id": "PH-EL-024", "module_id": "electronics", "subtopic": "Intrinsic Conductivity ln(σ) vs 1/T",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "JAM 2027 Expected (High-Yield)", "year": 2027,
        "question": "A plot of ln(σ) versus 1/T (with T in Kelvin) for an intrinsic semiconductor is a straight line with slope m = −5800 K. Taking k_B = 8.62 × 10⁻⁵ eV/K, the optical band gap E_g (in eV) is ____. (Round to 2 decimal places)",
        "options": [], "answer": "1.00",
        "why_core": "Intrinsic conductivity scales as σ ∝ exp(−E_g / (2 k_B T))! Don't miss the factor of 2 in the denominator!",
        "steps": [
            "Take natural log: ln(σ) = const − [E_g / (2 k_B)] · (1/T).",
            "Slope m = −E_g / (2 k_B) ⇒ E_g = −2 k_B m.",
            "Substitute: E_g = 2 × (8.62 × 10⁻⁵ eV/K) × (5800 K) = 0.99992 eV ≈ 1.00 eV."
        ],
        "eliminations": {},
        "trap": "The #1 JAM trap in semiconductor physics: forgetting the factor of 2 and reporting E_g = 0.50 eV instead of 1.00 eV!",
        "shortcut": "E_g = 2 k_B |slope| = 2 × 8.62e-5 × 5800 = 1.00 eV!",
        "svg_key": "ln_sigma_inv_t"
    },
    {
        "id": "PH-EL-025", "module_id": "electronics", "subtopic": "Full-Wave Bridge Rectifier Ripple",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "JAM 2027 Expected (High-Yield)", "year": 2027,
        "question": "A full-wave bridge rectifier driven by a 50 Hz AC supply feeds a load R_L = 1 kΩ with a filter capacitor C = 500 μF. Assuming peak voltage V_p = 10 V, the approximate peak-to-peak ripple voltage V_r(pp) (in V) is ____. (Round to 2 decimal places)",
        "options": [], "answer": "0.20",
        "why_core": "For a full-wave rectifier, the capacitor recharges TWICE per AC cycle (f_ripple = 2f = 100 Hz)! So V_r(pp) ≈ V_p / (2 f R_L C).",
        "steps": [
            "Ripple frequency: f_r = 2f = 2 × 50 = 100 Hz.",
            "Time constant: R_L C = (10³ Ω)(500 × 10⁻⁶ F) = 0.5 s.",
            "Peak-to-peak ripple: V_r(pp) ≈ V_p / (f_r R_L C) = 10 / (100 × 0.5) = 10 / 50 = 0.20 V."
        ],
        "eliminations": {},
        "trap": "Using f = 50 Hz (half-wave formula) gives double the ripple (0.40 V)!",
        "shortcut": "Full-wave: V_r(pp) = V_p / (2 f R C) = 10 / 50 = 0.20 V!"
    },
    {
        "id": "PH-EL-026", "module_id": "electronics", "subtopic": "Non-Inverting Op-Amp & Virtual Short",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "JAM 2027 Expected (High-Yield)", "year": 2027,
        "question": "An ideal non-inverting Op-Amp has R₁ = 4 kΩ (to ground) and R_f = 12 kΩ (feedback). If the output is V_out = 8 V, the input voltage V_in (in V) is ____. (Round to 1 decimal place)",
        "options": [], "answer": "2.0",
        "why_core": "Non-inverting closed-loop gain is A_v = 1 + R_f/R₁ (never forget the '+1'!).",
        "steps": [
            "Gain: A_v = 1 + R_f / R₁ = 1 + 12 / 4 = 1 + 3 = 4.",
            "Input: V_in = V_out / A_v = 8 / 4 = 2.0 V."
        ],
        "eliminations": {},
        "trap": "Using inverting magnitude R_f/R₁ = 3 gives 2.67 V — non-inverting always adds +1!",
        "shortcut": "A_v = 1 + 12/4 = 4 ⇒ V_in = 8/4 = 2.0 V!"
    },
    {
        "id": "PH-EL-027", "module_id": "electronics", "subtopic": "BJT Current Gains α, β, γ",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "JAM 2027 Expected (High-Yield)", "year": 2027,
        "question": "A BJT has common-base current gain α = 0.98. Its common-emitter current gain β is ____. (Integer)",
        "options": [], "answer": "49",
        "why_core": "Remember β = α / (1 − α) and α = β / (1 + β)!",
        "steps": [
            "β = α / (1 − α) = 0.98 / (1 − 0.98) = 0.98 / 0.02 = 49."
        ],
        "eliminations": {},
        "trap": "Tiny errors in α near 1 cause huge errors in β — compute 1 − α exactly!",
        "shortcut": "0.98 / 0.02 = 49 (and γ = β + 1 = 50)!"
    },
    {
        "id": "PH-EL-028", "module_id": "electronics", "subtopic": "Mass-Action Law in Doped Semiconductor",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "JAM 2027 Expected (High-Yield)", "year": 2027,
        "question": "Silicon at 300 K has intrinsic carrier concentration n_i = 1.5 × 10¹⁰ cm⁻³. It is doped with N_d = 4.5 × 10¹⁶ cm⁻³ donor atoms (fully ionized). The equilibrium hole concentration p₀ is ____ × 10³ cm⁻³. (Integer)",
        "options": [], "answer": "5",
        "why_core": "Thermal equilibrium obeys the mass-action law n₀ p₀ = n_i²! With n₀ ≈ N_d, p₀ = n_i² / N_d.",
        "steps": [
            "n_i² = (1.5 × 10¹⁰)² = 2.25 × 10²⁰ cm⁻⁶.",
            "p₀ = n_i² / N_d = (2.25 × 10²⁰) / (4.5 × 10¹⁶) = 0.5 × 10⁴ = 5 × 10³ cm⁻³."
        ],
        "eliminations": {},
        "trap": "Check the requested power of 10: '× 10³ cm⁻³' gives 5 (not 0.5 or 5000!).",
        "shortcut": "2.25 / 4.5 × 10⁴ = 5 × 10³ cm⁻³!"
    },

    # ═══════════════════════════════════════════════════════════════════════
    # MODULE 8: SOLID STATE PHYSICS (+16 Q)
    # ═══════════════════════════════════════════════════════════════════════
    {
        "id": "PH-SSP-013", "module_id": "solid_state", "subtopic": "SC, BCC, FCC Planar Density & Interplanar Spacing",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2025 Q49", "year": 2025,
        "question": "For a simple cubic crystal with lattice constant a, the ratio of the interplanar spacing d₁₀₀ : d₁₁₀ : d₁₁₁ equals 1 : 0.707 : x. The value of x is ____. (Round to 3 decimal places)",
        "options": [], "answer": "0.577",
        "why_core": "For any cubic lattice, d_hkl = a / √(h² + k² + l²)! Therefore the ratio d₁₀₀ : d₁₁₀ : d₁₁₁ is simply 1 : 1/√2 : 1/√3!",
        "steps": [
            "d₁₀₀ = a / √1 = a.",
            "d₁₁₀ = a / √2 = 0.7071 a.",
            "d₁₁₁ = a / √3 = 0.57735 a ≈ 0.577 a ⇒ x = 0.577."
        ],
        "eliminations": {},
        "trap": "For BCC, the (100) reflection is extinct (use (200), giving d₂₀₀ = a/2); for FCC, (110) and (100) are extinct (first allowed is (111) and (200))!",
        "shortcut": "1/√3 = 0.577 (memorize 1/√2 = 0.707, 1/√3 = 0.577)!",
        "svg_key": "miller_planes"
    },
    {
        "id": "PH-SSP-014", "module_id": "solid_state", "subtopic": "2D Hexagonal Atomic Packing Fraction",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2025 Q50", "year": 2025,
        "question": "Identical hard discs of radius R are close-packed in a 2D hexagonal (triangular) lattice. The atomic packing fraction (area fraction covered by discs) is ____. (Round to 2 decimal places)",
        "options": [], "answer": "0.91",
        "why_core": "In a 2D hexagonal lattice, each primitive rhombus cell (side a = 2R, angle 60°) contains 1 disc (area πR²) inside cell area a² sin 60° = 2√3 R²!",
        "steps": [
            "Nearest-neighbor contact: a = 2R.",
            "Area of primitive unit cell (60° rhombus): A_cell = a² sin 60° = 4R² (√3/2) = 2√3 R².",
            "Number of discs per primitive cell: N = 1 (4 corners × weighted 60°/360° + 120°/360° = 2×(1/6) + 2×(1/3) = 1!).",
            "Packing fraction: APF = πR² / (2√3 R²) = π / (2√3) = 3.14159 / 3.46410 = 0.9069 ≈ 0.91."
        ],
        "eliminations": {},
        "trap": "Comparing with 2D square packing (π/4 = 0.785) — hexagonal is the densest possible 2D packing (0.907)!",
        "shortcut": "2D hex APF = π / (2√3) ≈ 0.907 (2D square = π/4 ≈ 0.785)!"
    },
    {
        "id": "PH-SSP-015", "module_id": "solid_state", "subtopic": "Perpendicular Cubic Lattice Planes",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2025 Q33", "year": 2025,
        "question": "In a cubic crystal, two planes (h₁k₁l₁) and (h₂k₂l₂) are perpendicular iff their normal dot product h₁h₂ + k₁k₂ + l₁l₂ = 0. Which of the following pair(s) of planes are perpendicular?",
        "options": [
            "(A) (111) and (11̄0)",
            "(B) (100) and (011)",
            "(C) (210) and (12̄1)",
            "(D) (110) and (111)"
        ],
        "answer": "A,B,C",
        "why_core": "In cubic crystals ONLY, the direction [hkl] is perpendicular to the plane (hkl), so cos θ = (h₁h₂+k₁k₂+l₁l₂)/√[(h₁²+k₁²+l₁²)(h₂²+k₂²+l₂²)]!",
        "steps": [
            "(A) 1(1) + 1(−1) + 1(0) = 0 ⇒ PERPENDICULAR ✓!",
            "(B) 1(0) + 0(1) + 0(1) = 0 ⇒ PERPENDICULAR ✓!",
            "(C) 2(1) + 1(−2) + 0(1) = 0 ⇒ PERPENDICULAR ✓!",
            "(D) 1(1) + 1(1) + 0(1) = 2 ≠ 0 (θ = 35.26°) ⇒ NOT perpendicular ✗."
        ],
        "eliminations": {"D": "Dot product = 2 ≠ 0."},
        "trap": "Bar notation 1̄ means −1! Check every dot product term by term.",
        "shortcut": "h₁h₂ + k₁k₂ + l₁l₂ = 0 kills (D) in 2 seconds!"
    },
    {
        "id": "PH-SSP-016", "module_id": "solid_state", "subtopic": "Monoclinic to Tetragonal Volume Change",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2021 Q47", "year": 2021,
        "question": "A monoclinic crystal has a = b = c and β = 120° (α = γ = 90°). It undergoes a phase transition to a tetragonal crystal with the SAME edge lengths a, b, c (α = β = γ = 90°). The fractional volume increase (V_tet − V_mono) / V_mono is ____. (Round to 2 decimal places)",
        "options": [], "answer": "0.15",
        "why_core": "For a monoclinic cell (α = γ = 90°, β ≠ 90°), V_mono = abc sin β! For tetragonal, V_tet = abc.",
        "steps": [
            "V_mono = abc sin 120° = abc (√3 / 2) = 0.8660 abc.",
            "V_tet = abc.",
            "Fractional increase: (V_tet − V_mono) / V_mono = (1 − √3/2) / (√3/2) = 2/√3 − 1 = 1.1547 − 1 = 0.1547 ≈ 0.15."
        ],
        "eliminations": {},
        "trap": "Dividing by V_tet gives 1 − 0.866 = 0.134 instead of dividing by V_mono (0.155)!",
        "shortcut": "(1 / sin 120°) − 1 = 2/√3 − 1 = 0.155!"
    },
    {
        "id": "PH-SSP-017", "module_id": "solid_state", "subtopic": "Low-T Specific Heat (Electrons + Phonons)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2023 Q6", "year": 2023,
        "question": "At very low temperatures (T ≪ Θ_D), the total molar specific heat C_V of a simple metal varies as C_V = γT + βT³. Plotting C_V / T versus T² produces a straight line whose:",
        "options": [
            "(A) Slope is β (phonon contribution) and y-intercept is γ (electronic contribution)",
            "(B) Slope is γ and y-intercept is β",
            "(C) Slope is 3β and y-intercept is 0",
            "(D) Curve is parabolic with zero intercept"
        ],
        "answer": "A",
        "why_core": "Divide C_V = γT + βT³ by T to linearize: C_V/T = γ + β(T²)! Comparing to y = c + mx puts γ on the intercept and β on the slope.",
        "steps": [
            "Start with Debye + Sommerfeld low-T law: C_V = γT + βT³.",
            "Divide both sides by T: C_V / T = γ + β T².",
            "Plot y = C_V / T vs x = T²: slope = β (lattice/phonon Debye term), intercept = γ (free-electron Sommerfeld term)."
        ],
        "eliminations": {"B": "Swapped slope and intercept.", "C": "Didn't divide by T before interpreting.", "D": "γ > 0 for all metals!"},
        "trap": "For an INSULATOR (no free electrons), γ = 0 so the line passes through the origin!",
        "shortcut": "C_V/T = γ + βT² ⇒ y = c + mx!"
    },
    {
        "id": "PH-SSP-018", "module_id": "solid_state", "subtopic": "BCC Lattice Constant from Density",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2020 Q28", "year": 2020,
        "question": "Sodium crystallizes in a BCC lattice (Z = 2 atoms/cell) with atomic mass M = 23 g/mol and density ρ = 0.97 g/cm³. Using N_A = 6.022 × 10²³ mol⁻¹, the lattice constant a (in Å) is ____. (Round to 2 decimal places)",
        "options": [], "answer": "4.29",
        "why_core": "Master crystal density formula: ρ = (Z M) / (N_A a³)! Solve for a = (ZM / ρN_A)^{1/3}.",
        "steps": [
            "a³ = (Z M) / (ρ N_A) = (2 × 23) / (0.97 × 6.022 × 10²³) = 46 / (5.84134 × 10²³) = 7.8749 × 10⁻²³ cm³.",
            "Convert to Å³ (1 cm = 10⁸ Å ⇒ 1 cm³ = 10²⁴ Å³): a³ = 78.749 Å³.",
            "Cube root: a = (78.749)^{1/3} = 4.286 Å ≈ 4.29 Å."
        ],
        "eliminations": {},
        "trap": "Using Z = 4 (FCC) instead of Z = 2 (BCC) multiplies a by 2^{1/3} = 1.26 → 5.40 Å!",
        "shortcut": "Remember Z: SC=1, BCC=2, FCC=4, Diamond=8!"
    },
    {
        "id": "PH-SSP-019", "module_id": "solid_state", "subtopic": "Miller Indices from Intercepts",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2020 Q6", "year": 2020,
        "question": "A crystal plane intercepts the crystallographic axes at (a/2, b, ∞). Its Miller indices (hkl) are:",
        "options": ["(A) (210)", "(B) (120)", "(C) (201)", "(D) (½ 1 0)"],
        "answer": "A",
        "why_core": "Step 1: Divide intercepts by (a, b, c) → (1/2, 1, ∞). Step 2: Take reciprocals → (2, 1, 0). Step 3: Clear fractions → (210)!",
        "steps": [
            "Fractional intercepts: (1/2, 1, ∞).",
            "Reciprocals: (2, 1, 0).",
            "Already smallest integers ⇒ Miller indices = (210)."
        ],
        "eliminations": {"B": "Inverted order (120) corresponds to intercepts (a, b/2, ∞).", "C": "Zero goes in l (parallel to z-axis), not k.", "D": "Miller indices are reciprocals, not intercepts!"},
        "trap": "Parallel to z-axis means intercept = ∞ → reciprocal = 0 in the 3rd slot!",
        "shortcut": "Reciprocals of (½, 1, ∞) = (210)!"
    },
    {
        "id": "PH-SSP-020", "module_id": "solid_state", "subtopic": "Bragg Diffraction on FCC Lattice",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2020 Q48", "year": 2020,
        "question": "X-rays of wavelength λ = 1.54 Å diffract from an FCC metal with lattice constant a = 4.00 Å. What is the FIRST-ORDER Bragg angle θ (in degrees) for the (111) plane? (Round to 1 decimal place)",
        "options": [], "answer": "19.5",
        "why_core": "First compute d₁₁₁ = a/√3, then apply Bragg's law 2 d₁₁₁ sin θ = λ!",
        "steps": [
            "Interplanar spacing: d₁₁₁ = 4.00 / √3 = 2.3094 Å.",
            "Bragg's law (n = 1): sin θ = λ / (2 d₁₁₁) = 1.54 / (2 × 2.3094) = 1.54 / 4.6188 = 0.3334.",
            "θ = arcsin(0.3334) = 19.47° ≈ 19.5°."
        ],
        "eliminations": {},
        "trap": "Reporting 2θ = 39.0° instead of the Bragg angle θ = 19.5°!",
        "shortcut": "sin θ = λ√3 / (2a) = 1.54(1.732)/8 = 0.333 ⇒ θ = 19.5°!"
    },
    {
        "id": "PH-SSP-021", "module_id": "solid_state", "subtopic": "BCC First Allowed Diffraction Ratio",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2021 Q9", "year": 2021,
        "question": "In powder X-ray diffraction of a BCC crystal, the sequence of allowed values of (h² + k² + l²) starts with:",
        "options": [
            "(A) 2, 4, 6, 8, 10, 12",
            "(B) 1, 2, 3, 4, 5, 6",
            "(C) 3, 4, 8, 11, 12, 16",
            "(D) 3, 8, 11, 16, 19, 24"
        ],
        "answer": "A",
        "why_core": "Selection rules from the structure factor S_hkl: SC = all integers; BCC = h+k+l EVEN (so h²+k²+l² = even); FCC = all even OR all odd; Diamond = FCC + h+k+l ≠ 4n+2!",
        "steps": [
            "BCC condition: h + k + l must be EVEN.",
            "Check lowest sums: (110)→2, (200)→4, (211)→6, (220)→8, (310)→10, (222)→12.",
            "Note sin²θ ∝ (h²+k²+l²), so consecutive ratios are 1 : 2 : 3 : 4 : 5 : 6!"
        ],
        "eliminations": {"B": "Simple cubic (SC) — includes forbidden (100)→1.", "C": "FCC (all odd or all even).", "D": "Diamond cubic (drops 4, 12, ...)."},
        "trap": "Notice BCC is missing 14 only much later (7 is impossible as sum of 3 squares, 14 = 9+4+1 IS allowed!).",
        "shortcut": "SC: 1,2,3,4 | BCC: 2,4,6,8 | FCC: 3,4,8,11 | Diamond: 3,8,11,16!"
    },
    {
        "id": "PH-SSP-022", "module_id": "solid_state", "subtopic": "Reciprocal Lattice of BCC & FCC",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "JAM 2027 Expected (High-Yield)", "year": 2027,
        "question": "If a crystal has real-space primitive cell volume V_p, its reciprocal lattice primitive cell volume (including the 2π physics convention) is:",
        "options": [
            "(A) (2π)³ / V_p",
            "(B) (2π)² / V_p",
            "(C) 1 / V_p",
            "(D) (2π)³ V_p"
        ],
        "answer": "A",
        "why_core": "Reciprocal vectors are b₁ = 2π(a₂×a₃)/V_p etc., so b₁·(b₂×b₃) = (2π)³ / V_p! And remember the dual pairs: BCC ↔ FCC, SC ↔ SC!",
        "steps": [
            "By vector triple-product identity, b₁·(b₂×b₃) = (2π)³ / [a₁·(a₂×a₃)] = (2π)³ / V_p.",
            "Also recall: reciprocal of FCC (a) is BCC (4π/a), and reciprocal of BCC (a) is FCC (4π/a)."
        ],
        "eliminations": {"B": "Only 2D reciprocal area has (2π)².", "C": "Crystallography convention without 2π (physics uses 2π!).", "D": "Wrong dimensions [L³] instead of [L⁻³]."},
        "trap": "Check dimensions: [b] = L⁻¹ ⇒ [V_rec] = L⁻³ ⇒ must divide by V_p!",
        "shortcut": "V_rec = (2π)³ / V_p, and BCC* = FCC, FCC* = BCC!"
    },
    {
        "id": "PH-SSP-023", "module_id": "solid_state", "subtopic": "Nearest-Neighbor Distance & APF",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "JAM 2027 Expected (High-Yield)", "year": 2027,
        "question": "Aluminum is FCC with lattice constant a = 4.05 Å. Its atomic radius R (in Å) is ____. (Round to 2 decimal places)",
        "options": [], "answer": "1.43",
        "why_core": "In FCC, atoms touch along the face diagonal: 4R = √2 a ⇒ R = a / (2√2) = a√2 / 4.",
        "steps": [
            "Face diagonal length = √2 a = 1.4142 × 4.05 = 5.7276 Å.",
            "4R = 5.7276 Å ⇒ R = 5.7276 / 4 = 1.4319 Å ≈ 1.43 Å."
        ],
        "eliminations": {},
        "trap": "Using the BCC formula R = a√3/4 (= 1.75 Å) instead of FCC R = a√2/4 (= 1.43 Å)!",
        "shortcut": "SC: a/2 | BCC: a√3/4 | FCC: a√2/4!"
    },
    {
        "id": "PH-SSP-024", "module_id": "solid_state", "subtopic": "Hall Coefficient & Carrier Sign",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "JAM 2027 Expected (High-Yield)", "year": 2027,
        "question": "A p-type semiconductor slab of thickness t = 1 mm carries current I = 10 mA in a transverse magnetic field B = 0.5 T. The measured Hall voltage is V_H = +2.5 mV. The hole concentration p is ____ × 10²¹ m⁻³. (Take e = 1.6 × 10⁻¹⁹ C; round to 1 decimal place)",
        "options": [], "answer": "12.5",
        "why_core": "Hall voltage V_H = (I B) / (n e t)! Notice the width w cancels completely — only thickness t (parallel to B) survives!",
        "steps": [
            "Solve for carrier density: p = (I B) / (e t V_H).",
            "Substitute SI units: I = 0.01 A, B = 0.5 T, e = 1.6×10⁻¹⁹ C, t = 10⁻³ m, V_H = 2.5×10⁻³ V.",
            "p = (0.01 × 0.5) / (1.6×10⁻¹⁹ × 10⁻³ × 2.5×10⁻³) = 5×10⁻³ / (4×10⁻²⁵) = 1.25 × 10²² m⁻³ = 12.5 × 10²¹ m⁻³."
        ],
        "eliminations": {},
        "trap": "Convert mm → m and mV → V! One missed factor of 10⁻³ ruins the answer by 1000×.",
        "shortcut": "p = IB / (etV_H) = 12.5 × 10²¹ m⁻³!"
    },
    {
        "id": "PH-SSP-025", "module_id": "solid_state", "subtopic": "Fermi Energy vs Electron Density",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "JAM 2027 Expected (High-Yield)", "year": 2027,
        "question": "A 3D free-electron gas has Fermi energy E_F = 4.0 eV. If the electron number density n is increased by a factor of 8, the new Fermi energy (in eV) is ____. (Integer)",
        "options": [], "answer": "16",
        "why_core": "In 3D, E_F = (ℏ²/2m)(3π²n)^{2/3} ∝ n^{2/3}! Multiply n by 8 → E_F multiplies by 8^{2/3} = 4!",
        "steps": [
            "E_F' / E_F = (n' / n)^{2/3} = 8^{2/3} = (8^{1/3})² = 2² = 4.",
            "E_F' = 4 × 4.0 eV = 16 eV."
        ],
        "eliminations": {},
        "trap": "Check dimensionality! 3D: E_F ∝ n^{2/3} | 2D: E_F ∝ n¹ | 1D: E_F ∝ n²!",
        "shortcut": "8^{2/3} = 4 ⇒ 4 × 4 = 16 eV!"
    },
    {
        "id": "PH-SSP-026", "module_id": "solid_state", "subtopic": "Moseley's Law (K_α X-ray Line)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "JAM 2027 Expected (High-Yield)", "year": 2027,
        "question": "The K_α X-ray wavelength of copper (Z = 29) is 1.54 Å. Using Moseley's law √(1/λ) ∝ (Z − 1), the K_α wavelength of molybdenum (Z = 42) is ____ Å. (Round to 2 decimal places)",
        "options": [], "answer": "0.72",
        "why_core": "For K_α lines, the screening constant is σ = 1, so λ ∝ 1 / (Z − 1)²!",
        "steps": [
            "Ratio: λ_Mo / λ_Cu = [(Z_Cu − 1) / (Z_Mo − 1)]² = (28 / 41)².",
            "Compute: (28 / 41)² = 784 / 1681 = 0.46639.",
            "λ_Mo = 1.54 × 0.46639 = 0.7182 Å ≈ 0.72 Å (actual experimental Mo K_α = 0.71 Å!)."
        ],
        "eliminations": {},
        "trap": "Forgetting the screening constant σ = 1 (using 29/42 instead of 28/41)!",
        "shortcut": "λ_Mo = 1.54 × (28/41)² = 0.72 Å!"
    },
    {
        "id": "PH-SSP-027", "module_id": "solid_state", "subtopic": "Superconductor Critical Field",
        "tier": "T2", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "JAM 2027 Expected (High-Yield)", "year": 2027,
        "question": "A Type-I superconductor has critical temperature T_c = 7.2 K and zero-temperature critical field B_c(0) = 0.080 T. Using the parabolic law B_c(T) = B_c(0)[1 − (T/T_c)²], the critical field at T = 3.6 K (in T) is ____. (Round to 2 decimal places)",
        "options": [], "answer": "0.06",
        "why_core": "At half the critical temperature (T/T_c = 1/2), 1 − (1/2)² = 3/4 = 0.75!",
        "steps": [
            "T / T_c = 3.6 / 7.2 = 0.5.",
            "B_c(3.6 K) = 0.080 × [1 − (0.5)²] = 0.080 × 0.75 = 0.060 T."
        ],
        "eliminations": {},
        "trap": "Forgetting to square (T/T_c) gives 0.04 T instead of 0.06 T!",
        "shortcut": "At T = T_c/2, B_c = (3/4) B_c(0) = 0.06 T!"
    },
    {
        "id": "PH-SSP-028", "module_id": "solid_state", "subtopic": "Coordination Number & Effective Atoms",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "JAM 2027 Expected (High-Yield)", "year": 2027,
        "question": "Which of the following crystal structure statements is/are TRUE?",
        "options": [
            "(A) Both FCC and HCP have coordination number 12 and packing fraction 0.74",
            "(B) Diamond cubic has 8 atoms per conventional unit cell and coordination number 4",
            "(C) BCC has coordination number 8 and packing fraction 0.68",
            "(D) Simple cubic (SC) has packing fraction π/3 ≈ 1.05"
        ],
        "answer": "A,B,C",
        "why_core": "Memorize the master Solid State summary table: SC (Z=1, CN=6, APF=0.52), BCC (Z=2, CN=8, APF=0.68), FCC/HCP (Z=4/6, CN=12, APF=0.74), Diamond (Z=8, CN=4, APF=0.34)!",
        "steps": [
            "(A) FCC and HCP are both close-packed: CN = 12, APF = π/(3√2) = 0.7405 ⇒ TRUE!",
            "(B) Diamond = FCC (4) + 4 interior tetrahedral sites = 8 atoms/cell, tetrahedral CN = 4, APF = √3π/16 = 0.34 ⇒ TRUE!",
            "(C) BCC: CN = 8, APF = √3π/8 = 0.6802 ⇒ TRUE!",
            "(D) Packing fraction can NEVER exceed 1! SC has APF = π/6 = 0.5236 ⇒ FALSE."
        ],
        "eliminations": {"D": "Impossible (>1); SC APF = π/6 ≈ 0.52."},
        "trap": "Always reject any APF > 1 (and note Diamond is famously loose at 0.34)!",
        "shortcut": "SC 0.52 | BCC 0.68 | FCC/HCP 0.74 | Diamond 0.34!"
    },
]
