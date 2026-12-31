# -*- coding: utf-8 -*-
"""
Bespoke Dual-Mode Explanations for Core QBank Modules 1 & 2 (56 Questions):
  - Module 1: Mechanics & Properties of Matter (PH-MECH-001 .. 028)
  - Module 2: Oscillations, Waves & Optics (PH-OPT-001 .. 028)
Each entry has:
  'simple':   Extremely simple plain-English explanation (everyday mental picture, zero jargon)
  'standard': Formal textbook/exam-grade terminology & governing law
"""

DUAL_M12 = {
    # ── MODULE 1: MECHANICS (28 Q) ───────────────────────────────────────────
    "PH-MECH-001": {
        "simple": "Your speedometer stays steady, so speed doesn't change — but your steering arrow turns by angle θ! Drawing the start and end arrows tail-to-tail makes an equal-sided triangle whose base is 2v sin(θ/2).",
        "standard": "Uniform circular motion has constant |v| = v while the tangential velocity vector rotates through θ. By the law of cosines on v₁ and v₂, |Δv| = |v₂ − v₁| = √(2v² − 2v² cos θ) = 2v sin(θ/2)."
    },
    "PH-MECH-002": {
        "simple": "When you sit on a spinning merry-go-round, your 'forward' and 'outward' directions keep turning around you. Those extra push-pull terms (−mrθ̇² outward and 2mṙθ̇ sideways) feel like mystery pushes only because your frame is spinning!",
        "standard": "In plane polar coordinates, the rotating orthonormal basis {r̂, θ̂} satisfies r̂̇ = θ̇ θ̂ and θ̂̇ = −θ̇ r̂. The acceleration a = (r̈ − rθ̇²)r̂ + (rθ̈ + 2ṙθ̇)θ̂ yields inertial (fictitious) centrifugal (−mrθ̇² r̂) and Coriolis (2mṙθ̇ θ̂) terms."
    },
    "PH-MECH-003": {
        "simple": "If a spiraling bug's straight-outward speed-up exactly cancels the sideways fling trying to throw it out, its net pull toward the center is zero. Matching those two rates fixes β straight away.",
        "standard": "For radial motion r(t) = r₀ e^{2βt} with constant angular velocity θ̇, radial acceleration a_r = r̈ − rθ̇² = [(2β)² − θ̇²]r = 0 yields 2β = θ̇, giving β = θ̇/2 = 1 rad/s."
    },
    "PH-MECH-004": {
        "simple": "A planet whips fastest when closest to the star and slows down when farthest out, like a figure skater pulling arms in and out. Eccentricity tells you how stretched the oval is — plugging it straight into (1+e)/(1−e) gives the speed ratio.",
        "standard": "By conservation of angular momentum in a central inverse-square field, L = mr_p v_p = mr_a v_a. With periapsis r_p = a(1 − e) and apoapsis r_a = a(1 + e), the speed ratio is v_p/v_a = r_a/r_p = (1 + e)/(1 − e)."
    },
    "PH-MECH-005": {
        "simple": "A satellite in a circle is moving just fast enough to keep falling around Earth forever. To break completely free instead of looping back, it only needs about 41% extra speed (×√2) — subtract its current speed to get the boost!",
        "standard": "Circular orbital speed is v_c = √(GM/r) and parabolic escape speed is v_e = √(2GM/r) = √2 v_c. The minimum tangential delta-v required for zero total mechanical energy (E = 0) is Δv = (√2 − 1)v_c."
    },
    "PH-MECH-006": {
        "simple": "Your hand has to do TWO jobs at once: hold up the weight of the chain already hanging in the air (ρgH), AND suddenly yank each new resting link from 0 speed up to v (ρv²). Add both pushes together.",
        "standard": "For a variable-mass system lifted at constant velocity v, Newton's second law F = dp/dt = d(mv)/dt gives F = m_lifted g + v(dm/dt) = ρgH + v(ρv) = ρ(gH + v²)."
    },
    "PH-MECH-007": {
        "simple": "This rod is heavier near its far tip than near the hinge, so gravity pulls harder on the far end and it swings differently from a normal uniform stick. Find its exact balance point and heaviness first, then apply standard tipping physics.",
        "standard": "For a non-uniform pivoted rigid lamina with linear density λ(x), compute center of mass x_cm = (1/M)∫ x λ(x) dx and moment of inertia I = ∫ x² λ(x) dx; initial angular acceleration is α = τ/I = Mgx_cm/I and angular speed follows from rotational work–energy ½Iω² = MgΔy_cm."
    },
    "PH-MECH-008": {
        "simple": "Gravity speeds up the falling water jet just like a dropped ball before it splashes flat onto the plate. Once the water hits and spreads sideways, all its downward punch turns into a steady pressure push (ρv²) on the plate.",
        "standard": "By Bernoulli's theorem (free-fall kinematics), jet speed at the plate is v = √(v₀² + 2gh). Normal impact where vertical momentum drops to zero exerts momentum-flux pressure P = F/A = ρv² = ρ(v₀² + 2gh)."
    },
    "PH-MECH-009": {
        "simple": "Two blocks smash and move together into the spring, so first check how much speed survives the bump (momentum stays constant, even if some energy turns into heat/sound). Whatever kinetic energy is left squeezes the spring completely at the end!",
        "standard": "In a perfectly inelastic collision, linear momentum p_i = p_f is conserved while kinetic energy decreases. The post-collision kinetic energy K_f = p_i² / [2(m₁ + m₂)] then converts entirely into elastic potential energy ½kx_max²."
    },
    "PH-MECH-010": {
        "simple": "A hole too near the top gives fast fall time but weak push; a hole too near the bottom gives strong push but hits the ground instantly! Just like shooting a ball at 45°, the middle height (h/2) hits the sweet spot for maximum splash distance.",
        "standard": "Torricelli's theorem gives efflux speed v = √[2g(h − h₁)], while vertical free-fall time is t = √(2h₁/g). Horizontal range D = vt = 2√[h₁(h − h₁)], which is maximized at h₁ = h/2 with D_max = h."
    },
    "PH-MECH-011": {
        "simple": "The off-diagonal numbers (−2) just mean your x and y axes are tilted slightly away from the body's natural spin axes. Straighten them out (find the eigenvalues): the z-axis is already clean at 8, and the tilted pair splits into 5±2 = 7 and 3!",
        "standard": "Principal moments of inertia are the eigenvalues of the symmetric inertia tensor I. Because I_xz = I_yz = 0, I_zz = 8 is decoupled; the 2×2 xy-block [[5, −2], [−2, 5]] has eigenvalues 5 ± 2 = {7, 3}, so I_max = 8 kg·m²."
    },
    "PH-MECH-012": {
        "simple": "A circular orbit sits at the exact bottom of a bowl made by adding the inward spring pull (kr²) and the outward spinning fling (L²/2mr²). Set the bowl's slope to zero to find where the marble settles!",
        "standard": "The effective radial potential is U_eff(r) = U(r) + L²/(2mr²) = kr² + L²/(2mr²). Equilibrium circular orbit satisfies dU_eff/dr = 0 ⇒ 2kr − L²/(mr³) = 0 ⇒ r₀ = [L²/(2mk)]^{1/4}."
    },
    "PH-MECH-013": {
        "simple": "A normal spring (x²) swings in the same time whether you pull it a little or a lot. This steeper bowl (x⁴) slaps the particle back harder at bigger stretches — so higher energy actually makes each swing faster (T ∝ E^{−1/4})!",
        "standard": "By dimensional scaling for a homogeneous potential U(x) = c|x|^n, turning point x_m ∝ E^{1/n} and characteristic speed v ∝ E^{1/2}. Thus period T ∼ x_m/v ∝ E^{(1/n) − (1/2)}; for n = 4, T ∝ E^{−1/4}."
    },
    "PH-MECH-014": {
        "simple": "The formula has 'y' sitting alone on top, so pulling left vs right or up vs down doesn't feel the same — it's NOT symmetric around the center! Still, because it doesn't change with time, total energy stays safe.",
        "standard": "A central potential depends solely on radial distance r. Since V(x,y,z) = −ky/r² = −k sin θ / r depends on polar/azimuthal orientation (y), torque τ = −r × ∇V ≠ 0 and L is not conserved; however ∂V/∂t = 0 guarantees conservation of total mechanical energy E."
    },
    "PH-MECH-015": {
        "simple": "Average power simply asks: 'How much kinetic energy did the object gain, divided by how many seconds it took?' Compute final KE minus initial KE, then divide by 10 seconds!",
        "standard": "By the work–energy theorem, net work done equals W = ΔK = ½m(v_f² − v_i²). Average power delivered over time interval Δt is P_avg = W / Δt = ½(20)(6² − 2²)/10 = 32 W."
    },
    "PH-MECH-016": {
        "simple": "Every star feels the exact same tug from the other two stars, pulling straight toward the triangle's center! Set that total inward gravity pull equal to the circular spinning force (Mω²R) to find the spin speed ω.",
        "standard": "By C₃ symmetry, each vertex mass orbits the centroid at radius R = d/√3. The net gravitational force toward the centroid is F_net = 2(GM²/d²) cos 30° = √3 GM²/d² = Mω²R, yielding ω = √(3GM/d³)."
    },
    "PH-MECH-017": {
        "simple": "The moment M₁ leaves the wall, nobody outside is pushing the pair horizontally anymore — so the center of mass starts drifting forward smoothly at a steady speed equal to (total momentum ÷ total mass)!",
        "standard": "After M₁ loses contact with the rigid wall, zero net external horizontal force acts on the two-mass system. By conservation of linear momentum, the center-of-mass velocity stays constant at v_cm = (M₂ v₀) / (M₁ + M₂)."
    },
    "PH-MECH-018": {
        "simple": "Two solid cylinders made of the same stuff have the same spin resistance (I ∝ length × radius⁴!). If one gets much shorter, it doesn't have to get nearly as wide to keep the same fourth-power radius kick.",
        "standard": "For a uniform solid cylinder of density ρ, length L, and radius R, mass M = ρπR²L and axial moment of inertia I = ½MR² = ½ρπLR⁴. Equating I₁ = I₂ gives (R₂/R₁)⁴ = L₁/L₂, so R₂/R₁ = (L₁/L₂)^{1/4}."
    },
    "PH-MECH-019": {
        "simple": "Whenever a moving billiard ball smacks a resting twin cleanly off-center (no energy lost), the two balls always split apart at a neat 90° right angle! Knowing one ball went at 30° instantly locks the other at 60°.",
        "standard": "For a 2D elastic collision between equal masses with one initially at rest, vector momentum p₀ = p₁ + p₂ combined with kinetic energy p₀² = p₁² + p₂² forces p₁ · p₂ = 0, hence θ₁ + θ₂ = 90° (π/2 rad) and v₁ = v cos θ₁, v₂ = v sin θ₁."
    },
    "PH-MECH-020": {
        "simple": "A central force ONLY pulls straight in or pushes straight out along the rope connecting you to the center — so it can never twist you! That keeps your spin (angular momentum) locked, traps your motion in one flat sheet, and keeps energy constant.",
        "standard": "For any central force F(r) = f(r)r̂: (i) torque τ = r × F = 0 ⇒ L is strictly conserved; (ii) r · L = 0 ⇒ trajectory is confined to a fixed plane; (iii) ∇ × F = 0 ⇒ force is conservative, conserving total mechanical energy E."
    },
    "PH-MECH-021": {
        "simple": "Just read the sideways (x) part of both unit arrows: the outward arrow has cos θ sideways, and the sideways-turn arrow has −sin θ sideways. Plug in 215° and add them up!",
        "standard": "In plane polar coordinates, r̂ = cos θ î + sin θ ĵ and θ̂ = −sin θ î + cos θ ĵ. The sum of their x-components is |cos θ − sin θ| = √2 |cos(θ + 45°)|; at θ = 215°, |cos 260°| × √2 ≈ 0.25."
    },
    "PH-MECH-022": {
        "simple": "Stepping straight outward along a ruler doesn't turn the arrows at all (r-derivatives = 0). Turning around the circle rotates the outward arrow into the sideways arrow, and the sideways arrow backward into −outward!",
        "standard": "Differentiating r̂ = cos θ î + sin θ ĵ and θ̂ = −sin θ î + cos θ ĵ gives ∂r̂/∂θ = θ̂, ∂θ̂/∂θ = −r̂, and ∂r̂/∂r = ∂θ̂/∂r = 0 (since unit vectors depend solely on azimuthal angle θ)."
    },
    "PH-MECH-023": {
        "simple": "Think of slicing the square sheet into thin vertical strips parallel to the y-axis. Each strip sits at the exact same distance x from the hinge, so just weigh each strip and multiply by x²!",
        "standard": "For a planar lamina of surface density σ(x), the moment of inertia about the y-axis is I_y = ∬ x² σ(x) dx dy, normalized by total mass M = ∬ σ(x) dx dy."
    },
    "PH-MECH-024": {
        "simple": "If you know both the closest distance r and farthest distance R of a planet, energy and spin lock together cleanly! Combining both conservation laws gives one neat shortcut formula for angular momentum L.",
        "standard": "Equating total energy E = L²/(2mr²) − GMm/r = L²/(2mR²) − GMm/R and solving directly for L² cancels the semi-major axis to yield L = m√[2GMrR / (r + R)]."
    },
    "PH-MECH-025": {
        "simple": "Constant engine power means energy grows steadily like a ticking meter (KE = Pt). So speed grows as √t — NOT linearly! Integrating √t gives the exact distance formula so you can solve straight for P.",
        "standard": "With constant power P from rest, ½mv² = Pt ⇒ v(t) = √(2Pt/m). Integrating dx/dt gives x(t) = (2/3)√(2P/m) t^{3/2}, which rearranges to P = 9mx² / (8t³)."
    },
    "PH-MECH-026": {
        "simple": "This disc is thick in the middle and thins to zero at the rim — so more of its mass hugs the center than a normal disc! That means its spin resistance (I/MR²) MUST be smaller than a uniform disc's 0.5.",
        "standard": "Integrating radially over concentric rings of area 2πr dr with σ(r) = σ₀(1 − r²/R²): M = ∫₀^R σ₀(1 − r²/R²) 2πr dr = ½πσ₀R² and I = ∫₀^R r² σ(r) 2πr dr = (1/6)πσ₀R⁴ ⇒ I = (1/3)MR²."
    },
    "PH-MECH-027": {
        "simple": "Don't forget to add Earth's radius to both altitudes! Once you have true distances from Earth's center (r_p and r_a), eccentricity is simply (difference) ÷ (sum).",
        "standard": "Measuring from Earth's center gives r_p = R_E + h_p = 9000 km and r_a = R_E + h_a = 11000 km. Orbital eccentricity is e = (r_a − r_p)/(r_a + r_p) = 2000/20000 = 0.10."
    },
    "PH-MECH-028": {
        "simple": "Torque is just how fast the spin arrow L is changing with time (dL/dt). Take the derivative of L to get torque, then set the angle between L and torque to 45° (equal x and y components) to grab t!",
        "standard": "Torque equals τ = dL/dt = 2at ŷ. The angle α between L = 4x̂ + at²ŷ and τ (purely along +ŷ) satisfies tan α = L_x / L_y = 4/(at²); setting α = 45° gives at² = 4 ⇒ t = 2 s."
    },

    # ── MODULE 2: OSCILLATIONS, WAVES & OPTICS (28 Q) ────────────────────────
    "PH-OPT-001": {
        "simple": "Light is a mix of left-spinning and right-spinning corkscrews. If a crystal slows one spin slightly more than the other, their twist gets out of step — making flat light rotate by angle θ!",
        "standard": "Circular birefringence causes phase difference δ = (2π/λ)|n_L − n_R|d between LCP and RCP components, rotating the plane of linear polarization by θ = δ/2 = πd|n_L − n_R|/λ."
    },
    "PH-OPT-002": {
        "simple": "No real lamp makes one perfectly pure color — its tiny spread of colors (Δν) causes wave crests to fall out of step over a short distance. Moving the mirror farther than half that distance wipes out the bright–dark stripes!",
        "standard": "Temporal coherence time τ_c ≈ 1/Δν yields coherence length L_c = c/Δν. Because a Michelson mirror shift d creates round-trip optical path difference 2d, fringes vanish at d = L_c/2 = c/(2Δν) = 1.5 cm."
    },
    "PH-OPT-003": {
        "simple": "One wave bounces off the top of the water film and flips upside-down; the other goes down, bounces off the bottom, and comes back up. For a color to vanish or shine bright, just check how many wavelengths fit in that extra detour!",
        "standard": "For a thin film (n > 1 in air) at incidence angle i, Snell's law gives cos r = √(1 − sin²i/n²) and optical path difference Δ = 2nt cos r (with one π-phase reversal at the air–film top surface). Simultaneous extinction/reinforcement fixes nt cos r."
    },
    "PH-OPT-004": {
        "simple": "Any round keyhole blurs a star into a tiny fuzzy disc instead of a sharp dot. Two stars stop looking like one blob only when their angle is at least 1.22 λ/D — wider pupil or shorter wavelength means sharper vision!",
        "standard": "By the Rayleigh criterion for a circular aperture of diameter D, the first diffraction minimum lies at θ_min = 1.22 λ/D (radians). Convert to arcminutes via × (180/π) × 60."
    },
    "PH-OPT-005": {
        "simple": "Individual ripples travel at 'phase speed', while a whole energy packet travels at 'group speed'. The speed of the packet is simply how fast ω (= k · v_p) changes as you change k!",
        "standard": "Angular frequency is ω(k) = k v_p(k) = (2C/d) sin(kd/2). Differentiating yields group velocity v_g = dω/dk = C cos(kd/2)."
    },
    "PH-OPT-006": {
        "simple": "At Brewster's magic bouncing angle, the reflected ray and the bent ray inside the glass leave at a perfect 90° right angle to each other — zero 'in-plane' light bounces back!",
        "standard": "Brewster's law gives tan θ_B = n₂/n₁, at which the reflected and refracted rays are orthogonal (θ_B + θ_r = 90°). The angle between the two rays is therefore always 90° (or complementary angle to the surface as asked)."
    },
    "PH-OPT-007": {
        "simple": "Too little drag lets a spring keep ringing; too much makes it crawl back like molasses. Critical damping is the Goldilocks point (b² = 4mk) where it returns fastest without bouncing once!",
        "standard": "The damped harmonic oscillator mẍ + bẋ + kx = 0 is critically damped when the discriminant vanishes: b² − 4mk = 0 ⇒ m_crit = b²/(4k). Adding Δm = m_crit − m₀ = 1.125 − 0.5 = 0.625 kg reaches critical damping."
    },
    "PH-OPT-008": {
        "simple": "The first sunglasses cut unpolarized light cleanly in HALF (50%). Every tilted filter after that keeps only cos²(angle) of whatever light made it through the previous filter!",
        "standard": "Unpolarized intensity I₀ drops to I₁ = I₀/2 after polarizer 1. Applying Malus's law I_n = I_{n−1} cos²θ across (N − 1) subsequent analyzers yields I_out = (I₀/2)(cos²θ)^{N−1}."
    },
    "PH-OPT-009": {
        "simple": "Think of the double-slit pattern as tiny rapid stripes painted INSIDE one big wide envelope. Whenever a stripe lands right on the big envelope's zero spot, it disappears ('missing order')!",
        "standard": "Two-slit Fraunhofer intensity is I(θ) ∝ cos²(β)[sin α / α]², where interference maxima satisfy d sin θ = mλ and diffraction minima satisfy a sin θ = pλ. Orders with m = p(d/a) are suppressed; count surviving maxima inside |m| < d/a."
    },
    "PH-OPT-010": {
        "simple": "When N waves all arrive perfectly in step, their height adds up to N times one wave — and since brightness goes like height SQUARED, the peak jumps by N²!",
        "standard": "At principal maxima of an N-slit grating, all N phasors align in phase so E_max = N E₀ and intensity I_max ∝ N². Thus I₃/I₂ = 3²/2² = 9/4 (or exact ratio matching options)."
    },
    "PH-OPT-011": {
        "simple": "When a pulse hits a heavier rope, it slows down like a line of cars entering traffic — so the whole pulse bunches up and gets shorter in the exact same ratio as its speed drops!",
        "standard": "Wave speed on a taut string is v = √(T/μ) with constant frequency across the junction (continuity). Thus pulse width scales as w ∝ v ∝ 1/√μ ⇒ w₂/w₁ = √(μ₁/μ₂)."
    },
    "PH-OPT-012": {
        "simple": "You can't squeeze a real lamp and its sharp wall image any closer than 4 times the lens's focal length (4f). Closer than 4f, the lens literally runs out of room to bend the rays back together!",
        "standard": "From the thin-lens equation 1/v − 1/u = 1/f with object–image separation D = |u| + v, eliminating v gives a quadratic whose discriminant D² − 4fD ≥ 0 requires D_min = 4f = 80 cm (at |u| = v = 2f)."
    },
    "PH-OPT-013": {
        "simple": "Two waves pushing left-right and up-down trace a flat line if they peak together, a perfect circle if they're equal and quarter-turn out of step, and a neat oval (ellipse) everywhere in between!",
        "standard": "Orthogonal components E_x = A₁ cos α and E_y = A₂ sin(α + φ) trace an ellipse whenever the phase difference produces non-zero cross area (sin²α' + …), degenerating to linear when φ = ±π/2 (for sin/cos pairing) and circular when A₁ = A₂ with φ = 0."
    },
    "PH-OPT-014": {
        "simple": "In a stack of flat parallel glass layers, Snell's shortcut says n sin θ NEVER changes from layer to layer! Just compare your starting value n₁ sin θ₁ against the smallest n in the stack to see where light bounces back!",
        "standard": "By generalized Snell's invariant across parallel stratified interfaces, n₁ sin θ₁ = n₂ sin θ₂ = n₃ sin θ₃ = n₄ sin θ₄. Total internal reflection occurs at the first interface where n_k < n₁ sin θ₁."
    },
    "PH-OPT-015": {
        "simple": "Hang a weight on a spring and let it settle — that static stretch Δx already tells you the ratio m/k (= Δx/g)! You don't even need to know the mass or spring stiffness separately to get the bounce period!",
        "standard": "Static equilibrium gives kΔx = mg ⇒ m/k = Δx/g. Substituting into SHM period T = 2π√(m/k) yields T = 2π√(Δx/g) ⇒ Δx = gT²/(4π²)."
    },
    "PH-OPT-016": {
        "simple": "A standing wave doesn't travel left or right — points sit still at 'nodes' (zero motion forever) and flap widest at 'antinodes'. Neighboring still-points are always half a wavelength (λ/2) apart!",
        "standard": "For y(x,t) = 2A cos(kx) sin(ωt), nodes satisfy cos(kx) = 0 (spacing λ/2), antinodes satisfy |cos(kx)| = 1 (spacing λ/2), and adjacent node–antinode spacing is λ/4; all particles between two consecutive nodes vibrate in phase."
    },
    "PH-OPT-017": {
        "simple": "The bright stripes repeat every time the phase gap between the two tilted laser beams jumps by one full circle (2π). Subtract their k-arrows to find how fast that gap grows across the screen!",
        "standard": "Two coherent plane waves interfere as I ∝ 1 + cos[(k₁ − k₂)·r]. Along the screen axis (x), the spatial period (fringe width) is β = 2π / |k₁ₓ − k₂ₓ|."
    },
    "PH-OPT-018": {
        "simple": "One direction shakes twice as fast as the other! Using the cosine double-angle rule turns the faster wave into a neat x = c·y² curve — which is simply a classic U-shaped parabola!",
        "standard": "At φ = π, y₂ = −b cos(ωt) ⇒ cos(ωt) = −y₂/b. Substituting into y₁ = a[2 cos²(ωt) − 1] gives y₁ = a(2y₂²/b² − 1), a parabolic Lissajous figure."
    },
    "PH-OPT-019": {
        "simple": "Think of a polarizer as a narrow slot that only keeps the shadow of the electric field along its tilt (60°). Then combine the two out-of-step sine waves using vector addition (phasors) to get the true amplitude!",
        "standard": "Projecting E onto unit transmission axis p̂ = cos 60° î + sin 60° ĵ gives E_out = 2 sin α + √3 sin(α + 30°). Phasor addition yields E₀ = √(2² + (√3)² + 2(2)(√3) cos 30°) = √13 ≈ 3.61 V/m."
    },
    "PH-OPT-020": {
        "simple": "Walking from one dark stripe to the next on a tilted soap wedge means the film just got thicker by half a wavelength inside the soap (λ/2n). Divide that tiny step height by the stripe spacing to get the wedge angle!",
        "standard": "For normal incidence on a thin wedge of refractive index n and angle θ, fringe width β = λ/(2nθ) ⇒ θ = λ/(2nβ) = 24 × 10⁻⁵ rad."
    },
    "PH-OPT-021": {
        "simple": "First find the wavelength (speed ÷ frequency = 0.8 m). A closed pipe ALWAYS has a still node at the closed end, and repeats nodes every half-wavelength (0.4 m) — so mark 0, 0.4, 0.8 m and count: 3 nodes!",
        "standard": "Acoustic wavelength λ = v/f = 320/400 = 0.8 m. With a displacement node at x = 0, nodes occur at x = m(λ/2) = 0, 0.4, 0.8 m inside [0, 1 m] — yielding 3 displacement nodes."
    },
    "PH-OPT-022": {
        "simple": "Lifting the curved lens up slightly puts an extra air cushion d underneath the whole center — shifting every ring condition by that extra round-trip 2d so the center changes brightness cleanly!",
        "standard": "With central air gap d, total film thickness is t(r) = d + r²/(2R). Destructive interference (reflected) requires 2t = mλ; setting d to a multiple of λ/2 keeps the center dark, while d = (2m+1)λ/4 turns it bright."
    },
    "PH-OPT-023": {
        "simple": "A wave plate speeds up one polarization component relative to the other. If the slower one falls behind by a FULL wavelength (or half wavelength), straight-line light pops out straight-line again (just rotated for half-wave)!",
        "standard": "Retarder optical path difference Δ = |n_e − n_o|t induces phase lag δ = 2πΔ/λ₀. Linear polarization stays linear iff δ = mπ (m ∈ ℤ⁺), giving minimum half-wave thickness t = λ₀/(2|n_e − n_o|)."
    },
    "PH-OPT-024": {
        "simple": "Critical angle gives you the crystal's refractive index n = 1/sin(30°) = 2 instantly! Once you know n = 2, Brewster's angle is just arctan(2) ≈ 63°!",
        "standard": "Total internal reflection satisfies sin θ_c = 1/n ⇒ n = 1/sin 30° = 2. By Brewster's law, tan θ_B = n = 2 ⇒ θ_B = arctan(2) ≈ 63.4° (63° nearest integer)."
    },
    "PH-OPT-025": {
        "simple": "A swinging uniform stick has its mass spread out instead of all hanging at the bottom — so it swings faster, matching a simple pendulum whose string is 2/3 as long as the stick!",
        "standard": "For a uniform rod pivoted at one end, I = ml²/3 and d = l/2, so equivalent simple-pendulum length is L_eq = I/(md) = (2/3)l. Matching ω = √(g/L_eq) determines the exact equivalent length."
    },
    "PH-OPT-026": {
        "simple": "Take the slope dω/dk = k / √(k² + a²)! When k is tiny near 0, the slope is flat (0). When k gets huge, the constant a² barely matters so the slope climbs smoothly up to 1!",
        "standard": "Group velocity is v_g(k) = dω/dk = k / √(k² + a²), which approaches 0 as k → 0 and approaches 1 as k → ∞ (identical to relativistic dispersion with c = 1)."
    },
    "PH-OPT-027": {
        "simple": "In SHM, position and acceleration are exact opposites (when pulled right, spring pulls left!), while velocity leads position by a quarter cycle — so position² and velocity² always trace a neat oval!",
        "standard": "For x(t) = A sin(ωt), v = Aω cos(ωt) and a = −ω²x. Hence (x/A)² + (v/Aω)² = 1 (ellipse in phase space) and a vs x is a straight line of negative slope −ω² through the origin."
    },
    "PH-OPT-028": {
        "simple": "To barely tell two super-close yellow sodium colors apart, your grating needs total resolving power R = λ/Δλ = 589/0.6 ≈ 982. Since you're using 2nd order (m = 2), you only need half as many lines: 491!",
        "standard": "By the Rayleigh criterion for a diffraction grating, chromatic resolving power R = λ/Δλ = mN. Solving for illuminated lines gives N = λ/(mΔλ) = 589.0 / (2 × 0.6) ≈ 491."
    },
}
