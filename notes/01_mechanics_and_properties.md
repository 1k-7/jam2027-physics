# Priority #1: Mechanics & General Properties of Matter

> **Weightage:** 16.1% (87 Q across 2018–2026, ~9.7 Q/paper) &nbsp;|&nbsp; **Difficulty:** Medium &nbsp;|&nbsp; **Trend:** Growing &nbsp;|&nbsp; **Best Textbook:** Kleppner & Kolenkow; D.S. Mathur

**Official Syllabus (Section 2):** Newton's laws of motion and applications; Velocity and acceleration in Cartesian, polar and cylindrical coordinate systems; Uniformly rotating frame, centrifugal and Coriolis forces; Motion under a central force, Kepler's laws, Gravitational Law and field; Conservative and non-conservative forces; System of particles, Center of mass, conservation of linear momentum, angular momentum, energy; Variable mass systems; Elastic and inelastic collisions; Rigid body motion, fixed axis rotations, rotation and translation, moments and products of inertia, parallel & perpendicular axes theorems, principal moments & axes; Kinematics of moving fluids, equation of continuity, Euler's equation, Bernoulli's theorem.

Highest volume unit in JAM Physics (16.1%, ~9.7 Q/paper). Master coordinate kinematics, central forces, variable mass, collisions, rigid-body moments of inertia, and fluid mechanics.

![polar](../assets/svg/polar.svg)

## 1. Coordinate Systems & Rotating Frames

- **🟢 Ultra-Simple Intuition:** When a particle moves along a curved path, the ruler arrows (r̂, θ̂) spin with it! Because the arrows themselves turn, you get extra acceleration pieces: one pulls inward (centripetal, −rθ̇²) and one sideways (Coriolis, 2ṙθ̇) — just like trying to walk straight on a spinning merry-go-round.
- **🔵 Standard Exam Explanation:** In plane polar coordinates (r, θ), dr̂/dθ = θ̂ and dθ̂/dθ = −r̂. Therefore r = r r̂, v = ṙ r̂ + rθ̇ θ̂, and a = (r̈ − rθ̇²) r̂ + (rθ̈ + 2ṙθ̇) θ̂. In cylindrical coordinates (ρ, φ, z), add z̈ ẑ. In a frame rotating at constant Ω, a_inertial = a_rot + 2Ω × v_rot + Ω × (Ω × r), giving fictitious forces F_cor = −2m(Ω × v_rot) and F_cent = −mΩ × (Ω × r).
- **⚠️ JAM Trap / Edge Case:** Coriolis force acts only when the particle moves relative to the rotating frame (v_rot ≠ 0). In JAM 2026 Q33, mr̈ and mrθ̈ are kinematic terms, while centrifugal & Coriolis terms are fictitious!

## 2. Central Forces, Effective Potential & Kepler's Laws

- **🟢 Ultra-Simple Intuition:** A central force always pulls straight toward (or pushes away from) one fixed point — like gravity from the Sun. Because it never pushes sideways, it cannot twist the orbit: the angular momentum stays locked forever, forcing the planet to stay flat in one plane and sweep equal pie slices in equal times.
- **🔵 Standard Exam Explanation:** For F(r) = f(r) r̂, torque τ = r × F = 0 ⇒ L = mr²θ̇ = const (vector!). Hence motion is planar and dA/dt = L/(2m) = const (Kepler II). Radial motion reduces to 1D in U_eff(r) = U(r) + L²/(2mr²). Circular orbit radius r₀ satisfies U_eff'(r₀) = 0; stable iff U_eff''(r₀) > 0. For U = −GMm/r: ellipse has semi-major axis a = (r_min + r_max)/2, eccentricity e = (r_max − r_min)/(r_max + r_min), L = m√(2GMr_min r_max/(r_min + r_max)), E = −GMm/(2a), T² = (4π²/GM)a³ (Kepler III holds ONLY for 1/r² force!).
- **⚠️ JAM Trap / Edge Case:** Kepler's 1st & 3rd laws require inverse-square force (1/r²). Kepler's 2nd law (equal areas) & planar motion hold for ANY central force! Always check this in MSQs (JAM 2023 Q40).

## 3. Variable Mass Systems & Collisions

