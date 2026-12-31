# -*- coding: utf-8 -*-
"""
Verified IIT JAM Physics (PH) 2027 metadata:
- Exam schedule & pattern (IIT Kharagpur, Feb 14, 2027)
- Official 9-year (2018-2026) chapter-wise PYQ counts (540 questions, sourced from PYQ analysis)
- Official qualifying cutoffs (2019-2026)
- Complete 7-section official syllabus organized into 8 study modules by priority
- 45-day high-yield sprint plan (Jan 1 - Feb 14, 2027)
"""

EXAM_INFO = {
    "title": "IIT JAM 2027 — Physics (PH)",
    "organizing_institute": "IIT Kharagpur",
    "official_site": "https://jam.iitkgp.ac.in",
    "exam_date": "2027-02-14",
    "exam_date_label": "Sunday, February 14, 2027",
    "admit_card_date": "January 5, 2027",
    "result_date": "March 18, 2027",
    "mode": "Computer-Based Test (CBT)",
    "duration_minutes": 180,
    "total_questions": 60,
    "total_marks": 100,
    "sections": [
        {
            "section": "A",
            "type": "MCQ (Single Correct)",
            "questions": "30 (10×1M + 20×2M)",
            "marks": 50,
            "negative": "−1/3 (1M), −2/3 (2M)",
            "strategy": "High discipline! Skip 50-50 guesses. Attempt only when ≥2 options eliminated or derived cleanly."
        },
        {
            "section": "B",
            "type": "MSQ (One or More Correct)",
            "questions": "10 (10×2M)",
            "marks": 20,
            "negative": "None (No partial marks)",
            "strategy": "Attempt ALL 10! Check every option (A–D) independently with extreme/limiting cases & counterexamples."
        },
        {
            "section": "C",
            "type": "NAT (Numerical Answer Type)",
            "questions": "20 (10×1M + 10×2M)",
            "marks": 30,
            "negative": "None",
            "strategy": "Attempt ALL 20! Watch units (eV vs J, Å vs nm, cm vs m) and rounding rules. Practice with virtual calculator."
        }
    ],
    "note_on_2026_syllabus": "No major changes from JAM 2026 to JAM 2027. Note: Error Analysis of Experimental Data (significant digits, rounding, types of errors, mean, median, standard deviation) was added under Mathematical Methods in JAM 2026 and IS HIGH-YIELD for JAM 2027 (already tested in JAM 2026 Q59!)."
}

CUTOFFS = [
    {"year": 2019, "gen": 24.99, "obc_ews": 22.49, "sc_st_pwd": 12.50, "org": "IIT Kharagpur"},
    {"year": 2020, "gen": 21.70, "obc_ews": 19.53, "sc_st_pwd": 10.85, "org": "IIT Kanpur"},
    {"year": 2021, "gen": 19.91, "obc_ews": 17.92, "sc_st_pwd": 9.96,  "org": "IISc Bangalore"},
    {"year": 2022, "gen": 26.05, "obc_ews": 23.45, "sc_st_pwd": 13.03, "org": "IIT Roorkee"},
    {"year": 2023, "gen": 18.44, "obc_ews": 16.60, "sc_st_pwd": 9.22,  "org": "IIT Guwahati"},
    {"year": 2024, "gen": 19.63, "obc_ews": 17.66, "sc_st_pwd": 9.81,  "org": "IIT Madras"},
    {"year": 2025, "gen": 14.66, "obc_ews": 13.19, "sc_st_pwd": 7.33,  "org": "IIT Delhi"},
    {"year": 2026, "gen": 12.04, "obc_ews": 10.83, "sc_st_pwd": 6.02,  "org": "IIT Bombay"},
]

