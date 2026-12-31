# -*- coding: utf-8 -*-
"""
Bespoke Dual-Mode Explanations for Core QBank Modules 7 & 8 (56 Questions):
  - Module 7: Electronics & Devices (PH-EL-001 .. 028)
  - Module 8: Solid State Physics (PH-SSP-001 .. 028)
"""

DUAL_M78 = {
    # ── MODULE 7: ELECTRONICS & DEVICES (28 Q) ───────────────────────────────
    "PH-EL-001": {
        "simple": "A Zener diode is a safety relief valve stuck at V_Z! Below turn-on voltage, the valve stays shut; above it, any extra input current pours harmlessly through the Zener up to its max current limit I_ZM.",
        "standard": "Regulation persists between V_i,min = V_Z(1 + R_S/R_L) (where I_Z = 0) and V_i,max = V_i,min + I_ZM R_S (maximum allowable Zener current before thermal breakdown)."
    },
    "PH-EL-002": {
        "simple": "Just compute the voltage divider without the Zener: if it tries to exceed V_Z = 20 V, the Zener snaps ON! Don't push past V_i,max or it overheats.",
        "standard": "Zener conducts in reverse breakdown iff Thevenin open-circuit voltage V_th = V_i R_L/(R_S + R_L) ≥ V_Z, while keeping I_Z = (V_i − V_Z)/R_S − V_Z/R_L ≤ I_ZM."
    },
    "PH-EL-003": {
        "simple": "When all four resistors match around an ideal Op-Amp, it simply acts as a clean subtractor: output voltage is literally (plus input) minus (minus input)!",
        "standard": "By superposition and virtual short (V_+ = V_−), a balanced difference amplifier (R_f/R₁ = R₃/R₂) produces V_out = (R_f/R₁)(V₂ − V₁)."
    },
    "PH-EL-004": {
        "simple": "A great Op-Amp amplifies the DIFFERENCE between its two inputs hugely, and tries hard to ignore their AVERAGE (noise!). CMRR tells you how many times better it amplifies the signal than the noise.",
        "standard": "With differential input V_d = V₁ − V₂ and common-mode input V_cm = ½(V₁ + V₂), output is V_out = A_d V_d + A_cm V_cm = A_d(V_d + V_cm/CMRR)."
    },
    "PH-EL-005": {
        "simple": "The two resistors on the left set a steady base voltage V_B. Drop 0.7 V to get emitter V_E, divide by R_E to grab the current, then subtract the voltage drop across R_C from V_CC!",
        "standard": "Applying Thevenin equivalent at the base (V_th, R_th), solve I_B = (V_th − V_BE)/[R_th + (β+1)R_E], collector current I_C = βI_B, and V_CE = V_CC − I_C R_C − I_E R_E."
    },
    "PH-EL-006": {
        "simple": "A turned-on diode doesn't have one fixed resistance — its curve gets steeper at higher current! Dynamic resistance is simply 26 mV divided by the current in mA.",
        "standard": "Differentiating Shockley's diode equation I = I_s(e^{V/ηV_T} − 1) yields small-signal AC resistance r_ac = dV/dI ≈ ηV_T / I_D."
    },
    "PH-EL-007": {
        "simple": "Spot the common letter C sitting inside every single term! Pull C outside — every possible pair of A and B covers 100% of cases (sums to 1), leaving just plain C!",
        "standard": "Factoring out C yields C(ĀB̄ + ĀB + AB̄ + AB) = C[(Ā + A)(B̄ + B)] = C·1 = C by the complement law."
    },
    "PH-EL-008": {
        "simple": "Every '1' sits in an odd power of 2 (2, 8, 32, …) — that's just a simple geometric series jumping by ×4 each time! Add the series directly with a(r^n − 1)/(r − 1).",
        "standard": "An m-bit alternating pattern 1010…10₂ equals ∑_{k=0}^{(m/2)−1} 2·4^k = (2/3)(2^m − 1)."
    },
    "PH-EL-009": {
        "simple": "Convert each binary number separately (whole part left of the dot, halves/quarters right of the dot: .1 = 0.5, .01 = 0.25, .11 = 0.75) and simply add them in normal decimal!",
        "standard": "Evaluating positional weights 2^k (k ∈ ℤ) converts each binary operand to base 10 before summing."
    },
    "PH-EL-010": {
        "simple": "Fastest zero-mistake exam method: convert both binary strings to ordinary decimal numbers, subtract them in 2 seconds, then match the binary option!",
        "standard": "Converting both operands to base-10 (or using 2's complement addition) yields 117 − 30 = 87 = 1010111₂."
    },
    "PH-EL-011": {
        "simple": "An ideal Op-Amp's minus input acts like a 'virtual ground' at 0 V and swallows zero current — so every drop of current leaving V_s flows straight through the feedback resistor R_f!",
        "standard": "By virtual ground (V_− = 0) and zero input bias current, feedback current equals input current: I_f = I₁ = V_s/R₁ = 0.6/120 = 5 mA (independent of R_f)."
    },
    "PH-EL-012": {
        "simple": "For an oscillator to keep singing steadily without dying out or clipping, the signal going once around the loop must return EXACTLY the same size (gain = 1) and in step (0° shift)!",
        "standard": "The Barkhausen criterion requires loop gain |Aβ| = 1 and total phase shift 2πn (0°). In a symmetric Wien bridge, β = 1/3 at ω₀ = 1/(RC), requiring non-inverting gain A_v = 1 + R_f/R₁ ≥ 3."
    },
    "PH-EL-013": {
        "simple": "Saturation means the transistor is turned ALL the way ON like a closed switch (V_CE pinned at 0.2 V). Find that max collector current, divide by β for the smallest base current needed, then pick R_B!",
        "standard": "At saturation edge, I_C,sat = (V_CC − V_CE,sat)/R_C = 9.8 mA, I_B,min = I_C,sat/β = 0.098 mA, and R_B,max = (V_BB − V_BE)/I_B,min ≈ 43.9 kΩ."
    },
    "PH-EL-014": {
        "simple": "Total current through R_s stays locked at 50 mA! When the load takes MOST of it (40 mA), R_L is smallest; when the Zener takes most of it (leaving only 10 mA for load), R_L is largest — ratio = 40/10 = 4!",
        "standard": "Constant series current I_s = (V_in − V_Z)/R_s = 50 mA splits as I_L = I_s − I_Z. Thus R_L,max/R_L,min = I_L,max/I_L,min = (50 − 10)/(50 − 40) = 4.0."
    },
    "PH-EL-015": {
        "simple": "A differentiator output is just how FAST the input is rising (its slope!), scaled by −R_f C. Since a straight ramp rises at a constant speed (+2 V/s), the output stays flat at −0.2 V!",
        "standard": "Ideal inverting differentiator satisfies V_out(t) = −R_f C (dV_in/dt) = −(100 kΩ)(1 μF)(+2 V/s) = −0.2 V."
    },
    "PH-EL-016": {
        "simple": "Test the 4 pairs of 0s and 1s — or use De Morgan: (AB)' becomes A' + B', and A' swallows up the extra A'B, leaving just A' + B' (a plain NAND gate)!",
        "standard": "Applying De Morgan's theorem (AB)' = A' + B' and Boolean absorption A' + A'B = A'(1 + B) = A' simplifies Y identically to A' + B'."
    },
    "PH-EL-017": {
        "simple": "Memorize the quick 1-2-3-4-5 ladder for NAND gates: NOT=1, AND=2, OR=3, XOR=4, XNOR=5! (And for NOR gates, XOR and XNOR simply swap 4 and 5!)",
        "standard": "Minimal universal synthesis of A ⊕ B = AB' + A'B using 2-input NAND gates requires exactly 4 gates via shared term (A·B)'."
    },
    "PH-EL-018": {
        "simple": "In base-16 (hex), A means 10, B means 11, up to F = 15. So 3A is simply three 16s plus 10: 48 + 10 = 58!",
        "standard": "Positional radix conversion gives (3A)₁₆ = 3×16¹ + 10×16⁰ = 58₁₀."
    },
    "PH-EL-019": {
        "simple": "The silicon diode stays asleep until the output voltage tries to beat the +3 V battery PLUS its own 0.7 V wake-up toll! Above +3.7 V, the diode turns ON and chops the wave flat at +3.7 V.",
        "standard": "Forward conduction threshold of the biased shunt silicon clipper is V_out ≥ V_B + V_γ = 3.0 + 0.7 = +3.7 V, clamping positive peaks at +3.7 V while passing lower voltages unaltered."
    },
    "PH-EL-020": {
        "simple": "Chain two inverting amplifiers together and their gains simply multiply — minus times minus turns PLUS (+15)! Multiply +0.5 V by +15 to get +7.5 V.",
        "standard": "Zero output impedance of ideal Op-Amps eliminates inter-stage loading, so A_tot = (−R_f1/R₁)(−R_f2/R₂) = (−5)(−3) = +15 ⇒ V_out = +7.5 V."
    },
    "PH-EL-021": {
        "simple": "Read voltages step-by-step like stairs: divider sets base at 3 V → subtract 0.7 V to get emitter 2.3 V → divide by 1.1 kΩ for current (2.09 mA) → drop across R_C from 12 V to land on V_C = 7.8 V!",
        "standard": "Under the stiff divider approximation (I_B ≈ 0), V_B = V_CC R₂/(R₁+R₂) = 3.0 V, V_E = V_B − V_BE = 2.3 V, I_C ≈ I_E = V_E/R_E = 2.09 mA, and V_C = V_CC − I_C R_C = 7.8 V."
    },
    "PH-EL-022": {
        "simple": "Heating a doped semiconductor wakes up tons of native electrons & holes that completely drown out the tiny dopant atoms — so it forgets it was n-type and settles its Fermi level right in the middle of the gap!",
        "standard": "As T increases, intrinsic concentration n_i(T) ∝ T^{3/2} e^{−E_g/(2k_BT)} grows exponentially until n_i ≫ N_d, driving E_F = E_i + k_BT ln(N_d/n_i) downward toward mid-gap intrinsic level E_i."
    },
    "PH-EL-023": {
        "simple": "Charge must balance on both sides of a p-n junction, so the lightly doped side has to give up a much wider strip to match! Reverse bias stretches the barrier wider (∝ √V), and the electric field peaks sharply right at x = 0.",
        "standard": "Charge neutrality N_a x_p = N_d x_n places greater depletion width on the lightly doped side; Poisson's equation gives triangular E(x) peaking at x = 0, W ∝ √(V_bi + V_R), and logarithmic V_bi = (k_BT/q) ln(N_a N_d/n_i²)."
    },
    "PH-EL-024": {
        "simple": "Never forget the famous factor of 2! The steepness of the straight line ln(σ) vs 1/T equals −E_g / (2k_B), so multiply |slope| by 2k_B to recover the true band gap E_g!",
        "standard": "Intrinsic conductivity scales as σ ∝ exp(−E_g / 2k_BT). Thus slope m = d(ln σ)/d(1/T) = −E_g/(2k_B) yields E_g = −2k_B m ≈ 1.00 eV."
    },
    "PH-EL-025": {
        "simple": "A full-wave rectifier flips the negative half upside down, so the filter capacitor gets topped up TWICE every cycle (100 times/sec instead of 50!) — cutting the wavy ripple voltage neatly in half!",
        "standard": "At ripple frequency f_r = 2f = 100 Hz, peak-to-peak capacitor ripple is approximated by V_r(pp) ≈ V_p / (f_r R_L C) = 10 / (100 × 1000 × 500×10⁻⁶) = 0.20 V."
    },
    "PH-EL-026": {
        "simple": "A non-inverting amplifier ALWAYS has an extra '+1' baked into its gain: 1 + R_f/R₁ = 1 + 3 = 4! So an 8 V output only needed a 2 V input.",
        "standard": "Virtual short V_− = V_+ = V_in sets closed-loop gain A_v = 1 + R_f/R₁ = 4, giving V_in = V_out/A_v = 2.0 V."
    },
    "PH-EL-027": {
        "simple": "If 98% of emitter current makes it to the collector (α = 0.98), only 2% escapes out the base — so the collector-to-base amplification ratio β is simply 98 ÷ 2 = 49!",
        "standard": "From I_E = I_B + I_C, common-emitter gain is β = α / (1 − α) = 0.98 / 0.02 = 49."
    },
    "PH-EL-028": {
        "simple": "In any semiconductor at steady temperature, (electrons × holes) stays locked equal to n_i²! Flood it with extra electrons (donors) and the hole count shrinks by the exact same factor.",
        "standard": "By the mass-action law n₀ p₀ = n_i² with complete ionization n₀ ≈ N_d, equilibrium minority hole concentration is p₀ = n_i²/N_d = 5 × 10³ cm⁻³."
    },

    # ── MODULE 8: SOLID STATE PHYSICS (28 Q) ─────────────────────────────────
    "PH-SSP-001": {
        "simple": "Think of NaCl as two overlapping FCC cubes shifted half a step apart: 4 Na⁺ ions plus 4 Cl⁻ ions fit inside one cube — 8 ions total (4 formula pairs)!",
        "standard": "Rock-salt (NaCl) consists of two interpenetrating FCC sublattices (offset by a/2 along ⟨100⟩), yielding Z = 4 Na⁺ and 4 Cl⁻ (8 total ions) per conventional unit cell."
    },
    "PH-SSP-002": {
        "simple": "In a BCC cube, one ball sits dead center touching all 8 corners along the longest inner diagonal (√3 a = 4R). Packing fraction is simply (volume of 2 balls) ÷ (cube volume) = 68%!",
        "standard": "BCC has Z = 2 atoms per cell with body-diagonal contact 4R = √3 a, yielding APF = [2·(4/3)πR³] / a³ = √3π/8 ≈ 0.680."
    },
    "PH-SSP-003": {
        "simple": "Keep the product (electrons × holes) locked at n_i²! Divide n_i² by donor density N_d to get the tiny leftover minority hole density.",
        "standard": "Mass-action law n₀ p₀ = n_i² under extrinsic neutrality (n₀ ≈ N_d) gives minority concentration p₀ = n_i²/N_d = 2.25 × 10³ cm⁻³."
    },
    "PH-SSP-004": {
        "simple": "Bragg's law says reflected X-rays reinforce when the extra path between stacked atomic floors (2d sin θ) equals one full wavelength λ! Plug d = a = 5 Å and λ = 1 Å to grab θ.",
        "standard": "Applying Bragg's condition 2d_hkl sin θ = nλ with n = 1 and d₁₀₀ = a = 5 Å gives θ = arcsin(λ/2a) ≈ 5.74°."
    },
    "PH-SSP-005": {
        "simple": "Turn intercepts into Miller indices in 3 tiny steps: divide by cell lengths → flip upside down (reciprocals) → multiply to clear fractions into neat small integers!",
        "standard": "Taking reciprocals of fractional intercepts (3, 4, 2) yields (1/3, 1/4, 1/2); multiplying by LCM 12 gives Miller indices (436)."
    },
    "PH-SSP-006": {
        "simple": "A hexagonal close-packed crystal uses 2 identical atoms per primitive cell — one sitting on the bottom A-layer and one tucked into the shifted B-layer!",
        "standard": "HCP is a hexagonal Bravais lattice with a 2-atom basis at (0, 0, 0) and (2/3, 1/3, 1/2) per primitive unit cell (6 atoms in the conventional hexagonal cell)."
    },
    "PH-SSP-007": {
        "simple": "Density is literally just (mass of atoms inside one cube) ÷ (volume of one cube)! Plug Z = 4 for FCC and solve the cube root for the edge length a.",
        "standard": "Crystal density ρ = ZM / (N_A a³) with Z = 4 (FCC) yields lattice parameter a = [4(63.55) / (6.023×10²³ × 8.91)]^{1/3} = 3.62 Å."
    },
    "PH-SSP-008": {
        "simple": "In a BCC crystal, the extra atom sitting right in the dead center reflects waves cleanly out of step whenever (h+k+l) is ODD — erasing those peaks! Only EVEN sums survive!",
        "standard": "BCC geometric structure factor S_hkl = f[1 + e^{iπ(h+k+l)}] vanishes when h+k+l is odd; allowed reflections have h+k+l even (h²+k²+l² = 2, 4, 6, 8, …)."
    },
    "PH-SSP-009": {
        "simple": "Because sin θ can NEVER climb above 1, the maximum order n is simply the whole-number part (floor!) of 2d/λ!",
        "standard": "Enforcing sin θ = nλ/(2d) ≤ 1 yields maximum observable diffraction order n_max = ⌊2d/λ⌋ = ⌊2(3.61/√2)/0.90⌋ = 5."
    },
    "PH-SSP-010": {
        "simple": "An orthorhombic crystal is just a stretched rectangular box (90° corners, unequal sides a, b, c). Use the 3D stretched Pythagoras rule 1/d² = h²/a² + k²/b² + l²/c²!",
        "standard": "For orthogonal unequal axes, d_hkl = [h²/a² + k²/b² + l²/c²]^{−1/2}; for (101) with a = 3, c = 4 Å, d₁₀₁ = 1/√(1/9 + 1/16) = 2.4 Å."
    },
    "PH-SSP-011": {
        "simple": "In 3D metals, packing 64× more electrons into the same box only lifts the top energy level by 64^{2/3} = 16× (cube root 4, then squared = 16)!",
        "standard": "3D free-electron Fermi energy is E_F = (ℏ²/2m)(3π²n)^{2/3} ∝ n^{2/3}; thus ε_A/ε_B = 64^{2/3} = 16."
    },
    "PH-SSP-012": {
        "simple": "Picture three temperature zones as you heat a doped semiconductor: ultra-cold (electrons stuck asleep on dopants), room temp (all dopants awake = flat plateau!), blazing hot (native pairs explode!).",
        "standard": "On ln σ vs 1/T, extrinsic semiconductors show freeze-out (low T, slope −E_d/2k_B), exhaustion/saturation plateau (mid T, n ≈ N_d), and intrinsic regime (high T, slope −E_g/2k_B)."
    },
    "PH-SSP-013": {
        "simple": "Tilting atomic planes diagonally packs them closer together! In a cube, spacing simply shrinks as 1 : 1/√2 : 1/√3 = 1 : 0.707 : 0.577.",
        "standard": "Cubic interplanar spacing d_hkl = a/√(h² + k² + l²) yields d₁₀₀ : d₁₁₀ : d₁₁₁ = 1 : 1/√2 : 1/√3 = 1 : 0.707 : 0.577."
    },
    "PH-SSP-014": {
        "simple": "Think of coins packed as tightly as humanly possible on a tabletop — they form triangles (hexagonal!). That covers almost 91% of the table (π/2√3 ≈ 0.907), beating square tiling (78.5%)!",
        "standard": "2D triangular close-packed primitive cell (a = 2R, angle 60°) holds 1 disc of area πR² within cell area a² sin 60° = 2√3 R², giving APF = π/(2√3) ≈ 0.91."
    },
    "PH-SSP-015": {
        "simple": "In a cubic crystal ONLY, just multiply matching Miller digits together and add: if the sum is 0, the two planes meet at a crisp 90° right angle!",
        "standard": "Because [hkl] ⊥ (hkl) in cubic symmetry, cos θ = (h₁h₂+k₁k₂+l₁l₂)/√[(h₁²+k₁²+l₁²)(h₂²+k₂²+l₂²)]; orthogonality holds iff the dot product vanishes."
    },
    "PH-SSP-016": {
        "simple": "Squashing a box upright from tilted 120° straight to 90° makes it stand taller and hold more volume (1 / sin 120° ≈ 1.155×) — a 15% volume jump!",
        "standard": "Monoclinic cell volume is V_mono = abc sin β (√3/2 abc at 120°), while tetragonal is V_tet = abc; fractional expansion (V_tet − V_mono)/V_mono = 2/√3 − 1 ≈ 0.15."
    },
    "PH-SSP-017": {
        "simple": "Divide C_V = γT + βT³ by T to straighten it into y = c + mx! The y-intercept gives free electrons (γ) and the slope gives lattice vibrations (β).",
        "standard": "Linearizing Sommerfeld–Debye low-temperature heat capacity C_V/T = γ + βT² identifies electronic coefficient γ as intercept and phonon coefficient β as slope against T²."
    },
    "PH-SSP-018": {
        "simple": "Weigh 2 sodium atoms inside one BCC cube and divide by density to get the cube's volume — then take the cube root (and convert cm → Å) to get edge length 4.29 Å!",
        "standard": "Using ρ = ZM/(N_A a³) with Z = 2 (BCC), M = 23 g/mol, ρ = 0.97 g/cm³ gives a = [2×23/(0.97×6.022×10²³)]^{1/3} = 4.29 Å."
    },
    "PH-SSP-019": {
        "simple": "Plane cuts x halfway (½), y at 1, and never touches z (parallel = ∞). Flip all three upside down: 2, 1, 0 → (210)!",
        "standard": "Taking reciprocals of fractional intercepts (1/2, 1, ∞) directly produces Miller indices (210)."
    },
    "PH-SSP-020": {
        "simple": "Find the spacing between (111) diagonal floors in FCC (a/√3 = 2.31 Å), then plug straight into Bragg's formula sin θ = λ/(2d) to get 19.5°!",
        "standard": "With d₁₁₁ = 4.00/√3 = 2.309 Å and n = 1, Bragg's law sin θ = 1.54/(2 × 2.309) = 0.3334 gives θ = 19.5°."
    },
    "PH-SSP-021": {
        "simple": "BCC only keeps diffraction peaks whose (h+k+l) is even — which means h²+k²+l² starts marching straight up the even numbers: 2, 4, 6, 8, 10, 12!",
        "standard": "Selection rule h+k+l = even for BCC produces allowed values of s = h²+k²+l² = 2, 4, 6, 8, 10, 12 (sin²θ ratios 1:2:3:4:5:6)."
    },
    "PH-SSP-022": {
        "simple": "Reciprocal space flips lengths upside down (L → 1/L) with a 2π factor per dimension! So a 3D cell volume flips to (2π)³ / V_p.",
        "standard": "With physics convention b_i = 2π(a_j × a_k)/V_p, reciprocal primitive cell volume is b₁·(b₂ × b₃) = (2π)³/V_p (with duals BCC* = FCC, FCC* = BCC)."
    },
    "PH-SSP-023": {
        "simple": "In FCC, atoms touch diagonally across every square face (length √2 a = 4R). Divide the face diagonal by 4 to grab the atomic radius!",
        "standard": "Face-diagonal contact in FCC gives 4R = √2 a ⇒ R = a√2/4 = 4.05√2/4 ≈ 1.43 Å."
    },
    "PH-SSP-024": {
        "simple": "A magnetic field shoves moving charges to one side of a metal ribbon, building up a sideways voltage V_H! Measure V_H to instantly count how many carriers sit inside (and their +/− sign!).",
        "standard": "Balancing Lorentz and Hall fields yields V_H = IB/(net), giving hole density p = IB/(etV_H) = 12.5 × 10²¹ m⁻³ (positive R_H confirms p-type holes)."
    },
    "PH-SSP-025": {
        "simple": "In 3D, Fermi energy rises like the (2/3) power of density: cube root of 8 is 2, squared is 4 — so 4.0 eV jumps to 16 eV!",
        "standard": "Using 3D free-electron scaling E_F ∝ n^{2/3}, increasing n by 8× scales E_F by 8^{2/3} = 4 ⇒ 16 eV."
    },
    "PH-SSP-026": {
        "simple": "Heavier atoms pull their inner electrons WAY tighter, shooting out shorter X-rays proportional to 1/(Z − 1)²! Scale copper's 1.54 Å by (28/41)² to hit molybdenum's 0.72 Å!",
        "standard": "Moseley's law for K_α lines (σ = 1) gives λ ∝ (Z − 1)⁻², so λ_Mo = λ_Cu [(29 − 1)/(42 − 1)]² = 1.54(28/41)² ≈ 0.72 Å."
    },
    "PH-SSP-027": {
        "simple": "Warm a superconductor halfway to its quitting temperature T_c and its critical magnetic field drops by (1/2)² = 1/4, keeping 3/4 (0.06 T) of its full strength!",
        "standard": "Tuyn's parabolic law B_c(T) = B_c(0)[1 − (T/T_c)²] yields B_c(T_c/2) = (3/4)(0.080) = 0.060 T."
    },
    "PH-SSP-028": {
        "simple": "Packing fraction can NEVER beat 100% (1.0)! Lock in the classic table: SC = 52%, BCC = 68%, FCC/HCP = 74%, and loose Diamond = 34%.",
        "standard": "Crystal packing metrics: SC (Z=1, CN=6, APF=π/6≈0.52), BCC (Z=2, CN=8, APF=√3π/8≈0.68), FCC/HCP (CN=12, APF=π/3√2≈0.74), Diamond (Z=8, CN=4, APF=√3π/16≈0.34)."
    },
}