- **🟢 Ultra-Simple Intuition:** When a rocket burns fuel or you yank a chain off the floor, the force has to do TWO jobs: hold/push the existing mass, AND instantly accelerate the brand-new bits of mass that just joined the ride. In elastic collisions of equal masses in 2D, the two balls always split at a crisp 90° angle (just like billiards!).
- **🔵 Standard Exam Explanation:** Rocket/chain thrust equation: F_ext = m(dv/dt) − v_rel(dm/dt). Lifting a chain of linear density ρ vertically at constant speed v: at height H, weight = ρgH and momentum rate = ρv², so F = ρ(gH + v²). For elastic collision of m₁ = m₂ with m₂ initially at rest (non-head-on): p₁ = p₁' + p₂' and p₁² = p₁'² + p₂'² ⇒ p₁' · p₂' = 0 (angle = 90° always!). Coefficient of restitution e = (v₂ − v₁)/(u₁ − u₂); for inelastic collision, ΔK_lost = ½μ(1 − e²)(u₁ − u₂)².
- **⚠️ JAM Trap / Edge Case:** In a completely inelastic collision of two equal masses, the center-of-mass kinetic energy ½Mv_cm² is NEVER lost — only the relative kinetic energy vanishes!

## 4. Rigid Body Motion, Inertia Tensor & Principal Axes

- **🟢 Ultra-Simple Intuition:** Moment of inertia (I) measures how stubbornly an object resists spinning — mass far from the spin axis makes it way harder to turn. Parallel-axis theorem lets you slide an axis away from the center of mass (+Md²); perpendicular-axis theorem only works for flat 2D sheets (I_z = I_x + I_y).
- **🔵 Standard Exam Explanation:** Inertia tensor components: I_ii = ∑m(r² − x_i²), products of inertia I_ij = −∑m x_i x_j (i ≠ j). Parallel-axis theorem: I = I_cm + Md². Perpendicular-axis theorem (planar lamina in xy-plane only): I_z = I_x + I_y. Principal moments λ₁, λ₂, λ₃ are eigenvalues of the symmetric matrix I, with orthogonal principal axes where I_ij = 0 (i ≠ j). Pure rolling on incline of angle α: a = g sin α / (1 + I_cm/(MR²)).
- **⚠️ JAM Trap / Edge Case:** For non-uniform rods/discs (e.g., λ(x) = 3Mx²/L³, σ(r) = σ₀(1−r²/R²)), NEVER use uniform formulas — always integrate ∫r² dm and first verify the mass M = ∫dm!

## 5. Fluid Mechanics: Continuity, Euler & Bernoulli

- **🟢 Ultra-Simple Intuition:** Squeeze a garden hose and the water speeds up (continuity) while its sideways pressure drops (Bernoulli). Water shooting out of a hole at depth h hits the same speed as if you dropped a marble from height h (Torricelli: √2gh).
- **🔵 Standard Exam Explanation:** For steady, incompressible, non-viscous, irrotational flow: (1) Continuity: A₁v₁ = A₂v₂. (2) Bernoulli: P + ½ρv² + ρgh = const along a streamline. (3) Torricelli efflux from depth (h − h₁): v = √(2g(h − h₁)), range on ground D = 2√(h₁(h − h₁)), max range D_max = h at h₁ = h/2. Force/pressure of a jet stopping on a flat plate: F = ρAv², pressure P = ρv² (note: NOT ½ρv² — momentum hits at rate ρAv·v!).
- **⚠️ JAM Trap / Edge Case:** When a fluid jet strikes a flat plate and spreads sideways (JAM 2023 Q25), pressure = ρv_impact² (using speed AFTER falling height Δy: v² = v₀² + 2gΔy), NOT Bernoulli's ½ρv²!

## 6. Conservation Laws, Work–Energy & Constant-Power Motion