AIR_TARGETS = [
    {"band": "AIR 1 – 20",   "easy_paper": "76 – 85+", "mod_paper": "68 – 76", "hard_paper": "60 – 68", "outcome": "IISc Bangalore Int. PhD, IIT Bombay / Delhi / Kanpur top choice"},
    {"band": "AIR 21 – 50",  "easy_paper": "70 – 76",  "mod_paper": "62 – 68", "hard_paper": "55 – 60", "outcome": "IIT Bombay, IIT Delhi, IIT Madras, IIT Kanpur M.Sc. Physics"},
    {"band": "AIR 51 – 150", "easy_paper": "60 – 70",  "mod_paper": "52 – 62", "hard_paper": "45 – 55", "outcome": "Old IITs (KGP, Roorkee, Guwahati, B, D, K, M depending on round)"},
    {"band": "AIR 151 – 350","easy_paper": "50 – 60",  "mod_paper": "42 – 52", "hard_paper": "35 – 45", "outcome": "Safe IIT seat (KGP, Roorkee, Guwahati, Hyderabad, Indore, BHU)"},
    {"band": "AIR 351 – 700","easy_paper": "40 – 50",  "mod_paper": "32 – 42", "hard_paper": "26 – 35", "outcome": "Newer IITs & Top NITs (CCMN)"},
    {"band": "Qualifying",   "easy_paper": "22 – 26",  "mod_paper": "18 – 22", "hard_paper": "12 – 16", "outcome": "Merit list eligible (does NOT guarantee IIT seat)"},
]

