# -*- coding: utf-8 -*-
"""
Complete Dual-Mode Notes Book for IIT JAM 2027 Physics (PH).
Every concept has BOTH:
  - simple: Extremely simple, intuition-first wording & everyday analogy
  - standard: Rigorous B.Sc./textbook exam phrasing, exact equations & conditions
  - trap: The #1 mistake or edge case JAM loves to test
Plus comparison tables, SVG visual diagram keys, and Formula Lock cards.
Ordered strictly by Weightage & ROI Priority (#1 -> #8).
"""

NOTES_MODULES = [
    {
        "module_id": "mechanics",
        "title": "Mechanics & General Properties of Matter",
        "priority_rank": 1,
        "summary": "Highest volume unit in JAM Physics (16.1%, ~9.7 Q/paper). Master coordinate kinematics, central forces, variable mass, collisions, rigid-body moments of inertia, and fluid mechanics.",
        "svg_keys": ["polar"],
        "concepts": [
            {
                "topic": "Coordinate Systems & Rotating Frames",
                "simple": "When a particle moves along a curved path, the ruler arrows (r̂, θ̂) spin with it! Because the arrows themselves turn, you get extra acceleration pieces: one pulls inward (centripetal, −rθ̇²) and one sideways (Coriolis, 2ṙθ̇) — just like trying to walk straight on a spinning merry-go-round.",
                "standard": "In plane polar coordinates (r, θ), dr̂/dθ = θ̂ and dθ̂/dθ = −r̂. Therefore r = r r̂, v = ṙ r̂ + rθ̇ θ̂, and a = (r̈ − rθ̇²) r̂ + (rθ̈ + 2ṙθ̇) θ̂. In cylindrical coordinates (ρ, φ, z), add z̈ ẑ. In a frame rotating at constant Ω, a_inertial = a_rot + 2Ω × v_rot + Ω × (Ω × r), giving fictitious forces F_cor = −2m(Ω × v_rot) and F_cent = −mΩ × (Ω × r).",
                "trap": "Coriolis force acts only when the particle moves relative to the rotating frame (v_rot ≠ 0). In JAM 2026 Q33, mr̈ and mrθ̈ are kinematic terms, while centrifugal & Coriolis terms are fictitious!"
            },
            {
                "topic": "Central Forces, Effective Potential & Kepler's Laws",
                "simple": "A central force always pulls straight toward (or pushes away from) one fixed point — like gravity from the Sun. Because it never pushes sideways, it cannot twist the orbit: the angular momentum stays locked forever, forcing the planet to stay flat in one plane and sweep equal pie slices in equal times.",
                "standard": "For F(r) = f(r) r̂, torque τ = r × F = 0 ⇒ L = mr²θ̇ = const (vector!). Hence motion is planar and dA/dt = L/(2m) = const (Kepler II). Radial motion reduces to 1D in U_eff(r) = U(r) + L²/(2mr²). Circular orbit radius r₀ satisfies U_eff'(r₀) = 0; stable iff U_eff''(r₀) > 0. For U = −GMm/r: ellipse has semi-major axis a = (r_min + r_max)/2, eccentricity e = (r_max − r_min)/(r_max + r_min), L = m√(2GMr_min r_max/(r_min + r_max)), E = −GMm/(2a), T² = (4π²/GM)a³ (Kepler III holds ONLY for 1/r² force!).",
                "trap": "Kepler's 1st & 3rd laws require inverse-square force (1/r²). Kepler's 2nd law (equal areas) & planar motion hold for ANY central force! Always check this in MSQs (JAM 2023 Q40)."
            },
            {
                "topic": "Variable Mass Systems & Collisions",
                "simple": "When a rocket burns fuel or you yank a chain off the floor, the force has to do TWO jobs: hold/push the existing mass, AND instantly accelerate the brand-new bits of mass that just joined the ride. In elastic collisions of equal masses in 2D, the two balls always split at a crisp 90° angle (just like billiards!).",
                "standard": "Rocket/chain thrust equation: F_ext = m(dv/dt) − v_rel(dm/dt). Lifting a chain of linear density ρ vertically at constant speed v: at height H, weight = ρgH and momentum rate = ρv², so F = ρ(gH + v²). For elastic collision of m₁ = m₂ with m₂ initially at rest (non-head-on): p₁ = p₁' + p₂' and p₁² = p₁'² + p₂'² ⇒ p₁' · p₂' = 0 (angle = 90° always!). Coefficient of restitution e = (v₂ − v₁)/(u₁ − u₂); for inelastic collision, ΔK_lost = ½μ(1 − e²)(u₁ − u₂)².",
                "trap": "In a completely inelastic collision of two equal masses, the center-of-mass kinetic energy ½Mv_cm² is NEVER lost — only the relative kinetic energy vanishes!"
            },
            {
                "topic": "Rigid Body Motion, Inertia Tensor & Principal Axes",
                "simple": "Moment of inertia (I) measures how stubbornly an object resists spinning — mass far from the spin axis makes it way harder to turn. Parallel-axis theorem lets you slide an axis away from the center of mass (+Md²); perpendicular-axis theorem only works for flat 2D sheets (I_z = I_x + I_y).",
                "standard": "Inertia tensor components: I_ii = ∑m(r² − x_i²), products of inertia I_ij = −∑m x_i x_j (i ≠ j). Parallel-axis theorem: I = I_cm + Md². Perpendicular-axis theorem (planar lamina in xy-plane only): I_z = I_x + I_y. Principal moments λ₁, λ₂, λ₃ are eigenvalues of the symmetric matrix I, with orthogonal principal axes where I_ij = 0 (i ≠ j). Pure rolling on incline of angle α: a = g sin α / (1 + I_cm/(MR²)).",
                "trap": "For non-uniform rods/discs (e.g., λ(x) = 3Mx²/L³, σ(r) = σ₀(1−r²/R²)), NEVER use uniform formulas — always integrate ∫r² dm and first verify the mass M = ∫dm!"
            },
            {
                "topic": "Fluid Mechanics: Continuity, Euler & Bernoulli",
                "simple": "Squeeze a garden hose and the water speeds up (continuity) while its sideways pressure drops (Bernoulli). Water shooting out of a hole at depth h hits the same speed as if you dropped a marble from height h (Torricelli: √2gh).",
                "standard": "For steady, incompressible, non-viscous, irrotational flow: (1) Continuity: A₁v₁ = A₂v₂. (2) Bernoulli: P + ½ρv² + ρgh = const along a streamline. (3) Torricelli efflux from depth (h − h₁): v = √(2g(h − h₁)), range on ground D = 2√(h₁(h − h₁)), max range D_max = h at h₁ = h/2. Force/pressure of a jet stopping on a flat plate: F = ρAv², pressure P = ρv² (note: NOT ½ρv² — momentum hits at rate ρAv·v!).",
                "trap": "When a fluid jet strikes a flat plate and spreads sideways (JAM 2023 Q25), pressure = ρv_impact² (using speed AFTER falling height Δy: v² = v₀² + 2gΔy), NOT Bernoulli's ½ρv²!"
            }
        ],
        "tables": [
            {
                "caption": "Quick-Recall Moments of Inertia (about CM, mass M)",
                "headers": ["Body", "Axis", "I_cm", "Roll Factor I/(MR²)"],
                "rows": [
                    ["Thin Rod (L)", "Perp. center / end", "ML²/12  |  ML²/3", "—"],
                    ["Ring / Hollow Cylinder (R)", "Symmetry axis", "MR²", "1"],
                    ["Disc / Solid Cylinder (R)", "Symmetry axis", "MR²/2", "1/2"],
                    ["Hollow Sphere (R)", "Diameter", "2MR²/3", "2/3"],
                    ["Solid Sphere (R)", "Diameter", "2MR²/5", "2/5"],
                    ["Square Lamina (a)", "Perp. center / edge", "Ma²/6  |  Ma²/3 (about y-axis at side)", "—"],
                ]
            },
            {
                "caption": "Velocity & Acceleration Across Coordinate Systems",
                "headers": ["System", "Position r", "Velocity v", "Radial / Transverse a"],
                "rows": [
                    ["Cartesian (x,y,z)", "xî + yĵ + zk̂", "ẋî + ẏĵ + żk̂", "ẍî + ÿĵ + z̈k̂"],
                    ["Polar (r,θ)", "r r̂", "ṙ r̂ + rθ̇ θ̂", "(r̈ − rθ̇²)r̂ + (rθ̈ + 2ṙθ̇)θ̂"],
                    ["Cylindrical (ρ,φ,z)", "ρ ρ̂ + z ẑ", "ρ̇ ρ̂ + ρφ̇ φ̂ + ż ẑ", "(ρ̈ − ρφ̇²)ρ̂ + (ρφ̈ + 2ρ̇φ̇)φ̂ + z̈ ẑ"],
                ]
            }
        ],
        "formula_card": [
            "a_polar = (r̈ − rθ̇²) r̂ + (rθ̈ + 2ṙθ̇) θ̂",
            "F_cor = −2m(Ω × v_rot),  F_cent = −mΩ × (Ω × r)",
            "U_eff(r) = U(r) + L²/(2mr²),  T² = (4π²/GM) a³",
            "e = (r_max − r_min)/(r_max + r_min),  L = m√(2GM r_min r_max/(r_min + r_max))",
            "P + ½ρv² + ρgh = const  |  v_efflux = √(2gΔh)  |  D_max = H (at h = H/2)",
            "Chain lift at const v: F = ρ(gH + v²)  |  Jet pressure on flat wall: P = ρv²"
        ]
    },
    {
        "module_id": "optics_waves",
        "title": "Oscillations, Waves & Optics",
        "priority_rank": 2,
        "summary": "2nd largest unit (15.6%, ~9.3 Q/paper) and one of the easiest to score fast! Focus on damped/forced SHM, Lissajous, phase vs group velocity, thin films, Michelson, Fraunhofer, gratings, and polarization/retarders.",
        "svg_keys": ["fraunhofer"],
        "concepts": [
            {
                "topic": "SHM, Damped/Forced Oscillators & Lissajous Figures",
                "simple": "A spring bounces back and forth at natural frequency ω₀. Add air drag (damping b) and it dies down; push it periodically at ω₀ and it hits resonance! Combine two perpendicular swings: equal frequencies make a line/circle/ellipse; a 2:1 frequency ratio draws a figure-8 or parabola.",
                "standard": "Damped oscillator: mẍ + bẋ + kx = 0 ⇒ ω₀ = √(k/m), γ = b/(2m). Underdamped (γ < ω₀): ω_d = √(ω₀² − γ²). Critically damped: b = 2√(km) (i.e. b² = 4km). Forced: x_0(ω) = (F₀/m)/√[(ω₀²−ω²)² + (2γω)²], amplitude peak at ω_r = √(ω₀² − 2γ²), velocity resonance at ω = ω₀. Quality factor Q = ω₀/(2γ) = ω₀m/b. Physical pendulum: T = 2π√(I/(mgd)); minimum T occurs at d = k_g (radius of gyration).",
                "trap": "Amplitude resonance frequency is √(ω₀² − 2γ²), NOT ω₀! And for critical damping, b² = 4km (remember in JAM 2023 Q47: solve for total mass m = b²/(4k), then subtract initial mass!)."
            },
            {
                "topic": "Waves, Phase Velocity, Group Velocity & Doppler Effect",
                "simple": "Individual ripples move at phase velocity (v_p = ω/k). A wave packet (the actual lump carrying energy/information) moves at group velocity (v_g = dω/dk). For sound/light in vacuum ω ∝ k so v_p = v_g; for water waves or matter waves, they differ!",
                "standard": "1D wave equation: ∂²y/∂x² = (1/v²)∂²y/∂t². General traveling wave: f(x ± vt). Standing wave: 2A cos(kx) sin(ωt) has nodes at kx = (n+½)π and antinodes at kx = nπ; node-to-node spacing = λ/2. String speed v = √(T/μ); when wave enters denser string (same T), frequency f is constant while λ ∝ 1/√μ (pulse width scales as v ∝ 1/√μ!). v_p = ω/k, v_g = dω/dk = v_p + k(dv_p/dk) = v_p − λ(dv_p/dλ). Sound Doppler: f' = f(v ± v_o)/(v ∓ v_s).",
                "trap": "For a non-relativistic free particle: E = p²/(2m) ⇒ ω = ℏk²/(2m) ⇒ v_p = ½ v_g! For a relativistic free particle: v_p v_g = c². For ω = c√(k² + a²): v_g = ck/√(k²+a²) → c as k → ∞."
            },
            {
                "topic": "Fermat's Principle, Thin Lenses & Image Formation",
                "simple": "Light is lazy — it picks the path that takes the shortest (or stationary) travel time. Every ray from an object point to its real image takes the EXACT same optical path length (∑ n·d).",
                "standard": "Optical path length OPL = ∫n ds. Lens maker's equation: 1/f = (n−1)(1/R₁ − 1/R₂). Equivalent focal length of two thin lenses separated by d: 1/f_eq = 1/f₁ + 1/f₂ − d/(f₁f₂). Minimum distance between object and real image for convex lens = 4f (at u = 2f, v = 2f). Longitudinal magnification: L'/L = −m² = −(v/u)². Thick/curved refraction: n₂/v − n₁/u = (n₂ − n₁)/R.",
                "trap": "For Newton's rings or lens problems, double-check the π phase shift upon reflection from a denser medium (n₁ < n₂)! That flips constructive/destructive conditions."
            },
            {
                "topic": "Interference, Thin Films & Michelson Interferometer",
                "simple": "Two waves meeting in step add up (bright); out of step cancel (dark). In a soap/oil film, the ray bouncing off the top gets an extra half-wavelength flip if the surface below is denser — so thin films follow the 'reversed' condition: 2μt cos r = (m + ½)λ for bright reflection!",
                "standard": "Two-slit intensity: I = 4I₁ cos²(δ/2), δ = (2π/λ)Δx; fringe width β = λD/d. For N identical slits, principal max I_N = N² I₁ (so I₂/I₃ = 4/9!). Thin film in air (denser film, r inside film by Snell's law): reflected bright: 2μt cos r = (m + ½)λ; dark: 2μt cos r = mλ. Wedge film fringe spacing: w = λ/(2μθ). Michelson interferometer: moving mirror by d shifts Δx = 2d = mλ; coherence length L_c = c/Δν ⇒ mirror move for vanishing fringes d_min = L_c/2 = c/(2Δν) (JAM 2026 Q53!).",
                "trap": "In a thin film at oblique incidence angle i, ALWAYS compute cos r using Snell's law (sin r = sin i / μ) — NEVER plug cos i! And if film sits on denser glass (μ_air < μ_film < μ_glass), BOTH reflections flip by π, canceling out!"
            },
            {
                "topic": "Fraunhofer Diffraction, Rayleigh Criterion & Gratings",
                "simple": "When light squeezes through a narrow slit, it fans out like ripples from a harbor gate. The wider the slit or shorter the wavelength, the sharper the image — that's why huge telescopes see finer stars!",
                "standard": "Single slit (width a): I(β) = I₀(sin β / β)², β = (πa sin θ)/λ. Minima at a sin θ = mλ (m = ±1, ±2, ...). Central maximum angular width = 2λ/a. Double slit with slit width a & separation d: missing orders when d/a = integer! Grating (N lines, spacing d): principal max d sin θ = mλ, resolving power R = λ/Δλ = mN. Rayleigh criterion: circular aperture θ_min = 1.22 λ/D; microscope lateral resolution d_min = 0.61λ/(n sin α) (NA = n sin α).",
                "trap": "Remember the 1.22 factor for CIRCULAR apertures (eye pupil, telescope) vs 1.00 for rectangular single slits! And for human eye in arc-minutes: 1 rad = (180/π)×60 ≈ 3437.75 arcmin."
            },
            {
                "topic": "Polarization, Brewster's Law, Retarders & Optical Rotation",
                "simple": "Unpolarized light wiggles in all sideways directions; a polarizer keeps only one direction (halving unpolarized intensity first, then Malus's law cos²θ!). A quarter-wave plate (QWP) shifts one component by 90° (turns diagonal linear into circular); a half-wave plate (HWP) shifts by 180° (flips linear angle or turns LCP ↔ RCP!).",
                "standard": "Malus's law: I = I₀ cos²θ (after first polarizer on unpolarized light: I₁ = I₀/2). Brewster angle: tan θ_B = n₂/n₁, and reflected ⊥ refracted rays (angle between them = 90°!). Critical angle: sin θ_c = n_rarer/n_denser. Retarder phase shift: δ = (2π/λ)|n_e − n_o|t. QWP: δ = π/2 ⇒ t = λ/(4Δn). HWP: δ = π ⇒ t = λ/(2Δn). Optical rotation: θ = (πd/λ)|n_L − n_R| (radians!).",
                "trap": "In optical rotation θ = (πd/λ)|n_L − n_R|, ALWAYS convert θ from degrees to radians before solving for Δn! (Classic trap tested in JAM 2026 Q1!)"
            }
        ],
        "tables": [
            {
                "caption": "Retarders & Polarization Output (Incident Linear at angle α to Optic Axis)",
                "headers": ["Element", "Phase δ", "Min Thickness t", "α = 0° / 90°", "α = 45°", "Other α"],
                "rows": [
                    ["Quarter-Wave Plate (QWP)", "π/2", "λ / (4|nₑ−nₒ|)", "Linear", "Circular", "Elliptical"],
                    ["Half-Wave Plate (HWP)", "π", "λ / (2|nₑ−nₒ|)", "Linear", "Linear (rotated 90°)", "Linear (rotated 2α)"],
                    ["Full-Wave Plate", "2π", "λ / |nₑ−nₒ|", "Linear", "Linear", "Linear"],
                ]
            }
        ],
        "formula_card": [
            "Damped SHM: ω_d = √(ω₀² − γ²),  Critical: b² = 4km,  Q = ω₀m/b",
            "v_p = ω/k,  v_g = dω/dk  |  N-slit max: I_N = N² I₁",
            "Thin film (n_air < n_film > n_sub) bright: 2μt cos r = (m + ½)λ",
            "Michelson coherence: L_c = c/Δν,  vanishing shift d = c/(2Δν)",
            "Rayleigh: θ_min = 1.22λ/D (circle)  |  Grating RP = λ/Δλ = mN",
            "Brewster: tan θ_B = n₂/n₁  |  Optical rot: θ(rad) = (πd/λ)|n_L − n_R|"
        ]
    },
    {
        "module_id": "em",
        "title": "Electricity & Magnetism",
        "priority_rank": 3,
        "summary": "Top mark-scoring pillar (15.0%, ~9.0 Q/paper; surged to 18 M in JAM 2025!). Electrostatics alone is the #2 most-asked chapter in ALL of JAM Physics (31 Q, 5.7%). Master Griffiths Ch. 1–9 essentials.",
        "svg_keys": ["em_bc"],
        "concepts": [
            {
                "topic": "Electrostatics: Gauss's Law, Potential, Energy & Laplace",
                "simple": "Gauss's law is flux accounting: count how many field lines poke out of a closed balloon — it depends ONLY on the total charge trapped inside (Q_enc/ε₀), never on charges outside or how the balloon is shaped! Electrostatic field is always conservative (curl = 0), so closed-loop work is ALWAYS zero.",
                "standard": "∇·E = ρ/ε₀, ∇×E = 0, E = −∇V, ∇²V = −ρ/ε₀ (Poisson; = 0 Laplace). Line integral ∫_A^B E·dr = V(A) − V(B) (path-independent!). Solid sphere (radius R, uniform charge Q): E_in = Qr/(4πε₀R³), E_out = Q/(4πε₀r²); Energy U_in = Q²/(40πε₀R), U_out = Q²/(8πε₀R) ⇒ ratio U_in/U_out = 1/5 = 0.2 (in dielectric ε_r: U_in drops by ε_r, ratio = 1/(5ε_r)!). Uniqueness theorem: V is unique once specified on all boundaries.",
                "trap": "In concentric spherical shells with outer shell grounded (V(2R) = 0, JAM 2026 Q39), potential in R < r < 2R is NOT Q/(4πε₀r)! Subtract the constant from the −Q induced on outer shell: V(r) = (Q/4πε₀)(1/r − 1/(2R))."
            },
            {
                "topic": "Dielectrics, Polarization & Bound Charges",
                "simple": "Put an insulator in an electric field and its molecules stretch into tiny dipoles. The opposing tips cancel inside, leaving surface bound charge (σ_b) on the skin and volume bound charge (ρ_b) wherever stretching varies. D tracks ONLY free charges you put there yourself!",
                "standard": "P = ε₀χ_e E, D = ε₀E + P = εE, ε = ε₀(1 + χ_e). Free charge: ∇·D = ρ_f. Bound charges: ρ_b = −∇·P, σ_b = P·n̂ (n̂ points OUT of the dielectric!). Always check total bound charge ∫ρ_b dV + ∮σ_b dS = 0. Boundary conditions across interface (no σ_f): E₁∥ = E₂∥ and D₁⊥ = D₂⊥ (note: P⊥ is discontinuous!).",
                "trap": "At a dielectric interface with σ_f = 0, it is D⊥ and E∥ that are continuous — NOT E⊥ or P⊥! And in a cylindrical/spherical shell, check the sign of n̂ (inward at inner surface r = a, outward at outer surface r = b)."
            },
            {
                "topic": "Magnetostatics, Ampere's Law & Lorentz Force",
                "simple": "Electric currents make swirling magnetic loops (∇·B = 0 means no magnetic monopoles!). A magnetic field pushes a moving charge sideways (F = q v×B), so it does ZERO work — it curves the path without changing speed! For a uniformly charged spinning body, μ/L = q/(2m) always!",
                "standard": "Biot-Savart: B = (μ₀/4π)∫(I dl × r̂)/r². Ampere's law: ∮B·dl = μ₀I_enc, ∇×B = μ₀J. Long wire (radius a, uniform I): B_in = μ₀Ir/(2πa²), B_out = μ₀I/(2πr). Magnetic dipole on-axis (z ≫ R): B = (μ₀/4π)(2μ_m/z³) where μ_m = IA. Gyromagnetic ratio of any uniform q/m rotating body: μ_m/L = q/(2m). Cyclotron radius r = mv⊥/(qB). Boundary condition: B₁⊥ = B₂⊥, B₁∥ − B₂∥ = μ₀(K × n̂).",
                "trap": "Surface current boundary condition: |B₂∥ − B₁∥| = μ₀K (direction K̂ satisfies B₂ − B₁ = μ₀K×n̂). Don't forget the factor of 2 in dipole B-field on axis: B ∝ 1/s³, so flux ∝ 1/s³, and induced emf = −dΦ/dt ∝ v/s⁴ (JAM 2026 Q38!)."
            },
            {
                "topic": "Faraday's Law, Inductance & AC LCR Circuits",
                "simple": "Nature hates changing magnetic flux — push a magnet in or pull a loop out, and a current wakes up to fight the change. In an AC circuit, inductors hold current back (voltage leads +90°), capacitors push current ahead (voltage lags −90°), and at resonance they cancel perfectly leaving pure R!",
                "standard": "Faraday: ε = −dΦ_B/dt, ∇×E = −∂B/∂t. Motional emf: ε = ∮(v × B)·dl. Mutual inductance M = Φ₂₁/I₁ = M₁₂. Series LCR: Z = √[R² + (ωL − 1/(ωC))²], X_L = ωL, X_C = 1/(ωC), tan φ = (X_L − X_C)/R. Resonance: ω₀ = 1/√(LC). Avg power ⟨P⟩ = I_rms² R = V_rms I_rms cos φ. Transient RL: i(t) = (ε/R)(1 − e^{-Rt/L}); RC charge: q(t) = Cε(1 − e^{-t/RC}).",
                "trap": "Voltage across L or C in a series LCR circuit CAN exceed the source voltage V_0 (by factor Q)! Only the vector sum √(V_R² + (V_L − V_C)²) equals V_0."
            },
            {
                "topic": "Maxwell's Equations, EM Waves, Poynting & Fresnel",
                "simple": "A changing E makes a B (Maxwell's displacement current fix!), and a changing B makes an E — they leapfrog forward together at speed c = 1/√(μ₀ε₀)! The Poynting vector S = (E×B)/μ₀ points where energy flows (even straight INTO a resistor wire to heat it!).",
                "standard": "Displacement current: J_d = ε₀ ∂E/∂t. Wave propagation: k̂ × E = ωB, |B| = |E|/c (in vacuum), c = 1/√(μ₀ε₀). Time-averaged intensity I = ⟨|S|⟩ = ½cε₀E₀² = ½(c/μ₀)B₀² = E_rms²/(μ₀c). Normal incidence between n₁, n₂: reflection R = [(n₁−n₂)/(n₁+n₂)]², transmission T = 4n₁n₂/(n₁+n₂)², R + T = 1. Conduction vs displacement current equality: σ = ωε₀ε_r.",
                "trap": "Remember the ½ factor in time-averaged intensity I = ½cε₀E₀²! When a problem asks for peak electric field E₀ from laser power P/A, solve E₀ = √(2I/(cε₀)), NOT √(I/(cε₀))!"
            }
        ],
        "tables": [
            {
                "caption": "Maxwell's Equations (Differential & Integral Forms)",
                "headers": ["Law", "Differential", "Integral", "Physical Meaning"],
                "rows": [
                    ["Gauss (E)", "∇·E = ρ/ε₀", "∯ E·dS = Q_enc/ε₀", "Charges make diverging E"],
                    ["Gauss (B)", "∇·B = 0", "∯ B·dS = 0", "No magnetic monopoles"],
                    ["Faraday", "∇×E = −∂B/∂t", "∮ E·dl = −dΦ_B/dt", "Changing B curls E"],
                    ["Ampère–Maxwell", "∇×B = μ₀J + μ₀ε₀∂E/∂t", "∮ B·dl = μ₀(I_enc + I_d)", "Current & changing E curl B"],
                ]
            }
        ],
        "formula_card": [
            "U_in/U_out (uniform dielectric sphere) = 1/(5ε_r)",
            "ρ_b = −∇·P,  σ_b = P·n̂  |  E₁∥ = E₂∥,  D₁⊥ = D₂⊥ (σ_f = 0)",
            "μ_m/L = q/(2m)  |  |B₂∥ − B₁∥| = μ₀K  |  σ = ωε₀ε_r (J_c = J_d)",
            "Z = √(R² + (ωL − 1/ωC)²),  ω₀ = 1/√(LC),  ⟨P⟩ = V_rms² R / Z²",
            "I = ½cε₀E₀² = ½(c/μ₀)B₀²  |  R_normal = [(n₁−n₂)/(n₁+n₂)]²"
        ]
    },
    {
        "module_id": "math_methods",
        "title": "Mathematical Methods & Error Analysis",
        "priority_rank": 4,
        "summary": "13.7% direct (~8.2 Q/paper) — AND the toolkit for ALL 7 other units! Study this FIRST if rebuilding basics. Includes the NEW JAM 2026/2027 topic: Error Analysis of Experimental Data.",
        "svg_keys": ["vec_thms"],
        "concepts": [
            {
                "topic": "Vector Calculus & The 3 Integral Theorems",
                "simple": "Gradient points steepest uphill. Divergence measures if a point acts like a faucet (positive) or drain (negative). Curl measures if a little paddlewheel spins there. Green/Stokes turn a loop integral into a flat sheet integral; Gauss Divergence turns a surface bubble integral into a volume integral!",
                "standard": "Conservative (irrotational) iff ∇×F = 0 (∂F_y/∂x = ∂F_x/∂y). Solenoidal iff ∇·F = 0. Key identities: ∇·r = 3, ∇×r = 0, ∇(rⁿ) = n r^{n-2} r, ∇·(rⁿ r) = (n+3) rⁿ, ∇×(∇×V) = ∇(∇·V) − ∇²V. Divergence: ∯F·n̂ dS = ∭(∇·F)dV (so ∯r·n̂ dS = 3V). Stokes: ∮F·dr = ∬(∇×F)·dS. Green (2D): ∮(Pdx+Qdy) = ∬(∂Q/∂x−∂P/∂y)dA.",
                "trap": "Always check singularities at r = 0! ∇·(r̂/r²) = 4πδ³(r), NOT 0 inside a volume containing the origin! And check orientation (anticlockwise = +ẑ normal)."
            },
            {
                "topic": "Matrices, Determinants, Eigenvalues & Special Matrices",
                "simple": "Trace is the SUM of eigenvalues; Determinant is their PRODUCT! So for any 2×2 matrix you get eigenvalues in 5 seconds via λ² − Tr(A)λ + det(A) = 0 without touching the matrix entries!",
                "standard": "Tr(A) = ∑λ_i, det(A) = ∏λ_i, det(A⁻¹) = 1/det(A), det(AB) = det(A)det(B). Eigenvalues of f(A) are f(λ_i) (e.g., B = I + A + A² ⇒ μ_i = 1 + λ_i + λ_i², Tr(B) = ∑μ_i!). Hermitian (A† = A): real eigenvalues, orthogonal eigenvectors. Unitary (A†A = I): |λ| = 1. Orthogonal (AᵀA = I): det = ±1. Skew-Hermitian (A† = −A): purely imaginary or zero eigenvalues.",
                "trap": "Product PQ of two Hermitian matrices is Hermitian ONLY IF [P, Q] = 0! However, PQ + QP and i(PQ − QP) are ALWAYS Hermitian (classic JAM MSQ!)."
            },
            {
                "topic": "Calculus, Jacobians, Taylor & Fourier Series",
                "simple": "A Jacobian is the area/volume stretch factor when you switch coordinates (dx dy = r dr dθ has Jacobian r). Taylor turns ugly functions into polynomials around a point. Fourier breaks ANY repeating shape into pure sine/cosine notes — even functions have ONLY cosines, odd functions have ONLY sines!",
                "standard": "Jacobian: J = ∂(u,v)/∂(x,y) = det[[u_x, u_y],[v_x, v_y]]; chain rule: J(u,v; r,θ) = J(u,v; x,y)·J(x,y; r,θ). Exact differential Mdx + Ndy = 0 iff ∂M/∂y = ∂N/∂x. Taylor: f(x) = ∑ f^{(n)}(x₀)(x−x₀)ⁿ/n!. Fourier on [−π, π]: a₀ = (1/π)∫f dx, aₙ = (1/π)∫f cos(nx)dx, bₙ = (1/π)∫f sin(nx)dx. Even f ⇒ bₙ = 0; Odd f ⇒ a₀ = aₙ = 0. Dirichlet: at a jump, series converges to ½[f(x⁺)+f(x⁻)].",
                "trap": "Check symmetry BEFORE integrating Fourier coefficients! In JAM 2026 Q24 & 2023 Q32, symmetry instantly eliminates half the coefficients in 2 seconds."
            },
            {
                "topic": "Complex Numbers & Linear Differential Equations",
                "simple": "Multiplying by e^{iθ} just rotates a vector by angle θ on the 2D plane! Powers and roots become trivial with De Moivre: raise r to the power, multiply θ by n. For 2nd-order constant-coefficient ODEs, guess y = e^{rx} and solve the quadratic!",
                "standard": "z = x + iy = r e^{iθ}, r = |z|, θ = arg(z). De Moivre: zⁿ = rⁿ e^{inθ}. Real part of z² = x² − y² = (z² + z̄²)/2 (so z² + z̄² = 4 is a hyperbola x² − y² = 2!). Linear 2nd-order ODE y'' + ay' + by = 0: auxiliary r² + ar + b = 0. Real distinct: c₁e^{r₁x}+c₂e^{r₂x}; repeated: (c₁+c₂x)e^{rx}; complex α ± iβ: e^{αx}(c₁cos βx + c₂sin βx).",
                "trap": "In polar conversion of z = 1 − i√3, watch the quadrant! Here x > 0, y < 0 ⇒ θ = −π/3 (NOT +2π/3). For (1−i√3)³: r³ = 8, 3θ = −π ⇒ −8."
            },
            {
                "topic": "Error Analysis of Experimental Data (NEW 2026–2027 Syllabus!)",
                "simple": "Every lab measurement has a wobble (least count / random scatter). Errors ALWAYS add — never cancel! For multiplication/division/powers like g = 4π²L/T², PERCENTAGE errors add multiplied by the exponent magnitude |n|!",
                "standard": "Mean x̄ = (1/N)∑x_i. Median = middle sorted value. Sample std dev σ = √[∑(x_i − x̄)²/(N−1)]. Propagation for Z = A^a B^b / C^c: (1) Worst-case max fractional error: ΔZ/Z = |a|(ΔA/A) + |b|(ΔB/B) + |c|(ΔC/C). (2) Independent random (quadrature): (σ_Z/Z)² = a²(σ_A/A)² + b²(σ_B/B)² + c²(σ_C/C)². Significant digits: leading zeros NEVER count (0.00361 has 3); trailing zeros count only with a decimal point.",
                "trap": "In JAM 2026 Q59, pendulum T = t/N has ΔT/T = Δt/t (NOT Δt/T!), and L = gT²/(4π²) ⇒ %error(L) = %error(g) + 2×(%error(t)) = 2.5% + 2×(1/80×100%) = 5.0%! Note: JAM uses WORST-CASE additive errors unless 'standard deviation / independent' is stated."
            }
        ],
        "tables": [
            {
                "caption": "Special Matrices Cheat Sheet (Must Memorize!)",
                "headers": ["Type", "Definition", "Eigenvalues", "Key Property"],
                "rows": [
                    ["Hermitian", "A† = A", "Always Real", "Orthogonal eigenvectors; observables"],
                    ["Skew-Hermitian", "A† = −A", "Purely Imaginary or 0", "iA is Hermitian"],
                    ["Unitary", "A†A = I", "|λ| = 1 (e^{iφ})", "Preserves norm; |det A| = 1"],
                    ["Orthogonal", "AᵀA = I (real)", "|λ| = 1", "det A = ±1 (rotation=+1)"],
                    ["Idempotent", "A² = A", "0 or 1", "Projection operator"],
                ]
            }
        ],
        "formula_card": [
            "Tr(A) = ∑λᵢ,  det(A) = ∏λᵢ,  det(A⁻¹) = 1/det(A)",
            "λ² − Tr(A)λ + det(A) = 0  (2×2 fast eigenvalues)",
            "∯ r·n̂ dS = 3V  |  ∇·(rⁿ r) = (n+3)rⁿ  |  ∇×(∇×V) = ∇(∇·V) − ∇²V",
            "Even f: bₙ = 0  |  Odd f: a₀ = aₙ = 0  |  zⁿ = rⁿ(cos nθ + i sin nθ)",
            "Z = AᵃBᵇ/Cᶜ ⇒ ΔZ/Z = |a|ΔA/A + |b|ΔB/B + |c|ΔC/C"
        ]
    },
    {
        "module_id": "thermo",
        "title": "Kinetic Theory, Thermodynamics & Stat Mech",
        "priority_rank": 5,
        "summary": "Thermodynamics is the #1 MOST-ASKED CHAPTER in ALL of JAM Physics (40 Q, 7.4%, in every paper!). Combine with KTG & Stat Mech = 13.3% (~8 Q/paper) of super clean, formula-driven marks.",
        "svg_keys": ["carnot", "phase1", "mb_dist"],
        "concepts": [
            {
                "topic": "Kinetic Theory of Gases, Equipartition & Mean Free Path",
                "simple": "Temperature is just average kinetic energy per wobble mode (½k_B T per degree of freedom). Lighter or hotter gas atoms zip faster (v ∝ √(T/M)). Mean free path is the average straight sprint between crashes — squeeze more gas in or make bigger atoms, and λ shrinks!",
                "standard": "Equipartition: ⟨E⟩ = (f/2)k_B T ⇒ C_V = (f/2)R, C_P = C_V + R, γ = 1 + 2/f (mono: f=3, γ=5/3; di rigid: f=5, γ=7/5; non-linear poly: f=6, γ=4/3). MB speeds: v_p = √(2k_BT/m), v_avg = √(8k_BT/πm), v_rms = √(3k_BT/m). Mean free path: λ = 1/(√2 π d² n) = k_B T / (√2 π d² P). Dilute gas viscosity η = ⅓ρv_avg λ ∝ √T (INDEPENDENT of pressure P at fixed T!). van der Waals: (P + a/v²)(v − b) = RT, T_c = 8a/(27Rb), P_c = a/(27b²), v_c = 3b, Z_c = P_c v_c/(RT_c) = 3/8.",
                "trap": "Viscosity of a dilute ideal gas is INDEPENDENT of pressure (JAM 2023 Q3) because ρ ∝ P while λ ∝ 1/P so they cancel! For gas mixtures: C_V,mix = (n₁C_V1 + n₂C_V2)/(n₁+n₂), NOT γ_avg!"
            },
            {
                "topic": "Laws of Thermodynamics, Entropy & Carnot Cycle",
                "simple": "1st law: you can't get energy for free (dQ = dU + PdV). 2nd law: entropy (disorder) of the whole universe never decreases (ΔS_univ ≥ 0), and no engine beats Carnot's efficiency η = 1 − T_cold/T_hot. Free expansion into vacuum does ZERO work and stays at constant T for an ideal gas!",
                "standard": "Ideal gas ΔS = nC_V ln(T₂/T₁) + nR ln(V₂/V₁) = nC_P ln(T₂/T₁) − nR ln(P₂/P₁). Constant-C body contacting reservoir T_R: ΔS_body = C ln(T_R/T_i), ΔS_res = −C(T_R − T_i)/T_R, ΔS_univ > 0. Reversible isothermal: W = nRT ln(V_f/V_i), ΔU = 0, ΔF = −W. Reversible adiabatic: TV^{γ-1} = const, PV^γ = const, W = (P₁V₁ − P₂V₂)/(γ − 1). Free expansion: Q = 0, W = 0, ΔU = 0, ΔT = 0, ΔS = nR ln(V₂/V₁) > 0. Carnot: η = 1 − T_L/T_H, COP_ref = T_L/(T_H − T_L).",
                "trap": "Free expansion is adiabatic (Q = 0) and gives P₁V₁ = P₂V₂ (since T = const) — NOT P₁V₁^γ = P₂V₂^γ! (Classic JAM 2021 Q32 MSQ trap!)"
            },
            {
                "topic": "Thermodynamic Potentials, Maxwell Relations & Exactness",
                "simple": "Four magic energy baskets (U, H, F, G) — each is convenient for a different lab setup. Use the famous mnemonic 'Good Physicists Have Studied Under Very Fine Teachers' to write ALL 4 Maxwell relations in 5 seconds flat!",
                "standard": "Differentials: dU = TdS − PdV, dH = TdS + VdP, dF = −SdT − PdV, dG = −SdT + VdP. Maxwell relations (from equality of mixed partials): (∂T/∂V)_S = −(∂P/∂S)_V; (∂T/∂P)_S = (∂V/∂S)_P; (∂S/∂V)_T = (∂P/∂T)_V; (∂S/∂P)_T = −(∂V/∂T)_P. Energy equation: (∂U/∂V)_T = T(∂P/∂T)_V − P. Heat capacity difference: C_P − C_V = TVβ²/κ_T. Cyclic rule: (∂P/∂T)_V = β/κ_T where β = (1/V)(∂V/∂T)_P and κ_T = −(1/V)(∂V/∂P)_T.",
                "trap": "For an ideal gas (∂U/∂V)_T = 0; for a photon gas P = u(T)/3 ⇒ (∂U/∂V)_T = u(T)! Also check d(ln V) = βdT − κ_T dP exactness: (∂β/∂P)_T = −(∂κ_T/∂T)_P (JAM 2023 Q17)."
            },
            {
                "topic": "Phase Transitions & Clausius–Clapeyron Equation",
                "simple": "In a 1st-order transition (ice melting, water boiling), temperature stays stuck while latent heat pours in — so entropy S and volume V JUMP suddenly while Gibbs energy G has a sharp corner (continuous, but kinked!).",
                "standard": "Ehrenfest classification: 1st order ⇒ G continuous, 1st derivatives S = −(∂G/∂T)_P and V = (∂G/∂P)_T discontinuous, latent heat L = T_c ΔS ≠ 0, C_p shows δ-function divergence (C_p → ∞ at T_c). Clausius-Clapeyron: dP/dT = L/[T(V₂ − V₁)] = ΔS/ΔV. Along coexistence curve, μ₁(P,T) = μ₂(P,T). At the critical point C, v₁ = v₂ and distinction vanishes.",
                "trap": "Remember for water/ice (V_liquid < V_solid), dP/dT < 0 — squeezing ice melts it! Also check both JAM 2023 Q35 & 2026 Q40 on 1st-order transition properties (G continuous with kink, S & V discontinuous, C_p → ∞ at T_c)."
            },
            {
                "topic": "Ensembles, Boltzmann Factor & Quantum Statistics (MB/FD/BE)",
                "simple": "Higher energy states are exponentially less popular by e^{−E/k_BT}. Fermions (electrons) hate sharing a seat so they push outward hardest (highest pressure!). Bosons (photons) love crowding together (lowest pressure!). Classical MB sits right in the middle.",
                "standard": "Canonical partition function Z = ∑ g_i e^{−βE_i} (β = 1/k_BT). Mean energy ⟨E⟩ = −∂(ln Z)/∂β, F = −k_BT ln Z, S = k_B ln Ω (disordered vs ordered). Two-level system (±ε): Z = 2 cosh(βε), ⟨E⟩ = −Nε tanh(βε). Distributions: n(ε) = 1/[e^{β(ε−μ)} + a] with a = 0 (MB), +1 (FD), −1 (BE). Classical limit: e^{β(ε−μ)} ≫ 1 (i.e., ε − μ ≫ k_BT). Pressure at fixed N, V, T: P_FD > P_MB > P_BE! Blackbody: Wien λ_max T = b, Stefan-Boltzmann u = aT⁴ (P = σT⁴), energy density u(λ) = u(ν)·|dν/dλ| = u(ν)·c/λ².",
                "trap": "When converting Planck's u(ν) to u(λ) (JAM 2025 Q48), multiply by c/λ² — do NOT just substitute ν = c/λ! And for 2-level systems check whether energies are (0, ε) or (−ε, +ε)!"
            }
        ],
        "tables": [
            {
                "caption": "Maxwell Relations & Thermodynamic Potentials Master Table",
                "headers": ["Potential", "Natural Vars", "Differential", "Maxwell Relation"],
                "rows": [
                    ["Internal Energy U", "(S, V)", "dU = TdS − PdV", "(∂T/∂V)_S = −(∂P/∂S)_V"],
                    ["Enthalpy H = U+PV", "(S, P)", "dH = TdS + VdP", "(∂T/∂P)_S = +(∂V/∂S)_P"],
                    ["Helmholtz F = U−TS", "(T, V)", "dF = −SdT − PdV", "(∂S/∂V)_T = +(∂P/∂T)_V"],
                    ["Gibbs G = H−TS", "(T, P)", "dG = −SdT + VdP", "(∂S/∂P)_T = −(∂V/∂T)_P"],
                ]
            },
            {
                "caption": "Classical vs Quantum Statistics Comparison",
                "headers": ["Property", "Maxwell–Boltzmann (MB)", "Fermi–Dirac (FD)", "Bose–Einstein (BE)"],
                "rows": [
                    ["Particles", "Distinguishable (classical)", "Indistinguishable, half-int spin", "Indistinguishable, int spin"],
                    ["Occupation n(ε)", "e^{−β(ε−μ)}", "1 / (e^{β(ε−μ)} + 1)", "1 / (e^{β(ε−μ)} − 1)"],
                    ["Max per state", "Unlimited", "1 (Pauli exclusion)", "Unlimited"],
                    ["Pressure ranking", "Middle (P_MB)", "HIGHEST (P_FD)", "LOWEST (P_BE)"],
                ]
            }
        ],
        "formula_card": [
            "v_p : v_avg : v_rms = √2 : √(8/π) : √3  |  λ = k_BT/(√2 π d² P)",
            "η_gas = ⅓ρv_avg λ ∝ √T (indep of P)  |  vdW: Z_c = 3/8, T_c = 8a/(27Rb)",
            "ΔS = nC_V ln(T₂/T₁) + nR ln(V₂/V₁)  |  Carnot η = 1 − T_L/T_H",
            "dP/dT = L/[T(V₂−V₁)]  |  C_P − C_V = TVβ²/κ_T  |  (∂β/∂P)_T = −(∂κ_T/∂T)_P",
            "⟨E⟩ = −∂ln Z/∂β  |  u(λ) = (c/λ²)u(ν)  |  P_FD > P_MB > P_BE"
        ]
    },
    {
        "module_id": "quantum_modern",
        "title": "Quantum Mechanics & Modern Physics",
        "priority_rank": 6,
        "summary": "Fastest-growing unit! Exploded to 13 Q / 21 marks in JAM 2026 alone! Covers Special Relativity, Early Quantum (Photoelectric, Compton, Bohr, X-rays), Schrödinger equation (1D/2D/3D Box, SHO, Step), and Nuclear Physics.",
        "svg_keys": ["inf_well", "sho_qc", "step_pot", "minkowski"],
        "concepts": [
            {
                "topic": "Special Relativity & Lorentz Transformations",
                "simple": "Moving clocks tick slowly (time dilation), moving rulers look shorter along motion (length contraction), and two events that look simultaneous to you DON'T look simultaneous to someone flying past! Speeds never simply add up — nothing beats c.",
                "standard": "γ = 1/√(1 − β²), β = v/c. Lorentz (S' moving +v along x): x' = γ(x − vt), t' = γ(t − vx/c²), y' = y, z' = z. Proper time Δτ: Δt = γΔτ (dilated). Proper length L₀: L = L₀/γ (contracted, ONLY parallel component!). Velocity addition: u'_x = (u_x − v)/(1 − u_x v/c²). Relativistic energy: E = γmc², K = (γ − 1)mc², E² = p²c² + m²c⁴. Spacetime interval Δs² = c²Δt² − Δr² is invariant (>0 timelike, =0 lightlike, <0 spacelike).",
                "trap": "In inelastic relativistic collisions (JAM 2025 Q26, 2023 Q58), TOTAL ENERGY E and MOMENTUM p are conserved — rest mass M is NOT conserved (M ≠ ∑m_i)! Always use M²c⁴ = E_tot² − p_tot²c²."
            },
            {
                "topic": "Early Quantum: Blackbody, Photoelectric, Compton, Bohr & X-rays",
                "simple": "Light travels in energy packets (photons, E = hc/λ). Knocking an electron out of metal needs enough energy per photon (not just bright dim-red light!). X-ray photons bouncing off electrons lose energy and come out with a longer wavelength — max shift at 180° back-bounce!",
                "standard": "Photoelectric: K_max = eV_s = hc/λ − φ₀ (doubling power doubles photocurrent, leaves V_s unchanged!). Compton: Δλ = λ_c(1 − cos θ), λ_c = h/(m_e c) = 0.0243 Å; max shift at θ = 180° is 2λ_c. de Broglie: λ = h/p = h/√(2mK) (electron: 12.27/√V Å). Bohr atom: E_n = −13.6 Z²/n² eV, r_n = 0.529 n²/Z Å, v_n = 2.18×10⁶ Z/n m/s. X-ray cutoff: λ_min = hc/(eV) ≈ 12400/V(V) Å. Moseley's K_α law: 1/λ = R(Z − 1)²(1/1² − 1/2²).",
                "trap": "For K_α X-rays (n=2→1), use screening Z_eff = Z − 1 (NOT Z!). Also distinguish de Broglie λ of an accelerated electron vs shortest X-ray λ_min = hc/(eV) (JAM 2023 Q51)."
            },
            {
                "topic": "Wavefunctions, Operators, Superposition & Uncertainty",
                "simple": "A quantum state can be a cocktail of energy states: |ψ⟩ = c₁|ψ₁⟩ + c₂|ψ₂⟩. Measuring energy snaps it to E_n with probability |c_n|², so the average energy is just ∑|c_n|² E_n. The tighter you squeeze a particle into a tiny box (small Δx), the wilder its momentum jitters (large Δp)!",
                "standard": "Normalization: ∫|ψ|²dx = 1 ⇒ ∑|c_n|² = 1. Expectation value: ⟨A⟩ = ⟨ψ|Â|ψ⟩; for Hermitian Â, ⟨A⟩ is always real. Commutator: [x̂, p̂] = iℏ. Generalized uncertainty: Δx Δp ≥ ℏ/2. Minimum energy via uncertainty: set Δx ~ a, Δp ~ ℏ/(2a), minimize E = (Δp)²/(2m) + V(a). Note: parity symmetry makes ⟨x⟩ = ⟨p⟩ = 0 for ANY stationary state of a symmetric well!",
                "trap": "Watch JAM 2026 Q6: if c₀, c₁ are both purely imaginary, c₀*c₁ is REAL! And check whether the question gives ΔxΔp ≈ ℏ/2 or ΔxΔp ≈ ℏ (read the bracketed hint carefully!)."
            },
            {
                "topic": "1D/2D/3D Boxes, Harmonic Oscillator & Step Potential",
                "simple": "Trapping a wave forces it to fit half-waves inside the box — so only discrete energies E_n ∝ n² survive! In a 3D cube, different combinations of (n_x, n_y, n_z) give the SAME total energy (degeneracy). In a harmonic oscillator, energy rungs are equally spaced like a ladder (½, 3/2, 5/2 ... ℏω).",
                "standard": "1D Box [0, L]: ψ_n = √(2/L)sin(nπx/L), E_n = n²π²ℏ²/(2mL²), n = 1,2,3…; ⟨x⟩ = L/2, ⟨p⟩ = 0, Δp = nπℏ/L. 3D Cube: E = (n_x²+n_y²+n_z²)E₁ (degeneracies: sum=3→1, 6→3, 9→3, 11→3, 12→1, 14→6 [5th excited state!]). 1D SHO: E_n = (n + ½)ℏω, n = 0,1,2…; ladder operators x = √(ℏ/2mω)(a+a†), p = i√(mωℏ/2)(a†−a). Step potential V₀: if E < V₀, R = 1, T = 0, ψ(x>0) = Be^{−κx} with κ = √[2m(V₀−E)]/ℏ; if E > V₀, R = [(k₁−k₂)/(k₁+k₂)]², T = 4k₁k₂/(k₁+k₂)².",
                "trap": "In probability decay past a step potential (JAM 2025 Q47), probability density is |ψ|² ∝ e^{−2κx} — DON'T forget the factor of 2 in the exponent! Also count ground state as n=0 for SHO, n=1 for box!"
            },
            {
                "topic": "Nuclear Physics: Binding Energy, Radioactivity & Decay Chains",
                "simple": "Nuclear radius grows gently like A^{1/3}, so nuclear density is almost constant for ALL atoms (iron, gold, uranium!). Radioactive decay is exponential — half disappears every T_{1/2}. When parent A decays to daughter B, equilibrium is reached when B's count rate matches A's.",
                "standard": "R = R₀ A^{1/3} (R₀ ≈ 1.2 fm), Volume ∝ A. Mass defect & binding energy B = [Zm_p + (A−Z)m_n − M]c²; peak B/A ≈ 8.8 MeV near ⁵⁶Fe/⁶²Ni. Decay law: N(t) = N₀ e^{−λt}, T_{1/2} = ln 2 / λ, mean life τ = 1/λ, Activity A = λN. Distance of closest approach (α-particle): r_min = (1/4πε₀)(2Ze²/K). Bateman chain A → B → C: N_B(t) = [λ_A/(λ_B−λ_A)]N₀(e^{−λ_At} − e^{−λ_Bt}); if λ_B ≫ λ_A (secular eq.): N_B/N_A → λ_A/λ_B; for small t: N_B ≈ λ_A N₀ t.",
                "trap": "Remember for mirror nuclei (Z and N swapped at constant A, JAM 2025 Q29), volume, surface, and asymmetry terms are identical — only the Coulomb term −a₃Z²/A^{1/3} differs, so ΔB ∝ (Z² − N²)!"
            }
        ],
        "tables": [
            {
                "caption": "3D Cubic Box Energy Levels & Degeneracy (Order Check!)",
                "headers": ["Level", "(nₓ, nᵧ, n_z)", "nₓ²+nᵧ²+n_z²", "Degeneracy"],
                "rows": [
                    ["Ground (0th)", "(1,1,1)", "3", "1"],
                    ["1st excited", "(2,1,1) perms", "6", "3"],
                    ["2nd excited", "(2,2,1) perms", "9", "3"],
                    ["3rd excited", "(3,1,1) perms", "11", "3"],
                    ["4th excited", "(2,2,2)", "12", "1"],
                    ["5th excited", "(3,2,1) perms", "14", "6  ← JAM 2022 Q6!"],
                ]
            }
        ],
        "formula_card": [
            "γ = 1/√(1−β²),  E² = p²c² + m²c⁴,  Δs² = c²Δt² − Δr²",
            "Δλ = (h/m_e c)(1 − cos θ)  |  K_α: 1/λ = R(Z−1)²(3/4)",
            "1D Box: Eₙ = n²π²ℏ²/(2mL²)  |  SHO: Eₙ = (n + ½)ℏω",
            "Step E>V₀: R = [(k₁−k₂)/(k₁+k₂)]²  |  E<V₀: |ψ|² ∝ e^{−2κx}",
            "R = R₀A^{1/3}  |  N = N₀e^{−λt}, T_{1/2} = ln2/λ  |  Secular: N_B/N_A = λ_A/λ_B"
        ]
    },
    {
        "module_id": "electronics",
        "title": "Semiconductor Devices & Electronics",
        "priority_rank": 7,
        "summary": "8.7% (~5.2 Q/paper) — literally the BEST marks-per-hour investment in JAM! Five golden rules solve 95% of all questions: Diode drop, Zener ON bounds, BJT KVL, Ideal Op-Amp, and Boolean/De Morgan.",
        "svg_keys": ["zener", "opamp"],
        "concepts": [
            {
                "topic": "p-n Junction Diodes & Zener Voltage Regulators",
                "simple": "A diode is a one-way check valve for current (needs ~0.7 V to open for Si, ~0.3 V for Ge). A Zener diode is designed to hold a rock-steady voltage V_Z when pushed backward — as long as the supply V_i isn't too low (Zener sleeps) or too high (Zener burns out!).",
                "standard": "Shockley diode eq: I = I_s(e^{V/(ηV_T)} − 1), V_T = k_BT/q ≈ 26 mV at 300 K. Dynamic resistance: r_ac = dV/dI = ηV_T / I (at I = 26 mA, η=1 ⇒ r_ac = 1 Ω!). Zener regulator with R_S, R_L, V_Z, I_ZM: V_L = V_Z when ON. Turn-on minimum: V_i,min = V_Z(1 + R_S/R_L). Safe maximum: I_S,max = I_L + I_ZM = V_Z/R_L + I_ZM ⇒ V_i,max = V_Z + R_S(V_Z/R_L + I_ZM).",
                "trap": "Always check if V_thevenin = V_i R_L/(R_S+R_L) ≥ V_Z FIRST! If not, the Zener is OFF (open circuit) and V_out = V_thevenin, NOT V_Z!"
            },
            {
                "topic": "BJT Configurations (CB, CE, CC), RC Amplifiers & Oscillators",
                "simple": "A BJT is a tiny water valve: a trickle of base current I_B controls a giant collector current I_C = β I_B. Use KVL around the Base–Emitter loop to find I_B, multiply by β to get I_C, then KVL around Collector–Emitter to get V_C or V_CE!",
                "standard": "I_E = I_B + I_C, I_C = β I_B = α I_E, β = α/(1−α). Active region: V_BE ≈ 0.7 V (Si), V_CE > V_CE,sat (~0.2 V). Saturation: I_C,sat = (V_CC − V_CE,sat)/(R_C+R_E) and I_B ≥ I_C,sat/β. Voltage divider bias: use Thevenin V_TH = V_CC R₂/(R₁+R₂), R_TH = R₁∥R₂ ⇒ I_B = (V_TH − V_BE)/(R_TH + (β+1)R_E). Barkhausen criterion for sustained sinusoidal oscillations: loop gain |Aβ| = 1 and phase shift = 0° or 360°.",
                "trap": "In a voltage-divider biased BJT (JAM 2023 Q22), do NOT assume I_B = 0 unless βR_E ≫ 10R₂! Using exact Thevenin equivalent ALWAYS works cleanly."
            },
            {
                "topic": "Ideal Op-Amp Applications & CMRR",
                "simple": "In negative feedback, an ideal Op-Amp obeys TWO golden rules: (1) Zero current enters its + or − pins; (2) It adjusts V_out to make V₊ = V₋ (virtual short!). Solve ANY Op-Amp circuit in 2 lines with KCL at the − node!",
                "standard": "Inverting amp: V_out = −(R_f/R₁)V_in. Non-inverting: V_out = (1 + R_f/R₁)V_in. Difference amp (balanced R_f/R₁ = R₃/R₂): V_out = (R_f/R₁)(V₂ − V₁). Integrator: V_out = −(1/RC)∫V_in dt; Differentiator: V_out = −RC(dV_in/dt) (ramp input → flat constant step output!). Finite CMRR: V_out = A_d V_d + A_cm V_cm where V_d = V₁−V₂, V_cm = ½(V₁+V₂), CMRR = |A_d/A_cm|.",
                "trap": "CMRR is sometimes given as a ratio (e.g. 100 in JAM 2026 Q43) and sometimes in dB (= 20 log₁₀(A_d/A_cm)). Watch out for the factor of 20 (voltage gain), NOT 10!"
            },
            {
                "topic": "Digital Electronics: Binary, Logic Gates & De Morgan",
                "simple": "Binary only knows 0 and 1 (place values 1, 2, 4, 8, 16… and ½, ¼, ⅛…). De Morgan's magic scissors: 'break the bar, flip the gate' (AND↔OR). NAND and NOR are universal — you can build ANY logic circuit out of them!",
                "standard": "De Morgan: (A·B)' = A' + B', (A+B)' = A'·B'. Key identities: A + A'B = A + B, AB + AB' = A, A + AB = A, A ⊕ B = A'B + AB'. Alternating even-length m-bit binary (1010…10): decimal = 2(4^{m/2} − 1)/3 = 2(2^m − 1)/3! (Check m=2: '10' = 2; m=4: '1010' = 10 — exact!). Binary fractional: .b₁b₂ = b₁/2 + b₂/4.",
                "trap": "Always verify your simplified Boolean expression by plugging in 2–3 test rows of the truth table — catches careless bar-flipping errors 100% of the time!"
            }
        ],
        "tables": [
            {
                "caption": "BJT Modes Comparison",
                "headers": ["Mode", "Input / Output", "Current Gain", "Voltage Gain", "Phase Shift"],
                "rows": [
                    ["CB (Common Base)", "E → C", "α < 1 (~0.99)", "High", "0°"],
                    ["CE (Common Emitter)", "B → C", "β = α/(1−α) (high)", "High", "180° (inverting)"],
                    ["CC (Emitter Follower)", "B → E", "β + 1 (high)", "≈ 1", "0° (high Z_in, low Z_out)"],
                ]
            },
            {
                "caption": "Universal Logic Gates Truth Table Quick Check",
                "headers": ["A", "B", "AND", "OR", "NAND", "NOR", "XOR"],
                "rows": [
                    ["0", "0", "0", "0", "1", "1", "0"],
                    ["0", "1", "0", "1", "1", "0", "1"],
                    ["1", "0", "0", "1", "1", "0", "1"],
                    ["1", "1", "1", "1", "0", "0", "0"],
                ]
            }
        ],
        "formula_card": [
            "r_ac = ηV_T/I (V_T ≈ 26 mV)  |  Zener: V_i,min = V_Z(1+R_S/R_L), V_i,max = V_Z+R_S(I_L+I_ZM)",
            "BJT: I_C = βI_B, I_E = (β+1)I_B  |  Barkhausen: Aβ = 1∠0°",
            "Op-Amp: V₊ = V₋, I₊ = I₋ = 0  |  V_out = A_d(V_d + V_cm/CMRR)",
            "De Morgan: (AB)' = A' + B', (A+B)' = A'B'  |  XOR = A'B + AB'"
        ]
    },
    {
        "module_id": "solid_state",
        "title": "Solid State Physics",
        "priority_rank": 8,
        "summary": "Shortest syllabus in ALL of JAM (7.0%, ~4.2 Q/paper), and Crystal Structure & XRD jumped 3.9% → 6.1% recently! Master this in 2 days for guaranteed marks.",
        "svg_keys": ["bragg", "fermi_p"],
        "concepts": [
            {
                "topic": "Crystal Structures, Bravais Lattices & Packing Fraction",
                "simple": "A crystal is wallpaper in 3D: Lattice (empty grid dots) + Basis (the group of atoms stamped on every dot). Remember the 'Big 3' cubic packing numbers: SC = 52%, BCC = 68%, FCC/HCP = 74%!",
                "standard": "Density ρ = nM/(N_A V_cell) where n = effective atoms/cell (SC=1, BCC=2, FCC=4, Diamond=8, NaCl=4 Na⁺ + 4 Cl⁻ = 8 ions!). Unit cell volumes: Cubic a³; Orthorhombic abc; Monoclinic abc sin β. HCP primitive basis = 2 atoms, c/a = √(8/3) ≈ 1.633. Nearest-neighbor distance: SC = a, BCC = a√3/2, FCC = a/√2.",
                "trap": "Read carefully whether a question asks for NaCl 'formula units' (4) vs 'TOTAL ions (Na⁺ + Cl⁻)' (8 — JAM 2024 Q1!). Also HCP primitive cell has 2 atoms in basis (JAM 2024 Q12), NOT 1 or 6!"
            },
            {
                "topic": "Miller Indices, Interplanar Spacing & Bragg XRD",
                "simple": "To name a crystal plane (hkl): find where it cuts the x, y, z axes → flip them upside down → clear fractions! For directions [uvw], do NOT flip — just take the vector and clear fractions. X-rays bounce brightly only when extra path 2d sin θ fits a whole number of wavelengths (nλ)!",
                "standard": "Interplanar spacing: Orthorhombic 1/d² = h²/a² + k²/b² + l²/c²; Cubic d = a/√(h²+k²+l²). Angle between cubic planes/directions: cos φ = (h₁h₂+k₁k₂+l₁l₂)/[√(h₁²+k₁²+l₁²)√(h₂²+k₂²+l₂²)] (perpendicular iff dot product = 0!). Bragg law: 2d sin θ = nλ (max order n_max = ⌊2d/λ⌋). Systematic absences (allowed reflections): SC = all (hkl); BCC = h+k+l even (h²+k²+l² = 2,4,6,8…); FCC = h,k,l all even or all odd (3,4,8,11,12…).",
                "trap": "For Miller indices of planes (hkl) take RECIPROCALS of intercepts; for directions [uvw] do NOT take reciprocals! Notice plane planar density in SC: σ_100 : σ_110 : σ_111 = 1 : 1/√2 : 1/√3."
            },
            {
                "topic": "Semiconductors, Mass-Action Law & Fermi Energy",
                "simple": "In a pure semiconductor, heating knocks electrons into the conduction band leaving holes behind (n = p = n_i). Dope it with extra electrons (n-type) and holes drop drastically because n·p = n_i² stays locked! Conductivity vs 1/T has 3 steps: freeze-out (steep), saturation (flat!), intrinsic (steep again!).",
                "standard": "Mass-action law: np = n_i² (equilibrium). For n-type with N_d ≫ n_i: n ≈ N_d, p = n_i²/N_d. Free electron Fermi energy (3D): E_F = (ℏ²/2m)(3π²n)^{2/3} ∝ n^{2/3}! Intrinsic E_F = (E_c + E_v)/2 + (3/4)k_BT ln(m_h*/m_e*). Conductivity: σ = nqμ_e + pqμ_h; intrinsic ln σ ≈ const − E_g/(2k_BT) (slope magnitude = E_g/(2k_B)); freeze-out slope ∝ E_d/(2k_B).",
                "trap": "In ln σ vs 1/T for n-type Si (JAM 2022 Q40), slope in intrinsic region gives E_g/(2k_B), slope in freeze-out gives E_d/(2k_B), and in saturation region σ is nearly flat (n ≈ N_d)!"
            }
        ],
        "tables": [
            {
                "caption": "Cubic Crystal Structures Master Table (Guaranteed 2–4 Marks!)",
                "headers": ["Structure", "Atoms/Cell (n)", "Radius r(a)", "Coord. #", "APF", "Allowed XRD (hkl)", "h²+k²+l²"],
                "rows": [
                    ["Simple Cubic (SC)", "1", "a/2", "6", "52.4% (π/6)", "All h, k, l", "1, 2, 3, 4, 5, 6…"],
                    ["Body-Centered (BCC)", "2", "a√3/4", "8", "68.0% (√3π/8)", "h+k+l = even", "2, 4, 6, 8, 10…"],
                    ["Face-Centered (FCC)", "4", "a√2/4", "12", "74.0% (√2π/6)", "All even or all odd", "3, 4, 8, 11, 12…"],
                    ["Diamond Cubic", "8", "a√3/8", "4", "34.0%", "FCC & h+k+l≠4n+2", "3, 8, 11, 16…"],
                ]
            }
        ],
        "formula_card": [
            "ρ = nM / (N_A a³)  |  d_hkl = a / √(h²+k²+l²)  |  2d sin θ = nλ",
            "SC: APF 52% | BCC: 68% (h+k+l even) | FCC: 74% (all even/odd)",
            "np = n_i²  |  p ≈ n_i²/N_d  |  E_F(3D metal) ∝ n^{2/3}",
            "Intrinsic ln σ slope = −E_g/(2k_B)  |  n_max = ⌊2d/λ⌋"
        ]
    }
]

if __name__ == "__main__":
    print(f"OK: {len(NOTES_MODULES)} dual-mode notes modules authored, {sum(len(m['concepts']) for m in NOTES_MODULES)} dual-mode concepts.")
