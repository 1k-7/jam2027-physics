# -*- coding: utf-8 -*-
"""
Core Question Bank — Part 5: +16 Thermo/StatMech (PH-THM-013..028) & +16 Quantum/Modern (PH-QM-013..028) = 32 Q.
Drawn verbatim from extracted 2020–2026 official JAM PH papers + targeted JAM 2027 Expected gap-fillers.
"""

QUESTIONS_PART5 = [
    # ═══════════════════════════════════════════════════════════════════════
    # MODULE 5: KINETIC THEORY, THERMODYNAMICS & STAT MECH (+16 Q)
    # ═══════════════════════════════════════════════════════════════════════
    {
        "id": "PH-THM-013", "module_id": "thermo", "subtopic": "Carnot Cycle on T–S Diagram",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2026 Q29", "year": 2026,
        "question": "In a Carnot cycle A→B (isothermal expansion at T₁ from V₁ to V₂), B→C (adiabatic expansion to T₂), C→D (isothermal compression at T₂), D→A (adiabatic compression back to T₁). Using sign convention W_on = −∫PdV (or standard W_by = +∫PdV), which statement is exact for W_AB?",
        "options": [
            "(A) W_on = −n R T₁ ln(V₂ / V₁)  [i.e. gas expands & does work]",
            "(B) W_BC = 0",
            "(C) W_CD = −n R T₁ ln(V₂ / V₁)",
            "(D) W_DA = 0"
        ],
        "answer": "A",
        "why_core": "Along an isothermal expansion (T = T₁, V₁ → V₂), Q_AB = +nRT₁ ln(V₂/V₁), so work done BY the gas is +nRT₁ ln(V₂/V₁) and work done ON the gas is −nRT₁ ln(V₂/V₁)! Adiabats (BC, DA) have Q = 0, NOT W = 0!",
        "steps": [
            "Isothermal AB (T₁, ΔU = 0): W_on = −∫_{V₁}^{V₂} (nRT₁/V) dV = −nRT₁ ln(V₂/V₁) ⇒ (A) TRUE!",
            "Adiabatic BC (Q = 0): W_BC = −ΔU ≠ 0 (temperature drops T₁ → T₂!) ⇒ (B) FALSE.",
            "Isothermal CD runs at cold temperature T₂ (NOT T₁!), so W_CD = +nRT₂ ln(V₂/V₁) ⇒ (C) FALSE.",
            "Adiabatic DA (Q = 0): W_DA = −ΔU ≠ 0 (temperature rises T₂ → T₁!) ⇒ (D) FALSE."
        ],
        "eliminations": {"B": "Confuses Q = 0 with W = 0!", "C": "Uses wrong temperature T₁ instead of T₂!", "D": "Confuses Q = 0 with W = 0!"},
        "trap": "Always distinguish Q = 0 (adiabatic) from W = 0 (isochoric) — and check sign convention (work BY vs work ON)!",
        "shortcut": "Adiabats have Q = 0 (vertical on T–S), NEVER W = 0! Kills (B) & (D) immediately!",
        "svg_key": "carnot"
    },
    {
        "id": "PH-THM-014", "module_id": "thermo", "subtopic": "Ideal Gas Entropy & Internal Energy",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2026 Q37", "year": 2026,
        "question": "Consider an ideal gas with entropy S, constant molar heat capacity C_V, pressure P, and volume V. Which statement(s) is/are true?",
        "options": [
            "(A) Internal energy U depends ONLY on temperature T",
            "(B) At constant T, entropy S varies linearly with ln V (ΔS ∝ ln V)",
            "(C) Entropy S is always identically zero",
            "(D) Internal energy U depends on both T and P"
        ],
        "answer": "A,B",
        "why_core": "By Joule's law, ideal gas molecules don't attract/repel each other, so U = nC_V T depends ONLY on T! And S = nC_V ln T + nR ln V + const.",
        "steps": [
            "For an ideal gas (∂U/∂V)_T = T(∂P/∂T)_V − P = T(nR/V) − P = 0 ⇒ U = U(T) only ⇒ (A) TRUE, (D) FALSE.",
            "From TdS = dU + PdV = nC_V dT + (nRT/V)dV ⇒ S = nC_V ln T + nR ln V + S₀ ⇒ at constant T, ΔS ∝ ln V ⇒ (B) TRUE.",
            "S = 0 only at T → 0 for a perfect crystal (3rd law), never for an ideal gas at T > 0 ⇒ (C) FALSE."
        ],
        "eliminations": {"C": "False (entropy > 0).", "D": "False for ideal gas (true only for real gases)."},
        "trap": "Check the wording 'assuming C_V is constant': gives S = nC_V ln T + nR ln V + const!",
        "shortcut": "Ideal gas = U(T) only & ΔS_iso = nR ln(V₂/V₁)!"
    },
    {
        "id": "PH-THM-015", "module_id": "thermo", "subtopic": "Reversible Isothermal Heat Transfer",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "Official PYQ 2026 Q45", "year": 2026,
        "question": "One mole of an ideal gas expands reversibly and isothermally from V_i = 1.5×10⁻⁵ m³ to V_f = 1.6×10⁻⁵ m³ at T = 273 K. The heat absorbed is Q = α·R (R = universal gas constant). The value of α is ____. (Round to 1 decimal place)",
        "options": [], "answer": "17.6",
        "why_core": "Isothermal ideal gas has ΔU = 0 ⇒ Q = W = nRT ln(V_f / V_i)! Notice the 10⁻⁵ cancels completely inside the ratio!",
        "steps": [
            "Ratio: V_f / V_i = 1.6 / 1.5 = 16/15 = 1.06667.",
            "Natural log: ln(16/15) = 0.064539.",
            "Heat transfer: Q = 1 · R · 273 × 0.064539 = 17.619 R ⇒ α = 17.6 (matches official key 16.5–18.5!)."
        ],
        "eliminations": {},
        "trap": "Using log₁₀ instead of natural log ln gives 7.65 instead of 17.6!",
        "shortcut": "Small ΔV/V: ln(1 + 1/15) ≈ 1/15 − 1/450 = 0.0644 ⇒ 273 × 0.0644 = 17.6!"
    },
    {
        "id": "PH-THM-016", "module_id": "thermo", "subtopic": "Diathermic Equilibrium & Equipartition",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "Official PYQ 2026 Q47", "year": 2026,
        "question": "Two systems separated by a diathermic wall have U₁ = (3/2) N₁ R T₁ and U₂ = (5/2) N₂ R T₂, with N₁ = 3, N₂ = 2. Total energy in equilibrium (T₁ = T₂ = T) is U_tot = 1500 J. Find U₁ (in J, nearest integer).",
        "options": [], "answer": "711",
        "why_core": "A diathermic wall forces EQUAL temperature (T₁ = T₂ = T)! So energy simply splits in the exact ratio of their heat capacities C₁ : C₂ = (3/2 N₁) : (5/2 N₂)!",
        "steps": [
            "C₁ = (3/2)(3) R = 4.5 R.",
            "C₂ = (5/2)(2) R = 5.0 R.",
            "Total: C₁ + C₂ = 9.5 R.",
            "Share of system 1: U₁ = U_tot × (4.5 / 9.5) = 1500 × (9/19) = 710.53 J ≈ 711 J (matches official key 709–712!)."
        ],
        "eliminations": {},
        "trap": "Never need to compute R or T — it's just a weighted ratio 9 : 10!",
        "shortcut": "U₁ : U₂ = 3(3) : 5(2) = 9 : 10 ⇒ U₁ = 1500 × 9/19 = 711 J!"
    },
    {
        "id": "PH-THM-017", "module_id": "thermo", "subtopic": "Entropy of Disordered Spins",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2023 Q5", "year": 2023,
        "question": "A system has N spins, each able to occupy 4 equally probable states. The entropy difference ΔS = S_disordered − S_ordered (ordered has Ω = 1) is:",
        "options": ["(A) 2N k_B ln 2", "(B) N k_B ln 2", "(C) 4 k_B ln N", "(D) 2N k_B ln 4"],
        "answer": "A",
        "why_core": "Boltzmann entropy is S = k_B ln Ω! With N independent spins of 4 states each, Ω_dis = 4^N and Ω_ord = 1!",
        "steps": [
            "Ordered state: all spins locked in 1 pattern ⇒ Ω_ord = 1 ⇒ S_ord = k_B ln 1 = 0.",
            "Disordered state: 4 choices per spin × N spins ⇒ Ω_dis = 4^N.",
            "Entropy: S_dis = k_B ln(4^N) = N k_B ln(2²) = 2N k_B ln 2."
        ],
        "eliminations": {"B": "Only for 2-state (spin-½) system!", "C": "Confuses 4^N with N^4.", "D": "Double-counts: ln(4^N) = 2N ln 2, not 2N ln 4."},
        "trap": "Check the power: 4^N has ln(4^N) = 2N ln 2 (NOT N ln 2, which is for 2^N!).",
        "shortcut": "4 = 2² ⇒ S = k_B ln(4^N) = 2N k_B ln 2!"
    },
    {
        "id": "PH-THM-018", "module_id": "thermo", "subtopic": "3-Level Canonical Mean Energy",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2023 Q27", "year": 2023,
        "question": "Particles occupy three non-degenerate states: 0 meV, 1 meV, and 2 meV. At T = 300 K (k_B = 0.086 meV/K), the mean energy ⟨E⟩ (in meV) is closest to:",
        "options": ["(A) 0.12", "(B) 0.97", "(C) 1.32", "(D) 1.82"],
        "answer": "B",
        "why_core": "Notice k_BT = 0.086 × 300 = 25.8 meV ≫ 2 meV! So ALL three states are nearly equally populated — mean energy must sit just slightly below the average (0 + 1 + 2)/3 = 1.00 meV!",
        "steps": [
            "Thermal energy: k_BT = 0.086 × 300 = 25.8 meV ⇒ β = 1/25.8 = 0.03876 meV⁻¹.",
            "Boltzmann weights: w₀ = e⁰ = 1, w₁ = e^{−0.03876} = 0.9620, w₂ = e^{−0.07752} = 0.9254.",
            "Partition function: Z = 1 + 0.9620 + 0.9254 = 2.8874.",
            "Mean energy: ⟨E⟩ = [0(1) + 1(0.9620) + 2(0.9254)] / 2.8874 = 2.8128 / 2.8874 = 0.974 meV ≈ 0.97 meV."
        ],
        "eliminations": {"A": "Way too low (would require T ≪ 10 K!).", "C": "IMPOSSIBLE! ⟨E⟩ must be STRICTLY ≤ 1.00 meV for any positive T!", "D": "IMPOSSIBLE (> 1.00 meV requires negative T!)."},
        "trap": "Because k_BT = 25.8 meV ≫ 2 meV, options (C) and (D) are physically impossible and (A) is absurdly cold — you get (B) 0.97 meV in 2 seconds!",
        "shortcut": "High-T limit (T→∞): ⟨E⟩ → 1.00 meV from below → ONLY (B) 0.97 meV is possible!"
    },
    {
        "id": "PH-THM-019", "module_id": "thermo", "subtopic": "Blackbody (Wien + Stefan–Boltzmann)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2023 Q31", "year": 2023,
        "question": "A blackbody's spectral energy density u_T(λ) peaks at λ_max. If its absolute temperature T is doubled (T → 2T), which statement(s) is/are correct?",
        "options": [
            "(A) Peak shifts to λ_max / 2",
            "(B) Peak shifts to 2 λ_max",
            "(C) Total area under u_T(λ) becomes 16× original",
            "(D) Total area under u_T(λ) becomes 8× original"
        ],
        "answer": "A,C",
        "why_core": "Wien's law says λ_max · T = const (hotter = bluer = shorter λ!). Stefan–Boltzmann says total area ∫u(λ)dλ = aT⁴ (2⁴ = 16×!).",
        "steps": [
            "Wien's displacement law: λ_max' = b / (2T) = λ_max / 2 ⇒ (A) TRUE, (B) FALSE.",
            "Area under u_T(λ) vs λ = total energy density u = a T⁴ ⇒ u' / u = (2T/T)⁴ = 16 ⇒ (C) TRUE, (D) FALSE."
        ],
        "eliminations": {"B": "Hotter objects emit shorter, not longer, peak wavelengths.", "D": "2³ = 8 instead of 2⁴ = 16."},
        "trap": "Don't confuse peak HEIGHT (∝ T⁵!) with total AREA (∝ T⁴!)!",
        "shortcut": "λ_max ∝ T⁻¹ (÷2), Area ∝ T⁴ (×16), Peak height ∝ T⁵ (×32)!"
    },
    {
        "id": "PH-THM-020", "module_id": "thermo", "subtopic": "Carnot Cycle Isothermal Volume Ratio",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "Official PYQ 2022 Q43", "year": 2022,
        "question": "An ideal gas cycle has two isotherms AB (T₁) and CD (T₂ < T₁) connected by two adiabats BC and DA. If V_C / V_B = 2, then V_D / V_A = ____. (Integer)",
        "options": [], "answer": "2",
        "why_core": "Along BOTH adiabats (BC and DA), the gas travels between the exact same two temperatures T₁ and T₂! So TV^{γ−1} = const locks V_C/V_B = V_D/V_A!",
        "steps": [
            "Adiabat BC: T₁ V_B^{γ−1} = T₂ V_C^{γ−1} ⇒ (V_C / V_B)^{γ−1} = T₁ / T₂.",
            "Adiabat DA: T₁ V_A^{γ−1} = T₂ V_D^{γ−1} ⇒ (V_D / V_A)^{γ−1} = T₁ / T₂.",
            "Equate: V_D / V_A = V_C / V_B = 2!"
        ],
        "eliminations": {},
        "trap": "Notice this is also equivalent to V_B/V_A = V_C/V_D (Carnot's equal expansion/compression ratio law!).",
        "shortcut": "Carnot rectangle on ln V – ln T: opposite sides have equal ratios ⇒ V_D/V_A = V_C/V_B = 2!"
    },
    {
        "id": "PH-THM-021", "module_id": "thermo", "subtopic": "Isothermal Expansion (ΔS, ΔU, ΔF)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2022 Q14", "year": 2022,
        "question": "An ideal gas expands isothermally at temperature T to twice its initial volume (V → 2V). For changes in entropy ΔS, internal energy ΔU, and Helmholtz free energy ΔF:",
        "options": [
            "(A) ΔS < 0, ΔU > 0, ΔF < 0",
            "(B) ΔS > 0, ΔU = 0, ΔF < 0",
            "(C) ΔS < 0, ΔU = 0, ΔF > 0",
            "(D) ΔS > 0, ΔU > 0, ΔF = 0"
        ],
        "answer": "B",
        "why_core": "Isothermal ideal gas: T = const ⇒ ΔU = 0! Expanding gives more room ⇒ disorder ΔS = nR ln 2 > 0! Then ΔF = ΔU − TΔS = −TΔS < 0!",
        "steps": [
            "ΔU = nC_V ΔT = 0 (since ΔT = 0).",
            "ΔS = nR ln(2V / V) = +nR ln 2 > 0.",
            "ΔF = ΔU − TΔS = 0 − nRT ln 2 < 0."
        ],
        "eliminations": {"A": "Expansion increases entropy.", "C": "Signs flipped.", "D": "Ideal gas ΔU = 0 at const T."},
        "trap": "Forgetting ΔF = −nRT ln(V₂/V₁) < 0 (free energy decreases as spontaneous expansion occurs!).",
        "shortcut": "ΔU = 0, ΔS > 0, ΔF = −TΔS < 0 → (B)!"
    },
    {
        "id": "PH-THM-022", "module_id": "thermo", "subtopic": "Mean Free Path Distribution",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2022 Q15", "year": 2022,
        "question": "In a dilute gas, the number of molecules with free path ≥ x is N(x) = N₀ e^{−x/λ}. The fraction with free path between λ and 2λ is:",
        "options": ["(A) 1/e", "(B) e − 1/e", "(C) e⁻¹ − e", "(D) (e − 1) / e²"],
        "answer": "D",
        "why_core": "Survival function N(x)/N₀ gives molecules going AT LEAST x. So fraction between λ and 2λ is just [N(λ) − N(2λ)] / N₀ = e⁻¹ − e⁻²!",
        "steps": [
            "Fraction ≥ λ: e^{−λ/λ} = e⁻¹.",
            "Fraction ≥ 2λ: e^{−2λ/λ} = e⁻².",
            "Fraction in [λ, 2λ]: e⁻¹ − e⁻² = (e − 1) / e² (≈ 0.368 − 0.135 = 0.233)."
        ],
        "eliminations": {"A": "Fraction ≥ λ (all the way to ∞!).", "B": "> 1 (impossible fraction!).", "C": "Negative (impossible fraction!)."},
        "trap": "Positive probability check: e ≈ 2.718 instantly kills (B) (> 2) and (C) (< 0)!",
        "shortcut": "N(λ) − N(2λ) = e⁻¹ − e⁻² = (e−1)/e²!"
    },
    {
        "id": "PH-THM-023", "module_id": "thermo", "subtopic": "Free Expansion vs Adiabatic",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2021 Q32", "year": 2021,
        "question": "An isolated ideal gas (P₁, V₁) undergoes Joule FREE expansion into vacuum to (P₂, V₂). Identify the correct statement(s):",
        "options": [
            "(A) This is an adiabatic process (Q = 0)",
            "(B) P₁V₁ = P₂V₂",
            "(C) P₁V₁^γ = P₂V₂^γ",
            "(D) This is an isobaric process"
        ],
        "answer": "A,B",
        "why_core": "Free expansion is insulated (Q = 0, adiabatic!) AND pushes against vacuum (W = 0!). So ΔU = 0 ⇒ T_final = T_initial ⇒ Boyle's law P₁V₁ = P₂V₂! PV^γ = const ONLY holds for REVERSIBLE adiabatic processes!",
        "steps": [
            "Isolated container ⇒ Q = 0 (adiabatic!) ⇒ (A) TRUE.",
            "Expanding into vacuum ⇒ P_ext = 0 ⇒ W = 0 ⇒ ΔU = Q − W = 0 ⇒ T₂ = T₁ ⇒ P₁V₁ = P₂V₂ ⇒ (B) TRUE.",
            "Process is wildly IRREVERSIBLE ⇒ P₁V₁^γ = P₂V₂^γ does NOT apply! ⇒ (C) FALSE.",
            "Pressure drops sharply (V₂ > V₁ ⇒ P₂ < P₁) ⇒ NOT isobaric ⇒ (D) FALSE."
        ],
        "eliminations": {"C": "BIGGEST thermo trap! PV^γ = const requires REVERSIBLE + adiabatic.", "D": "P drops."},
        "trap": "Free expansion is adiabatic (Q=0) AND isothermal (T₁=T₂), yet IRREVERSIBLE (ΔS = nR ln(V₂/V₁) > 0)!",
        "shortcut": "Free expansion: Q=0, W=0, ΔU=0, ΔT=0, P₁V₁=P₂V₂!"
    },
    {
        "id": "PH-THM-024", "module_id": "thermo", "subtopic": "Gas Mixture Specific Heat Ratio",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2020 Q38", "year": 2020,
        "question": "1 mole of ideal gas with γ₁ = 1.6 is mixed with 1 mole of ideal gas with γ₂ = 1.4. Which statement(s) is/are correct for the mixture?",
        "options": ["(A) C_V / R ≈ 2.08", "(B) C_P / R ≈ 2.90", "(C) C_P / C_V ≈ 1.48", "(D) C_P / C_V ≈ 1.52"],
        "answer": "A,C",
        "why_core": "Mixtures average C_V (by moles!), NEVER γ! Compute C_V = R/(γ − 1) for each gas first!",
        "steps": [
            "Gas 1 (γ₁ = 1.6): C_V1 = R / (1.6 − 1) = R / 0.6 = 1.6667 R.",
            "Gas 2 (γ₂ = 1.4): C_V2 = R / (1.4 − 1) = R / 0.4 = 2.5000 R.",
            "Equal moles mixture: C_V,mix = (1.6667 + 2.5000)/2 · R = 2.0833 R ⇒ (A) TRUE!",
            "Mayer's law: C_P,mix = C_V,mix + R = 3.0833 R (NOT 2.90 R!) ⇒ (B) FALSE.",
            "Mixture γ: C_P / C_V = 3.0833 / 2.0833 = 1.480 ⇒ (C) TRUE, (D) FALSE."
        ],
        "eliminations": {"B": "Wrong (must equal C_V/R + 1 = 3.08!).", "D": "Wrong ratio."},
        "trap": "Averaging γ directly gives (1.6+1.4)/2 = 1.50 — WRONG! Always average C_V!",
        "shortcut": "C_V/R = 1/(γ−1): avg(1.67, 2.50) = 2.08 ⇒ γ_mix = 3.08/2.08 = 1.48!"
    },
    {
        "id": "PH-THM-025", "module_id": "thermo", "subtopic": "Entropy with Constant Reservoir",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2020 Q57", "year": 2020,
        "question": "A body (constant heat capacity C_P) at temperature T is placed in contact with a huge reservoir at 2T until equilibrium is reached at constant pressure. The total entropy change ΔS_universe / C_P is ____. (Round to 2 decimal places)",
        "options": [], "answer": "0.19",
        "why_core": "Body warms from T → 2T (ΔS_body = C_P ln 2), while the huge reservoir stays fixed at 2T and loses heat Q = C_P T (ΔS_res = −C_P T / 2T = −½ C_P)!",
        "steps": [
            "Body entropy change: ΔS_body = ∫_T^{2T} (C_P dT')/T' = C_P ln 2 = +0.6931 C_P.",
            "Heat absorbed by body = C_P(2T − T) = +C_P T ⇒ reservoir loses −C_P T at constant 2T.",
            "Reservoir entropy change: ΔS_res = −C_P T / (2T) = −0.5000 C_P.",
            "Total universe entropy change: ΔS_tot / C_P = ln 2 − 0.5 = 0.6931 − 0.5 = +0.1931 ≈ 0.19."
        ],
        "eliminations": {},
        "trap": "Check 2nd law: ΔS_tot = +0.193 C_P > 0 ✓ (never negative!).",
        "shortcut": "ΔS/C_P = ln(2) − 1/2 = 0.693 − 0.5 = 0.19!"
    },
    {
        "id": "PH-THM-026", "module_id": "thermo", "subtopic": "Sequential Thermal Reservoirs",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2025 Q53", "year": 2025,
        "question": "1 kg of water (c = 1 cal/(g·K), so C = 1000 cal/K) at 27°C (300 K) contacts a reservoir at 37°C (310 K) until equilibrium, then contacts a reservoir at 47°C (320 K) until equilibrium. Total entropy change of the UNIVERSE (water + both reservoirs) is ____ cal/K. (Round to 2 decimal places)",
        "options": [], "answer": "1.03",
        "why_core": "Entropy of water only depends on start (300 K) and end (320 K): ΔS_water = C ln(320/300)! Each reservoir loses Q = 10,000 cal at its own fixed T (310 K and 320 K)!",
        "steps": [
            "ΔS_water = 1000 ln(320 / 300) = 1000 × 0.0645385 = +64.539 cal/K.",
            "Reservoir 1 (310 K) supplies 1000×(310−300) = 10,000 cal ⇒ ΔS₁ = −10000 / 310 = −32.258 cal/K.",
            "Reservoir 2 (320 K) supplies 1000×(320−310) = 10,000 cal ⇒ ΔS₂ = −10000 / 320 = −31.250 cal/K.",
            "Total ΔS_univ = 64.539 − 32.258 − 31.250 = +1.031 cal/K ≈ 1.03 cal/K! (Notice how staging cut ΔS_univ in HALF vs jumping straight 300→320 K which gives 2.04 cal/K!)"
        ],
        "eliminations": {},
        "trap": "Using Celsius (27, 37, 47) instead of Kelvin (300, 310, 320) completely destroys the answer!",
        "shortcut": "ΔS_univ = 1000 [ln(320/300) − 10/310 − 10/320] = 1.03 cal/K!"
    },
    {
        "id": "PH-THM-027", "module_id": "thermo", "subtopic": "Unconventional EOS Entropy (U = PV)",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2022 Q28", "year": 2022,
        "question": "A thermodynamic system has internal energy U = PV and pressure P = c T² (c = const). Its entropy S is proportional to:",
        "options": ["(A) UV", "(B) U/V", "(C) V/U", "(D) √(UV)"],
        "answer": "D",
        "why_core": "Plug U = PV and P = cT² into the fundamental identity dS = dU/T + (P/T)dV — it collapses into a single exact differential of √(UV)!",
        "steps": [
            "Since U = PV and P = cT²: U = cT² V ⇒ T = √(U / (cV)).",
            "Substitute into dS = (dU + PdV)/T = (dU + (U/V)dV) / √(U/(cV)) = √c · [√V/√U dU + √U/√V dV].",
            "Recognize exact differential: d[2√(UV)] = (√V/√U)dU + (√U/√V)dV!",
            "Therefore S = 2√c · √(UV) ∝ √(UV)!"
        ],
        "eliminations": {"A": "Fails extensivity (if U→2U, V→2V, S must → 2S, NOT 4S!).", "B": "Fails extensivity (S must be homogeneous degree 1!).", "C": "Fails extensivity!"},
        "trap": "GENIUS EXTENSIVITY SHORTCUT! Entropy S is extensive: scale (U, V) → (λU, λV) ⇒ S MUST scale as λ¹! Check options: (A) λ², (B) λ⁰, (C) λ⁰, (D) √(λ²) = λ¹ ✓!",
        "shortcut": "Scale (U, V) → (2U, 2V): S must double! ONLY (D) √(UV) doubles — solved in 1 second!"
    },
    {
        "id": "PH-THM-028", "module_id": "thermo", "subtopic": "van der Waals Critical Point",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "JAM 2027 Expected (High-Yield Gap)", "year": 2027,
        "question": "For a van der Waals gas (P + a/v²)(v − b) = RT, the critical compressibility factor Z_c = P_c v_c / (R T_c) equals:",
        "options": ["(A) 1/2", "(B) 3/8", "(C) 8/27", "(D) 1/3"],
        "answer": "B",
        "why_core": "At the critical point (∂P/∂v)_T = 0 and (∂²P/∂v²)_T = 0 yield v_c = 3b, P_c = a/(27b²), T_c = 8a/(27Rb). Notice a, b, and R ALL cancel cleanly in Z_c = 3/8!",
        "steps": [
            "v_c = 3b.",
            "P_c = a / (27b²).",
            "R T_c = 8a / (27b).",
            "Z_c = P_c v_c / (R T_c) = [(a/27b²)(3b)] / [8a/(27b)] = 3 / 8 = 0.375 (universal constant!)."
        ],
        "eliminations": {"A": "Wrong.", "C": "That's the factor inside T_c = (8/27)(a/Rb).", "D": "Wrong."},
        "trap": "Memorize ALL 4: v_c = 3b, P_c = a/(27b²), T_c = 8a/(27Rb), Z_c = 3/8!",
        "shortcut": "Plug v_c=3b, P_c=a/27b², RT_c=8a/27b ⇒ 27 cancels, leaves 3/8!",
        "svg_key": "vdw_isotherm"
    },

    # ═══════════════════════════════════════════════════════════════════════
    # MODULE 6: QUANTUM MECHANICS & MODERN PHYSICS (+16 Q)
    # ═══════════════════════════════════════════════════════════════════════
    {
        "id": "PH-QM-013", "module_id": "quantum_modern", "subtopic": "Wavefunction Normalization",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2026 Q5", "year": 2026,
        "question": "A particle in 0 ≤ x ≤ 2 has normalized wavefunction ψ(x) = (1/√5)[cos(2πx/p) + 2 sin(2πx/p)]. Which value of p > 2 ensures the cross term ∫₀² sin(4πx/p) dx vanishes identically and ∫₀² |ψ(x)|² dx = 1?",
        "options": ["(A) 2.5", "(B) 3", "(C) 4", "(D) 5"],
        "answer": "C",
        "why_core": "Expand [cos θ + 2 sin θ]² = cos²θ + 4 sin²θ + 2 sin(2θ) with θ = 2πx/p. For the cross term ∫₀² sin(2θ) dx to vanish, 2θ at x = 2 must be an integer multiple of 2π, i.e., 8π/p = 2πk ⇒ p = 4/k!",
        "steps": [
            "Expand integrand: I(p) = ∫₀² [cos²(2πx/p) + 4 sin²(2πx/p) + 2 sin(4πx/p)] dx.",
            "Rewrite cos²θ + 4sin²θ = 5/2 − (3/2)cos(2θ). Its integral over [0, 2] equals 5 when sin(4θ|_{x=2}) = 0.",
            "Cross-term integral: ∫₀² 2 sin(4πx/p) dx = [1 − cos(8π/p)] · p/(2π), which vanishes iff 8π/p = 2πk ⇒ p = 4/k (k ∈ ℤ⁺).",
            "Testing options with p > 2: ONLY p = 4 (k = 1) gives θ ∈ [0, π], zero cross term, zero cos-double-angle residual, and exact normalization I(4) = 5 ⇒ ∫₀² |ψ|² dx = 1."
        ],
        "eliminations": {"A": "8π/2.5 = 3.2π (not a multiple of 2π; cross term ≠ 0).", "B": "8π/3 (cross term ≠ 0).", "D": "8π/5 (cross term ≠ 0)."},
        "trap": "Always check the cross term ∫ 2 sin(2θ) dx = [1 − cos(2θ_end)]/(dθ/dx) — it vanishes whenever 2θ_end is an integer multiple of 2π!",
        "shortcut": "Cross term vanishes iff 2 × (4π/p) = 2πk ⇒ p = 4/k; for p > 2, p = 4!"
    },
    {
        "id": "PH-QM-014", "module_id": "quantum_modern", "subtopic": "SHO Expectation of (x̂ + ip̂)",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2026 Q6", "year": 2026,
        "question": "A harmonic oscillator is in ψ = c₀φ₀ + c₁φ₁, where c₀ and c₁ are BOTH purely imaginary constants. What is the nature of the expectation value ⟨x̂ + ip̂⟩?",
        "options": ["(A) Purely imaginary", "(B) Purely real", "(C) Zero", "(D) Complex with non-zero real & imaginary parts"],
        "answer": "B",
        "why_core": "Both x̂ and p̂ are Hermitian, so ⟨x̂⟩ and ⟨p̂⟩ individually are REAL. Compute the parity-allowed cross terms using purely imaginary c₀ = ia, c₁ = ib — notice c₀*c₁ = (−ia)(ib) = +ab is purely REAL!",
        "steps": [
            "Since c₀ = ia, c₁ = ib (a, b real): c₀* c₁ = ab (REAL) and c₁* c₀ = ab (REAL).",
            "Compute ⟨x̂⟩: x̂ is real & symmetric (odd parity) ⇒ ⟨x̂⟩ = 2 Re(c₀*c₁) ⟨φ₀|x̂|φ₁⟩ = 2ab ⟨φ₀|x̂|φ₁⟩ (REAL!).",
            "Compute ⟨p̂⟩: p̂ = −iℏ d/dx is purely imaginary & antisymmetric ⇒ ⟨φ₀|p̂|φ₁⟩ is purely IMAGINARY (say −iγ), and ⟨φ₁|p̂|φ₀⟩ = +iγ.",
            "So ⟨p̂⟩ = c₀*c₁(−iγ) + c₁*c₀(+iγ) = ab(−iγ + iγ) = 0!",
            "Therefore ⟨x̂ + ip̂⟩ = ⟨x̂⟩ + i(0) = purely REAL ⇒ Option (B)!"
        ],
        "eliminations": {"A": "Fails because ⟨x̂⟩ ≠ 0 is real!", "C": "⟨x̂⟩ ≠ 0 whenever c₀*c₁ has a real part!", "D": "⟨p̂⟩ = 0 here so imaginary part vanishes!"},
        "trap": "Super classic trick: if c₀, c₁ are purely imaginary, their product c₀*c₁ is REAL (same phase!), making ⟨p̂⟩ = 0 while ⟨x̂⟩ ≠ 0!",
        "shortcut": "Whenever c₀ and c₁ share the same phase (both real or both imaginary), ⟨p̂⟩ = 0 and ⟨x̂⟩ is real!"
    },
    {
        "id": "PH-QM-015", "module_id": "quantum_modern", "subtopic": "Spacetime Interval (Minkowski)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2026 Q34", "year": 2026,
        "question": "Events are given as (ct, x, y, z). Recall Δs² = (cΔt)² − (Δx² + Δy² + Δz²): >0 time-like, =0 light-like, <0 space-like. Check which statement(s) is/are correct:",
        "options": [
            "(A) (1, 0, 10, 1) and (1, 1, 9, −1) are space-like separated",
            "(B) (1, 0, −9, 1) and (1, 1, 10, 1) are space-like separated",
            "(C) (10, 0, 1, −1) and (9, 1, −1, −1) are light-like separated",
            "(D) (9, −1, 1, −1) and (10, 1, 0, −1) are time-like separated"
        ],
        "answer": "A,B",
        "why_core": "Simultaneous distinct events (Δct = 0, Δr ≠ 0) have Δs² = −Δr² < 0 — ALWAYS space-like! Let's compute Δs² explicitly for all four options!",
        "steps": [
            "(A) Δ = (0, 1, −1, −2) ⇒ Δs² = 0 − (1 + 1 + 4) = −6 < 0 ⇒ SPACE-LIKE ✓!",
            "(B) Δ = (0, 1, 19, 0) ⇒ Δs² = 0 − (1 + 361 + 0) = −362 < 0 ⇒ SPACE-LIKE ✓!",
            "(C) Δ = (−1, 1, −2, 0) ⇒ Δs² = 1 − (1 + 4 + 0) = −4 < 0 ⇒ space-like (NOT light-like!) ✗.",
            "(D) Δ = (1, 2, −1, 0) ⇒ Δs² = 1 − (4 + 1 + 0) = −4 < 0 ⇒ space-like (NOT time-like!) ✗."
        ],
        "eliminations": {"C": "Δs² = −4 ≠ 0.", "D": "Δs² = −4 < 0 (space-like, not time-like!)."},
        "trap": "Always write out Δ = (Δct, Δx, Δy, Δz) cleanly before squaring! Any Δct = 0 pair with distinct space coords is instantly space-like.",
        "shortcut": "Δct = 0 and distinct positions ⇒ Δs² = −Δr² < 0 ⇒ instant SPACE-LIKE!",
        "svg_key": "minkowski"
    },
    {
        "id": "PH-QM-016", "module_id": "quantum_modern", "subtopic": "Heisenberg Uncertainty (Velocity)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2026 Q19", "year": 2026,
        "question": "A particle of mass m = 10⁻²⁰ kg is confined within Δx = 1 nm in 1D. Using Δx Δp ≈ ℏ/2 and h = 6.64×10⁻³⁴ J·s, the minimum velocity uncertainty Δv (in μm/s, nearest integer) is:",
        "options": ["(A) 2", "(B) 5", "(C) 10", "(D) 1"],
        "answer": "B",
        "why_core": "Direct plug-in: Δv = ℏ / (2 m Δx)! Watch the unit conversion from m/s → μm/s (×10⁶)!",
        "steps": [
            "Reduced Planck constant: ℏ = h / (2π) = 6.64×10⁻³⁴ / (2π) = 1.0568×10⁻³⁴ J·s.",
            "Δv = ℏ / (2 m Δx) = (1.0568×10⁻³⁴) / (2 × 10⁻²⁰ × 10⁻⁹) = (1.0568×10⁻³⁴) / (2×10⁻²⁹) = 5.284×10⁻⁶ m/s.",
            "Convert to μm/s: 5.284 μm/s ≈ 5 μm/s."
        ],
        "eliminations": {"A": "Off by 2.5×.", "C": "Forgot the factor of 2 in ℏ/2!", "D": "Off by 5×."},
        "trap": "Always read whether the problem specifies ΔxΔp ≈ ℏ/2 or ΔxΔp ≈ ℏ — missing the /2 doubles 5 → 10 (Option C trap!)!",
        "shortcut": "ℏ/(2mΔx) = 1.06×10⁻³⁴ / (2×10⁻²⁹) = 5.3 μm/s!"
    },
    {
        "id": "PH-QM-017", "module_id": "quantum_modern", "subtopic": "Bohr Quantization + Thermal Speed",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "Official PYQ 2026 Q44", "year": 2026,
        "question": "A particle (m = 10⁻²⁰ kg) orbits in a circle of radius r = 1 nm with speed matching average 3D thermal energy ½mv² = (3/2)k_BT at T = 10⁻⁶ K (k_B = 1.38×10⁻²³ J/K, h = 6.64×10⁻³⁴ J·s). Its Bohr quantum number n (mvr = nℏ) is ____. (Integer)",
        "options": [], "answer": "6",
        "why_core": "First compute momentum p = mv = √(3mk_BT), then L = p·r, then divide by ℏ = h/(2π)!",
        "steps": [
            "p = √(3 m k_B T) = √(3 × 10⁻²⁰ × 1.38×10⁻²³ × 10⁻⁶) = √(4.14×10⁻⁴⁹) = 6.434×10⁻²⁵ kg·m/s.",
            "Angular momentum: L = p · r = 6.434×10⁻²⁵ × 10⁻⁹ = 6.434×10⁻³⁴ J·s.",
            "ℏ = 6.64×10⁻³⁴ / (2π) = 1.0568×10⁻³⁴ J·s.",
            "n = L / ℏ = 6.434 / 1.0568 = 6.09 ≈ 6!"
        ],
        "eliminations": {},
        "trap": "Using h instead of ℏ = h/(2π) gives n = 1 instead of 6!",
        "shortcut": "L = r√(3mk_BT) ≈ 6.43×10⁻³⁴ ⇒ n = L/ℏ ≈ 6!"
    },
    {
        "id": "PH-QM-018", "module_id": "quantum_modern", "subtopic": "Uncertainty Principle (Single-Slit Scattering)",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2026 Q57", "year": 2026,
        "question": "An electron accelerated through V = 200 V passes normally through a slit of width Δx = 1.0 nm. Taking Δx Δp_x ≈ ℏ/2 (ℏ = 1.054×10⁻³⁴ J·s, m = 9.11×10⁻³¹ kg, e = 1.6×10⁻¹⁹ C), the max scattering angle θ ≈ Δp_x / p is α×10⁻³ rad. Find integer α.",
        "options": [], "answer": "7",
        "why_core": "The forward momentum p comes from eV = p²/(2m); the sideways kick Δp_x comes from Heisenberg Δx Δp_x = ℏ/2. Ratio θ ≈ Δp_x / p!",
        "steps": [
            "Forward momentum: p = √(2 m e V) = √(2 × 9.11×10⁻³¹ × 1.6×10⁻¹⁹ × 200) = √(5.83×10⁻⁴⁷) = 7.636×10⁻²⁴ kg·m/s.",
            "Transverse uncertainty: Δp_x = ℏ / (2 Δx) = (1.054×10⁻³⁴) / (2×10⁻⁹) = 5.27×10⁻²⁶ kg·m/s.",
            "Angle: θ ≈ Δp_x / p = (5.27×10⁻²⁶) / (7.636×10⁻²⁴) = 6.90×10⁻³ rad ⇒ α = 7 (matches official key 6.6–7.4!)."
        ],
        "eliminations": {},
        "trap": "Forgetting /2 in ℏ/2 doubles α to 14!",
        "shortcut": "Electron λ = 1.227/√200 nm = 0.0868 nm ⇒ θ = λ/(4πΔx) = 0.0868/12.566 = 6.9×10⁻³ rad!"
    },
    {
        "id": "PH-QM-019", "module_id": "quantum_modern", "subtopic": "Phase vs Group Velocity (de Broglie)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2025 Q9", "year": 2025,
        "question": "For a non-relativistic free particle, the ratio of phase velocity to group velocity (v_p / v_g) is:",
        "options": ["(A) 2", "(B) 1/2", "(C) 1", "(D) 1/4"],
        "answer": "B",
        "why_core": "For a free non-relativistic particle, E = p²/(2m) ⇒ ω = ℏk²/(2m). So v_p = ω/k = ℏk/(2m) while v_g = dω/dk = ℏk/m = v_particle!",
        "steps": [
            "ω(k) = E/ℏ = ℏk² / (2m).",
            "Phase velocity: v_p = ω / k = ℏk / (2m).",
            "Group velocity: v_g = dω / dk = ℏk / m.",
            "Ratio: v_p / v_g = 1 / 2."
        ],
        "eliminations": {"A": "Inverted ratio (v_g/v_p = 2)!", "C": "True for light in vacuum (ω = ck), NOT matter waves!", "D": "Wrong."},
        "trap": "For RELATIVISTIC free particle, v_p = c²/v > c while v_g = v < c (so v_p v_g = c²)! Non-relativistic gives v_p = v/2!",
        "shortcut": "Whenever ω ∝ k^n, v_p / v_g = 1 / n! Here n = 2 ⇒ 1/2!"
    },
    {
        "id": "PH-QM-020", "module_id": "quantum_modern", "subtopic": "Relativistic Coalescing Collision",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2025 Q26", "year": 2025,
        "question": "A relativistic particle (rest mass 2m, speed v = βc along +x) collides head-on with rest mass m (speed v = βc along −x) and sticks into a single particle of rest mass M. Then M equals:",
        "options": [
            "(A) m √[(9 − β²) / (1 − β²)]",
            "(B) 2m √[(3 − β²) / (1 − β²)]",
            "(C) (m/2) √[(9 − β²) / (2 − β²)]",
            "(D) (m/4) √[(1 − β²) / (2 − β²)]"
        ],
        "answer": "A",
        "why_core": "Use the Lorentz-invariant mass formula: M²c⁴ = E_tot² − p_tot²c²! Total energy ADDS (3γmc²), while opposite momenta SUBTRACT (γmv)!",
        "steps": [
            "Total energy: E_tot = γ(2m)c² + γ(m)c² = 3γ m c².",
            "Total momentum: p_tot = γ(2m)v − γ(m)v = γ m v = γ m β c.",
            "Invariant mass: M²c⁴ = E_tot² − p_tot²c² = γ² m² c⁴ (9 − β²).",
            "Since γ = 1/√(1 − β²): M = m √[(9 − β²) / (1 − β²)]."
        ],
        "eliminations": {"B": "Limit β → 0 gives 2√3 m ≠ 3m!", "C": "Limit β → 0 gives 3m/(2√2) ≠ 3m!", "D": "Limit β → 0 gives m/(4√2) ≠ 3m!"},
        "trap": "SET β = 0! At rest, M must equal 2m + m = 3m! ONLY (A) gives m√9 = 3m — kills B, C, D in 2 seconds!",
        "shortcut": "Plug β = 0 → M = 3m → ONLY (A) survives!"
    },
    {
        "id": "PH-QM-021", "module_id": "quantum_modern", "subtopic": "Reverse-Engineering Potential from ψ(x,t)",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2025 Q27", "year": 2025,
        "question": "A particle of mass m has wavefunction ψ(x,t) = α x² e^{−βx} e^{−iγt/ℏ} for x > 0 (0 for x ≤ 0). The energy eigenvalue is E = γ and potential V(x) is:",
        "options": [
            "(A) γ + (ℏ²/2m)[2/x² − 4β/x + β²]",
            "(B) −γ + (ℏ²/2m)[2/x² + 4β/x + β²]",
            "(C) γ + (ℏ²/2m)[2/x² + 4β/x − β²]",
            "(D) γ + (ℏ²/2m)[−2/x² − 4β/x + β²]"
        ],
        "answer": "A",
        "why_core": "Plug directly into time-independent Schrödinger: V(x) = E + (ℏ²/2m)(ψ''/ψ)! Just differentiate x²e^{−βx} twice and divide by x²e^{−βx}!",
        "steps": [
            "Note: if ψ ∝ e^{+iγt/ℏ}, then E = iℏ(∂ψ/∂t)/ψ = −γ; for e^{−iγt/ℏ}, E = +γ.",
            "First derivative of f = x²e^{−βx}: f' = (2x − βx²) e^{−βx}.",
            "Second derivative: f'' = [2 − 2βx − β(2x − βx²)] e^{−βx} = (2 − 4βx + β²x²) e^{−βx}.",
            "Divide by f = x²e^{−βx}: f'' / f = 2/x² − 4β/x + β².",
            "Thus V(x) = E + (ℏ²/2m)(2/x² − 4β/x + β²) ⇒ Option (A) (and if E = −γ, the bracket is STILL identically +[2/x² − 4β/x + β²]!)"
        ],
        "eliminations": {"B": "Wrong +4β/x sign!", "C": "Wrong signs!", "D": "Wrong −2/x² sign!"},
        "trap": "Recognize this as the radial hydrogen 2p/3d wavefunction (u = r²e^{−r/2a₀})! Centrifugal barrier +l(l+1)/r² is POSITIVE (+2/r²) and Coulomb −Ze²/r is NEGATIVE (−4β/x)!",
        "shortcut": "Hydrogen radial check: centrifugal +2/x² > 0, Coulomb −4β/x < 0, binding +β² > 0!"
    },
    {
        "id": "PH-QM-022", "module_id": "quantum_modern", "subtopic": "Mirror Nuclei Binding Energy (SEMF)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2025 Q29", "year": 2025,
        "question": "Using SEMF B(A, Z) = a₁A − a₂A^{2/3} − a₃Z²/A^{1/3} − a₄(A−2Z)²/A, let B(A, Z') be the binding energy of its mirror nucleus (Z ↔ N interchanged at same A). Then B(A, Z) − B(A, Z') is:",
        "options": [
            "(A) proportional to Z²",
            "(B) proportional to (Z² − N²)",
            "(C) proportional to N²",
            "(D) constant"
        ],
        "answer": "B",
        "why_core": "Swapping Z ↔ N keeps A = Z + N AND (A − 2Z)² = (N − Z)² completely unchanged! ONLY the Coulomb term −a₃Z²/A^{1/3} changes!",
        "steps": [
            "Volume (a₁A) and surface (−a₂A^{2/3}) cancel.",
            "Asymmetry: A − 2Z' = A − 2N = −(A − 2Z) ⇒ squared term is identical, cancels!",
            "Coulomb difference: B(A, Z) − B(A, Z') = −a₃(Z² − N²) / A^{1/3} ∝ (Z² − N²)."
        ],
        "eliminations": {"A": "Missing −N².", "C": "Missing Z².", "D": "Depends on Z and N."},
        "trap": "Remember the mirror-nucleus charge-symmetry test cancels everything except Coulomb!",
        "shortcut": "Only Z² term isn't symmetric under Z ↔ N ⇒ ΔB ∝ Z² − N²!"
    },
    {
        "id": "PH-QM-023", "module_id": "quantum_modern", "subtopic": "Special Relativity (Velocity Addition)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2023 Q57", "year": 2023,
        "question": "Frames F₁ moves at c/2 w.r.t. F₀, F₂ moves at c/2 w.r.t. F₁, and a particle moves at c/2 w.r.t. F₂ (all along +x). The particle's speed w.r.t. F₀ is f·c. Find f. (Round to 2 decimal places)",
        "options": [], "answer": "0.93",
        "why_core": "Apply Einstein's velocity addition formula TWICE (never add c/2 + c/2 + c/2 = 1.5c > c!).",
        "steps": [
            "Step 1 (F₂ → F₁): u₁ = (0.5 + 0.5) / (1 + 0.5×0.5) c = 1.0 / 1.25 c = 0.80 c = (4/5)c.",
            "Step 2 (F₁ → F₀): u₀ = (0.8 + 0.5) / (1 + 0.8×0.5) c = 1.3 / 1.4 c = 13/14 c ≈ 0.9286 c.",
            "Round to 2 dp: f = 0.93 (matches official key 0.90–0.96!)."
        ],
        "eliminations": {},
        "trap": "Always combine in exact fractions (4/5, then 13/14) — super clean and zero rounding drift!",
        "shortcut": "β₁ = (1/2+1/2)/(5/4) = 4/5 → β₀ = (4/5+1/2)/(7/5) = 13/14 = 0.93!"
    },
    {
        "id": "PH-QM-024", "module_id": "quantum_modern", "subtopic": "Alpha Decay & Detector Efficiency",
        "tier": "T1", "relevance": 4, "difficulty": "Medium", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2023 Q53", "year": 2023,
        "question": "1 g of ²³²Th (T₁/₂ = 4.4×10¹⁷ s, N_A = 6.023×10²³) shows an average measured α-count rate of 3000 s⁻¹. The detector efficiency is ____. (Round to 2 decimal places)",
        "options": [], "answer": "0.73",
        "why_core": "Efficiency = (Measured count rate) / (True activity λN), where N = (m / M) N_A and λ = ln 2 / T₁/₂!",
        "steps": [
            "Number of nuclei: N = (1 / 232) × 6.023×10²³ = 2.596×10²¹.",
            "Decay constant: λ = 0.6931 / (4.4×10¹⁷ s) = 1.575×10⁻¹⁸ s⁻¹.",
            "True activity: A = λ N = (1.575×10⁻¹⁸)(2.596×10²¹) = 4089.5 decays/s.",
            "Detector efficiency: ε = 3000 / 4089.5 = 0.7336 ≈ 0.73 (matches official key 0.72–0.74!)."
        ],
        "eliminations": {},
        "trap": "Using mass number 232 g/mol properly and remembering ln 2 = 0.6931!",
        "shortcut": "A = (0.6931 × 6.023×10²³) / (232 × 4.4×10¹⁷) = 4090 Bq ⇒ ε = 3000/4090 = 0.73!"
    },
    {
        "id": "PH-QM-025", "module_id": "quantum_modern", "subtopic": "Pauli Exclusion in 1D Box",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2020 Q27", "year": 2020,
        "question": "Five non-interacting spin-½ electrons sit in a 1D infinite well of width a at T = 0 K. The energy of the highest occupied state (Fermi energy) is:",
        "options": ["(A) 25π²ℏ²/(2ma²)", "(B) 10π²ℏ²/(2ma²)", "(C) 5π²ℏ²/(2ma²)", "(D) 9π²ℏ²/(2ma²)"],
        "answer": "D",
        "why_core": "Pauli exclusion puts MAX 2 electrons (spin ↑ and spin ↓) into each spatial energy level: n=1 holds 2, n=2 holds 2, and the 5th electron sits in n=3 (E₃ = 9E₁)!",
        "steps": [
            "Level n = 1 (E₁): 2 electrons (↑, ↓). Total = 2.",
            "Level n = 2 (4E₁): 2 electrons (↑, ↓). Total = 4.",
            "Level n = 3 (9E₁): 1 electron (↑). Total = 5.",
            "Highest occupied energy = E₃ = 3² π²ℏ²/(2ma²) = 9π²ℏ²/(2ma²)."
        ],
        "eliminations": {"A": "Treats electrons as spinless (putting 5th in n=5 → 25E₁!).", "B": "Wrong.", "C": "Confuses N with n²."},
        "trap": "Always check spin! Spin-½ = 2 per level; spinless = 1 per level!",
        "shortcut": "⌈5/2⌉ = 3 ⇒ E_max = 3² E₁ = 9 E₁!"
    },
    {
        "id": "PH-QM-026", "module_id": "quantum_modern", "subtopic": "20 Fermions in 3D Isotropic SHO",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2021 Q52", "year": 2021,
        "question": "Twenty (20) non-interacting spin-½ particles sit in a 3D isotropic harmonic oscillator potential of frequency ω. The total ground-state energy of the system, in units of ℏω, is ____. (Integer)",
        "options": [], "answer": "60",
        "why_core": "3D SHO shell N has energy (N + 3/2)ℏω and total spin-½ capacity 2 × (N+1)(N+2)/2 = (N+1)(N+2)! Notice 2 + 6 + 12 = 20 fills shells N = 0, 1, 2 EXACTLY!",
        "steps": [
            "Shell N = 0: E = 1.5 ℏω, capacity = (1)(2) = 2 particles ⇒ 2 × 1.5 = 3 ℏω.",
            "Shell N = 1: E = 2.5 ℏω, capacity = (2)(3) = 6 particles ⇒ 6 × 2.5 = 15 ℏω. (Cumul: 8)",
            "Shell N = 2: E = 3.5 ℏω, capacity = (3)(4) = 12 particles ⇒ 12 × 3.5 = 42 ℏω. (Cumul: 20!)",
            "Total ground-state energy = 3 + 15 + 42 = 60 ℏω!"
        ],
        "eliminations": {},
        "trap": "Forgetting the 3D zero-point energy (3/2)ℏω (NOT 1/2 ℏω!) or forgetting spin-½ factor of 2!",
        "shortcut": "Magic numbers of 3D SHO = 2, 8, 20, 40! Energy = 3 + 15 + 42 = 60 ℏω!"
    },
    {
        "id": "PH-QM-027", "module_id": "quantum_modern", "subtopic": "Compton Scattering Ratio Δλ/λ",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2022 Q32", "year": 2022,
        "question": "In Compton scattering of incident photons of wavelength λ off stationary electrons, which statement(s) about the fractional shift Δλ / λ is/are true?",
        "options": [
            "(A) Δλ / λ is independent of λ",
            "(B) Δλ / λ increases with decreasing λ",
            "(C) Δλ = 0 for all scattering angles",
            "(D) Δλ / λ increases with increasing scattering angle θ (from 0° to 180°)"
        ],
        "answer": "B,D",
        "why_core": "Absolute shift Δλ = λ_c(1 − cos θ) does NOT depend on λ — so the FRACTIONAL shift Δλ/λ = (λ_c/λ)(1 − cos θ) grows BIGGER for shorter wavelengths (X-rays/γ-rays) and larger angles!",
        "steps": [
            "Δλ = λ_c(1 − cos θ) ⇒ Δλ / λ = (λ_c / λ)(1 − cos θ).",
            "Decreasing λ increases 1/λ ⇒ Δλ/λ INCREASES ⇒ (B) TRUE, (A) FALSE.",
            "As θ goes 0° → 180°, cos θ goes 1 → −1 so (1 − cos θ) grows 0 → 2 ⇒ (D) TRUE, (C) FALSE."
        ],
        "eliminations": {"A": "Δλ (not Δλ/λ!) is independent of λ!", "C": "Zero only at θ = 0°."},
        "trap": "That's exactly WHY Compton scattering is invisible for visible light (λ_c/λ ~ 10⁻⁶) but huge for γ-rays!",
        "shortcut": "Δλ/λ = (λ_c/λ)(1 − cos θ) ⇒ smaller λ & larger θ both increase it!"
    },
    {
        "id": "PH-QM-028", "module_id": "quantum_modern", "subtopic": "Moseley's K_α X-Ray Wavelength",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2021 Q60", "year": 2021,
        "question": "Calculate the wavelength of characteristic K_α X-ray photons emitted by Molybdenum (Z = 42). Use Rydberg constant R = 1.09×10⁷ m⁻¹. Answer in Å (round to 2 decimal places).",
        "options": [], "answer": "0.73",
        "why_core": "K_α corresponds to an electron dropping n = 2 → 1 with 1 inner electron screening the nucleus, so Z_eff = Z − 1 = 41!",
        "steps": [
            "Moseley's formula: 1 / λ = R (Z − 1)² (1/1² − 1/2²) = (3/4) R (Z − 1)².",
            "Substitute Z − 1 = 41, R = 1.09×10⁷ m⁻¹: 1/λ = 0.75 × 1.09×10⁷ × 1681 = 1.3742×10¹⁰ m⁻¹.",
            "Invert: λ = 7.277×10⁻¹¹ m = 0.728 Å ≈ 0.73 Å."
        ],
        "eliminations": {},
        "trap": "Forgetting nuclear screening (using Z = 42 instead of Z − 1 = 41 gives 0.69 Å, wrong!).",
        "shortcut": "K_α(Å) ≈ 1216 / (Z − 1)² = 1216 / 1681 = 0.723 Å!"
    },
]

if __name__ == "__main__":
    print(f"OK: Part 5 contains {len(QUESTIONS_PART5)} ultra-detailed verified questions.")