MODULES = [
    {
        "id": "mechanics",
        "num": 1,
        "slug": "01_mechanics_and_properties",
        "title": "Mechanics & General Properties of Matter",
        "short": "Mechanics",
        "official_section": "Section 2",
        "priority": "P0 — Highest Volume",
        "tier": "T1",
        "share_pct": 16.1,
        "total_q_9yr": 87,
        "avg_q_per_paper": 9.7,
        "trend": "growing",
        "difficulty": "Medium",
        "color": "#1d4ed8",
        "study_order_prereq": 2,
        "recommended_book": "Kleppner & Kolenkow; D.S. Mathur",
        "chapters": [
            {"name": "Newtonian Mechanics and Properties of Matter", "years": [3,2,3,5,2,3,4,5,4], "total": 31},
            {"name": "Central Force Motion and Gravitation",        "years": [4,2,2,1,3,1,2,3,1], "total": 19},
            {"name": "Special Relativity*",                         "years": [2,2,1,2,2,3,3,1,3], "total": 19},
            {"name": "Rigid Body Dynamics and Rotating Frames",     "years": [2,3,2,3,1,3,2,1,1], "total": 18},
        ],
        "note": "*Special Relativity is officially listed in Section 6 (Modern Physics) in the brochure; some analyses group it with Mechanics. In our study modules we teach Special Relativity thoroughly in Module 6 (Quantum & Modern Physics) while tracking its 19 Q count transparently here in the 540-question dataset.",
        "syllabus": "Newton's laws of motion and applications; Velocity and acceleration in Cartesian, polar and cylindrical coordinate systems; Uniformly rotating frame, centrifugal and Coriolis forces; Motion under a central force, Kepler's laws, Gravitational Law and field; Conservative and non-conservative forces; System of particles, Center of mass, conservation of linear momentum, angular momentum, energy; Variable mass systems; Elastic and inelastic collisions; Rigid body motion, fixed axis rotations, rotation and translation, moments and products of inertia, parallel & perpendicular axes theorems, principal moments & axes; Kinematics of moving fluids, equation of continuity, Euler's equation, Bernoulli's theorem."
    },
    {
        "id": "optics_waves",
        "num": 2,
        "slug": "02_oscillations_waves_optics",
        "title": "Oscillations, Waves & Optics",
        "short": "Waves & Optics",
        "official_section": "Section 3",
        "priority": "P0 — Fast High-Yield",
        "tier": "T1",
        "share_pct": 15.6,
        "total_q_9yr": 84,
        "avg_q_per_paper": 9.3,
        "trend": "stable",
        "difficulty": "Easy–Med",
        "color": "#0f766e",
        "study_order_prereq": 4,
        "recommended_book": "N.K. Bajaj; A.B. Gupta / Brij Lal",
        "chapters": [
            {"name": "Waves",                  "years": [2,1,2,0,4,3,3,1,1], "total": 17},
            {"name": "Geometrical Optics",     "years": [2,2,2,4,0,0,1,3,1], "total": 15},
            {"name": "Polarization and Lasers","years": [2,0,2,2,2,1,2,2,2], "total": 15},
            {"name": "Oscillations",           "years": [2,1,2,1,2,2,1,1,2], "total": 14},
            {"name": "Interference",           "years": [1,1,1,3,0,1,1,1,3], "total": 12},
            {"name": "Diffraction",            "years": [2,2,0,1,2,1,1,1,1], "total": 11},
        ],
        "note": "Extremely reliable scoring unit (~9–10 Q every single year). Thin-film interference, polarization/retarders, phase vs group velocity, and Rayleigh criterion repeat relentlessly.",
        "syllabus": "Differential equation for simple harmonic oscillator and its general solution; Superposition of two or more SHMs, Lissajous figures; Damped and forced oscillators, resonance; Wave equation, traveling and standing waves in 1D; Energy density and energy transmission in waves; Group velocity and phase velocity; Sound waves in media, Doppler Effect; Fermat's Principle, general theory of image formation, thick lens, thin lens and lens combinations; Interference of light, optical path retardation; Fraunhofer diffraction, Rayleigh criterion and resolving power, diffraction gratings; Polarization (linear, circular, elliptic), double refraction and optical rotation."
    },
    {
        "id": "em",
        "num": 3,
        "slug": "03_electricity_and_magnetism",
        "title": "Electricity & Magnetism",
        "short": "E&M",
        "official_section": "Section 4",
        "priority": "P0 — Top Mark Weight",
        "tier": "T1",
        "share_pct": 15.0,
        "total_q_9yr": 81,
        "avg_q_per_paper": 9.0,
        "trend": "growing",
        "difficulty": "Med–Hard",
        "color": "#b45309",
        "study_order_prereq": 3,
        "recommended_book": "D.J. Griffiths — Intro to Electrodynamics",
        "chapters": [
            {"name": "Electrostatics",                          "years": [2,4,4,3,3,3,3,6,3], "total": 31},
            {"name": "Maxwell Equations and Electromagnetic Waves","years": [3,2,2,1,0,2,3,1,1], "total": 15},
            {"name": "Magnetostatics",                          "years": [2,1,2,1,3,0,0,2,2], "total": 13},
            {"name": "Circuits and AC Networks",                "years": [0,1,1,2,2,1,1,1,2], "total": 11},
            {"name": "Electromagnetic Induction",               "years": [2,0,1,2,1,2,1,1,1], "total": 11},
        ],
        "note": "Electrostatics is the #2 most-asked chapter across ALL of JAM Physics (31 Q, 5.7%). In JAM 2025, E&M surged to 18 marks!",
        "syllabus": "Coulomb's law, Gauss's law, electric field and potential, electrostatic boundary conditions, solution of Laplace's equation for simple cases (up to 2D); Conductors, capacitors, dielectrics, dielectric polarization, volume and surface bound charges, electrostatic energy; Biot-Savart law, Ampere's law, Faraday's law of electromagnetic induction, self and mutual inductance; Alternating currents, simple DC and AC circuits with R, L and C components; Displacement current, Maxwell's equations and plane EM waves, Poynting's theorem, reflection and refraction at a dielectric interface (normal incidence); Lorentz Force and motion of charged particles in E and B fields."
    },
    {
        "id": "math_methods",
        "num": 4,
        "slug": "04_mathematical_methods",
        "title": "Mathematical Methods & Error Analysis",
        "short": "Math Methods",
        "official_section": "Section 1",
        "priority": "P0 — Core Toolkit (Study 1st!)",
        "tier": "T1",
        "share_pct": 13.7,
        "total_q_9yr": 74,
        "avg_q_per_paper": 8.2,
        "trend": "stable",
        "difficulty": "Easy–Med",
        "color": "#4338ca",
        "study_order_prereq": 1,
        "recommended_book": "M. Boas / H.K. Dass / Arfken & Weber",
        "chapters": [
            {"name": "Calculus and Complex Numbers",                 "years": [3,2,3,3,3,3,3,3,3], "total": 26},
            {"name": "Vector Calculus",                              "years": [2,3,3,1,5,4,4,3,1], "total": 26},
            {"name": "Linear Algebra, Differential Equations & Transforms","years": [3,2,2,3,2,3,2,1,4], "total": 22},
        ],
        "note": "Start here! Vector calculus, eigenvalues/determinants, Fourier/Taylor series, and ODEs appear BOTH directly (~14%) and inside E&M, Mechanics, Thermo & QM. NEW: Error Analysis (added 2026, tested in 2026 Q59!).",
        "syllabus": "Calculus of single and multiple variables, partial derivatives, Jacobian, imperfect and perfect differentials, Taylor expansion, Fourier series; Vector algebra, vector calculus, multiple integrals, Divergence theorem, Green's theorem, Stokes' theorem; First order equations and linear second order differential equations with constant coefficients; Matrices and determinants, eigenvalues/eigenvectors; Algebra of complex numbers; Error analysis of Experimental Data: significant digits and rounding of numbers, types of errors, mean, median, standard deviation."
    },
    {
        "id": "thermo",
        "num": 5,
        "slug": "05_kinetic_theory_thermodynamics",
        "title": "Kinetic Theory, Thermodynamics & Stat Mech",
        "short": "Thermo & Stat Mech",
        "official_section": "Section 5",
        "priority": "P1 — #1 Single Chapter",
        "tier": "T1",
        "share_pct": 13.3,
        "total_q_9yr": 72,
        "avg_q_per_paper": 8.0,
        "trend": "stable",
        "difficulty": "Easy–Med",
        "color": "#dc2626",
        "study_order_prereq": 5,
        "recommended_book": "Garg, Bansal & Ghosh; Zemansky & Dittman",
        "chapters": [
            {"name": "Thermodynamics",                               "years": [5,6,5,4,6,2,3,4,5], "total": 40},
            {"name": "Kinetic Theory of Gases",                      "years": [2,1,1,2,2,3,2,2,1], "total": 16},
            {"name": "Statistical Mechanics and Blackbody Radiation","years": [1,2,3,1,1,4,2,2,0], "total": 16},
        ],
        "note": "Thermodynamics alone is the #1 MOST-ASKED CHAPTER in JAM Physics (40 questions, 7.4%, ~4.4 Q in EVERY single paper 2018–2026!).",
        "syllabus": "Elements of Kinetic theory of gases; Velocity distribution and equipartition of energy; Specific heat of mono-, di- and tri-atomic gases; Ideal gas, van der Waals gas and equation of state; Mean free path; Laws of thermodynamics, zeroth law & thermal equilibrium, first law and consequences, isothermal and adiabatic processes, reversible/irreversible/quasi-static processes, second law and entropy, Carnot cycle; Maxwell's thermodynamic relations and simple applications; Thermodynamic potentials and applications; Phase transitions and Clausius-Clapeyron equation; Ideas of ensembles, Maxwell-Boltzmann, Fermi-Dirac and Bose-Einstein distributions."
    },
    {
        "id": "quantum_modern",
        "num": 6,
        "slug": "06_quantum_and_modern_physics",
        "title": "Quantum Mechanics & Modern Physics",
        "short": "Quantum & Modern",
        "official_section": "Section 6",
        "priority": "P1 — Fastest Growing!",
        "tier": "T1",
        "share_pct": 10.6,
        "total_q_9yr": 57,
        "avg_q_per_paper": 6.3,
        "trend": "surging",
        "difficulty": "Medium",
        "color": "#0284c7",
        "study_order_prereq": 6,
        "recommended_book": "D.J. Griffiths (QM); Arthur Beiser; K. Krane",
        "chapters": [
            {"name": "Quantum Mechanics",                      "years": [2,2,4,2,3,2,3,2,6], "total": 26},
            {"name": "Early Quantum Theory and Atomic Physics","years": [1,3,2,1,2,3,1,1,4], "total": 18},
            {"name": "Nuclear and Particle Physics",           "years": [1,4,1,2,1,1,1,2,0], "total": 13},
        ],
        "note": "QM jumped from 4.2% to 6.1% recently — and in JAM 2026 alone, Quantum + Modern + Relativity exploded to 13 questions / 21 marks! Never skip 1D/2D/3D boxes, SHO, step potential, or expectation values.",
        "syllabus": "Inertial frames and Galilean invariance, postulates of special relativity, Lorentz transformations, length contraction, time dilation, velocity addition, mass-energy equivalence; Blackbody radiation, photoelectric effect, Compton effect, Bohr's atomic model, X-rays; Wave-particle duality, uncertainty principle, superposition principle, expectation values; Schrödinger equation for 1D, 2D and 3D boxes, 1D harmonic oscillator, reflection and transmission at a step potential, Pauli exclusion principle; Atomic nucleus, mass and binding energy, radioactivity & decay laws."
    },
    {
        "id": "electronics",
        "num": 7,
        "slug": "07_devices_and_electronics",
        "title": "Semiconductor Devices & Electronics",
        "short": "Electronics",
        "official_section": "Section 7 (Part B)",
        "priority": "P1 — Guaranteed ROI",
        "tier": "T2",
        "share_pct": 8.7,
        "total_q_9yr": 47,
        "avg_q_per_paper": 5.2,
        "trend": "stable",
        "difficulty": "Easy–Med",
        "color": "#059669",
        "study_order_prereq": 7,
        "recommended_book": "Boylestad & Nashelsky; Floyd (Digital)",
        "chapters": [
            {"name": "Semiconductor Devices", "years": [2,3,2,2,2,3,2,3,2], "total": 21},
            {"name": "Digital Electronics",   "years": [1,2,2,2,3,1,2,1,1], "total": 15},
            {"name": "Analog Electronics",    "years": [2,1,1,1,1,1,1,1,2], "total": 11},
        ],
        "note": "Literally free marks once you memorize 5 rules: Boolean/De Morgan simplification, Zener ON/OFF bounds, BJT KVL, Ideal Op-Amp golden rules, and pn-junction diode drop!",
        "syllabus": "p-n junction diode, I-V characteristics, Zener diode and its applications; BJT characteristics in CB, CE, CC modes; Single stage amplifier, two-stage R-C coupled amplifiers; Simple Oscillators, Barkhausen condition, sinusoidal oscillators; OPAMP and applications (inverting, non-inverting, subtractor, integrator/differentiator); Boolean algebra, binary number systems, conversions, binary addition/subtraction, logic gates (AND, OR, NOT, NAND, NOR, XOR), truth tables, gate combinations, De Morgan's theorem."
    },
    {
        "id": "solid_state",
        "num": 8,
        "slug": "08_solid_state_physics",
        "title": "Solid State Physics",
        "short": "Solid State",
        "official_section": "Section 7 (Part A)",
        "priority": "P2 — Quickest Marks",
        "tier": "T2",
        "share_pct": 7.0,
        "total_q_9yr": 38,
        "avg_q_per_paper": 4.2,
        "trend": "growing",
        "difficulty": "Easy",
        "color": "#7c2d12",
        "study_order_prereq": 8,
        "recommended_book": "Charles Kittel / S.O. Pillai / M.A. Wahab",
        "chapters": [
            {"name": "Crystal Structure and X-ray Diffraction","years": [2,4,3,3,0,2,4,5,2], "total": 25},
            {"name": "Band Theory and Semiconductors",         "years": [2,1,1,2,2,2,2,0,1], "total": 13},
        ],
        "note": "Shortest syllabus in all of JAM Physics — finish it in 2 days and collect 4–7 virtually guaranteed marks! Crystal Structure & XRD jumped 3.9% → 6.1% recently.",
        "syllabus": "Crystal structure, Bravais lattices and basis; Miller indices (planes & directions), interplanar spacing, packing fraction & coordination number; X-ray diffraction and Bragg's law, systematic absences (SC/BCC/FCC); Intrinsic and extrinsic semiconductors, mass-action law, variation of resistivity/conductivity with temperature; Fermi level position and temperature dependence."
    }
]

