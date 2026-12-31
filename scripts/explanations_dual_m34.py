# -*- coding: utf-8 -*-
"""
Bespoke Dual-Mode Explanations for Core QBank Modules 3 & 4 (56 Questions):
  - Module 3: Electricity & Magnetism (PH-EM-001 .. 028)
  - Module 4: Mathematical Methods & Error Analysis (PH-MATH-001 .. 028)
"""

DUAL_M34 = {
    # ── MODULE 3: ELECTRICITY & MAGNETISM (28 Q) ─────────────────────────────
    "PH-EM-001": {
        "simple": "Think of a grounded metal shell as an electrical shield connected to Earth: the inner charge pulls an exact opposite −Q onto the inside wall, and the shell happily drains any extra charge away so outside feels zero field!",
        "standard": "By Gauss's law inside a conductor (E = 0), induced charge on the inner surface is −Q. Grounding enforces V = 0 on the outer shell, forcing outer surface charge q_out = 0 so E = 0 for all r > b."
    },
    "PH-EM-002": {
        "simple": "Crossing a flat border between two materials: the sideways part of E stays identical (continuous!), while the straight-through part gets divided by the dielectric constant so εE matches on both sides.",
        "standard": "At a charge-free interface (σ_f = 0), Maxwell's boundary conditions enforce continuity of tangential E (E₁∥ = E₂∥) and normal displacement D (εᵣ₁ E₁⊥ = εᵣ₂ E₂⊥)."
    },
    "PH-EM-003": {
        "simple": "Outside the charged ball, the material doesn't matter — the field is identical to vacuum. Inside the ball, the dielectric softens E by 1/εᵣ, dropping the stored energy inside by that same factor!",
        "standard": "Using electrostatic energy density u = ½ D·E = ½ ε₀εᵣ E², integrating inside (r < a, E ∝ r/εᵣ) gives U_in = q²/(40πε₀εᵣ a) and outside (r > a) gives U_out = q²/(8πε₀a), yielding U_in/U_out = 1/(5εᵣ)."
    },
    "PH-EM-004": {
        "simple": "In a flat uniform electric field, moving along the field drops your voltage by E × (distance along E). Moving sideways changes nothing — just take the dot product E · d!",
        "standard": "Potential difference in a uniform electrostatic field is |ΔV| = |∫ E·dr| = |E · Δr| = E Δr cos θ = 70(1) cos 60° = 35.0 V."
    },
    "PH-EM-005": {
        "simple": "First find brightness (power ÷ tiny spot area = intensity I). Then turn intensity directly into peak electric field using the standard light formula I = ½ cε₀ E₀²!",
        "standard": "Time-averaged Poynting magnitude (intensity) is I = P/A = ½ cε₀ E₀². Solving gives E₀ = √[2I / (cε₀)] ≈ 274.4 kV/m."
    },
    "PH-EM-006": {
        "simple": "An inductor fights fast changes (X_L = ωL) and a capacitor fights slow changes (X_C = 1/ωC). Subtract the two to see who wins, then combine with R via Pythagoras to get total resistance Z!",
        "standard": "Series RLC complex impedance is Z = R + j(ωL − 1/ωC), with magnitude |Z| = √[R² + (X_L − X_C)²], phase tan φ = (X_L − X_C)/R, and resonance at ω₀ = 1/√(LC)."
    },
    "PH-EM-007": {
        "simple": "Loop Q acts like a tiny bar magnet whose field weakens like 1/s³ far away. As its current changes, the magnetic flux threading loop P changes — generating an induced voltage proportional to dI/dt!",
        "standard": "Far-field on-axis dipole field is B(s) = μ₀ m/(2πs³) = μ₀ I R₂²/(2s³). Mutual flux Φ_P = B(s)(πR₁²) gives induced EMF |ε| = M|dI/dt| = [μ₀π R₁² R₂²/(2s³)]|dI/dt|."
    },
    "PH-EM-008": {
        "simple": "A real material behaves like a leaky capacitor: ordinary current leaks through (σE) while charging field shifts displace charge (ωεE). They tie equally when σ = ωε₀εᵣ!",
        "standard": "Comparing conduction current density J_c = σE and harmonic displacement current density |J_d| = ωε₀εᵣ E, equality |J_c| = |J_d| occurs at crossover angular frequency ω = σ/(ε₀εᵣ)."
    },
    "PH-EM-009": {
        "simple": "Only the sideways jump in the magnetic field across a flat sheet tells you how much surface current flows there! Take the sideways difference (B₂ − B₁), divide by μ₀, and spin it 90° with the normal vector.",
        "standard": "Ampère's boundary condition across a current sheet is n̂ × (B₂ − B₁) = μ₀ K. The normal component B_z is continuous while the tangential jump yields |K| = |ΔB∥|/μ₀."
    },
    "PH-EM-010": {
        "simple": "Surprise! The battery's electrical energy actually pours IN through the empty air right outside the wire's surface and turns into heat inside! Inside a virtual sphere catching length D of the wire, you catch fraction D/L of total power V²/R.",
        "standard": "By Poynting's theorem, energy flows radially inward across the wire surface with flux equal to local Joule dissipation: ∮ S·dA = I²R_seg = (D/L)(V²/R) = 0.03125 W."
    },
    "PH-EM-011": {
        "simple": "Any spinning uniformly charged object has a magic fixed ratio between its magnet strength (μ) and its spin amount (L): always Q/(2m) — the radius and spin speed cancel completely!",
        "standard": "For a rotating ring (or any body with identical charge and mass density profiles), magnetic moment μ = IA = (Qω/2π)(πR²) = ½QωR² and angular momentum L = mR²ω, giving gyromagnetic ratio μ/L = Q/(2m)."
    },
    "PH-EM-012": {
        "simple": "Between two charging capacitor plates there's no wire, yet a changing electric field still creates swirling circles of magnetic field right in the air gap — just like a real wire would!",
        "standard": "Ampère–Maxwell's law ∮ B·dl = μ₀ε₀ dΦ_E/dt on a circular contour of radius r < R yields B(r,t) = ½ μ₀ε₀ r (dE/dt), linearly growing with r and proportional to cos(ωt)."
    },
    "PH-EM-013": {
        "simple": "An LC circuit is just a playground swing between electric energy in the capacitor (½CV₀²) and magnetic energy in the coil (½LI₀²). Setting those two peaks equal immediately unlocks L and the oscillation speed!",
        "standard": "Conservation of electromagnetic energy requires ½CV₀² = ½LI₀² ⇒ L = C(V₀/I₀)² = 2.5 mH, with angular frequency ω = 1/√(LC) = 10⁴ rad/s and total energy U = ½CV₀² = 8 μJ."
    },
    "PH-EM-014": {
        "simple": "Glue two identical pyramids base-to-base to trap the charge right at the dead center of a closed octahedron! Total flux leaving all 8 triangular walls is q/ε₀ — so half leaves one pyramid: q/(2ε₀)!",
        "standard": "By Gauss's law and mirror symmetry, placing an identical pyramid underneath encloses q in a closed volume with net flux q/ε₀; thus flux through the upper four sloping faces equals q/(2ε₀)."
    },
    "PH-EM-015": {
        "simple": "Positive charge packed between two grounded walls pushes the voltage UP into a smooth hill peaking in the middle. Just check which option equals 0 at both walls and curves downward (−d²V/dx² = ρ/ε₀ > 0)!",
        "standard": "Solving the 1D Poisson equation d²V/dx² = −ρ(x)/ε₀ subject to Dirichlet boundary conditions V(0) = V(d) = 0 yields the unique electrostatic potential profile."
    },
    "PH-EM-016": {
        "simple": "Light's E arrow, B arrow, and travel direction k always form a clean 3D right-hand corner! Reject any option not at 90° to k, then confirm E × B points forward along +k!",
        "standard": "From Faraday's law for a plane wave, B = (1/c)(k̂ × E). With k̂ = (î + ĵ)/√2 and Ê = ẑ, cross product yields B = (E₀/c√2)(î − ĵ), verified by E × B ∝ +k̂."
    },
    "PH-EM-017": {
        "simple": "To go from magnetic potential A to real current density J, just take two curls: first B = ∇ × A, then J = (∇ × B)/μ₀. Since A only depends on x² and y², only simple constants survive!",
        "standard": "Because ∇·A = 2ax ≠ 0 (not Coulomb gauge), compute explicitly: B = ∇ × A = −2by k̂, then J = (∇ × B)/μ₀ = −(2b/μ₀) î."
    },
    "PH-EM-018": {
        "simple": "Stand outside a breathing charged balloon — as long as its total charge doesn't change and it stays perfectly round, Gauss's law says the outside electric field never notices it breathing at all (zero ripples, zero light radiated)!",
        "standard": "By spherical symmetry and Gauss's law, E(r > R_max) = Q/(4πε₀r²) is strictly time-independent. Consequently B = 0 and Poynting flux S = 0 outside — a spherically pulsating charge emits zero EM radiation."
    },
    "PH-EM-019": {
        "simple": "Light waves in empty space NEVER vibrate forward-and-backward — only sideways! So the travel arrow k and field arrow E must be strictly perpendicular (dot product k · E = 0).",
        "standard": "Gauss's law in source-free space (∇·E = 0) reduces for plane waves to ik · E = 0 ⇒ k · E = 0. Substituting k = (a, −600, 0) and E ∝ (4, 3, 0) yields 4a − 1800 = 0 ⇒ a = 450 m⁻¹."
    },
    "PH-EM-020": {
        "simple": "A genuine static electric field can NEVER swirl around in a closed loop (you'd get free infinite energy going in a circle!). Setting its swirl (curl) to zero kills the bad B term immediately!",
        "standard": "Electrostatic fields are conservative and irrotational: ∇ × F = 0. In cylindrical coordinates, (∇ × F)_φ = −∂F_z/∂s = B/s² = 0 requires B = 0."
    },
    "PH-EM-021": {
        "simple": "At the magic resonant speed ω₀ = 1/√(LC), the coil's resistance and capacitor's resistance cancel each other cleanly — letting maximum current zoom through the loop!",
        "standard": "Resonance in a series LC circuit occurs when X_L = X_C ⇒ ω₀ = 1/√(LC) = 1/√(10⁻⁷) = 3162 rad/s (f₀ ≈ 503 Hz), where net reactive impedance vanishes."
    },
    "PH-EM-022": {
        "simple": "Frozen polarization inside a shell pulls bound charge to both surfaces (+ on one, − on the other). Because the arrows spread as 1/r², the bulk inside stays completely neutral — total bound charge always adds up to zero!",
        "standard": "Bound volume charge ρ_b = −∇·P = −(1/r²)∂(r² P_r)/∂r = 0 for P = (k/r²)r̂. Surface bound charges σ_b = P·n̂ give +k/b² at r = b and −k/a² at r = a, summing to zero net bound charge."
    },
    "PH-EM-023": {
        "simple": "Only the plain resistor R burns real heat power — coils and capacitors just bounce energy back and forth! Find total impedance Z first, get rms current I = V/Z, then compute P = I²R.",
        "standard": "At 50 Hz (ω = 100π rad/s), X_L = ωL, X_C = 1/(ωC), and |Z| = √[R² + (X_L − X_C)²]. True average power dissipated is P_avg = V_rms I_rms cos φ = I_rms² R = 298.1 W."
    },
    "PH-EM-024": {
        "simple": "A coil acts like heavy inertia for electric current — when you flip the switch, current ramps up smoothly instead of jumping! After one time constant τ = L/R, it reaches 63.2% of its final steady value.",
        "standard": "Solving L di/dt + Ri = ε with i(0) = 0 yields i(t) = (ε/R)(1 − e^{−t/τ}), where τ = L/R = 1 μs. At t = τ, i = 1 mA × (1 − e⁻¹) ≈ 0.632 mA."
    },
    "PH-EM-025": {
        "simple": "Slice the spinning ring-sheet into paper-thin circular hoops. Each hoop is a tiny current loop whose magnet strength is (loop current × loop area) — add all the hoops from R₁ to R₂!",
        "standard": "A concentric ring of width dr carries charge dQ = 2πσr dr and current dI = dQ(ω₀/2π) = σω₀r dr. Integrating magnetic dipole moment dμ = dI(πr²) from R₁ to R₂ yields μ = (π/4)σω₀(R₂⁴ − R₁⁴)."
    },
    "PH-EM-026": {
        "simple": "Magnetic force NEVER pushes along the velocity or along B — it kicks sideways at 90° to both! Since v lies in the yz-plane and B points along z, the initial kick MUST shoot straight along x!",
        "standard": "Lorentz force F = q(v × B). With v = (v/√2)(ŷ + ẑ) and B = B₀ ẑ, F = (qvB₀/√2)(ŷ × ẑ) = (qvB₀/√2)x̂, giving initial acceleration a = [qvB₀/(√2 m)]x̂ (and helical motion)."
    },
    "PH-EM-027": {
        "simple": "Careful — in 3D space between two shells, voltage curves as 1/r, NOT a straight line! Fit A/r + B to the inner and outer walls, then plug in 3R/2 to get 5V/3 (1.67V), slightly higher than 1.5V.",
        "standard": "In the charge-free annular region, spherical Laplace equation ∇²V = 0 yields V(r) = A/r + B. Applying V(R) = V and V(2R) = 2V gives A = −2VR, B = 3V, so V(3R/2) = 5V/3 ≈ 1.67 V."
    },
    "PH-EM-028": {
        "simple": "Replace the flat metal mirror with an imaginary twin charge −q at distance d behind the glass. Because the field only actually exists on YOUR side (not behind the mirror), the stored energy is HALF of a normal pair!",
        "standard": "By the method of images, the real charge +q experiences attractive force F(z) = −q²/(16πε₀z²) from image −q at −z. Integrating work from ∞ to d yields electrostatic energy U = −q²/(16πε₀d)."
    },

    # ── MODULE 4: MATHEMATICAL METHODS & ERROR ANALYSIS (28 Q) ───────────────
    "PH-MATH-001": {
        "simple": "Since length goes like time SQUARED (l ∝ t²), every 1% slip in timing hits length TWICE (2%)! Add the % error in g to double the % error in time to get the worst-case total.",
        "standard": "From T = 2π√(l/g) with T = t/N, l = gt²/(4π²N²). Maximum relative uncertainty adds linearly: (δl/l)_max = δg/g + 2(δt/t) = 2.5% + 2(1/80×100%) = 5.0%."
    },
    "PH-MATH-002": {
        "simple": "The position arrow r points straight outward everywhere like spokes on a 3D ball. Its total 'outwardness' (divergence) is simply 1 + 1 + 1 = 3 — multiply by the ball's volume to get total flux!",
        "standard": "By Gauss's divergence theorem, ∬_S r·n̂ dS = ∭_V (∇·r) dV. Since ∇·r = ∂x/∂x + ∂y/∂y + ∂z/∂z = 3, the closed surface flux equals 3V."
    },
    "PH-MATH-003": {
        "simple": "Two eigenvalues always ADD up to the trace (1) and MULTIPLY to the determinant (−1)! Just solve λ² − λ − 1 = 0 to grab the famous golden ratio pair.",
        "standard": "The characteristic polynomial of a 2×2 matrix is λ² − Tr(A)λ + det(A) = 0. Substituting Tr = 1, det = −1 gives λ² − λ − 1 = 0 ⇒ λ = (1 ± √5)/2."
    },
    "PH-MATH-004": {
        "simple": "Never actually multiply the whole matrix out to find eigenvalues of I + A + A²! Just apply the exact same formula to the sum of eigenvalues using Trace (sum) and Determinant (product) — 10× faster!",
        "standard": "Using similarity invariance, Tr(I + A + A²) = n + Tr(A) + Tr(A²). Since Tr(A²) = Tr(A)² − 2 det(A) for 2×2 matrices, Tr(B) = 2 + 2.5 + (6.25 − 3) = 7.75."
    },
    "PH-MATH-005": {
        "simple": "Write the complex number as a length (2) times a clock angle (−60°). Cubing simply cubes the length (2³ = 8) and triples the clock angle (−180° = straight left on the number line = −8)!",
        "standard": "In polar form, 1 − i√3 = 2 e^{−iπ/3}. By De Moivre's theorem, (1 − i√3)³ = 2³ e^{−iπ} = 8(−1) = −8."
    },
    "PH-MATH-006": {
        "simple": "Flipping a product reverses its order: (PQ)† = Q†P† = QP. So PQ stays symmetric ONLY when P and Q commute — while P + Q and the anticommutator PQ + QP always stay safely Hermitian!",
        "standard": "Given P† = P and Q† = Q: (P + Q)† = P + Q and (PQ + QP)† = QP + PQ are always Hermitian; (PQ)† = QP = PQ iff [P, Q] = 0, and i[P, Q] is Hermitian while [P, Q] is anti-Hermitian."
    },
    "PH-MATH-007": {
        "simple": "Use the vector identity 'div minus Lap' instead of taking two giant curls! Wait — for V = xyz k̂, each term is easy enough to compute explicitly without missing a sign.",
        "standard": "Applying ∇ × (∇ × V) = ∇(∇·V) − ∇²V: since ∇²(xyz) = 0, it reduces cleanly to ∇(∂(xyz)/∂z) = ∇(xy) = y î + x ĵ, lying strictly in the xy-plane."
    },
    "PH-MATH-008": {
        "simple": "Since x² looks identical mirrored left-to-right (even function!), ALL sine waves automatically disappear (bₙ = 0). Only the flat average (a₀) and symmetric cosine waves (aₙ) survive!",
        "standard": "Because f(x) = x² is even on [−π, π], Fourier sine coefficients vanish identically (bₙ = 0). Cosine coefficients are a₀ = 2π²/3 and aₙ = 4(−1)ⁿ/n²."
    },
    "PH-MATH-009": {
        "simple": "Never integrate around a circle line-by-line when Green's theorem lets you turn it into a super-simple flat area integral! Subtract ∂P/∂y from ∂Q/∂x — all the messy trig terms cancel cleanly!",
        "standard": "By Green's theorem, ∮(P dx + Q dy) = ∬(∂Q/∂x − ∂P/∂y) dA. Here ∂Q/∂x − ∂P/∂y = (1/π)[(1 − cos y) − (−cos y)] = 1/π, so the integral equals (1/π)(π·1²) = 1."
    },
    "PH-MATH-010": {
        "simple": "That's the exact equation of a damped spring! Solve its characteristic quadratic (−2 ± i) to get a shrinking sine wave e^{−2x} sin x, then plug in π/2!",
        "standard": "Characteristic equation r² + 4r + 5 = 0 yields roots r = −2 ± i, giving general solution y(x) = e^{−2x}(A cos x + B sin x). Initial conditions y(0) = 0, y'(0) = 1 give y(x) = e^{−2x} sin x ⇒ y(π/2) = e^{−π} ≈ 0.043."
    },
    "PH-MATH-011": {
        "simple": "Use the chain rule for area scaling (Jacobians multiply!): first go from (u, v) to (x, y) getting r², then go from (x, y) to polar (r, θ) getting r — multiply them to get r³!",
        "standard": "By the Jacobian chain rule, ∂(u,v)/∂(r,θ) = [∂(u,v)/∂(x,y)][∂(x,y)/∂(r,θ)] = (x² + y²)(r) = r³."
    },
    "PH-MATH-012": {
        "simple": "Flipping a matrix turns its determinant upside down: det(A⁻¹) = 1 / det(A). So just compute the tiny determinant of A once and take its reciprocal!",
        "standard": "Using the multiplicative property det(A A⁻¹) = det(I) = 1, det(A⁻¹) = 1/det(A). Expanding A yields det(A) = 1 ⇒ det(A⁻¹) = 1 (verify row expansion)."
    },
    "PH-MATH-013": {
        "simple": "This is pure simple harmonic motion (A cos ωt + B sin ωt). At a quarter period (ωt = π/2), cosine dies to zero and sine hits 1 — so only B (= y'(0)/ω) survives!",
        "standard": "Solution of y'' + ω²y = 0 is y(t) = A cos(ωt) + B sin(ωt) with A = y(0) = 1/2 and B = y'(0)/ω = 1/ω. Evaluating at t = π/(2ω) yields y = B = 1/ω."
    },
    "PH-MATH-014": {
        "simple": "Careful with the wording! First write the Taylor formula centered at x₀ = 1 using (x − 1) and (x − 1)². Then expand the brackets — the plain x term is 3 − 6 = −3, NOT +3!",
        "standard": "Second-order Taylor polynomial of f(x) = x³ − 8 around x₀ = 1 is P₂(x) = f(1) + f'(1)(x−1) + ½f''(1)(x−1)² = −7 + 3(x−1) + 3(x−1)² = 3x² − 3x − 7, whose linear x-coefficient is −3."
    },
    "PH-MATH-015": {
        "simple": "Don't waste time with scary partial derivatives! Plug x = at and y = bt straight in FIRST — both a and b vanish instantly leaving t(e^{bt} + e^{at}), whose slope at 0 is just 1 + 1 = 2!",
        "standard": "Direct substitution reduces f(x(t), y(t)) = t(e^{bt} + e^{at}). Applying the product rule gives df/dt = e^{bt} + e^{at} + t(be^{bt} + ae^{at}), evaluating to 2 at t = 0."
    },
    "PH-MATH-016": {
        "simple": "For a system equal to zero to have a sneaky non-zero answer, its determinant MUST equal zero! Set det(A) = 0 to get m² − a² = −3, then double-check with a = 2, m = 1 (two columns become identical!).",
        "standard": "A homogeneous linear system Ax = 0 admits non-trivial solutions iff det(A) = 0. Expanding det = a(3 + m² − a²) = 0 with a ≠ 0 requires m² − a² = −3."
    },
    "PH-MATH-017": {
        "simple": "First simplify the fraction (1−i)/(1+i) by multiplying top and bottom by (1−i): it shrinks all the way down to just −i! Now just count how many quarter-turns reach −1!",
        "standard": "Rationalizing yields (1 − i)/(1 + i) = −i = e^{−iπ/2}. Raising to power n/2 gives e^{−inπ/4} = −1 = e^{−i(2k+1)π} ⇒ n = 4(2k + 1) (e.g., n = 4)."
    },
    "PH-MATH-018": {
        "simple": "Plug in z = x + iy and watch the imaginary parts cancel! You're left with 2(x² − y²) = 4, or x² − y² = 2 — the textbook equation of a hyperbola!",
        "standard": "Writing z = x + iy, z² + z̄² = 2 Re(z²) = 2(x² − y²) = 4 ⇒ x²/2 − y²/2 = 1, defining a rectangular hyperbola in the Argand plane."
    },
    "PH-MATH-019": {
        "simple": "A flat 2D force field is conservative (zero loop work) when its x-part changes with y at the exact same rate its y-part changes with x! Match the coefficients one-by-one.",
        "standard": "Exactness (irrotational condition ∇ × F = 0) in 2D requires ∂F_x/∂y = ∂F_y/∂x ⇒ 2ay + bx = 8x + 4y. Equating like terms yields a = 2, b = 8."
    },
    "PH-MATH-020": {
        "simple": "Plug cos x ≈ 1 − x²/2 into e^{cos x} = e · e^{−x²/2} ≈ e(1 − x²/2)! The number sitting in front of x² pops straight out as −e/2.",
        "standard": "Using Maclaurin series cos x = 1 − x²/2 + O(x⁴), e^{cos x} = e · exp(−x²/2 + O(x⁴)) = e[1 − x²/2 + O(x⁴)], so the x² coefficient is −e/2."
    },
    "PH-MATH-021": {
        "simple": "Guess two quick numbers that ADD to 6 (trace) and MULTIPLY to 8 (determinant): 2 and 4! No quadratic formula even needed!",
        "standard": "Eigenvalues satisfy λ² − Tr(M)λ + det(M) = λ² − 6λ + 8 = (λ − 2)(λ − 4) = 0 ⇒ λ = 2, 4."
    },
    "PH-MATH-022": {
        "simple": "Symmetric (even) curves only build from cosines; flip-symmetric (odd) curves only build from sines! f₁ has only even powers (cosines only) and f₂ has only odd powers (sines only).",
        "standard": "By parity orthogonality on symmetric interval [−T/2, T/2]: f₁(−t) = f₁(t) implies bₙ = 0 (cosine series), while f₂(−t) = −f₂(t) implies a₀ = aₙ = 0 (sine series)."
    },
    "PH-MATH-023": {
        "simple": "Instead of integrating over a whole curved dome, Stokes' theorem lets you just walk around the flat bottom rim circle! Even better: swap the dome for its flat circular lid and use area πR²!",
        "standard": "By Stokes' theorem, ∬_S (∇ × F)·n̂ dS = ∮_∂S F·dr depends only on the equatorial boundary circle z = 0, x² + y² = R². Using ∂F_y/∂x − ∂F_x/∂y = 1 on the flat disc yields πR²."
    },
    "PH-MATH-024": {
        "simple": "A sharp V-corner like |x| breaks the 1st derivative; a smoother bend like x|x| has a smooth slope (2|x|), so its 1st derivative passes fine — it's the 2nd derivative (curvature) that suddenly jumps!",
        "standard": "For f(x) = x|x|, f'(x) = 2|x| is continuous at x = 0, whereas f''(x) = 2 sgn(x) has a jump discontinuity from −2 to +2 at x = 0 (unlike smooth polynomials or cos|x| = cos x)."
    },
    "PH-MATH-025": {
        "simple": "Even though 0^0 looks scary, take the log: x ln x shrinks right down to 0 as x approaches 0+ — and e^0 is simply 1!",
        "standard": "Writing L = exp[lim_{x→0⁺} x ln x], apply L'Hôpital's rule to (ln x)/(1/x): lim (−1/x)/(−1/x²) = lim (−x) = 0 ⇒ L = e⁰ = 1."
    },
    "PH-MATH-026": {
        "simple": "Don't waste 3 minutes computing cofactors! Just multiply A by the option matrix — the correct inverse pops out the identity matrix (1s on diagonal, 0s everywhere else) instantly!",
        "standard": "Since det(A) = 1, A⁻¹ = adj(A) has integer entries; verify directly via AA⁻¹ = I."
    },
    "PH-MATH-027": {
        "simple": "The gradient arrow ∇V ALWAYS points straight perpendicular out of any level surface (just like straight uphill on a contour map!). Plug in the point and divide by the arrow's length to make it length 1.",
        "standard": "Unit normal to level surface V(x,y,z) = const is n̂ = ∇V / |∇V|. Evaluating ∇V = (8x, 1, 2z) at (1, 2, 1) gives (8, 1, 2), normalized by √69."
    },
    "PH-MATH-028": {
        "simple": "Average gives the best estimate (10.0 Ω), spread measures how tightly clustered your readings are, and dividing standard deviation by √N tells you how trustworthy the average itself is!",
        "standard": "For N measurements {x_i}, sample mean x̄ = (1/N)∑x_i, sample standard deviation s = √[∑(x_i − x̄)²/(N−1)], and standard error of the mean σ_mean = s/√N."
    },
}
