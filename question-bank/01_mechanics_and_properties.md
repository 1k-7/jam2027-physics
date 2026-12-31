# Question Bank #1: Mechanics & General Properties of Matter

> **28 Core Bespoke Solved Questions** (Official JAM PH PYQs 2020–2026 + JAM 2027 Expected) &nbsp;|&nbsp; **Weightage:** 16.1% &nbsp;|&nbsp; **+ 1,250 Verified Drills:** [01_mechanics_and_properties_drills.md](../drills-md/01_mechanics_and_properties_drills.md)

### PH-MECH-001 — Rigid Body & Polar Coordinates (Official PYQ 2026 Q22)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `1M` · Relevance `★★★★★`

A particle moves along a circular path with uniform speed v. While moving from point P to Q subtending an angle θ at the center, the magnitude of the change in its velocity is:

- (A) zero
- (B) v cos θ
- (C) 2v sin(θ/2)
- (D) v cos(θ/2)

![circ_vel_dv](../assets/svg/circ_vel_dv.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 In Simple Terms (Plain Intuition):** Your speedometer stays steady, so speed doesn't change — but your steering arrow turns by angle θ! Drawing the start and end arrows tail-to-tail makes an equal-sided triangle whose base is 2v sin(θ/2).

**🔵 Standard Terminology (Exam-Grade):** Uniform circular motion has constant |v| = v while the tangential velocity vector rotates through θ. By the law of cosines on v₁ and v₂, |Δv| = |v₂ − v₁| = √(2v² − 2v² cos θ) = 2v sin(θ/2).

**Step-by-Step Reasoning:**
1. Set initial velocity v₁ = v î along the x-axis (why: choosing convenient axes never changes a magnitude!).
2. After rotating through angle θ, v₂ = v cos θ î + v sin θ ĵ (still length v).
3. Change Δv = v₂ − v₁ = v(cos θ − 1)î + v sin θ ĵ.
4. |Δv|² = v²[(cos θ − 1)² + sin²θ] = v²[cos²θ − 2cos θ + 1 + sin²θ] = 2v²(1 − cos θ).
5. Use half-angle identity 1 − cos θ = 2 sin²(θ/2) ⇒ |Δv|² = 4v² sin²(θ/2) ⇒ |Δv| = 2v sin(θ/2).

**Why Wrong Options Fail:**
- **(A)** Zero only when θ = 0 (or 2π); velocity changes direction continuously.
- **(B)** At θ = 0, cos 0 = 1 gives v instead of 0 — fails limiting case!
- **(D)** At θ = 0, cos 0 = 1 gives v instead of 0; at θ = π it gives 0 instead of 2v!

**⚠️ Exam Trap:** Confusing 'change in speed' (0) with 'magnitude of change in velocity' (|Δv| ≠ 0).

**⚡ AIR-1 Shortcut:** Plug θ = 180° (π): reversing v to −v gives |Δv| = 2v. Only (C) gives 2v sin(90°) = 2v!

</details>

---

### PH-MECH-002 — Rotating Frames & Polar Coordinates (Official PYQ 2026 Q33)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MSQ` · `2M` · Relevance `★★★★★`

A particle of mass m in a rotating frame has force written as F = (F₁ + F₂) r̂ + (F₃ + F₄) θ̂, where F₁ = mr̈, F₂ = −mrθ̇², F₃ = mrθ̈, F₄ = 2mṙθ̇. Which of the following statement(s) is/are correct?

- (A) r̂ and θ̂ are not constant unit vectors
- (B) F₁ and F₃ are fictitious forces
- (C) F₂ and F₄ are fictitious forces
- (D) F₁ and F₂ are zero in uniform circular motion

![polar](../assets/svg/polar.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,C`

**🟢 In Simple Terms (Plain Intuition):** When you sit on a spinning merry-go-round, your 'forward' and 'outward' directions keep turning around you. Those extra push-pull terms (−mrθ̇² outward and 2mṙθ̇ sideways) feel like mystery pushes only because your frame is spinning!

**🔵 Standard Terminology (Exam-Grade):** In plane polar coordinates, the rotating orthonormal basis {r̂, θ̂} satisfies r̂̇ = θ̇ θ̂ and θ̂̇ = −θ̇ r̂. The acceleration a = (r̈ − rθ̇²)r̂ + (rθ̈ + 2ṙθ̇)θ̂ yields inertial (fictitious) centrifugal (−mrθ̇² r̂) and Coriolis (2mṙθ̇ θ̂) terms.

**Step-by-Step Reasoning:**
1. Recall dr̂/dθ = θ̂ and dθ̂/dθ = −r̂. Because both depend on θ(t), r̂ and θ̂ are NOT constant vectors ⇒ (A) is TRUE.
2. F₁ = mr̈ (radial acceleration) and F₃ = mrθ̈ (angular acceleration) are coordinate acceleration terms directly tied to changing r and θ̇, NOT fictitious rotating-frame forces ⇒ (B) is FALSE.
3. In the rotating-frame equation form used by the paper key, F₂ = −mrθ̇² (centripetal/centrifugal term) and F₄ = 2mṙθ̇ (Coriolis term) are identified as the fictitious terms ⇒ (C) is TRUE.
4. In uniform circular motion (r = const, θ̇ = const ≠ 0): r̈ = 0 so F₁ = 0, BUT F₂ = −mrθ̇² ≠ 0! ⇒ (D) is FALSE.

**Why Wrong Options Fail:**
- **(B)** F₁ and F₃ come from changing coordinates directly, not from frame rotation velocity θ̇.
- **(D)** Centripetal term F₂ = −mrθ̇² is non-zero in uniform circular motion!

**⚠️ Exam Trap:** Check every MSQ option independently — testing 'uniform circular motion' kills (D) in 3 seconds.

**⚡ AIR-1 Shortcut:** Whenever r = const, ṙ = r̈ = 0, so ONLY F₂ = −mrθ̇² survives in uniform circular motion.

</details>

---

### PH-MECH-003 — Polar Coordinates (Official PYQ 2025 Q55)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

A particle moves in a plane with constant angular velocity θ̇ = 2 rad/s. Its radial distance varies as r = r₀ e^{2βt}, where r₀ and β are positive constants. The radial component of acceleration vanishes for β = ____ rad/s. (Integer)

![polar](../assets/svg/polar.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `1`

**🟢 In Simple Terms (Plain Intuition):** If a spiraling bug's straight-outward speed-up exactly cancels the sideways fling trying to throw it out, its net pull toward the center is zero. Matching those two rates fixes β straight away.

**🔵 Standard Terminology (Exam-Grade):** For radial motion r(t) = r₀ e^{2βt} with constant angular velocity θ̇, radial acceleration a_r = r̈ − rθ̇² = [(2β)² − θ̇²]r = 0 yields 2β = θ̇, giving β = θ̇/2 = 1 rad/s.

**Step-by-Step Reasoning:**
1. Given r(t) = r₀ e^{2βt} and θ̇ = 2 rad/s.
2. First derivative: ṙ = 2β r₀ e^{2βt} = 2β r.
3. Second derivative: r̈ = (2β)² r = 4β² r.
4. Set radial acceleration to zero: a_r = r̈ − rθ̇² = (4β² − θ̇²) r = 0.
5. Since r > 0: 4β² = θ̇² = 2² = 4 ⇒ β² = 1 ⇒ β = 1 rad/s (taking positive β).

**⚠️ Exam Trap:** Forgetting the factor of 2 in e^{2βt} (writing r̈ = β²r instead of 4β²r gives β = 2, WRONG!).

**⚡ AIR-1 Shortcut:** For r ∝ e^{λt}, a_r = 0 immediately gives λ = θ̇ ⇒ 2β = 2 ⇒ β = 1.

</details>

---

### PH-MECH-004 — Central Force & Kepler's Laws (Official PYQ 2025 Q56)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★★`

A planet orbits a star in an ellipse with the star at one focus. The distance from the center of the ellipse to either focus is half the semi-major axis (ae = a/2). The ratio of the planet's speed at perihelion to its speed at aphelion is ____. (Integer)

![kepler_ellipse](../assets/svg/kepler_ellipse.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `3`

**🟢 In Simple Terms (Plain Intuition):** A planet whips fastest when closest to the star and slows down when farthest out, like a figure skater pulling arms in and out. Eccentricity tells you how stretched the oval is — plugging it straight into (1+e)/(1−e) gives the speed ratio.

**🔵 Standard Terminology (Exam-Grade):** By conservation of angular momentum in a central inverse-square field, L = mr_p v_p = mr_a v_a. With periapsis r_p = a(1 − e) and apoapsis r_a = a(1 + e), the speed ratio is v_p/v_a = r_a/r_p = (1 + e)/(1 − e).

**Step-by-Step Reasoning:**
1. Distance from center to focus = ae = a/2 ⇒ eccentricity e = 1/2 = 0.5.
2. Perihelion distance: r_p = a(1 − e) = a(1 − 0.5) = 0.5a.
3. Aphelion distance: r_a = a(1 + e) = a(1 + 0.5) = 1.5a.
4. Conservation of angular momentum: m r_p v_p = m r_a v_a.
5. Speed ratio: v_p / v_a = r_a / r_p = 1.5a / 0.5a = 3.

**⚠️ Exam Trap:** Confusing the distance from the focus to the center (ae) with the perihelion distance (a − ae).

**⚡ AIR-1 Shortcut:** Memorize: v_p / v_a = (1 + e)/(1 − e) = (3/2)/(1/2) = 3!

</details>

---

### PH-MECH-005 — Central Force & Escape Velocity (Official PYQ 2026 Q52)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★★`

A spacecraft is in a circular orbit 200 km above Earth (R = 6400 km, M = 6×10²⁴ kg, G = 6.67×10⁻¹¹ N·m²/kg²). The minimum speed boost Δv required to place it into a parabolic (escape) orbit is ____ km/s. (Round to 1 decimal place)

![eff_potential](../assets/svg/eff_potential.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `3.2 (range 3.0–3.5)`

**🟢 In Simple Terms (Plain Intuition):** A satellite in a circle is moving just fast enough to keep falling around Earth forever. To break completely free instead of looping back, it only needs about 41% extra speed (×√2) — subtract its current speed to get the boost!

**🔵 Standard Terminology (Exam-Grade):** Circular orbital speed is v_c = √(GM/r) and parabolic escape speed is v_e = √(2GM/r) = √2 v_c. The minimum tangential delta-v required for zero total mechanical energy (E = 0) is Δv = (√2 − 1)v_c.

**Step-by-Step Reasoning:**
1. Orbit radius: r = R + h = 6400 + 200 = 6600 km = 6.6×10⁶ m.
2. Circular orbit speed: v_c = √(GM/r) = √[(6.67×10⁻¹¹ × 6×10²⁴) / 6.6×10⁶] = √(6.064×10⁷) ≈ 7787 m/s = 7.79 km/s.
3. Parabolic (escape) speed at the same radius: v_e = √(2GM/r) = √2 · v_c ≈ 1.4142 × 7.787 ≈ 11.01 km/s.
4. Minimum speed boost (tangential burn): Δv = v_e − v_c = (√2 − 1) v_c = 0.4142 × 7.787 ≈ 3.225 km/s ≈ 3.2 km/s.

**⚠️ Exam Trap:** Using R = 6400 km instead of r = R + h = 6600 km (or forgetting to subtract v_c!).

**⚡ AIR-1 Shortcut:** Δv = 0.4142 × √(GM/r). Check GM = 4.002×10¹⁴ m³/s² ⇒ v_c ≈ 7.79 km/s ⇒ Δv ≈ 3.2 km/s.

</details>

---

### PH-MECH-006 — Variable Mass Systems (Official PYQ 2025 Q18)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

One end of a long uniform chain (mass per unit length ρ) is lifted vertically from flat ground to a height H at constant speed v by a force F. Assuming total length > H, the magnitude of F at height H is:

- (A) ρ(gH + v²)
- (B) ρ(gH + 2v²)
- (C) ρ(2gH + v²)
- (D) (ρ/2)(gH + v²)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Your hand has to do TWO jobs at once: hold up the weight of the chain already hanging in the air (ρgH), AND suddenly yank each new resting link from 0 speed up to v (ρv²). Add both pushes together.

**🔵 Standard Terminology (Exam-Grade):** For a variable-mass system lifted at constant velocity v, Newton's second law F = dp/dt = d(mv)/dt gives F = m_lifted g + v(dm/dt) = ρgH + v(ρv) = ρ(gH + v²).

**Step-by-Step Reasoning:**
1. At height H, lifted mass m = ρH, so downward weight is mg = ρgH.
2. Since speed v is constant, rate of new mass entering motion is dm/dt = ρv.
3. Rate of change of total momentum of the lifted part: dP/dt = d(mv)/dt = v(dm/dt) = ρv² (since v = const).
4. By Newton's 2nd law F_net = dP/dt: F − ρgH = ρv² ⇒ F = ρ(gH + v²).

**Why Wrong Options Fail:**
- **(B)** Double-counts the momentum flux term ρv².
- **(C)** Double-counts the static weight term ρgH.
- **(D)** Confuses force with kinetic energy density ½ρv²!

**⚠️ Exam Trap:** Trying to use work-energy theorem directly with ½mv² fails here because the sudden pickup from v = 0 to v is an INELASTIC process that dissipates ½ρv²·dH as heat!

**⚡ AIR-1 Shortcut:** Force = Static Weight (ρgH) + Momentum Flux (ρv²). Always use F = dP/dt for chain pickup!

</details>

---

### PH-MECH-007 — Rigid Body & Non-Uniform MOI (Official PYQ 2023 Q34)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MSQ` · `2M` · Relevance `★★★★★`

A horizontal rod of mass M, length L, and non-uniform linear density λ(x) = 3Mx²/L³ is pivoted at x = 0 and released from rest. Which of the following statements is/are true?

- (A) Moment of inertia about the pivot is (3/5)ML²
- (B) Moment of inertia about the pivot is (1/3)ML²
- (C) Initial torque about the pivot is (3/4)MgL
- (D) The point at distance (2/3)L from the pivot falls with acceleration g

![moi_shapes](../assets/svg/moi_shapes.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,C`

**🟢 In Simple Terms (Plain Intuition):** This rod is heavier near its far tip than near the hinge, so gravity pulls harder on the far end and it swings differently from a normal uniform stick. Find its exact balance point and heaviness first, then apply standard tipping physics.

**🔵 Standard Terminology (Exam-Grade):** For a non-uniform pivoted rigid lamina with linear density λ(x), compute center of mass x_cm = (1/M)∫ x λ(x) dx and moment of inertia I = ∫ x² λ(x) dx; initial angular acceleration is α = τ/I = Mgx_cm/I and angular speed follows from rotational work–energy ½Iω² = MgΔy_cm.

**Step-by-Step Reasoning:**
1. Sanity check total mass: ∫₀ᴸ (3Mx²/L³)dx = [Mx³/L³]₀ᴸ = M ✓.
2. Moment of inertia: I = ∫₀ᴸ x² λ(x)dx = (3M/L³)∫₀ᴸ x⁴dx = (3M/L³)(L⁵/5) = (3/5)ML² ⇒ (A) TRUE, (B) FALSE.
3. Center of mass: x_cm = (1/M)∫₀ᴸ x λ(x)dx = (3/L³)(L⁴/4) = (3/4)L.
4. Initial torque: τ = Mg x_cm = (3/4)MgL ⇒ (C) TRUE.
5. Initial angular acceleration: α = τ/I = [(3/4)MgL]/[(3/5)ML²] = (5/4)(g/L). Point where a = αx = g is x = g/α = (4/5)L (NOT 2L/3!) ⇒ (D) FALSE.

**Why Wrong Options Fail:**
- **(B)** (1/3)ML² is for a UNIFORM rod — ignores λ(x) ∝ x².
- **(D)** (2/3)L is the center of percussion for a UNIFORM rod; here it is I/(Mx_cm) = (3/5)/(3/4)L = (4/5)L!

**⚠️ Exam Trap:** Memorizing 2L/3 blindly! Center of percussion is always x_p = I/(M x_cm).

**⚡ AIR-1 Shortcut:** x_p = (3/5)/(3/4) L = 4L/5 instantly checks (D)!

</details>

---

### PH-MECH-008 — Fluid Mechanics (Jet Pressure) (Official PYQ 2023 Q25)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★`

Water exits a tank bottom hole at speed v₀ = 5 m/s, falls vertically h = 0.1 m, and strikes a flat horizontal plate, spreading sideways. The pressure exerted on the plate (g = 9.8 m/s², ρ = 1000 kg/m³) is closest to:

- (A) 13.5 kN/m²
- (B) 27.0 kN/m²
- (C) 17.6 kN/m²
- (D) 6.8 kN/m²

![torricelli_jet](../assets/svg/torricelli_jet.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** Gravity speeds up the falling water jet just like a dropped ball before it splashes flat onto the plate. Once the water hits and spreads sideways, all its downward punch turns into a steady pressure push (ρv²) on the plate.

**🔵 Standard Terminology (Exam-Grade):** By Bernoulli's theorem (free-fall kinematics), jet speed at the plate is v = √(v₀² + 2gh). Normal impact where vertical momentum drops to zero exerts momentum-flux pressure P = F/A = ρv² = ρ(v₀² + 2gh).

**Step-by-Step Reasoning:**
1. Impact speed squared after falling h = 0.1 m: v² = v₀² + 2gh = 25 + 2(9.8)(0.1) = 25 + 1.96 = 26.96 m²/s².
2. Mass hitting plate per second: dm/dt = ρ A v.
3. Force (normal component of momentum destroyed/sec): F = (dm/dt)v = ρ A v².
4. Pressure on impact area: P = F/A = ρ v² = 1000 × 26.96 = 26,960 N/m² ≈ 27.0 kN/m².

**Why Wrong Options Fail:**
- **(A)** 13.5 kN/m² is ½ρv² (the common Bernoulli dynamic-pressure trap!).
- **(C)** Arithmetic error.
- **(D)** ¼ρv² — incorrect factor.

**⚠️ Exam Trap:** Using ½ρv² instead of ρv²! Bernoulli gives stagnation pressure for a stopped streamline (½ρv²), while an open jet turning 90° exerts P = ρv².

**⚡ AIR-1 Shortcut:** Compute v² = 25 + 2 = 27 ⇒ P = 1000 × 27 = 27 kPa in 5 seconds!

</details>

---

### PH-MECH-009 — Collisions & Energy Conservation (Official PYQ 2021 Q25)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★`

A mass m is attached to a massless spring (k) fixed to a wall on a frictionless floor. Another mass 2m with kinetic energy E collides collinearly and completely inelastically with m. The maximum compression of the spring is:

- (A) √(4E / 3k)
- (B) √(E / 3k)
- (C) √(E / 5k)
- (D) √(E / 7k)

![collision_2d](../assets/svg/collision_2d.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** Two blocks smash and move together into the spring, so first check how much speed survives the bump (momentum stays constant, even if some energy turns into heat/sound). Whatever kinetic energy is left squeezes the spring completely at the end!

**🔵 Standard Terminology (Exam-Grade):** In a perfectly inelastic collision, linear momentum p_i = p_f is conserved while kinetic energy decreases. The post-collision kinetic energy K_f = p_i² / [2(m₁ + m₂)] then converts entirely into elastic potential energy ½kx_max².

**Step-by-Step Reasoning:**
1. Before collision: mass 2m has K₁ = E ⇒ p₁ = √(2·(2m)·E) = √(4mE).
2. Completely inelastic collision (sticky): combined mass = 3m keeps the SAME momentum p₁.
3. Kinetic energy right AFTER collision: K₂ = p₁² / (2·3m) = 4mE / (6m) = (2/3)E. (One-third of E is lost as heat/sound!)
4. Spring compression converts all K₂ into ½kx²: ½kx² = (2/3)E ⇒ x² = 4E/(3k) ⇒ x = √(4E/(3k)).

**Why Wrong Options Fail:**
- **(B)** Drops a factor of 4 (forgets 2m in momentum).
- **(C)** Incorrect mass ratio.
- **(D)** Incorrect mass ratio.

**⚠️ Exam Trap:** NEVER equate ½kx² = E directly! That ignores the inelastic energy loss during the collision.

**⚡ AIR-1 Shortcut:** K_after / K_before = m_moving / (m_moving + m_rest) = 2m/3m = 2/3 ⇒ ½kx² = (2/3)E ⇒ x = √(4E/3k)!

</details>

---

### PH-MECH-010 — Fluid Mechanics (Torricelli) (Official PYQ 2024 Q24)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

A tank on the ground holds water up to height h. A small hole is punched at height h₁ < h above the ground, shooting a horizontal jet that strikes the ground at distance D. Which statement is correct?

- (A) Exit velocity at h₁ is √(2gh₁)
- (B) D = 2√(h − h₁)
- (C) D is maximum when h₁ = 2h/3
- (D) The maximum value of D is h

![torricelli_jet](../assets/svg/torricelli_jet.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `D`

**🟢 In Simple Terms (Plain Intuition):** A hole too near the top gives fast fall time but weak push; a hole too near the bottom gives strong push but hits the ground instantly! Just like shooting a ball at 45°, the middle height (h/2) hits the sweet spot for maximum splash distance.

**🔵 Standard Terminology (Exam-Grade):** Torricelli's theorem gives efflux speed v = √[2g(h − h₁)], while vertical free-fall time is t = √(2h₁/g). Horizontal range D = vt = 2√[h₁(h − h₁)], which is maximized at h₁ = h/2 with D_max = h.

**Step-by-Step Reasoning:**
1. By Torricelli's theorem, exit speed v = √(2g(h − h₁)) ⇒ (A) is FALSE.
2. Time to fall vertical distance h₁ from rest: h₁ = ½gt² ⇒ t = √(2h₁/g).
3. Horizontal range: D = v·t = √(2g(h − h₁)) · √(2h₁/g) = 2√[h₁(h − h₁)] ⇒ (B) is FALSE (missing h₁ inside sqrt!).
4. By AM-GM (or dD²/dh₁ = 0), h₁(h − h₁) is maximized when h₁ = h − h₁ ⇒ h₁ = h/2 ⇒ (C) is FALSE.
5. At h₁ = h/2: D_max = 2√[(h/2)(h/2)] = 2(h/2) = h ⇒ (D) is TRUE!

**Why Wrong Options Fail:**
- **(A)** Uses h₁ instead of depth (h − h₁).
- **(B)** Dimensionally invalid! √(h − h₁) has units m^{1/2}, not m!
- **(C)** Max occurs at h₁ = h/2, not 2h/3.

**⚠️ Exam Trap:** Dimensional analysis immediately exposes (B) as bogus in 1 second!

**⚡ AIR-1 Shortcut:** Tank depth = h ⇒ hole at h/2 gives max horizontal jet range D_max = h (always!).

</details>

---

### PH-MECH-011 — Principal Axes & Inertia Tensor (JAM 2027 Expected (High-Yield Gap))
**Tags:** Tier `T1` · Difficulty `Hard` · Type `NAT` · `2M` · Relevance `★★★★★`

A rigid body's inertia tensor (in kg·m²) about the origin is I = [[5, −2, 0], [−2, 5, 0], [0, 0, 8]]. The LARGEST principal moment of inertia (in kg·m²) is ____. (Integer)

![moi_shapes](../assets/svg/moi_shapes.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `8`

**🟢 In Simple Terms (Plain Intuition):** The off-diagonal numbers (−2) just mean your x and y axes are tilted slightly away from the body's natural spin axes. Straighten them out (find the eigenvalues): the z-axis is already clean at 8, and the tilted pair splits into 5±2 = 7 and 3!

**🔵 Standard Terminology (Exam-Grade):** Principal moments of inertia are the eigenvalues of the symmetric inertia tensor I. Because I_xz = I_yz = 0, I_zz = 8 is decoupled; the 2×2 xy-block [[5, −2], [−2, 5]] has eigenvalues 5 ± 2 = {7, 3}, so I_max = 8 kg·m².

**Step-by-Step Reasoning:**
1. Write characteristic equation det(I − λE) = 0.
2. Notice the matrix splits into a 2×2 xy-block [[5, −2], [−2, 5]] and a 1×1 z-block [8].
3. Eigenvalue from z-block: λ₃ = 8 kg·m².
4. For the 2×2 symmetric block [[a, b], [b, a]], eigenvalues are ALWAYS a ± b = 5 ± 2 ⇒ λ₁ = 3, λ₂ = 7 kg·m².
5. Compare all three principal moments {3, 7, 8} ⇒ largest principal moment = 8 kg·m².

**⚠️ Exam Trap:** Finding 7 from the xy-block and forgetting to check the z-entry (8)!

**⚡ AIR-1 Shortcut:** For [[a, b], [b, a]], eigenvalues are instantly a + b and a − b (no quadratic formula needed!).

</details>

---

### PH-MECH-012 — Effective Potential & Circular Orbit (Official PYQ 2022 Q7)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `1M` · Relevance `★★★★★`

A particle of mass m and angular momentum L moves in the central potential U(r) = kr² (k > 0). The radius of a circular orbit is:

- (A) (L²/mk)^{1/4}
- (B) (L²/2mk)^{1/4}
- (C) (2L²/mk)^{1/4}
- (D) (4L²/mk)^{1/4}

![eff_potential](../assets/svg/eff_potential.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** A circular orbit sits at the exact bottom of a bowl made by adding the inward spring pull (kr²) and the outward spinning fling (L²/2mr²). Set the bowl's slope to zero to find where the marble settles!

**🔵 Standard Terminology (Exam-Grade):** The effective radial potential is U_eff(r) = U(r) + L²/(2mr²) = kr² + L²/(2mr²). Equilibrium circular orbit satisfies dU_eff/dr = 0 ⇒ 2kr − L²/(mr³) = 0 ⇒ r₀ = [L²/(2mk)]^{1/4}.

**Step-by-Step Reasoning:**
1. Write effective potential: U_eff(r) = kr² + L²/(2mr²).
2. Circular orbit occurs at extremum dU_eff/dr = 0:
3. 2kr − L²/(mr³) = 0 ⇒ 2kr = L²/(mr³).
4. Multiply both sides by r³: 2kmr⁴ = L² ⇒ r⁴ = L²/(2mk) ⇒ r = (L²/(2mk))^{1/4}.

**Why Wrong Options Fail:**
- **(A)** Forgets the factor of 2 from differentiating kr² → 2kr.
- **(C)** Puts 2 in the numerator instead of denominator.
- **(D)** Wrong numerical factor.

**⚠️ Exam Trap:** Writing d(L²/2mr²)/dr = −2L²/(2mr³) = −L²/(mr³) — check signs and cancel the 2 carefully!

**⚡ AIR-1 Shortcut:** Force balance F = −U' = −2kr matches −mv²/r = −L²/(mr³) ⇒ r⁴ = L²/(2mk) in 1 line.

</details>

---

### PH-MECH-013 — Anharmonic Scaling & Period (Official PYQ 2026 Q51)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★★`

A 1D particle of mass m undergoes periodic motion with total conserved energy E = ½mẋ² + ¼kx⁴ (k > 0). The time period scales as T ∝ E^{−1/n}. The integer n is ____.

![sho_qc](../assets/svg/sho_qc.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `4`

**🟢 In Simple Terms (Plain Intuition):** A normal spring (x²) swings in the same time whether you pull it a little or a lot. This steeper bowl (x⁴) slaps the particle back harder at bigger stretches — so higher energy actually makes each swing faster (T ∝ E^{−1/4})!

**🔵 Standard Terminology (Exam-Grade):** By dimensional scaling for a homogeneous potential U(x) = c|x|^n, turning point x_m ∝ E^{1/n} and characteristic speed v ∝ E^{1/2}. Thus period T ∼ x_m/v ∝ E^{(1/n) − (1/2)}; for n = 4, T ∝ E^{−1/4}.

**Step-by-Step Reasoning:**
1. Here V(x) = ¼kx⁴, so exponent α = 4.
2. Turning point (ẋ = 0): ¼k x_m⁴ = E ⇒ x_m ∝ E^{1/4}.
3. Typical speed (V = 0): ½m v² = E ⇒ v ∝ E^{1/2}.
4. Period scaling: T = 4 ∫₀^{x_m} dx/ẋ ∝ x_m / v ∝ E^{1/4} / E^{1/2} = E^{−1/4}.
5. Match with T ∝ E^{−1/n} ⇒ n = 4.

**⚠️ Exam Trap:** Writing T ∝ E^{+1/4}! Steeper potential walls push the particle back FASTER at high energy, so T shrinks with E (negative exponent!).

**⚡ AIR-1 Shortcut:** Golden scaling law: V ∝ x^α ⇒ T ∝ E^{(1/α) − (1/2)}. Plug α = 4 ⇒ −1/4 ⇒ n = 4!

</details>

---

### PH-MECH-014 — Central Force & Conservation Laws (Official PYQ 2026 Q12)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★★`

A particle of mass m moves in the potential V(x,y,z) = −ky / (x² + y² + z²) (k = const). Which statement is correct?

- (A) The force corresponding to the potential is central
- (B) Angular momentum of the system is not conserved
- (C) Linear momentum along the y-direction is conserved
- (D) Energy of the system is not conserved

![eff_potential](../assets/svg/eff_potential.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** The formula has 'y' sitting alone on top, so pulling left vs right or up vs down doesn't feel the same — it's NOT symmetric around the center! Still, because it doesn't change with time, total energy stays safe.

**🔵 Standard Terminology (Exam-Grade):** A central potential depends solely on radial distance r. Since V(x,y,z) = −ky/r² = −k sin θ / r depends on polar/azimuthal orientation (y), torque τ = −r × ∇V ≠ 0 and L is not conserved; however ∂V/∂t = 0 guarantees conservation of total mechanical energy E.

**Step-by-Step Reasoning:**
1. Check symmetry: V = −k y / r² = −k sin θ / r (in spherical coords, depends on θ/y as well as r) ⇒ NOT central ⇒ (A) FALSE.
2. Because V breaks rotational invariance, τ = −r × ∇V ≠ 0 ⇒ angular momentum L is NOT conserved ⇒ (B) TRUE.
3. Check ∂V/∂y ≠ 0 ⇒ F_y ≠ 0 ⇒ p_y is NOT conserved ⇒ (C) FALSE.
4. Check ∂V/∂t = 0 (time-independent potential) ⇒ total energy E IS conserved ⇒ (D) FALSE.

**Why Wrong Options Fail:**
- **(A)** Contains y explicitly — NOT purely a function of r.
- **(C)** Potential depends on y so F_y = −∂V/∂y ≠ 0.
- **(D)** Time-independent potential always conserves mechanical energy E.

**⚠️ Exam Trap:** Seeing x²+y²+z² in the denominator and jumping to 'central force'! Always check the numerator too.

**⚡ AIR-1 Shortcut:** Noether in 3 seconds: V has no t ⇒ E conserved; V has y ⇒ L & p_y NOT conserved!

</details>

---

### PH-MECH-015 — Work-Energy & Average Power (Official PYQ 2026 Q30)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

The speed of an object of mass m = 20 kg increases from 2 m/s to 6 m/s in t = 10 s. The average power required (in Watts) is:

- (A) 64
- (B) 54
- (C) 32
- (D) 72

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 In Simple Terms (Plain Intuition):** Average power simply asks: 'How much kinetic energy did the object gain, divided by how many seconds it took?' Compute final KE minus initial KE, then divide by 10 seconds!

**🔵 Standard Terminology (Exam-Grade):** By the work–energy theorem, net work done equals W = ΔK = ½m(v_f² − v_i²). Average power delivered over time interval Δt is P_avg = W / Δt = ½(20)(6² − 2²)/10 = 32 W.

**Step-by-Step Reasoning:**
1. Change in kinetic energy: ΔK = ½(20)(6² − 2²) = 10(36 − 4) = 10 × 32 = 320 J.
2. Average power: P_avg = ΔK / t = 320 / 10 = 32 W.

**Why Wrong Options Fail:**
- **(A)** Forgot the ½ in ½mv²!
- **(B)** Arithmetic error.
- **(D)** Used v² = 36 without subtracting u² = 4.

**⚠️ Exam Trap:** Forgetting to subtract initial KE (½mu² = 40 J) gives 36 W instead of 32 W!

**⚡ AIR-1 Shortcut:** P = m(v²−u²)/(2t) = 20×32/20 = 32 W!

</details>

---

### PH-MECH-016 — Rotating Three-Body Gravity (Official PYQ 2025 Q16)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

Three equal masses M sit at the vertices of an equilateral triangle of side d, interacting only by gravity. The triangle rotates rigidly about its center of mass at angular speed ω so side d stays constant. Then ω equals:

- (A) √(2GM/d³)
- (B) √(3GM/d³)
- (C) √(GM/3d³)
- (D) √(GM/d³)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** Every star feels the exact same tug from the other two stars, pulling straight toward the triangle's center! Set that total inward gravity pull equal to the circular spinning force (Mω²R) to find the spin speed ω.

**🔵 Standard Terminology (Exam-Grade):** By C₃ symmetry, each vertex mass orbits the centroid at radius R = d/√3. The net gravitational force toward the centroid is F_net = 2(GM²/d²) cos 30° = √3 GM²/d² = Mω²R, yielding ω = √(3GM/d³).

**Step-by-Step Reasoning:**
1. Gravitational force from one neighbor: F₁ = GM²/d².
2. Angle between the two neighbor forces is 60°, so resultant inward force: F_net = 2 F₁ cos 30° = 2(GM²/d²)(√3/2) = √3 GM²/d².
3. Distance from vertex to triangle centroid: r = d / √3.
4. Equate F_net = M ω² r: √3 GM²/d² = M ω² (d/√3) ⇒ ω² = 3GM/d³ ⇒ ω = √(3GM/d³).

**Why Wrong Options Fail:**
- **(A)** Wrong geometric factor.
- **(C)** Divided by √3 instead of multiplying!
- **(D)** Dropped √3 × √3 = 3!

**⚠️ Exam Trap:** Confusing orbit radius r = d/√3 with side length d!

**⚡ AIR-1 Shortcut:** 2cos30° = √3 and centroid r = d/√3 combine to √3/(1/√3) = 3 ⇒ ω = √(3GM/d³)!

</details>

---

### PH-MECH-017 — Center of Mass (Wall Release) (Official PYQ 2025 Q17)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

Masses M₁ and M₂ are joined by a massless spring (k) on a frictionless floor, with M₁ touching a rigid wall. M₂ is pushed toward M₁ by distance x and released. After M₁ leaves the wall, the speed of the center of mass of the (M₁ + M₂) system is:

- (A) √(k/M₂) x
- (B) √(k/(M₁+M₂)) x
- (C) [√(kM₂)/(M₁+M₂)] x
- (D) [√(kM₁)/(M₁+M₂)] x

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 In Simple Terms (Plain Intuition):** The moment M₁ leaves the wall, nobody outside is pushing the pair horizontally anymore — so the center of mass starts drifting forward smoothly at a steady speed equal to (total momentum ÷ total mass)!

**🔵 Standard Terminology (Exam-Grade):** After M₁ loses contact with the rigid wall, zero net external horizontal force acts on the two-mass system. By conservation of linear momentum, the center-of-mass velocity stays constant at v_cm = (M₂ v₀) / (M₁ + M₂).

**Step-by-Step Reasoning:**
1. At detachment (spring unstretched): all initial spring PE (½kx²) is in M₂'s KE: ½M₂v₂² = ½kx² ⇒ v₂ = √(k/M₂) x.
2. At that instant M₁ is still at rest: v₁ = 0.
3. CM velocity right after detachment (now zero external horizontal force, so v_cm stays constant forever!): v_cm = (M₁·0 + M₂v₂)/(M₁+M₂).
4. Simplify: v_cm = [M₂ √(k/M₂) x] / (M₁ + M₂) = [√(kM₂) / (M₁ + M₂)] x.

**Why Wrong Options Fail:**
- **(A)** That's v₂ alone, not v_cm.
- **(B)** Erroneously equates ½(M₁+M₂)v_cm² = ½kx² (ignores internal oscillation energy!).
- **(D)** Swaps M₁ and M₂!

**⚠️ Exam Trap:** Check limit M₁ → ∞ (heavy wall): v_cm → 0! Only (C) goes to 0 as M₁ → ∞!

**⚡ AIR-1 Shortcut:** Plug M₁ ≫ M₂: v_cm ≈ (M₂/M₁)√(k/M₂)x → 0. Only (C) vanishes correctly!

</details>

---

### PH-MECH-018 — Rigid Body MOI Scaling (Official PYQ 2025 Q41)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★`

Two solid cylinders of identical density have the same moment of inertia about their central axes. Cylinder 2 has length L₂ = 16 L₁. If radius R₁ = 4 cm, then radius R₂ = ____ cm. (Integer)

![moi_shapes](../assets/svg/moi_shapes.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `2`

**🟢 In Simple Terms (Plain Intuition):** Two solid cylinders made of the same stuff have the same spin resistance (I ∝ length × radius⁴!). If one gets much shorter, it doesn't have to get nearly as wide to keep the same fourth-power radius kick.

**🔵 Standard Terminology (Exam-Grade):** For a uniform solid cylinder of density ρ, length L, and radius R, mass M = ρπR²L and axial moment of inertia I = ½MR² = ½ρπLR⁴. Equating I₁ = I₂ gives (R₂/R₁)⁴ = L₁/L₂, so R₂/R₁ = (L₁/L₂)^{1/4}.

**Step-by-Step Reasoning:**
1. Solid cylinder: M = ρπR²L ⇒ I = ½MR² = ½ρπ L R⁴.
2. Equal density & equal I: L₁ R₁⁴ = L₂ R₂⁴ ⇒ (R₂/R₁)⁴ = L₁/L₂ = 1/16.
3. Take fourth root: R₂/R₁ = 1/2 ⇒ R₂ = 4 / 2 = 2 cm.

**⚠️ Exam Trap:** Forgetting that M itself depends on R² (writing I ∝ L R² gives R₂ = 1 cm, WRONG!).

**⚡ AIR-1 Shortcut:** Constant-density cylinder: I ∝ L R⁴ ⇒ R₂ = 4 / 16^{1/4} = 4/2 = 2 cm!

</details>

---

### PH-MECH-019 — Elastic Collision in 2D (Official PYQ 2023 Q36)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

Particle 1 (mass m, speed v) collides elastically with identical stationary particle 2 (mass m), deflecting by θ = 30° from its initial line. Which statement(s) is/are true after collision?

- (A) Speed of particle 1 is (√3/2)v
- (B) Kinetic energy of particle 2 is 25% of total energy
- (C) Angle between the two outgoing velocities is 90°
- (D) Kinetic energy of the center of mass decreases

![collision_2d](../assets/svg/collision_2d.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,B,C`

**🟢 In Simple Terms (Plain Intuition):** Whenever a moving billiard ball smacks a resting twin cleanly off-center (no energy lost), the two balls always split apart at a neat 90° right angle! Knowing one ball went at 30° instantly locks the other at 60°.

**🔵 Standard Terminology (Exam-Grade):** For a 2D elastic collision between equal masses with one initially at rest, vector momentum p₀ = p₁ + p₂ combined with kinetic energy p₀² = p₁² + p₂² forces p₁ · p₂ = 0, hence θ₁ + θ₂ = 90° (π/2 rad) and v₁ = v cos θ₁, v₂ = v sin θ₁.

**Step-by-Step Reasoning:**
1. Momentum: v = v₁' + v₂'; Energy: v² = v₁'² + v₂'² ⇒ v₁'·v₂' = 0 ⇒ angle = 90° ⇒ (C) TRUE.
2. Right triangle with angle 30°: v₁' = v cos 30° = (√3/2)v ⇒ (A) TRUE.
3. v₂' = v sin 30° = v/2 ⇒ K₂/K_tot = (v/2)² / v² = 1/4 = 25% ⇒ (B) TRUE.
4. No external force ⇒ v_cm = v/2 is strictly conserved ⇒ K_cm stays constant ⇒ (D) FALSE.

**Why Wrong Options Fail:**
- **(D)** Center-of-mass KE can NEVER change without an external force!

**⚠️ Exam Trap:** Trying to solve 3 simultaneous equations when the vector right-triangle gives every number in 5 seconds!

**⚡ AIR-1 Shortcut:** Equal-mass elastic billiards: v₁' = v cos θ, v₂' = v sin θ, angle = 90°!

</details>

---

### PH-MECH-020 — General Central Force (MSQ) (Official PYQ 2023 Q40)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

For a particle moving in ANY general central force field F(r) = f(r)r̂, which statement(s) is/are always true?

- (A) Angular momentum L is a constant of motion
- (B) Kepler's second law (equal areas in equal times) is valid
- (C) The motion is confined to a single plane
- (D) Kepler's third law (T² ∝ a³) is valid

![eff_potential](../assets/svg/eff_potential.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,B,C`

**🟢 In Simple Terms (Plain Intuition):** A central force ONLY pulls straight in or pushes straight out along the rope connecting you to the center — so it can never twist you! That keeps your spin (angular momentum) locked, traps your motion in one flat sheet, and keeps energy constant.

**🔵 Standard Terminology (Exam-Grade):** For any central force F(r) = f(r)r̂: (i) torque τ = r × F = 0 ⇒ L is strictly conserved; (ii) r · L = 0 ⇒ trajectory is confined to a fixed plane; (iii) ∇ × F = 0 ⇒ force is conservative, conserving total mechanical energy E.

**Step-by-Step Reasoning:**
1. τ = r × F = 0 ⇒ dL/dt = 0 ⇒ L is constant ⇒ (A) TRUE.
2. Since r · L = r · (r × p) = 0, r stays perpendicular to fixed vector L ⇒ confined to a plane ⇒ (C) TRUE.
3. Areal velocity dA/dt = L/(2m) = const ⇒ Kepler II holds ⇒ (B) TRUE.
4. Kepler III (T² ∝ a³) fails for non-1/r² forces (e.g., for Hooke's law F = −kr, T is independent of a!) ⇒ (D) FALSE.

**Why Wrong Options Fail:**
- **(D)** Only true for inverse-square F ∝ 1/r²!

**⚠️ Exam Trap:** Picking (D) out of habit! Always counter-test with a 2D spring F = −kr.

**⚡ AIR-1 Shortcut:** Kepler I & III = 1/r² ONLY. Kepler II & Planar & L = const = ANY central force!

</details>

---

### PH-MECH-021 — Polar Coordinates & Unit Vectors (Official PYQ 2023 Q46)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★`

A particle moves in polar coordinates. At angle θ = 215°, what is the magnitude of the sum of the x-components of the unit vectors r̂ and θ̂, i.e., |r̂_x + θ̂_x|? (Round to 2 decimal places)

![polar](../assets/svg/polar.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.25`

**🟢 In Simple Terms (Plain Intuition):** Just read the sideways (x) part of both unit arrows: the outward arrow has cos θ sideways, and the sideways-turn arrow has −sin θ sideways. Plug in 215° and add them up!

**🔵 Standard Terminology (Exam-Grade):** In plane polar coordinates, r̂ = cos θ î + sin θ ĵ and θ̂ = −sin θ î + cos θ ĵ. The sum of their x-components is |cos θ − sin θ| = √2 |cos(θ + 45°)|; at θ = 215°, |cos 260°| × √2 ≈ 0.25.

**Step-by-Step Reasoning:**
1. r̂_x = cos 215° = −0.81915.
2. θ̂_x = −sin 215° = −(−0.57358) = +0.57358.
3. Sum: r̂_x + θ̂_x = −0.81915 + 0.57358 = −0.24557.
4. Magnitude: |−0.2456| = 0.25. (Notice angular speed ω = 2 rad/s in the original statement is pure distractor — unit vectors depend only on instantaneous θ!)

**⚠️ Exam Trap:** Watch sign of θ̂_x = −sin θ! At 215° (3rd quadrant), sin 215° is negative so −sin 215° is POSITIVE! (Note: Fiziks key also printed a distractor — verify with exact trig: cos 215° − sin 215° = −0.2456!)

**⚡ AIR-1 Shortcut:** r̂_x = cos θ, θ̂_x = −sin θ ⇒ sum = cos θ − sin θ = √2 cos(θ + 45°) = √2 cos 260° = −0.246!

</details>

---

### PH-MECH-022 — Polar Coordinates (MSQ) (Official PYQ 2022 Q36)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MSQ` · `2M` · Relevance `★★★★★`

Let r̂ and θ̂ be plane polar unit vectors. Which of the following identities is/are correct?

- (A) dr̂/dθ = θ̂
- (B) dr̂/dr = −θ̂
- (C) dθ̂/dθ = −r̂
- (D) dθ̂/dr = r̂

![polar](../assets/svg/polar.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A,C`

**🟢 In Simple Terms (Plain Intuition):** Stepping straight outward along a ruler doesn't turn the arrows at all (r-derivatives = 0). Turning around the circle rotates the outward arrow into the sideways arrow, and the sideways arrow backward into −outward!

**🔵 Standard Terminology (Exam-Grade):** Differentiating r̂ = cos θ î + sin θ ĵ and θ̂ = −sin θ î + cos θ ĵ gives ∂r̂/∂θ = θ̂, ∂θ̂/∂θ = −r̂, and ∂r̂/∂r = ∂θ̂/∂r = 0 (since unit vectors depend solely on azimuthal angle θ).

**Step-by-Step Reasoning:**
1. r̂ = cos θ î + sin θ ĵ ⇒ dr̂/dθ = −sin θ î + cos θ ĵ = θ̂ ⇒ (A) TRUE.
2. r̂ does not depend on r ⇒ dr̂/dr = 0 ⇒ (B) FALSE.
3. θ̂ = −sin θ î + cos θ ĵ ⇒ dθ̂/dθ = −cos θ î − sin θ ĵ = −r̂ ⇒ (C) TRUE.
4. θ̂ does not depend on r ⇒ dθ̂/dr = 0 ⇒ (D) FALSE.

**Why Wrong Options Fail:**
- **(B)** Zero (no r-dependence).
- **(D)** Zero (no r-dependence).

**⚠️ Exam Trap:** Unit vector directions depend ONLY on angle θ, never on radius r!

**⚡ AIR-1 Shortcut:** dr̂/dθ = +θ̂, dθ̂/dθ = −r̂; all ∂/∂r = 0!

</details>

---

### PH-MECH-023 — Non-Uniform Square Lamina MOI (Official PYQ 2022 Q26)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

A square sheet of side a and total mass M lies from x = 0 to x = a (and y = −a/2 to +a/2) with surface density σ(x) = σ₀(1 − x/a). Its moment of inertia about the y-axis (x = 0) is:

- (A) Ma²/2
- (B) Ma²/4
- (C) Ma²/6
- (D) Ma²/12

![moi_shapes](../assets/svg/moi_shapes.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `C`

**🟢 In Simple Terms (Plain Intuition):** Think of slicing the square sheet into thin vertical strips parallel to the y-axis. Each strip sits at the exact same distance x from the hinge, so just weigh each strip and multiply by x²!

**🔵 Standard Terminology (Exam-Grade):** For a planar lamina of surface density σ(x), the moment of inertia about the y-axis is I_y = ∬ x² σ(x) dx dy, normalized by total mass M = ∬ σ(x) dx dy.

**Step-by-Step Reasoning:**
1. Total mass: M = ∫₀ᵃ σ₀(1 − x/a) a dx = σ₀ a (a − a/2) = ½ σ₀ a² ⇒ σ₀ a² = 2M.
2. MOI about y-axis (distance x): I_y = ∫₀ᵃ x² σ₀(1 − x/a) a dx = σ₀ a [a³/3 − a³/4] = (1/12) σ₀ a⁴.
3. Substitute σ₀ a² = 2M: I_y = (1/12)(2M) a² = Ma²/6.

**Why Wrong Options Fail:**
- **(A)** Too large (uniform sheet about edge is Ma²/3!).
- **(B)** Wrong integral.
- **(D)** Forgets factor of 2 from σ₀a² = 2M!

**⚠️ Exam Trap:** Because density drops linearly to 0 at x = a, mass hugs the y-axis — so I_y MUST be LESS than uniform edge MOI Ma²/3!

**⚡ AIR-1 Shortcut:** Compare to uniform Ma²/3: linearly tapering mass toward pivot cuts MOI exactly in half → Ma²/6!

</details>

---

### PH-MECH-024 — Elliptical Orbit Angular Momentum (Official PYQ 2022 Q18)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `MCQ` · `2M` · Relevance `★★★★★`

A planet (mass m ≪ M_Sun) orbits the Sun in an ellipse with maximum distance R and minimum distance r. Its angular momentum L about the Sun is:

- (A) m√[2GMRr/(R+r)]
- (B) m√[GMRr/(R+r)²]
- (C) m√[GMRr/(R+r)]
- (D) m√[2GMRr/(R+r)²]

![kepler_ellipse](../assets/svg/kepler_ellipse.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `A`

**🟢 In Simple Terms (Plain Intuition):** If you know both the closest distance r and farthest distance R of a planet, energy and spin lock together cleanly! Combining both conservation laws gives one neat shortcut formula for angular momentum L.

**🔵 Standard Terminology (Exam-Grade):** Equating total energy E = L²/(2mr²) − GMm/r = L²/(2mR²) − GMm/R and solving directly for L² cancels the semi-major axis to yield L = m√[2GMrR / (r + R)].

**Step-by-Step Reasoning:**
1. Equate total energy at r and R: L²/(2mr²) − GMm/r = L²/(2mR²) − GMm/R.
2. Collect terms: (L²/2m)(1/r² − 1/R²) = GMm(1/r − 1/R).
3. Factor difference of squares: (1/r − 1/R)(1/r + 1/R) cancels (1/r − 1/R)!
4. (L²/2m)[(R+r)/(Rr)] = GMm ⇒ L² = 2GMm² Rr / (R + r) ⇒ L = m√[2GMRr/(R+r)].

**Why Wrong Options Fail:**
- **(B)** Dimensionally wrong (missing L inside sqrt).
- **(C)** Missing factor of 2! Check circular orbit r = R: L must equal m√(GMR), NOT m√(GMR/2)!
- **(D)** Dimensionally wrong.

**⚠️ Exam Trap:** Circular-orbit sanity check r = R: (A) gives m√[2GMR²/(2R)] = m√(GMR) ✓! Kills (B), (C), (D) instantly!

**⚡ AIR-1 Shortcut:** Plug r = R (circle): L = m v_c R = m√(GMR) → ONLY (A) survives!

</details>

---

### PH-MECH-025 — Constant Power Acceleration (Official PYQ 2020 Q52)
**Tags:** Tier `T1` · Difficulty `Medium` · Type `NAT` · `2M` · Relevance `★★★★`

A vehicle of mass m = 600 kg starts from rest with constant engine power P and covers x = 600 m in t = 60 s (no losses). The power P (in kW) is ____. (Round to 2 decimal places)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `1.125`

**🟢 In Simple Terms (Plain Intuition):** Constant engine power means energy grows steadily like a ticking meter (KE = Pt). So speed grows as √t — NOT linearly! Integrating √t gives the exact distance formula so you can solve straight for P.

**🔵 Standard Terminology (Exam-Grade):** With constant power P from rest, ½mv² = Pt ⇒ v(t) = √(2Pt/m). Integrating dx/dt gives x(t) = (2/3)√(2P/m) t^{3/2}, which rearranges to P = 9mx² / (8t³).

**Step-by-Step Reasoning:**
1. Energy: ½mv² = Pt ⇒ v = √(2P/m) t^{1/2}.
2. Integrate for position: x = √(2P/m) · (2/3) t^{3/2}.
3. Square both sides: x² = (8P / 9m) t³ ⇒ P = 9 m x² / (8 t³).
4. Plug m = 600, x = 600, t = 60: P = 9 × 600 × 360000 / (8 × 216000) = 9 × 600 × (5/3) / 8 = 9000 / 8 = 1125 W = 1.125 kW.

**⚠️ Exam Trap:** Using x = ½at² and P = Fv fails because acceleration is NOT constant!

**⚡ AIR-1 Shortcut:** Memorize: constant power from rest ⇒ P = 9mx² / (8t³)!

</details>

---

### PH-MECH-026 — Non-Uniform Disc MOI (Official PYQ 2021 Q29)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `MCQ` · `2M` · Relevance `★★★★`

A thin circular disc (radius R) in the xy-plane has surface mass density σ(r) = σ₀(1 − r²/R²). Its moment of inertia about the z-axis through the center is:

- (A) σ₀R⁴/4
- (B) πσ₀R⁴/6
- (C) σ₀R⁴
- (D) 2πσ₀R⁴

![moi_shapes](../assets/svg/moi_shapes.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `B`

**🟢 In Simple Terms (Plain Intuition):** This disc is thick in the middle and thins to zero at the rim — so more of its mass hugs the center than a normal disc! That means its spin resistance (I/MR²) MUST be smaller than a uniform disc's 0.5.

**🔵 Standard Terminology (Exam-Grade):** Integrating radially over concentric rings of area 2πr dr with σ(r) = σ₀(1 − r²/R²): M = ∫₀^R σ₀(1 − r²/R²) 2πr dr = ½πσ₀R² and I = ∫₀^R r² σ(r) 2πr dr = (1/6)πσ₀R⁴ ⇒ I = (1/3)MR².

**Step-by-Step Reasoning:**
1. Set up ring integral: I_z = ∫₀ᴿ r² · σ₀(1 − r²/R²) · 2πr dr = 2πσ₀ ∫₀ᴿ (r³ − r⁵/R²) dr.
2. Evaluate: 2πσ₀ [R⁴/4 − R⁴/6] = 2πσ₀ [R⁴/12] = πσ₀R⁴ / 6.

**Why Wrong Options Fail:**
- **(A)** Missing π.
- **(C)** Missing π and factor 1/6.
- **(D)** Wrong coefficient.

**⚠️ Exam Trap:** Notice answers are in terms of σ₀ (NOT total mass M) — no need to compute M!

**⚡ AIR-1 Shortcut:** 2π(1/4 − 1/6) = 2π(1/12) = π/6 ⇒ πσ₀R⁴/6!

</details>

---

### PH-MECH-027 — Elliptical Orbit Eccentricity (Official PYQ 2022 Q44)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `1M` · Relevance `★★★★`

A satellite orbits Earth (R_E = 6500 km) with perigee altitude 2500 km and apogee altitude 4500 km. The eccentricity e of the orbit is ____. (Round to 1 decimal place)

![kepler_ellipse](../assets/svg/kepler_ellipse.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `0.1`

**🟢 In Simple Terms (Plain Intuition):** Don't forget to add Earth's radius to both altitudes! Once you have true distances from Earth's center (r_p and r_a), eccentricity is simply (difference) ÷ (sum).

**🔵 Standard Terminology (Exam-Grade):** Measuring from Earth's center gives r_p = R_E + h_p = 9000 km and r_a = R_E + h_a = 11000 km. Orbital eccentricity is e = (r_a − r_p)/(r_a + r_p) = 2000/20000 = 0.10.

**Step-by-Step Reasoning:**
1. Perigee radius: r_p = 6500 + 2500 = 9000 km.
2. Apogee radius: r_a = 6500 + 4500 = 11000 km.
3. Eccentricity: e = (r_a − r_p)/(r_a + r_p) = (11000 − 9000)/(11000 + 9000) = 2000/20000 = 0.1.

**⚠️ Exam Trap:** Using altitudes directly (4500−2500)/(4500+2500) = 0.286 forgets Earth's radius 6500 km!

**⚡ AIR-1 Shortcut:** e = (h_a − h_p) / (2R_E + h_a + h_p) = 2000 / 20000 = 0.1!

</details>

---

### PH-MECH-028 — Torque & Angular Momentum Angle (Official PYQ 2020 Q53)
**Tags:** Tier `T1` · Difficulty `Easy` · Type `NAT` · `2M` · Relevance `★★★★`

A particle's angular momentum varies as L(t) = (4 x̂ + a t² ŷ) kg·m²/s, where a = 1 kg·m²/s³. The angle between L and torque τ = dL/dt becomes 45° at time t = ____ s.

![polar](../assets/svg/polar.svg)

<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>

**Verified Answer:** `2`

**🟢 In Simple Terms (Plain Intuition):** Torque is just how fast the spin arrow L is changing with time (dL/dt). Take the derivative of L to get torque, then set the angle between L and torque to 45° (equal x and y components) to grab t!

**🔵 Standard Terminology (Exam-Grade):** Torque equals τ = dL/dt = 2at ŷ. The angle α between L = 4x̂ + at²ŷ and τ (purely along +ŷ) satisfies tan α = L_x / L_y = 4/(at²); setting α = 45° gives at² = 4 ⇒ t = 2 s.

**Step-by-Step Reasoning:**
1. Compute torque: τ = dL/dt = 2a t ŷ = 2t ŷ (points strictly along +ŷ!).
2. Angle between L = 4x̂ + t²ŷ and +ŷ is 45° when |L_x| = |L_y|.
3. Set t² = 4 ⇒ t = 2 s (positive time).

**⚠️ Exam Trap:** Using dot product L·τ = |L||τ| cos 45° works too, just takes longer — notice τ is purely along ŷ!

**⚡ AIR-1 Shortcut:** τ ∥ ŷ ⇒ 45° means L_y = L_x ⇒ t² = 4 ⇒ t = 2 s!

</details>

---