- **🟢 Ultra-Simple Intuition:** If a force only depends on position (like gravity or a spring), it stores energy like a bank account — no path ever cheats you! If an engine delivers CONSTANT power P from rest, speed grows as √t and distance grows as t^{3/2}!
- **🔵 Standard Exam Explanation:** Conservative force: ∇ × F = 0 ⇔ F = −∇U ⇔ ∮ F·dr = 0. Power P = F·v = dK/dt. Constant power from rest: ½mv² = Pt ⇒ v = √(2Pt/m) ⇒ x(t) = (2/3)√(2P/m) t^{3/2} ⇒ P = (9 m x²) / (8 t³)! (Directly solves JAM 2020 Q52!).
- **⚠️ JAM Trap / Edge Case:** Never use v = u + at for a constant-power car! Acceleration a = P/(mv) decreases as speed rises — always integrate ½mv² = Pt!

## 7. Small Oscillations Around Any Potential Minimum & Anharmonic Scaling

- **🟢 Ultra-Simple Intuition:** Zoom in close enough to the bottom of ANY smooth valley U(x) and it looks like a parabola (SHM!) with spring constant k = U''(x₀). For a steeper anharmonic bowl U(x) ∝ x^{2n}, higher energy means a FASTER swing!
- **🔵 Standard Exam Explanation:** Equilibrium: U'(x₀) = 0, stable iff U''(x₀) > 0; small-oscillation frequency ω = √[U''(x₀)/m]. Scaling law for U(x) = c|x|^α: amplitude x_m ∝ E^{1/α}, speed v ∝ E^{1/2}, period T ∝ x_m / v ∝ E^{(1/α) − (1/2)}! Check α = 2 (SHM): T ∝ E⁰ (independent of E!). Check α = 4 (quartic, JAM 2026 Q51!): T ∝ E^{1/4 − 1/2} = E^{−1/4}!
- **⚠️ JAM Trap / Edge Case:** In JAM 2026 Q51 (E = ½mẋ² + ¼kx⁴), dimensional scaling instantly gives T ∝ E^{−1/4} (n = 4) without evaluating a single elliptic integral!

### Quick-Recall Moments of Inertia (about CM, mass M)

| Body | Axis | I_cm | Roll Factor I/(MR²) |
|---|---|---|---|
| Thin Rod (L) | Perp. center / end | ML²/12  |  ML²/3 | — |
| Ring / Hollow Cylinder (R) | Symmetry axis | MR² | 1 |
| Disc / Solid Cylinder (R) | Symmetry axis | MR²/2 | 1/2 |
| Hollow Sphere (R) | Diameter | 2MR²/3 | 2/3 |
| Solid Sphere (R) | Diameter | 2MR²/5 | 2/5 |
| Square Lamina (a) | Perp. center / edge | Ma²/6  |  Ma²/3 (about y-axis at side) | — |

### Velocity & Acceleration Across Coordinate Systems

| System | Position r | Velocity v | Radial / Transverse a |
|---|---|---|---|
| Cartesian (x,y,z) | xî + yĵ + zk̂ | ẋî + ẏĵ + żk̂ | ẍî + ÿĵ + z̈k̂ |
| Polar (r,θ) | r r̂ | ṙ r̂ + rθ̇ θ̂ | (r̈ − rθ̇²)r̂ + (rθ̈ + 2ṙθ̇)θ̂ |
| Cylindrical (ρ,φ,z) | ρ ρ̂ + z ẑ | ρ̇ ρ̂ + ρφ̇ φ̂ + ż ẑ | (ρ̈ − ρφ̇²)ρ̂ + (ρφ̈ + 2ρ̇φ̇)φ̂ + z̈ ẑ |

## ⚡ Formula Lock Card

- `a_polar = (r̈ − rθ̇²) r̂ + (rθ̈ + 2ṙθ̇) θ̂`
- `F_cor = −2m(Ω × v_rot),  F_cent = −mΩ × (Ω × r)`
- `U_eff(r) = U(r) + L²/(2mr²),  T² = (4π²/GM) a³`
- `e = (r_max − r_min)/(r_max + r_min),  L = m√(2GM r_min r_max/(r_min + r_max))`
- `P + ½ρv² + ρgh = const  |  v_efflux = √(2gΔh)  |  D_max = H (at h = H/2)`
- `Chain lift at const v: F = ρ(gH + v²)  |  Jet pressure on flat wall: P = ρv²`

---
→ Practice solved questions for this module: [Mechanics Question Bank](../question-bank/01_mechanics_and_properties.md) | [1,250 Verified Drills](../drills-md/01_mechanics_and_properties_drills.md)