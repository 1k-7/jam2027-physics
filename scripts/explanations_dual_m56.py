# -*- coding: utf-8 -*-
"""
Bespoke Dual-Mode Explanations for Core QBank Modules 5 & 6 (56 Questions):
  - Module 5: Kinetic Theory, Thermodynamics & Stat Mech (PH-THM-001 .. 028)
  - Module 6: Quantum Mechanics & Modern Physics (PH-QM-001 .. 028)
"""

DUAL_M56 = {
    # ── MODULE 5: THERMODYNAMICS, KTG & STAT MECH (28 Q) ─────────────────────
    "PH-THM-001": {
        "simple": "Hot metal cools down while cool water warms up until both meet at one middle temperature (T_f). Add the negative entropy change of the hot metal to the bigger positive entropy change of the water — the total is always positive!",
        "standard": "Thermal equilibrium sets T_f = (C₁T₁ + C₂T₂)/(C₁ + C₂) = 400 K. Total entropy change of the isolated system is ΔS_univ = C₁ ln(T_f/T₁) + C₂ ln(T_f/T₂) = +537.6 J/K > 0 (Clausius inequality)."
    },
    "PH-THM-002": {
        "simple": "When ice melts or water boils, the Gibbs energy curve stays smooth (continuous), yet its slope (entropy & volume) suddenly jumps — that's why boiling absorbs latent heat at a steady temperature!",
        "standard": "In a first-order phase transition (Ehrenfest classification), specific Gibbs potential g(T, P) is continuous across the coexistence curve while its first derivatives s = −(∂g/∂T)_P and v = (∂g/∂P)_T exhibit finite jump discontinuities."
    },
    "PH-THM-003": {
        "simple": "Because volume only cares about current T and P (not the path you took), mixed second derivatives must match! Comparing the T-slope of κ with the P-slope of β locks them equal with a minus sign.",
        "standard": "Exactness of state differential dV/V = β dT − κ dP requires equality of mixed partials: (∂β/∂P)_T = −(∂κ/∂T)_P."
    },
    "PH-THM-004": {
        "simple": "How heat capacity C_V changes with volume is controlled completely by the CURVATURE of pressure vs temperature! Differentiate P twice with respect to T and multiply by T — the AT term dies instantly!",
        "standard": "Combining C_V = T(∂S/∂T)_V with Maxwell relation (∂S/∂V)_T = (∂P/∂T)_V gives (∂C_V/∂V)_T = T(∂²P/∂T²)_V = 6BT²/V ∝ T²."
    },
    "PH-THM-005": {
        "simple": "A Carnot engine is the best possible heat engine allowed by physics — its efficiency depends ONLY on the cold and hot Kelvin temperatures: 1 − T_L/T_H. Knowing its work per cycle gives Q_H and Q_L immediately!",
        "standard": "For a reversible Carnot cycle, η = 1 − T_L/T_H = W/Q_H = 1/3 and ΔS_cycle = Q_H/T_H − Q_L/T_L = 0."
    },
    "PH-THM-006": {
        "simple": "Weird but famous gas fact: making an ideal gas thicker (higher pressure) does NOT make it stickier! More molecules carry momentum, sure — but they bump into each other proportionally sooner, cancelling out completely!",
        "standard": "Elementary kinetic theory yields η ≈ (1/3) ρ v̄ λ = (1/3)(m v̄)/(√2 σ), which is independent of pressure/density and scales as η ∝ √T (for hard spheres)."
    },
    "PH-THM-007": {
        "simple": "Remember the 1-2-3 speed ladder: most probable uses √2, average uses √(8/π), and rms uses √3! So the ratio v_rms : v_p is always √(3/2) ≈ 1.225!",
        "standard": "From the Maxwell–Boltzmann speed distribution, v_p = √(2k_BT/m), v_avg = √(8k_BT/πm), and v_rms = √(3k_BT/m), giving v_rms/v_p = √(3/2)."
    },
    "PH-THM-008": {
        "simple": "Mean free path asks how far a molecule flies between bumps. More room (bigger V) stretches the gap (∝ V), while fatter atoms (bigger radius r) bump WAY sooner (∝ 1/r²)!",
        "standard": "Hard-sphere mean free path is λ = V / (√2 N π d²) ∝ V / r². At fixed N, λ_Ar/λ_He = (V_Ar/V_He)(r_He/r_Ar)² = 2 / 1.5² ≈ 0.89."
    },
    "PH-THM-009": {
        "simple": "At freezing cold, every molecule sits lazily on the bottom floor (energy −ε). At blazing hot, they split 50–50 between bottom and top (average energy 0). The smooth hyperbolic curve −ε tanh(ε/k_BT) bridges both extremes!",
        "standard": "Canonical partition function Z₁ = e^{βε} + e^{−βε} = 2 cosh(βε) yields mean single-particle energy ⟨e⟩ = −∂(ln Z₁)/∂β = −ε tanh(ε/k_BT)."
    },
    "PH-THM-010": {
        "simple": "Fermions refuse to share a seat, so they push outward hardest (highest pressure!). Bosons love crowding into the same slow seat (lowest pressure!). Classical particles sit cleanly in the middle!",
        "standard": "Quantum exchange statistics induce effective repulsion for fermions (Pauli exclusion) and effective attraction for bosons relative to Maxwell–Boltzmann particles, enforcing P_FD > P_MB > P_BE at fixed (N, V, T)."
    },
    "PH-THM-011": {
        "simple": "Energy per unit frequency isn't the same number as energy per unit wavelength! Multiply by |dν/dλ| = c/λ² (= ν²/c) so the total energy in every color band stays exact!",
        "standard": "By conservation of spectral energy ρ_T(λ)|dλ| = ρ_T(ν)|dν| with ν = c/λ, the Jacobian transformation yields ρ_T(λ) = (ν²/c) ρ_T(ν) = 24 J/m⁴."
    },
    "PH-THM-012": {
        "simple": "Squeezing water raises its boiling point because steam takes up way more room than liquid water! Clausius–Clapeyron simply links extra pressure ΔP straight to the temperature jump ΔT.",
        "standard": "The Clausius–Clapeyron equation dP/dT = L / (T Δv) gives ΔT ≈ (T Δv / L) ΔP = 0.96 K for the given pressure rise."
    },
    "PH-THM-013": {
        "simple": "On a T–S graph, constant temperature is a flat horizontal line and constant entropy (adiabatic) is a straight vertical line — so an entire Carnot cycle is literally just a neat rectangle!",
        "standard": "A reversible Carnot cycle maps to a rectangle on the T–S plane bounded by isotherms T₁, T₂ and isentropes S_A, S_B; enclosed area equals net work W = (T₁ − T₂)(S_B − S_A)."
    },
    "PH-THM-014": {
        "simple": "For an ideal gas, internal energy U only cares about temperature T (never volume!), while entropy S grows logarithmically when you heat it up (ln T) or give it more room to spread out (ln V).",
        "standard": "For a constant-C_V ideal gas, U(T) = nC_V T + const and S(T,V) = nC_V ln T + nR ln V + const; adiabatic reversible processes obey TV^{γ−1} = const (ΔS = 0)."
    },
    "PH-THM-015": {
        "simple": "At steady temperature, an ideal gas has zero change in internal energy — so every joule of heat poured in turns straight into expansion work: Q = nRT ln(V_f/V_i)!",
        "standard": "Along a reversible isotherm (ΔU = 0), the first law gives Q = W = nRT ln(V_f/V_i) = (1)(8.314)(273) ln(1.6/1.5) ≈ 17.6 J."
    },
    "PH-THM-016": {
        "simple": "When two gases touch through a heat-conducting wall, they just share total energy according to their heat capacity size (3×3 = 9 parts vs 5×2 = 10 parts) — you don't even need to calculate T!",
        "standard": "Equipartition assigns constant heat capacities C₁ = (3/2)N₁R and C₂ = (5/2)N₂R. Thermal equilibrium equalizes T, partitioning energy proportionally: U₁ = U_tot [C₁/(C₁ + C₂)] = 1500 × (9/19) ≈ 711 J."
    },
    "PH-THM-017": {
        "simple": "Each spin has 4 choices, so N spins have 4^N total patterns! Take the log of 4^N (= 2N ln 2) and multiply by k_B — ordered state only has 1 pattern (ln 1 = 0).",
        "standard": "By Boltzmann's entropy formula S = k_B ln Ω, Ω_dis = 4^N and Ω_ord = 1 yield ΔS = k_B ln(4^N) = 2N k_B ln 2."
    },
    "PH-THM-018": {
        "simple": "Notice room-temp thermal energy (25.8 meV) is HUGE compared to the tiny gaps (0, 1, 2 meV)! So all three shelves are almost equally crowded, putting average energy just a hair under 1.00 meV!",
        "standard": "Canonical expectation ⟨E⟩ = (∑ E_i e^{−βE_i})/(∑ e^{−βE_i}) with β⁻¹ = k_BT = 25.8 meV yields ⟨E⟩ ≈ 0.97 meV."
    },
    "PH-THM-019": {
        "simple": "Double a glowing object's Kelvin temperature and its peak color shifts to HALF the wavelength (hotter = bluer!), while its total radiated power EXPLODES by 2⁴ = 16 times!",
        "standard": "By Wien's displacement law (λ_max T = b), T → 2T halves λ_max; by Stefan–Boltzmann's law (u = aT⁴), total energy density scales by 2⁴ = 16."
    },
    "PH-THM-020": {
        "simple": "In any Carnot rectangle, the two straight vertical adiabats connect the exact same pair of temperatures T₁ and T₂ — which forces the expansion ratio on the hot side to match the compression ratio on the cold side!",
        "standard": "Along adiabats T₁V_B^{γ−1} = T₂V_C^{γ−1} and T₁V_A^{γ−1} = T₂V_D^{γ−1}; dividing yields V_B/V_A = V_C/V_D (and V_C/V_B = V_D/V_A = 2)."
    },
    "PH-THM-021": {
        "simple": "Constant temperature means ΔU = 0! Spreading into double the room increases entropy by +nR ln 2, which automatically pulls Helmholtz free energy F = U − TS DOWN by −nRT ln 2!",
        "standard": "For an isothermal ideal-gas doubling (V → 2V): ΔU = 0, ΔS = nR ln 2 > 0, and ΔF = ΔU − TΔS = −nRT ln 2 < 0."
    },
    "PH-THM-022": {
        "simple": "N(x)/N₀ is simply the fraction surviving at least distance x! So the fraction stopping BETWEEN λ and 2λ is just (survivors at λ) minus (survivors at 2λ) = e⁻¹ − e⁻²!",
        "standard": "For exponential survival distribution P(X ≥ x) = e^{−x/λ}, the probability in interval [λ, 2λ] is P(λ ≤ X ≤ 2λ) = e⁻¹ − e⁻²."
    },
    "PH-THM-023": {
        "simple": "In free expansion into a vacuum, the gas pushes against nothing (zero work!) and no heat enters (isolated!) — so energy and temperature stay flat! Still, it's irreversible, so entropy shoots UP!",
        "standard": "Joule free expansion has Q = W = 0 ⇒ ΔU = 0 ⇒ ΔT = 0 for an ideal gas; because expansion into vacuum is irreversible, ΔS = nR ln(V₂/V₁) > 0."
    },
    "PH-THM-024": {
        "simple": "Never average γ directly! Convert each gas to its heat capacity C_V = R/(γ − 1), average those by moles, add 1R for C_P, then divide C_P/C_V to get the true mixture γ!",
        "standard": "Molar heat capacities add extensively: C_V,mix = (n₁C_V1 + n₂C_V2)/(n₁+n₂) = 2.083R, C_P,mix = C_V,mix + R = 3.083R, yielding γ_mix = C_P,mix/C_V,mix = 1.48."
    },
    "PH-THM-025": {
        "simple": "The body warms smoothly from T to 2T (entropy +C_P ln 2), while the huge ocean stays at 2T and gives up heat C_P T (entropy −½C_P). Add them: +0.693 − 0.500 = +0.193 C_P!",
        "standard": "ΔS_body = ∫_T^{2T} (C_P/T') dT' = C_P ln 2 and ΔS_res = −Q/(2T) = −C_P/2; total universe entropy increase is ΔS_univ/C_P = ln 2 − 0.5 ≈ 0.19."
    },
    "PH-THM-026": {
        "simple": "Heating water in two gentler steps (300→310→320 K) wastes way less entropy than dunking straight into 320 K! Compute water's total entropy gain minus each reservoir's loss at its own fixed Kelvin temperature.",
        "standard": "Because entropy is a state function, ΔS_water = C ln(320/300) = +64.54 cal/K. Subtracting reservoir losses (10000/310 + 10000/320) yields ΔS_univ = +1.03 cal/K."
    },
    "PH-THM-027": {
        "simple": "Smartest exam trick ever: entropy doubles if you double both energy AND volume! Check the four options — only √(UV) doubles when you double both U and V!",
        "standard": "Substituting U = PV and P = cT² into dS = (dU + PdV)/T yields the exact differential dS = √c d[2√(UV)] ⇒ S ∝ √(UV) (consistent with degree-1 extensivity)."
    },
    "PH-THM-028": {
        "simple": "At the critical point of a real gas, the bumpy S-curve flattens out completely! Plug the famous trio v_c = 3b, P_c = a/(27b²), RT_c = 8a/(27b) into Z_c = P_c v_c/(RT_c) — every constant cancels to 3/8!",
        "standard": "Enforcing (∂P/∂v)_T = (∂²P/∂v²)_T = 0 on the van der Waals EOS gives universal critical compressibility factor Z_c = P_c v_c/(RT_c) = 3/8 = 0.375."
    },

    # ── MODULE 6: QUANTUM MECHANICS & MODERN PHYSICS (28 Q) ──────────────────
    "PH-QM-001": {
        "simple": "The particle is a weighted cocktail of energy stairs: probability of stair n is simply its coefficient SQUARED! Compute the average stair number ⟨n⟩, then plug into (⟨n⟩ + ½)ℏω!",
        "standard": "By Born's rule, P_n = |c_n|² = (1/2)^{n+1}, a geometric distribution with mean ⟨n⟩ = ∑ n (1/2)^{n+1} = 1. Thus ⟨E⟩ = (⟨n⟩ + ½)ℏω = (3/2)ℏω = 0.75 × (2ℏω)."
    },
    "PH-QM-002": {
        "simple": "Adding a linear tilt (+3ax) to a parabola bowl doesn't bend the bowl at all — it just slides the bowl sideways AND drops its bottom down by −(slope)²/(2k)!",
        "standard": "Completing the square on V₂(x) = ½kx² + cx = ½k(x + c/k)² − c²/(2k) leaves harmonic frequency ω unchanged and shifts every eigenvalue uniformly by ΔE_n = −c²/(2k) = −18."
    },
    "PH-QM-003": {
        "simple": "In a 1D box, energy scales like n² / L²! So matching n = 1 in box 1 to n = 3 (second excited state!) in box 2 simply sets 1/L₁ = 3/L₂!",
        "standard": "Infinite-well eigenvalues are E_n = n²π²ℏ²/(2mL²). Equating E₁(L₁) = E₃(L₂) gives 1/L₁² = 9/L₂² ⇒ L₂/L₁ = 3."
    },
    "PH-QM-004": {
        "simple": "Use the pocket shortcut E₁ ≈ 37.6 / L(Å)² eV for an electron! Jump n=2 → n=1 emits 3×E₁ eV — then divide 1242 eV·nm by ΔE to get the color wavelength!",
        "standard": "For L = 10 Å, ground energy E₁ = h²/(8mL²) ≈ 0.376 eV. Transition ΔE = (2² − 1²)E₁ = 1.128 eV yields photon wavelength λ = hc/ΔE ≈ 1100 nm (1.1 μm)."
    },
    "PH-QM-005": {
        "simple": "List triples of positive integers (n_x, n_y, n_z) sorted by sum of squares S = n_x² + n_y² + n_z²: 3, 6, 9, 11, 12, 14! The 5th excited state (6th rung) is S = 14 = 1² + 2² + 3² — 6 ways to shuffle!",
        "standard": "3D cubic-well energies E = (π²ℏ²/2ma²)(n_x² + n_y² + n_z²). Ordering S values (3, 6, 9, 11, 12, 14), the 5th excited level corresponds to distinct triplet {1, 2, 3}, whose permutation degeneracy is 3! = 6."
    },
    "PH-QM-006": {
        "simple": "When a quantum particle hits a wall taller than its energy (E < V₀), it doesn't stop dead at the edge — its wave fades exponentially into the wall like a dying echo over distance 1/κ!",
        "standard": "In the classically forbidden region (V₀ > E), the stationary Schrödinger equation yields ψ(x) ∝ e^{−κx} with decay constant κ = √[2m(V₀ − E)]/ℏ = 1.62 fm⁻¹."
    },
    "PH-QM-007": {
        "simple": "Even when a quantum particle has MORE energy than a step cliff (E > V₀), its wave still partially bounces back — just like light partially reflecting off a flat pane of glass!",
        "standard": "Step reflection coefficient R = [(k₁ − k₂)/(k₁ + k₂)]² = [(1 − √(1 − U₀/E))/(1 + √(1 − U₀/E))]². Setting R = 0.04 and solving directly yields E/U₀."
    },
    "PH-QM-008": {
        "simple": "Square each number sitting in front of ψ₀, ψ₁, ψ₂ to get the probability of measuring that energy! Check that the probabilities add to 1, then take their weighted average for ⟨E⟩.",
        "standard": "Probabilities are P₀ = 1/3, P₁ = 1/6, P₂ = 1/2 (summing to 1). Expectation energy ⟨H⟩ = ∑ P_n (n + ½)ℏω = (1/3)(0.5) + (1/6)(1.5) + (1/2)(2.5) = (5/3)ℏω."
    },
    "PH-QM-009": {
        "simple": "Muons die so fast they shouldn't make it past 660 m — yet moving near light speed slows their onboard clock by factor γ, stretching their trip distance to γβcτ₀!",
        "standard": "Relativistic time dilation gives lab survival distance d = γvτ₀ = (β/√(1 − β²))cτ₀. Setting k = d/(cτ₀) gives β = k/√(1 + k²) ≈ 0.994."
    },
    "PH-QM-010": {
        "simple": "Special relativity turns kinetic energy into real mass! Just add the relativistic energies (γmc²) of both flying fragments and divide by c² to get the original bomb's rest mass!",
        "standard": "By conservation of total relativistic energy in the rest frame, M₀c² = γ₁m₁c² + γ₂m₂c² ⇒ M₀ = m/√(1 − 1/9) + 0.5m/√(1 − 1/4) ≈ 1.62m."
    },
    "PH-QM-011": {
        "simple": "Use the golden rule hc = 1242 eV·nm: energy of incoming light minus the minimum escape energy (work function) equals the electron's max leftover speed energy!",
        "standard": "Einstein's photoelectric equation gives K_max = hc(1/λ − 1/λ₀) = 1242(1/500 − 1/600) ≈ 0.414 eV."
    },
    "PH-QM-012": {
        "simple": "When parent A decays MUCH slower than child B, the child can't build up forever — it climbs to a peak where birth rate equals death rate, then calmly decays alongside the parent!",
        "standard": "In secular/transient equilibrium of the Bateman chain A → B → C with λ_B > λ_A, dN_B/dt = λ_A N_A − λ_B N_B = 0 defines maximum daughter population at t_max = ln(λ_B/λ_A)/(λ_B − λ_A)."
    },
    "PH-QM-013": {
        "simple": "For the total probability of finding the particle anywhere in [0, 2] to equal exactly 1, the messy cross term cos·sin MUST cancel cleanly to zero over the interval — picking p = 4!",
        "standard": "Normalization ∫₀² |ψ(x)|² dx = 1 expands to average value 5/2 plus cross term ∫₀² 2 sin(4πx/p) dx, which vanishes iff 8π/p = 2πk ⇒ p = 4/k (uniquely p = 4 for p > 2)."
    },
    "PH-QM-014": {
        "simple": "If both c₀ and c₁ are pure imaginary, their product c₀*c₁ is pure REAL — just like two real numbers! That kills the momentum cross term (⟨p̂⟩ = 0) and leaves ⟨x̂ + ip̂⟩ purely real!",
        "standard": "Because x̂ is real-symmetric and p̂ is imaginary-antisymmetric in the energy eigenbasis, same-phase coefficients (c₀*c₁ ∈ ℝ) force ⟨p̂⟩ = 0 while ⟨x̂⟩ ∈ ℝ, making ⟨x̂ + ip̂⟩ purely real."
    },
    "PH-QM-015": {
        "simple": "Compute (time step)² minus (space distance)². Any two events happening at the exact same clock time (Δct = 0) at different spots are ALWAYS 'space-like' (no light beam could connect them)!",
        "standard": "Using the Minkowski metric signature (+, −, −, −), Δs² = (cΔt)² − |Δr|² classifies pairs as time-like (>0), light-like (=0), or space-like (<0)."
    },
    "PH-QM-016": {
        "simple": "Squeezing a particle into a tiny 1 nm box forces its momentum to spread out by at least ℏ/(2Δx)! Divide that minimum jitter in momentum by mass m to get minimum speed jitter!",
        "standard": "By the Heisenberg uncertainty principle Δx Δp_x ≥ ℏ/2, minimum velocity uncertainty is Δv_min = ℏ/(2mΔx)."
    },
    "PH-QM-017": {
        "simple": "Match the particle's circling speed to average thermal energy (½mv² = 3/2 k_BT), multiply by radius r and mass m to get angular momentum, then divide by ℏ to get the Bohr quantum number n!",
        "standard": "Combining thermal speed v = √(3k_BT/m) with Bohr quantization L = mvr = nℏ yields n = r√(3mk_BT)/ℏ ≈ 6."
    },
    "PH-QM-018": {
        "simple": "A narrow slit squeezes the electron sideways (uncertainty Δx), giving it a sideways momentum kick Δp_x = ℏ/(2Δx). Compare that sideways kick to its forward speed to grab the tiny spreading angle!",
        "standard": "Forward momentum p = √(2meV); transverse diffraction spread Δp_x ≈ ℏ/(2Δx) yields angular divergence θ ≈ Δp_x / p."
    },
    "PH-QM-019": {
        "simple": "For any slow non-relativistic particle, its wave ripple moves at HALF the particle's actual speed! Because group speed equals real particle speed, v_p / v_g is always ½!",
        "standard": "From de Broglie relations E = p²/(2m) = ℏω and p = ℏk, v_p = ω/k = p/(2m) while v_g = dω/dk = p/m, giving exact ratio v_p/v_g = 1/2."
    },
    "PH-QM-020": {
        "simple": "When two relativistic balls smash and fuse into one blob, BOTH total momentum and total energy (including rest mass!) are conserved — compute E² − p²c² to pull out the new blob's rest mass!",
        "standard": "Invariant mass squared of the coalesced system satisfies M²c⁴ = E_tot² − p_tot²c² = [(2m + m)γc²]² − [(2m − m)γvc]², yielding M = m√(9γ² − γ²β²)."
    },
    "PH-QM-021": {
        "simple": "The spinning time clock e^{−iγt/ℏ} immediately shouts out the energy E = +γ! You don't even have to take a spatial derivative to read E straight off the exponent!",
        "standard": "Comparing ψ(x,t) = φ(x) e^{−iγt/ℏ} with stationary state evolution φ(x) e^{−iEt/ℏ} directly identifies energy eigenvalue E = γ (and V(x) follows from −(ℏ²/2m)φ''/φ + E)."
    },
    "PH-QM-022": {
        "simple": "Mirror nuclei simply swap protons and neutrons (same total A, symmetric volume/surface/asymmetry terms!). So EVERY term cancels when you subtract them — leaving ONLY the electrostatic proton repulsion difference!",
        "standard": "For mirror pair (A, Z) and (A, Z' = A − Z), volume, surface, and asymmetry terms are identical; thus B(A, Z) − B(A, Z') = a_c (Z'² − Z²)/A^{1/3}."
    },
    "PH-QM-023": {
        "simple": "Never just add c/2 + c/2 + c/2 = 1.5c — nothing beats light! Apply Einstein's velocity-addition formula (u + v)/(1 + uv/c²) twice to land safely below c at 0.93c!",
        "standard": "Applying Lorentz velocity composition u' = (u + v)/(1 + uv/c²) iteratively: first v₂₀ = (0.5 + 0.5)/(1 + 0.25) = 0.8c, then v₃₀ = (0.8 + 0.5)/(1 + 0.4) = 13/14 c ≈ 0.93c."
    },
    "PH-QM-024": {
        "simple": "Find how many thorium atoms sit in 1 gram, multiply by the decay rate λ (= ln 2 / T₁/₂) to get true decays/sec, then divide measured counts (3000) by true decays to get detector efficiency!",
        "standard": "True activity A_true = λN = (ln 2 / T₁/₂)(m N_A / M). Detection efficiency is η = A_measured / A_true ≈ 0.73."
    },
    "PH-QM-025": {
        "simple": "Electrons follow Pauli's rule: max TWO per floor (one spin-up, one spin-down). Pack 5 electrons from the bottom up: 2 on floor 1, 2 on floor 2, last 1 on floor 3 → highest energy is 3²E₁ = 9E₁!",
        "standard": "At T = 0 K, spin-½ fermions fill 1D infinite-well levels doubly (g_s = 2): n = 1 (2), n = 2 (2), n = 3 (1), placing Fermi energy at E_F = 9E₁."
    },
    "PH-QM-026": {
        "simple": "Count seats per floor in a 3D harmonic bowl (with spin ×2): floor 0 holds 2, floor 1 holds 6, floor 2 holds 12 — total 2 + 6 + 12 = 20 electrons! Add (N + 3/2)ℏω for every electron to get 60ℏω!",
        "standard": "3D isotropic SHO shell degeneracy (including spin-½) is g_N = (N + 1)(N + 2): N = 0 (2), N = 1 (6), N = 2 (12), summing to 20 fermions and E_tot = [2(1.5) + 6(2.5) + 12(3.5)]ℏω = 60ℏω."
    },
    "PH-QM-027": {
        "simple": "When an X-ray bounces off a resting electron like a billiard ball, it loses energy and stretches in wavelength by 0.0243 Å × (1 − cos φ) — zero stretch straight ahead, maximum stretch bouncing straight back (180°)!",
        "standard": "Compton shift Δλ = λ_C(1 − cos φ) with λ_C = h/(m_e c) ≈ 0.02426 Å gives fractional shift Δλ/λ = (λ_C/λ)(1 − cos φ), maximized at backscattering φ = π."
    },
    "PH-QM-028": {
        "simple": "When an electron drops from L-shell (n=2) to K-shell (n=1), one remaining inner electron blocks 1 unit of nuclear charge — so just use (Z − 1)² instead of Z² in the Rydberg formula!",
        "standard": "Moseley's law for K_α radiation (screening σ = 1) states 1/λ = (3/4) R_∞ (Z − 1)². For Mo (Z = 42), λ ≈ 0.73 Å."
    },
}
