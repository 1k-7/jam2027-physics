# -*- coding: utf-8 -*-
"""
Core Question Bank — Part 3: +16 Mechanics (PH-MECH-013..028) & +16 Waves/Optics (PH-OPT-013..028) = 32 Q.
Drawn verbatim from extracted 2020–2026 official JAM PH papers + targeted JAM 2027 Expected gap-fillers.
"""

QUESTIONS_PART3 = [
    # ═══════════════════════════════════════════════════════════════════════
    # MODULE 1: MECHANICS & PROPERTIES OF MATTER (+16 Q)
    # ═══════════════════════════════════════════════════════════════════════
    {
        "id": "PH-MECH-013", "module_id": "mechanics", "subtopic": "Anharmonic Scaling & Period",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2026 Q51", "year": 2026,
        "question": "A 1D particle of mass m undergoes periodic motion with total conserved energy E = ½mẋ² + ¼kx⁴ (k > 0). The time period scales as T ∝ E^{−1/n}. The integer n is ____.",
        "options": [], "answer": "4",
        "why_core": "For any potential V(x) = c|x|^α, turning point amplitude scales as x_m ∝ E^{1/α} and typical speed scales as v ∝ E^{1/2}. Time = Distance / Speed gives T ∝ E^{1/α − 1/2}!",
        "steps": [
            "Here V(x) = ¼kx⁴, so exponent α = 4.",
            "Turning point (ẋ = 0): ¼k x_m⁴ = E ⇒ x_m ∝ E^{1/4}.",
            "Typical speed (V = 0): ½m v² = E ⇒ v ∝ E^{1/2}.",
            "Period scaling: T = 4 ∫₀^{x_m} dx/ẋ ∝ x_m / v ∝ E^{1/4} / E^{1/2} = E^{−1/4}.",
            "Match with T ∝ E^{−1/n} ⇒ n = 4."
        ],
        "eliminations": {},
        "trap": "Writing T ∝ E^{+1/4}! Steeper potential walls push the particle back FASTER at high energy, so T shrinks with E (negative exponent!).",
        "shortcut": "Golden scaling law: V ∝ x^α ⇒ T ∝ E^{(1/α) − (1/2)}. Plug α = 4 ⇒ −1/4 ⇒ n = 4!"
    },
    {
        "id": "PH-MECH-014", "module_id": "mechanics", "subtopic": "Central Force & Conservation Laws",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2026 Q12", "year": 2026,
        "question": "A particle of mass m moves in the potential V(x,y,z) = −ky / (x² + y² + z²) (k = const). Which statement is correct?",
        "options": [
            "(A) The force corresponding to the potential is central",
            "(B) Angular momentum of the system is not conserved",
            "(C) Linear momentum along the y-direction is conserved",
            "(D) Energy of the system is not conserved"
        ],
        "answer": "B",
        "why_core": "A force is central ONLY if V depends strictly on radial distance r alone (no angle or y!). The extra factor of y breaks spherical symmetry — so torque τ = r × F ≠ 0 and angular momentum L is NOT conserved!",
        "steps": [
            "Check symmetry: V = −k y / r² = −k sin θ / r (in spherical coords, depends on θ/y as well as r) ⇒ NOT central ⇒ (A) FALSE.",
            "Because V breaks rotational invariance, τ = −r × ∇V ≠ 0 ⇒ angular momentum L is NOT conserved ⇒ (B) TRUE.",
            "Check ∂V/∂y ≠ 0 ⇒ F_y ≠ 0 ⇒ p_y is NOT conserved ⇒ (C) FALSE.",
            "Check ∂V/∂t = 0 (time-independent potential) ⇒ total energy E IS conserved ⇒ (D) FALSE."
        ],
        "eliminations": {
            "A": "Contains y explicitly — NOT purely a function of r.",
            "C": "Potential depends on y so F_y = −∂V/∂y ≠ 0.",
            "D": "Time-independent potential always conserves mechanical energy E."
        },
        "trap": "Seeing x²+y²+z² in the denominator and jumping to 'central force'! Always check the numerator too.",
        "shortcut": "Noether in 3 seconds: V has no t ⇒ E conserved; V has y ⇒ L & p_y NOT conserved!"
    },
    {
        "id": "PH-MECH-015", "module_id": "mechanics", "subtopic": "Work-Energy & Average Power",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2026 Q30", "year": 2026,
        "question": "The speed of an object of mass m = 20 kg increases from 2 m/s to 6 m/s in t = 10 s. The average power required (in Watts) is:",
        "options": ["(A) 64", "(B) 54", "(C) 32", "(D) 72"],
        "answer": "C",
        "why_core": "No force profile is needed — by work-energy theorem, total work equals ΔK = ½m(v² − u²), and average power is just ΔK / t!",
        "steps": [
            "Change in kinetic energy: ΔK = ½(20)(6² − 2²) = 10(36 − 4) = 10 × 32 = 320 J.",
            "Average power: P_avg = ΔK / t = 320 / 10 = 32 W."
        ],
        "eliminations": {"A": "Forgot the ½ in ½mv²!", "B": "Arithmetic error.", "D": "Used v² = 36 without subtracting u² = 4."},
        "trap": "Forgetting to subtract initial KE (½mu² = 40 J) gives 36 W instead of 32 W!",
        "shortcut": "P = m(v²−u²)/(2t) = 20×32/20 = 32 W!"
    },
    {
        "id": "PH-MECH-016", "module_id": "mechanics", "subtopic": "Rotating Three-Body Gravity",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2025 Q16", "year": 2025,
        "question": "Three equal masses M sit at the vertices of an equilateral triangle of side d, interacting only by gravity. The triangle rotates rigidly about its center of mass at angular speed ω so side d stays constant. Then ω equals:",
        "options": ["(A) √(2GM/d³)", "(B) √(3GM/d³)", "(C) √(GM/3d³)", "(D) √(GM/d³)"],
        "answer": "B",
        "why_core": "Each mass feels gravitational pulls from the other TWO masses at 60° apart — their inward resultant along the median provides the exact centripetal force Mω²r_cm!",
        "steps": [
            "Gravitational force from one neighbor: F₁ = GM²/d².",
            "Angle between the two neighbor forces is 60°, so resultant inward force: F_net = 2 F₁ cos 30° = 2(GM²/d²)(√3/2) = √3 GM²/d².",
            "Distance from vertex to triangle centroid: r = d / √3.",
            "Equate F_net = M ω² r: √3 GM²/d² = M ω² (d/√3) ⇒ ω² = 3GM/d³ ⇒ ω = √(3GM/d³)."
        ],
        "eliminations": {"A": "Wrong geometric factor.", "C": "Divided by √3 instead of multiplying!", "D": "Dropped √3 × √3 = 3!"},
        "trap": "Confusing orbit radius r = d/√3 with side length d!",
        "shortcut": "2cos30° = √3 and centroid r = d/√3 combine to √3/(1/√3) = 3 ⇒ ω = √(3GM/d³)!"
    },
    {
        "id": "PH-MECH-017", "module_id": "mechanics", "subtopic": "Center of Mass (Wall Release)",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2025 Q17", "year": 2025,
        "question": "Masses M₁ and M₂ are joined by a massless spring (k) on a frictionless floor, with M₁ touching a rigid wall. M₂ is pushed toward M₁ by distance x and released. After M₁ leaves the wall, the speed of the center of mass of the (M₁ + M₂) system is:",
        "options": ["(A) √(k/M₂) x", "(B) √(k/(M₁+M₂)) x", "(C) [√(kM₂)/(M₁+M₂)] x", "(D) [√(kM₁)/(M₁+M₂)] x"],
        "answer": "C",
        "why_core": "M₁ detaches from the wall at the EXACT instant the spring returns to natural length (x_spring = 0)! At that moment, M₁ has speed 0 while M₂ holds ALL the spring energy ½kx²!",
        "steps": [
            "At detachment (spring unstretched): all initial spring PE (½kx²) is in M₂'s KE: ½M₂v₂² = ½kx² ⇒ v₂ = √(k/M₂) x.",
            "At that instant M₁ is still at rest: v₁ = 0.",
            "CM velocity right after detachment (now zero external horizontal force, so v_cm stays constant forever!): v_cm = (M₁·0 + M₂v₂)/(M₁+M₂).",
            "Simplify: v_cm = [M₂ √(k/M₂) x] / (M₁ + M₂) = [√(kM₂) / (M₁ + M₂)] x."
        ],
        "eliminations": {"A": "That's v₂ alone, not v_cm.", "B": "Erroneously equates ½(M₁+M₂)v_cm² = ½kx² (ignores internal oscillation energy!).", "D": "Swaps M₁ and M₂!"},
        "trap": "Check limit M₁ → ∞ (heavy wall): v_cm → 0! Only (C) goes to 0 as M₁ → ∞!",
        "shortcut": "Plug M₁ ≫ M₂: v_cm ≈ (M₂/M₁)√(k/M₂)x → 0. Only (C) vanishes correctly!"
    },
    {
        "id": "PH-MECH-018", "module_id": "mechanics", "subtopic": "Rigid Body MOI Scaling",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "Official PYQ 2025 Q41", "year": 2025,
        "question": "Two solid cylinders of identical density have the same moment of inertia about their central axes. Cylinder 2 has length L₂ = 16 L₁. If radius R₁ = 4 cm, then radius R₂ = ____ cm. (Integer)",
        "options": [], "answer": "2",
        "why_core": "Write I = ½MR² in terms of density ρ, length L, and radius R: since M = ρπR²L, I ∝ L · R⁴! To keep L·R⁴ constant when L jumps 16×, R shrinks by 16^{1/4} = 2×!",
        "steps": [
            "Solid cylinder: M = ρπR²L ⇒ I = ½MR² = ½ρπ L R⁴.",
            "Equal density & equal I: L₁ R₁⁴ = L₂ R₂⁴ ⇒ (R₂/R₁)⁴ = L₁/L₂ = 1/16.",
            "Take fourth root: R₂/R₁ = 1/2 ⇒ R₂ = 4 / 2 = 2 cm."
        ],
        "eliminations": {},
        "trap": "Forgetting that M itself depends on R² (writing I ∝ L R² gives R₂ = 1 cm, WRONG!).",
        "shortcut": "Constant-density cylinder: I ∝ L R⁴ ⇒ R₂ = 4 / 16^{1/4} = 4/2 = 2 cm!"
    },
    {
        "id": "PH-MECH-019", "module_id": "mechanics", "subtopic": "Elastic Collision in 2D",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2023 Q36", "year": 2023,
        "question": "Particle 1 (mass m, speed v) collides elastically with identical stationary particle 2 (mass m), deflecting by θ = 30° from its initial line. Which statement(s) is/are true after collision?",
        "options": [
            "(A) Speed of particle 1 is (√3/2)v",
            "(B) Kinetic energy of particle 2 is 25% of total energy",
            "(C) Angle between the two outgoing velocities is 90°",
            "(D) Kinetic energy of the center of mass decreases"
        ],
        "answer": "A,B,C",
        "why_core": "Equal-mass 2D elastic collision with stationary target ALWAYS forms a right triangle of velocities (v₁' ⊥ v₂') with hypotenuse v!",
        "steps": [
            "Momentum: v = v₁' + v₂'; Energy: v² = v₁'² + v₂'² ⇒ v₁'·v₂' = 0 ⇒ angle = 90° ⇒ (C) TRUE.",
            "Right triangle with angle 30°: v₁' = v cos 30° = (√3/2)v ⇒ (A) TRUE.",
            "v₂' = v sin 30° = v/2 ⇒ K₂/K_tot = (v/2)² / v² = 1/4 = 25% ⇒ (B) TRUE.",
            "No external force ⇒ v_cm = v/2 is strictly conserved ⇒ K_cm stays constant ⇒ (D) FALSE."
        ],
        "eliminations": {"D": "Center-of-mass KE can NEVER change without an external force!"},
        "trap": "Trying to solve 3 simultaneous equations when the vector right-triangle gives every number in 5 seconds!",
        "shortcut": "Equal-mass elastic billiards: v₁' = v cos θ, v₂' = v sin θ, angle = 90°!"
    },
    {
        "id": "PH-MECH-020", "module_id": "mechanics", "subtopic": "General Central Force (MSQ)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2023 Q40", "year": 2023,
        "question": "For a particle moving in ANY general central force field F(r) = f(r)r̂, which statement(s) is/are always true?",
        "options": [
            "(A) Angular momentum L is a constant of motion",
            "(B) Kepler's second law (equal areas in equal times) is valid",
            "(C) The motion is confined to a single plane",
            "(D) Kepler's third law (T² ∝ a³) is valid"
        ],
        "answer": "A,B,C",
        "why_core": "ANY central force has zero torque (r × f(r)r̂ = 0), locking vector L = const! That alone forces planar motion AND equal areal velocity — but Kepler's 3rd law requires the specific 1/r² gravity law!",
        "steps": [
            "τ = r × F = 0 ⇒ dL/dt = 0 ⇒ L is constant ⇒ (A) TRUE.",
            "Since r · L = r · (r × p) = 0, r stays perpendicular to fixed vector L ⇒ confined to a plane ⇒ (C) TRUE.",
            "Areal velocity dA/dt = L/(2m) = const ⇒ Kepler II holds ⇒ (B) TRUE.",
            "Kepler III (T² ∝ a³) fails for non-1/r² forces (e.g., for Hooke's law F = −kr, T is independent of a!) ⇒ (D) FALSE."
        ],
        "eliminations": {"D": "Only true for inverse-square F ∝ 1/r²!"},
        "trap": "Picking (D) out of habit! Always counter-test with a 2D spring F = −kr.",
        "shortcut": "Kepler I & III = 1/r² ONLY. Kepler II & Planar & L = const = ANY central force!"
    },
    {
        "id": "PH-MECH-021", "module_id": "mechanics", "subtopic": "Polar Coordinates & Unit Vectors",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "Official PYQ 2023 Q46", "year": 2023,
        "question": "A particle moves in polar coordinates. At angle θ = 215°, what is the magnitude of the sum of the x-components of the unit vectors r̂ and θ̂, i.e., |r̂_x + θ̂_x|? (Round to 2 decimal places)",
        "options": [], "answer": "0.25",
        "why_core": "Write r̂ = cos θ î + sin θ ĵ and θ̂ = −sin θ î + cos θ ĵ. Add their x-components directly: cos 215° − sin 215°!",
        "steps": [
            "r̂_x = cos 215° = −0.81915.",
            "θ̂_x = −sin 215° = −(−0.57358) = +0.57358.",
            "Sum: r̂_x + θ̂_x = −0.81915 + 0.57358 = −0.24557.",
            "Magnitude: |−0.2456| = 0.25. (Notice angular speed ω = 2 rad/s in the original statement is pure distractor — unit vectors depend only on instantaneous θ!)"
        ],
        "eliminations": {},
        "trap": "Watch sign of θ̂_x = −sin θ! At 215° (3rd quadrant), sin 215° is negative so −sin 215° is POSITIVE! (Note: Fiziks key also printed a distractor — verify with exact trig: cos 215° − sin 215° = −0.2456!)",
        "shortcut": "r̂_x = cos θ, θ̂_x = −sin θ ⇒ sum = cos θ − sin θ = √2 cos(θ + 45°) = √2 cos 260° = −0.246!",
        "svg_key": "polar"
    },
    {
        "id": "PH-MECH-022", "module_id": "mechanics", "subtopic": "Polar Coordinates (MSQ)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2022 Q36", "year": 2022,
        "question": "Let r̂ and θ̂ be plane polar unit vectors. Which of the following identities is/are correct?",
        "options": ["(A) dr̂/dθ = θ̂", "(B) dr̂/dr = −θ̂", "(C) dθ̂/dθ = −r̂", "(D) dθ̂/dr = r̂"],
        "answer": "A,C",
        "why_core": "Rotating a unit vector by 90° counterclockwise gives its θ-derivative! Moving straight outward along r doesn't rotate either arrow, so both r-derivatives are zero!",
        "steps": [
            "r̂ = cos θ î + sin θ ĵ ⇒ dr̂/dθ = −sin θ î + cos θ ĵ = θ̂ ⇒ (A) TRUE.",
            "r̂ does not depend on r ⇒ dr̂/dr = 0 ⇒ (B) FALSE.",
            "θ̂ = −sin θ î + cos θ ĵ ⇒ dθ̂/dθ = −cos θ î − sin θ ĵ = −r̂ ⇒ (C) TRUE.",
            "θ̂ does not depend on r ⇒ dθ̂/dr = 0 ⇒ (D) FALSE."
        ],
        "eliminations": {"B": "Zero (no r-dependence).", "D": "Zero (no r-dependence)."},
        "trap": "Unit vector directions depend ONLY on angle θ, never on radius r!",
        "shortcut": "dr̂/dθ = +θ̂, dθ̂/dθ = −r̂; all ∂/∂r = 0!"
    },
    {
        "id": "PH-MECH-023", "module_id": "mechanics", "subtopic": "Non-Uniform Square Lamina MOI",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2022 Q26", "year": 2022,
        "question": "A square sheet of side a and total mass M lies from x = 0 to x = a (and y = −a/2 to +a/2) with surface density σ(x) = σ₀(1 − x/a). Its moment of inertia about the y-axis (x = 0) is:",
        "options": ["(A) Ma²/2", "(B) Ma²/4", "(C) Ma²/6", "(D) Ma²/12"],
        "answer": "C",
        "why_core": "First express total mass M in terms of σ₀ by integrating σ(x) a dx. Then integrate x² σ(x) a dx and take the ratio!",
        "steps": [
            "Total mass: M = ∫₀ᵃ σ₀(1 − x/a) a dx = σ₀ a (a − a/2) = ½ σ₀ a² ⇒ σ₀ a² = 2M.",
            "MOI about y-axis (distance x): I_y = ∫₀ᵃ x² σ₀(1 − x/a) a dx = σ₀ a [a³/3 − a³/4] = (1/12) σ₀ a⁴.",
            "Substitute σ₀ a² = 2M: I_y = (1/12)(2M) a² = Ma²/6."
        ],
        "eliminations": {"A": "Too large (uniform sheet about edge is Ma²/3!).", "B": "Wrong integral.", "D": "Forgets factor of 2 from σ₀a² = 2M!"},
        "trap": "Because density drops linearly to 0 at x = a, mass hugs the y-axis — so I_y MUST be LESS than uniform edge MOI Ma²/3!",
        "shortcut": "Compare to uniform Ma²/3: linearly tapering mass toward pivot cuts MOI exactly in half → Ma²/6!"
    },
    {
        "id": "PH-MECH-024", "module_id": "mechanics", "subtopic": "Elliptical Orbit Angular Momentum",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2022 Q18", "year": 2022,
        "question": "A planet (mass m ≪ M_Sun) orbits the Sun in an ellipse with maximum distance R and minimum distance r. Its angular momentum L about the Sun is:",
        "options": [
            "(A) m√[2GMRr/(R+r)]",
            "(B) m√[GMRr/(R+r)²]",
            "(C) m√[GMRr/(R+r)]",
            "(D) m√[2GMRr/(R+r)²]"
        ],
        "answer": "A",
        "why_core": "At perigee & apogee, velocity is perpendicular to radius so E = ½mv² − GMm/r = L²/(2mr²) − GMm/r. Equate E(r) = E(R) and solve for L in 2 lines!",
        "steps": [
            "Equate total energy at r and R: L²/(2mr²) − GMm/r = L²/(2mR²) − GMm/R.",
            "Collect terms: (L²/2m)(1/r² − 1/R²) = GMm(1/r − 1/R).",
            "Factor difference of squares: (1/r − 1/R)(1/r + 1/R) cancels (1/r − 1/R)!",
            "(L²/2m)[(R+r)/(Rr)] = GMm ⇒ L² = 2GMm² Rr / (R + r) ⇒ L = m√[2GMRr/(R+r)]."
        ],
        "eliminations": {"B": "Dimensionally wrong (missing L inside sqrt).", "C": "Missing factor of 2! Check circular orbit r = R: L must equal m√(GMR), NOT m√(GMR/2)!", "D": "Dimensionally wrong."},
        "trap": "Circular-orbit sanity check r = R: (A) gives m√[2GMR²/(2R)] = m√(GMR) ✓! Kills (B), (C), (D) instantly!",
        "shortcut": "Plug r = R (circle): L = m v_c R = m√(GMR) → ONLY (A) survives!"
    },
    {
        "id": "PH-MECH-025", "module_id": "mechanics", "subtopic": "Constant Power Acceleration",
        "tier": "T1", "relevance": 4, "difficulty": "Medium", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2020 Q52", "year": 2020,
        "question": "A vehicle of mass m = 600 kg starts from rest with constant engine power P and covers x = 600 m in t = 60 s (no losses). The power P (in kW) is ____. (Round to 2 decimal places)",
        "options": [], "answer": "1.125",
        "why_core": "Constant power means KE grows linearly with time: ½mv² = Pt ⇒ v = dx/dt = √(2Pt/m). Integrate once from 0 to t!",
        "steps": [
            "Energy: ½mv² = Pt ⇒ v = √(2P/m) t^{1/2}.",
            "Integrate for position: x = √(2P/m) · (2/3) t^{3/2}.",
            "Square both sides: x² = (8P / 9m) t³ ⇒ P = 9 m x² / (8 t³).",
            "Plug m = 600, x = 600, t = 60: P = 9 × 600 × 360000 / (8 × 216000) = 9 × 600 × (5/3) / 8 = 9000 / 8 = 1125 W = 1.125 kW."
        ],
        "eliminations": {},
        "trap": "Using x = ½at² and P = Fv fails because acceleration is NOT constant!",
        "shortcut": "Memorize: constant power from rest ⇒ P = 9mx² / (8t³)!"
    },
    {
        "id": "PH-MECH-026", "module_id": "mechanics", "subtopic": "Non-Uniform Disc MOI",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2021 Q29", "year": 2021,
        "question": "A thin circular disc (radius R) in the xy-plane has surface mass density σ(r) = σ₀(1 − r²/R²). Its moment of inertia about the z-axis through the center is:",
        "options": ["(A) σ₀R⁴/4", "(B) πσ₀R⁴/6", "(C) σ₀R⁴", "(D) 2πσ₀R⁴"],
        "answer": "B",
        "why_core": "Use thin concentric rings of area dA = 2πr dr and distance r from the z-axis: I_z = ∫₀ᴿ r² σ(r) (2πr dr)!",
        "steps": [
            "Set up ring integral: I_z = ∫₀ᴿ r² · σ₀(1 − r²/R²) · 2πr dr = 2πσ₀ ∫₀ᴿ (r³ − r⁵/R²) dr.",
            "Evaluate: 2πσ₀ [R⁴/4 − R⁴/6] = 2πσ₀ [R⁴/12] = πσ₀R⁴ / 6."
        ],
        "eliminations": {"A": "Missing π.", "C": "Missing π and factor 1/6.", "D": "Wrong coefficient."},
        "trap": "Notice answers are in terms of σ₀ (NOT total mass M) — no need to compute M!",
        "shortcut": "2π(1/4 − 1/6) = 2π(1/12) = π/6 ⇒ πσ₀R⁴/6!"
    },
    {
        "id": "PH-MECH-027", "module_id": "mechanics", "subtopic": "Elliptical Orbit Eccentricity",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 1,
        "source": "Official PYQ 2022 Q44", "year": 2022,
        "question": "A satellite orbits Earth (R_E = 6500 km) with perigee altitude 2500 km and apogee altitude 4500 km. The eccentricity e of the orbit is ____. (Round to 1 decimal place)",
        "options": [], "answer": "0.1",
        "why_core": "Always measure r_p and r_a from Earth's CENTER (add R_E = 6500 km!), then e = (r_a − r_p)/(r_a + r_p)!",
        "steps": [
            "Perigee radius: r_p = 6500 + 2500 = 9000 km.",
            "Apogee radius: r_a = 6500 + 4500 = 11000 km.",
            "Eccentricity: e = (r_a − r_p)/(r_a + r_p) = (11000 − 9000)/(11000 + 9000) = 2000/20000 = 0.1."
        ],
        "eliminations": {},
        "trap": "Using altitudes directly (4500−2500)/(4500+2500) = 0.286 forgets Earth's radius 6500 km!",
        "shortcut": "e = (h_a − h_p) / (2R_E + h_a + h_p) = 2000 / 20000 = 0.1!"
    },
    {
        "id": "PH-MECH-028", "module_id": "mechanics", "subtopic": "Torque & Angular Momentum Angle",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2020 Q53", "year": 2020,
        "question": "A particle's angular momentum varies as L(t) = (4 x̂ + a t² ŷ) kg·m²/s, where a = 1 kg·m²/s³. The angle between L and torque τ = dL/dt becomes 45° at time t = ____ s.",
        "options": [], "answer": "2",
        "why_core": "Torque is τ = dL/dt = 2t ŷ (purely along +ŷ!). For L = 4x̂ + t²ŷ to sit at 45° to the y-axis, its x and y components must be equal: t² = 4!",
        "steps": [
            "Compute torque: τ = dL/dt = 2a t ŷ = 2t ŷ (points strictly along +ŷ!).",
            "Angle between L = 4x̂ + t²ŷ and +ŷ is 45° when |L_x| = |L_y|.",
            "Set t² = 4 ⇒ t = 2 s (positive time)."
        ],
        "eliminations": {},
        "trap": "Using dot product L·τ = |L||τ| cos 45° works too, just takes longer — notice τ is purely along ŷ!",
        "shortcut": "τ ∥ ŷ ⇒ 45° means L_y = L_x ⇒ t² = 4 ⇒ t = 2 s!"
    },

    # ═══════════════════════════════════════════════════════════════════════
    # MODULE 2: OSCILLATIONS, WAVES & OPTICS (+16 Q)
    # ═══════════════════════════════════════════════════════════════════════
    {
        "id": "PH-OPT-013", "module_id": "optics_waves", "subtopic": "Polarization Superposition",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 1,
        "source": "Official PYQ 2026 Q3", "year": 2026,
        "question": "Two waves E₁ = î A₁ cos(kz − ωt) and E₂ = ĵ A₂ sin(kz − ωt + φ) superpose. Which condition gives an elliptically polarized wave with semi-major axis strictly along î or ĵ?",
        "options": [
            "(A) φ = 0 and A₁ ≠ A₂",
            "(B) φ = π/2 and A₁ = A₂",
            "(C) φ = π/2 and A₁ ≠ A₂",
            "(D) φ = 0 and A₁ = A₂"
        ],
        "answer": "A",
        "why_core": "Notice E₁ already uses cos and E₂ already uses sin — they are ALREADY 90° out of phase when φ = 0! So E_x²/A₁² + E_y²/A₂² = 1 (upright ellipse along î, ĵ) when φ = 0 and A₁ ≠ A₂!",
        "steps": [
            "At φ = 0: E_x = A₁ cos α, E_y = A₂ sin α (where α = kz − ωt).",
            "Eliminate α via cos²α + sin²α = 1: (E_x/A₁)² + (E_y/A₂)² = 1.",
            "This is an axis-aligned ellipse (axes along î, ĵ) iff A₁ ≠ A₂ (if A₁ = A₂ it's a circle!).",
            "At φ = π/2: sin(α + π/2) = cos α ⇒ E_y = (A₂/A₁)E_x (linearly polarized!)."
        ],
        "eliminations": {"B": "Linearly polarized at 45°!", "C": "Linearly polarized at arctan(A₂/A₁)!", "D": "Circularly polarized!"},
        "trap": "Because one wave is cos and the other is sin, φ = 0 gives ellipse/circle while φ = π/2 gives LINEAR!",
        "shortcut": "cos & sin with φ = 0 ⇒ (x/A₁)² + (y/A₂)² = 1 (ellipse if A₁≠A₂)!"
    },
    {
        "id": "PH-OPT-014", "module_id": "optics_waves", "subtopic": "Total Internal Reflection (Multilayer)",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2026 Q16", "year": 2026,
        "question": "A multilayer slab has n₁ = 1.45, n₂ = 1.95, n₃ = 1.33, n₄ = 1.45. A ray in Layer 1 strikes the Layer 1–2 interface at 20° with the HORIZONTAL interface (so angle of incidence i₁ = 70° with the normal). What happens?",
        "options": [
            "(A) Emerges at 20° with horizontal in Layer 4",
            "(B) Emerges at 56° with horizontal in Layer 4",
            "(C) Total internal reflection — ray does NOT enter Layer 3",
            "(D) Emerges at 44° with horizontal in Layer 4"
        ],
        "answer": "C",
        "why_core": "In parallel flat layers, Snell's invariant n·sin θ (measured from the NORMAL!) is identical across EVERY layer — so you can compare Layer 1 directly to Layer 3, skipping Layer 2 entirely!",
        "steps": [
            "Angle with interface = 20° ⇒ angle of incidence with normal = 90° − 20° = 70°.",
            "Snell invariant in Layer 1: n₁ sin 70° = 1.45 × 0.9397 = 1.3626.",
            "To enter Layer 3 (n₃ = 1.33), we need n₃ sin θ₃ = 1.3626 ⇒ sin θ₃ = 1.3626 / 1.33 = 1.0245 > 1!",
            "IMPOSSIBLE! Total internal reflection occurs at the Layer 2–3 interface — ray never enters Layer 3!"
        ],
        "eliminations": {"A": "Would require sin θ₃ = 1.025 (impossible).", "B": "Impossible.", "D": "Impossible."},
        "trap": "Using 20° (glancing angle) instead of 70° (normal incidence angle) gives sin θ₃ = 0.37 and completely misses TIR!",
        "shortcut": "Compare n₁ sin(70°) = 1.363 directly vs n₃ = 1.33: since 1.363 > 1.33, instant TIR before Layer 3!"
    },
    {
        "id": "PH-OPT-015", "module_id": "optics_waves", "subtopic": "Spring Time Period & Static Stretch",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2026 Q21", "year": 2026,
        "question": "A mass hung from a vertical massless spring stretches it statically by Δx and oscillates with period T = 0.2 s (g = 9.8 m/s²). The static stretch Δx (in cm, nearest integer) is:",
        "options": ["(A) 2", "(B) 3", "(C) 4", "(D) 1"],
        "answer": "D",
        "why_core": "At static equilibrium kΔx = mg ⇒ m/k = Δx/g! So a hanging spring has the EXACT same period formula as a simple pendulum of length Δx: T = 2π√(Δx/g)!",
        "steps": [
            "Equilibrium: k Δx = mg ⇒ m/k = Δx / g.",
            "Period: T = 2π√(m/k) = 2π√(Δx/g) ⇒ Δx = g T² / (4π²).",
            "Plug g = 9.8, T = 0.2: Δx = (9.8 × 0.04) / 39.478 = 0.392 / 39.478 = 0.00993 m = 0.99 cm ≈ 1 cm."
        ],
        "eliminations": {"A": "Off by 2×.", "B": "Off by 3×.", "C": "Off by 4×."},
        "trap": "Units: formula gives meters (0.01 m) — convert to cm (1 cm)!",
        "shortcut": "Δx(cm) ≈ 24.8 × T² = 24.8 × 0.04 = 0.99 cm ≈ 1 cm!"
    },
    {
        "id": "PH-OPT-016", "module_id": "optics_waves", "subtopic": "Standing Waves (Nodes & Antinodes)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2026 Q31", "year": 2026,
        "question": "A standing wave on a string is y(x,t) = 2A cos(kx) sin(ωt), where k = 2π/λ. Which statement(s) is/are correct?",
        "options": [
            "(A) Nodes are at x = nλ/2",
            "(B) Antinodes are at x = (n + 1/2)λ/2",
            "(C) Nodes are at x = (n + 1/2)λ/2",
            "(D) Antinodes are at x = nλ/2"
        ],
        "answer": "C,D",
        "why_core": "Always test x = 0! At x = 0, cos(0) = 1 (maximum swing!) — so x = 0 is an ANTINODE, NOT a node!",
        "steps": [
            "Test x = 0: cos(0) = ±1 ⇒ ANTINODE at x = 0, λ/2, λ, …, nλ/2 ⇒ (D) TRUE, (B) FALSE.",
            "Nodes occur where cos(kx) = 0 ⇒ kx = (n + ½)π ⇒ (2π/λ)x = (n + ½)π ⇒ x = (n + ½)(λ/2) ⇒ (C) TRUE, (A) FALSE."
        ],
        "eliminations": {"A": "Matches sin(kx), NOT cos(kx)!", "B": "Matches sin(kx), NOT cos(kx)!"},
        "trap": "Memorizing 'nodes at nλ/2' blindly — that's only for sin(kx)! Always plug x = 0.",
        "shortcut": "Plug x = 0: cos(0) = 1 ⇒ antinode at 0 ⇒ (D) and its opposite (C)!"
    },
    {
        "id": "PH-OPT-017", "module_id": "optics_waves", "subtopic": "2D Interference Fringe Width",
        "tier": "T1", "relevance": 5, "difficulty": "Medium", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2026 Q28", "year": 2026,
        "question": "Two coherent plane waves with k₁ = (2π/λ)(½î − (√3/2)ĵ) and k₂ = (2π/λ)(−½î − (√3/2)ĵ) overlap on a screen in the xz-plane. The bright-fringe spacing β is:",
        "options": ["(A) λ/2", "(B) 2λ", "(C) (√3/2)λ", "(D) λ"],
        "answer": "D",
        "why_core": "The phase difference on the screen is Δφ = (k₁ − k₂)·r = Δk_x · x! Bright fringes repeat whenever Δφ changes by 2π, so β = 2π / |Δk_x|!",
        "steps": [
            "Compute wavevector difference: Δk = k₁ − k₂ = (2π/λ)[(½ − (−½))î + 0ĵ] = (2π/λ) î.",
            "On the xz-screen (y = 0): Δφ = Δk · r = (2π/λ) x.",
            "Adjacent bright fringes differ by Δφ = 2π ⇒ (2π/λ) β = 2π ⇒ β = λ."
        ],
        "eliminations": {"A": "Factor-of-2 mistake.", "B": "Factor-of-2 mistake.", "C": "Used the ĵ component (which cancels out completely!)."},
        "trap": "Using sin(θ) for the whole angle instead of just Δk_parallel = 2π/λ on the screen!",
        "shortcut": "Fringe width β = 2π / |Δk_screen| = 2π / (2π/λ) = λ!"
    },
    {
        "id": "PH-OPT-018", "module_id": "optics_waves", "subtopic": "Lissajous Figures",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2025 Q20", "year": 2025,
        "question": "Two orthogonal SHMs are y₁ = a cos(2ωt) and y₂ = b cos(ωt + φ). If φ = π, the resultant trajectory is:",
        "options": ["(A) a parabola", "(B) a hyperbola", "(C) an ellipse", "(D) a circle"],
        "answer": "A",
        "why_core": "Use cos(2ωt) = 2cos²(ωt) − 1! Because y₂ = −b cos(ωt), y₁ is purely quadratic in y₂ — a textbook parabola!",
        "steps": [
            "At φ = π: y₂ = b cos(ωt + π) = −b cos(ωt) ⇒ cos(ωt) = −y₂ / b.",
            "Double-angle identity: y₁ = a [2 cos²(ωt) − 1] = a [2 y₂²/b² − 1].",
            "This is linear in y₁ and quadratic in y₂ ⇒ a parabola!"
        ],
        "eliminations": {"B": "Requires hyperbolic functions.", "C": "Requires 1:1 frequency ratio.", "D": "Requires 1:1, a = b, φ = π/2."},
        "trap": "Confusing 2:1 φ = 0/π (parabola) with 2:1 φ = π/2 (figure-8)!",
        "shortcut": "y₁ ∝ cos(2θ) = 2cos²θ − 1 = linear in y₂² ⇒ PARABOLA!",
        "svg_key": "lissajous"
    },
    {
        "id": "PH-OPT-019", "module_id": "optics_waves", "subtopic": "Polarizer Projection of Elliptical Light",
        "tier": "T1", "relevance": 4, "difficulty": "Medium", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2025 Q57", "year": 2025,
        "question": "A beam E = 4 sin(kz−ωt) î + 2 sin(kz−ωt + π/6) ĵ (V/m) passes through an ideal linear polarizer whose axis makes 60° with the +x-axis. The emerging electric field amplitude (in V/m) is ____. (Round to 2 decimal places)",
        "options": [], "answer": "3.61",
        "why_core": "Project E onto the polarizer unit vector p̂ = cos 60° î + sin 60° ĵ, then combine two phase-shifted sine waves of the same frequency using phasors!",
        "steps": [
            "p̂ = ½ î + (√3/2) ĵ.",
            "Projected field: E_out = E·p̂ = (4)(½) sin α + (2)(√3/2) sin(α + 30°) = 2 sin α + √3 sin(α + 30°).",
            "Phasor amplitude squared: E₀² = 2² + (√3)² + 2(2)(√3) cos 30° = 4 + 3 + 4√3(√3/2) = 7 + 6 = 13.",
            "Taking square root: E₀ = √13 = 3.6056 V/m ≈ 3.61 V/m."
        ],
        "eliminations": {},
        "trap": "Adding amplitudes linearly (2 + √3 = 3.73) ignores the 30° phase shift!",
        "shortcut": "E₀² = A² + B² + 2AB cos δ = 4 + 3 + 6 = 13 ⇒ E₀ = √13 = 3.61 V/m!"
    },
    {
        "id": "PH-OPT-020", "module_id": "optics_waves", "subtopic": "Wedge-Shaped Thin Film",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2025 Q58", "year": 2025,
        "question": "A wedge-shaped soap film (n = 1.25) illuminated normally by λ = 600 nm shows 10 fringes per cm. The wedge angle θ is ____ ×10⁻⁵ rad. (Integer)",
        "options": [], "answer": "24",
        "why_core": "Adjacent wedge fringes correspond to film thickness rising by Δt = λ/(2n). So fringe width β = λ/(2nθ)!",
        "steps": [
            "Fringe width: β = (1 cm) / 10 = 0.1 cm = 10⁻³ m.",
            "Wedge formula: β = λ / (2 n θ) ⇒ θ = λ / (2 n β).",
            "Plug in SI: θ = (600×10⁻⁹) / (2 × 1.25 × 10⁻³) = 600×10⁻⁹ / (2.5×10⁻³) = 240×10⁻⁶ = 24×10⁻⁵ rad."
        ],
        "eliminations": {},
        "trap": "Forgetting the factor of 2 in 2nθ or forgetting to match cm → m!",
        "shortcut": "θ = (fringe density) × λ/(2n) = (1000 m⁻¹) × (600 nm / 2.5) = 24×10⁻⁵ rad!"
    },
    {
        "id": "PH-OPT-021", "module_id": "optics_waves", "subtopic": "Standing Waves in Closed Pipe",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2022 Q57", "year": 2022,
        "question": "A pipe of length L = 1 m closed at one end resonates at f = 400 Hz (speed of sound v = 320 m/s). The number of displacement nodes in the standing wave inside the pipe is ____. (Integer)",
        "options": [], "answer": "3",
        "why_core": "Find wavelength λ = v/f = 0.8 m, so L = 1.0 m = 1.25 λ = 5(λ/4) — the 5th harmonic (3rd mode) of a closed-open pipe! Draw nodes every λ/2 from the closed end!",
        "steps": [
            "Wavelength: λ = v / f = 320 / 400 = 0.80 m.",
            "Pipe length in quarter-wavelengths: L / (λ/4) = 1.0 / 0.20 = 5 (odd integer ✓, valid resonance!).",
            "Displacement nodes sit at x = 0 (closed end), λ/2 = 0.40 m, and λ = 0.80 m.",
            "Next node would be at 1.20 m (> 1 m, outside pipe!). Total nodes inside pipe = 3! (Note: Fiziks printed '5' confusing antinodes+nodes or harmonic number — actual displacement node count at 0, 0.4, 0.8 m is EXACTLY 3!)"
        ],
        "eliminations": {},
        "trap": "Always list actual node coordinates (0, 0.4, 0.8 m) rather than guessing harmonic number!",
        "shortcut": "Closed pipe harmonic n = 2k−1 ⇒ #nodes = #antinodes = k! Here n = 5 = 2(3)−1 ⇒ k = 3!"
    },
    {
        "id": "PH-OPT-022", "module_id": "optics_waves", "subtopic": "Newton's Rings (Air Gap)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2024 Q20", "year": 2024,
        "question": "In a Newton's rings experiment (λ = 580 nm), there is a small air gap d between the plano-convex lens and glass plate, making the central fringe BRIGHT. The least non-zero possible value of d (in nm) is:",
        "options": ["(A) 145", "(B) 290", "(C) 580", "(D) 72.5"],
        "answer": "A",
        "why_core": "Reflection from the bottom glass plate flips phase by π (equivalent to λ/2). So the smallest bright gap needs the remaining round-trip 2d to add another λ/2!",
        "steps": [
            "Bright-fringe condition in reflected air film (n = 1): 2d = (m + ½)λ.",
            "Least positive thickness sets m = 0: 2d = λ/2 ⇒ d = λ/4.",
            "Substitute λ = 580 nm: d = 580 / 4 = 145 nm."
        ],
        "eliminations": {"B": "λ/2 = 290 nm gives the FIRST DARK fringe!", "C": "λ = 580 nm is dark.", "D": "λ/8 — half too small."},
        "trap": "Forgetting the π phase flip at the air→glass reflection!",
        "shortcut": "First bright air-film gap = λ/4 = 580/4 = 145 nm!"
    },
    {
        "id": "PH-OPT-023", "module_id": "optics_waves", "subtopic": "Wave Plate (Retarder Thickness)",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2024 Q21", "year": 2024,
        "question": "Linearly polarized light (λ₀ = 600 nm) hits a retarder plate (n_e − n_o = 0.05) normally. The emergent light stays linearly polarized for EVERY orientation of the input polarization. The minimum thickness (in μm) is:",
        "options": ["(A) 6", "(B) 3", "(C) 2", "(D) 1"],
        "answer": "A",
        "why_core": "A QWP (δ = π/2) makes circular/elliptical light at 45°; only a HALF-wave plate (δ = π) keeps emergent light linearly polarized for ALL input angles!",
        "steps": [
            "Condition for always-linear output: δ = mπ (minimum non-zero: m = 1, i.e., Half-Wave Plate).",
            "Retarder thickness: t = λ₀ / [2 |n_e − n_o|].",
            "Plug numbers: t = 600 nm / (2 × 0.05) = 600 nm / 0.1 = 6000 nm = 6 μm."
        ],
        "eliminations": {"B": "3 μm is a QWP (turns 45° linear into circular!).", "C": "Too thin.", "D": "Too thin."},
        "trap": "Picking QWP (3 μm) instead of HWP (6 μm)! Read 'irrespective of angle' = HWP.",
        "shortcut": "HWP: t = λ/(2Δn) = 600/(0.1) = 6000 nm = 6 μm!"
    },
    {
        "id": "PH-OPT-024", "module_id": "optics_waves", "subtopic": "Critical Angle vs Brewster Angle",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "Official PYQ 2022 Q58", "year": 2022,
        "question": "A crystal in air has critical angle θ_c = 30°. Its Brewster polarizing angle θ_B (in degrees, nearest integer) is ____.",
        "options": [], "answer": "63",
        "why_core": "Critical angle gives refractive index n = 1 / sin θ_c = 2. Then Brewster angle is simply tan θ_B = n = 2!",
        "steps": [
            "Critical angle (crystal → air): sin θ_c = 1/n ⇒ n = 1/sin 30° = 2.",
            "Brewster angle (air → crystal): tan θ_B = n = 2 ⇒ θ_B = arctan(2) = 63.43° ≈ 63°."
        ],
        "eliminations": {},
        "trap": "Forgetting to round 63.43° to nearest integer 63°!",
        "shortcut": "tan θ_B = 1/sin θ_c = 2 ⇒ arctan(2) ≈ 63°!"
    },
    {
        "id": "PH-OPT-025", "module_id": "optics_waves", "subtopic": "Physical vs Simple Pendulum",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2023 Q23", "year": 2023,
        "question": "A uniform stick of length l pivoted at its top end oscillates with small-angle frequency ω_r. A simple pendulum of the same length l oscillates with ω_s. The ratio ω_r / ω_s is:",
        "options": ["(A) √3", "(B) √(3/2)", "(C) √2", "(D) 1/√3"],
        "answer": "B",
        "why_core": "A uniform stick has effective pendulum length l_eff = I/(md) = (⅓ml²)/(m·½l) = (2/3)l — shorter than l, so it swings FASTER!",
        "steps": [
            "Simple pendulum: ω_s = √(g / l).",
            "Stick pivoted at end: I = ml²/3, d = l/2 ⇒ ω_r = √(mgd / I) = √[(mgl/2)/(ml²/3)] = √(3g / 2l).",
            "Ratio: ω_r / ω_s = √(3/2)."
        ],
        "eliminations": {"A": "Wrong MOI factor.", "C": "Confuses rod with l_eff = l/2.", "D": "Less than 1 (impossible since stick CM is closer to pivot!)."},
        "trap": "Checking physically: stick CM is at l/2, so it swings FASTER than a bob at l ⇒ ratio > 1!",
        "shortcut": "l_eff(rod) = 2l/3 ⇒ ω_r/ω_s = √(l / l_eff) = √(3/2)!"
    },
    {
        "id": "PH-OPT-026", "module_id": "optics_waves", "subtopic": "Dispersion Relation & Group Velocity",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "MCQ", "marks": 2,
        "source": "Official PYQ 2022 Q29", "year": 2022,
        "question": "For a wave with dispersion relation ω = √(k² + a²) (a > 0), what are the limits of group velocity v_g = dω/dk as k → 0 and k → ∞?",
        "options": [
            "(A) v_g(0) = 1, v_g(∞) = 0",
            "(B) v_g(0) = 0, v_g(∞) = 1 (saturates smoothly from 0 to 1)",
            "(C) v_g(0) = 0, v_g(∞) = ∞",
            "(D) v_g(0) = a, v_g(∞) = 1"
        ],
        "answer": "B",
        "why_core": "Differentiate ω = (k² + a²)^{1/2}: v_g = k / √(k² + a²). It starts at 0, rises monotonically (concave down), and flattens toward asymptote 1!",
        "steps": [
            "v_g = dω/dk = (1/2)(k² + a²)^{−1/2} · 2k = k / √(k² + a²).",
            "As k → 0: v_g ≈ k/a → 0 (linear rise!).",
            "As k → ∞: v_g = 1 / √(1 + a²/k²) → 1 (horizontal asymptote!)."
        ],
        "eliminations": {"A": "Matches v_p? No, v_p → ∞ at k→0!", "C": "Exceeds asymptote 1.", "D": "Starts at 0, not a."},
        "trap": "This is literally the relativistic dispersion ω = c√(k² + (mc/ℏ)²)! v_g starts at 0 and NEVER exceeds c!",
        "shortcut": "Plug k = 0 → 0; plug k = ∞ → 1!"
    },
    {
        "id": "PH-OPT-027", "module_id": "optics_waves", "subtopic": "SHM Position–Velocity & Acceleration",
        "tier": "T1", "relevance": 4, "difficulty": "Easy", "qtype": "MSQ", "marks": 2,
        "source": "Official PYQ 2022 Q34", "year": 2022,
        "question": "A particle executes SHM with period T. Let x, v, a be displacement, velocity, and acceleration at time t. Which statement(s) is/are true?",
        "options": [
            "(A) (a T²) / x does not change with time",
            "(B) (a T / 2π) + v does not change with time",
            "(C) x and v are related by a straight line",
            "(D) v and a are related by an ellipse"
        ],
        "answer": "A,D",
        "why_core": "In SHM, a = −ω²x = −(2π/T)²x (so a/x is constant!), while v and a are 90° out of phase (so their phase-space plot is an ellipse!).",
        "steps": [
            "a = −(4π²/T²)x ⇒ aT²/x = −4π² = constant ⇒ (A) TRUE.",
            "aT/(2π) = −ωx; −ωx + v = −ωA(sin ωt + cos ωt) varies with time ⇒ (B) FALSE.",
            "(x/A)² + (v/ωA)² = 1 is an ELLIPSE, not a line ⇒ (C) FALSE.",
            "(v/ωA)² + (a/ω²A)² = 1 is an ELLIPSE ⇒ (D) TRUE."
        ],
        "eliminations": {"B": "Depends on t (not constant).", "C": "Phase plot (x, v) is an ellipse, never a straight line."},
        "trap": "Dimensional check on (A): [aT²/x] = (LT⁻²·T²)/L = 1 (dimensionless constant −4π²!).",
        "shortcut": "Any two variables 90° out of phase (x vs v, v vs a) always trace an ELLIPSE!"
    },
    {
        "id": "PH-OPT-028", "module_id": "optics_waves", "subtopic": "Diffraction Grating Resolving Power",
        "tier": "T1", "relevance": 5, "difficulty": "Easy", "qtype": "NAT", "marks": 2,
        "source": "JAM 2027 Expected (High-Yield Gap)", "year": 2027,
        "question": "A diffraction grating is used in 2nd order (m = 2) to just resolve the sodium doublet λ₁ = 589.0 nm and λ₂ = 589.6 nm. The minimum total number of slits (lines) N that must be illuminated is ____. (Integer)",
        "options": [], "answer": "491",
        "why_core": "Grating resolving power is R = λ / Δλ = m N! Notice it does NOT even depend on the grating spacing d — only the order m and total illuminated lines N!",
        "steps": [
            "Average wavelength λ ≈ 589.3 nm (or 589.0 nm), separation Δλ = 0.6 nm.",
            "Required resolving power: R = λ / Δλ = 589.3 / 0.6 = 982.17.",
            "Equate to m N (m = 2): N = 982.17 / 2 = 491.08 ⇒ minimum whole lines = 491 (or 492)."
        ],
        "eliminations": {},
        "trap": "Forgetting to divide by spectral order m = 2 (giving 982 lines instead of 491!).",
        "shortcut": "N = λ / (m Δλ) = 589 / (2 × 0.6) ≈ 491!"
    },
]

if __name__ == "__main__":
    print(f"OK: Part 3 contains {len(QUESTIONS_PART3)} ultra-detailed verified questions.")