YEARS = [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]

SPRINT_45_DAY_PLAN = [
    {"days": "Days 1–5 (Jan 1–5)",   "phase": "Foundation Toolkit",    "modules": "Module 4: Math Methods + Error Analysis", "focus": "Vector calculus theorems, matrix trace/det/eigenvalues, complex numbers, ODEs, Taylor/Fourier, Error propagation", "daily_target": "35 Q + Notes"},
    {"days": "Days 6–11 (Jan 6–11)", "phase": "Core High-Weight I",    "modules": "Module 3: Electricity & Magnetism", "focus": "Gauss law, boundary conditions, Laplace, bound charges, Ampere/Faraday, AC LCR, Maxwell & Poynting", "daily_target": "35 Q + 2020–26 PYQs"},
    {"days": "Days 12–17 (Jan 12–17)","phase": "Core High-Weight II",  "modules": "Module 6: Quantum & Modern + Special Relativity", "focus": "1D/2D/3D boxes, SHO, step potential, expectation values, Lorentz transform, photoelectric, Compton, nuclear decay", "daily_target": "35 Q + 2020–26 PYQs"},
    {"days": "Days 18–23 (Jan 18–23)","phase": "Core High-Weight III", "modules": "Module 1: Mechanics & Fluids", "focus": "Polar/rotating frames, central force/Kepler, variable mass, collisions, rigid body MOI, Bernoulli", "daily_target": "35 Q + 2020–26 PYQs"},
    {"days": "Days 24–28 (Jan 24–28)","phase": "High-ROI Scoring I",   "modules": "Module 5: Thermo, KTG & Stat Mech", "focus": "Carnot, entropy, Maxwell relations, phase transitions, van der Waals, mean free path, MB/FD/BE distributions", "daily_target": "40 Q + 2020–26 PYQs"},
    {"days": "Days 29–33 (Jan 29–Feb 2)","phase": "High-ROI Scoring II","modules": "Module 2: Oscillations, Waves & Optics", "focus": "Damped/forced SHM, Lissajous, phase/group velocity, thin films, Michelson, Fraunhofer, polarization/retarders", "daily_target": "40 Q + 2020–26 PYQs"},
    {"days": "Days 34–37 (Feb 3–6)", "phase": "Guaranteed Free Marks", "modules": "Modules 7 & 8: Electronics + Solid State", "focus": "Boolean/De Morgan, Zener regulator, BJT KVL, Op-Amp golden rules, Bravais/APF, Miller indices, Bragg, Fermi level", "daily_target": "45 Q + 2020–26 PYQs"},
    {"days": "Days 38–43 (Feb 7–12)","phase": "Full Mock Simulation",  "modules": "All 8 Modules (Timed CBT 9:30–12:30)", "focus": "6 full-length timed papers (2021–2026 in exact order) + 3-hour error autopsy per paper + Mistake Blackbook", "daily_target": "1 full paper/day"},
    {"days": "Days 44–45 (Feb 13–14)","phase": "Peak Calm & Formula Lock","modules": "Formula Vault + Mistake Log", "focus": "Zero new problems! Light scan of Dual-Mode Formula Cards, sleep 8 hrs, exam on Sun Feb 14, 2027", "daily_target": "Light review only"},
]

if __name__ == "__main__":
    total = sum(m["total_q_9yr"] for m in MODULES)
    chap_total = sum(c["total"] for m in MODULES for c in m["chapters"])
    assert total == 540, f"Expected 540, got {total}"
    assert chap_total == 540, f"Chapter sum expected 540, got {chap_total}"
    for m in MODULES:
        assert sum(c["total"] for c in m["chapters"]) == m["total_q_9yr"], m["id"]
        for c in m["chapters"]:
            assert sum(c["years"]) == c["total"], c["name"]
    print(f"OK: Verified {len(MODULES)} modules, {sum(len(m['chapters']) for m in MODULES)} chapters, {total} questions across 2018-2026.")
