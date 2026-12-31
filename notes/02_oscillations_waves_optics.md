# Priority #2: Oscillations, Waves & Optics

> **Weightage:** 15.6% (84 Q across 2018–2026, ~9.3 Q/paper) &nbsp;|&nbsp; **Difficulty:** Easy–Med &nbsp;|&nbsp; **Trend:** Stable &nbsp;|&nbsp; **Best Textbook:** N.K. Bajaj; A.B. Gupta / Brij Lal

**Official Syllabus (Section 3):** Differential equation for simple harmonic oscillator and its general solution; Superposition of two or more SHMs, Lissajous figures; Damped and forced oscillators, resonance; Wave equation, traveling and standing waves in 1D; Energy density and energy transmission in waves; Group velocity and phase velocity; Sound waves in media, Doppler Effect; Fermat's Principle, general theory of image formation, thick lens, thin lens and lens combinations; Interference of light, optical path retardation; Fraunhofer diffraction, Rayleigh criterion and resolving power, diffraction gratings; Polarization (linear, circular, elliptic), double refraction and optical rotation.

2nd largest unit (15.6%, ~9.3 Q/paper) and one of the easiest to score fast! Focus on damped/forced SHM, Lissajous, phase vs group velocity, thin films, Michelson, Fraunhofer, gratings, and polarization/retarders.

![fraunhofer](../assets/svg/fraunhofer.svg)

![lissajous](../assets/svg/lissajous.svg)

![doppler_shift](../assets/svg/doppler_shift.svg)

![thin_lens_4f](../assets/svg/thin_lens_4f.svg)

## 1. SHM, Damped/Forced Oscillators & Lissajous Figures

- **🟢 Ultra-Simple Intuition:** A spring bounces back and forth at natural frequency ω₀. Add air drag (damping b) and it dies down; push it periodically at ω₀ and it hits resonance! Combine two perpendicular swings: equal frequencies make a line/circle/ellipse; a 2:1 frequency ratio draws a figure-8 or parabola.
- **🔵 Standard Exam Explanation:** Damped oscillator: mẍ + bẋ + kx = 0 ⇒ ω₀ = √(k/m), γ = b/(2m). Underdamped (γ < ω₀): ω_d = √(ω₀² − γ²). Critically damped: b = 2√(km) (i.e. b² = 4km). Forced: x_0(ω) = (F₀/m)/√[(ω₀²−ω²)² + (2γω)²], amplitude peak at ω_r = √(ω₀² − 2γ²), velocity resonance at ω = ω₀. Quality factor Q = ω₀/(2γ) = ω₀m/b. Physical pendulum: T = 2π√(I/(mgd)); minimum T occurs at d = k_g (radius of gyration).
- **⚠️ JAM Trap / Edge Case:** Amplitude resonance frequency is √(ω₀² − 2γ²), NOT ω₀! And for critical damping, b² = 4km (remember in JAM 2023 Q47: solve for total mass m = b²/(4k), then subtract initial mass!).

## 2. Waves, Phase Velocity, Group Velocity & Doppler Effect

- **🟢 Ultra-Simple Intuition:** Individual ripples move at phase velocity (v_p = ω/k). A wave packet (the actual lump carrying energy/information) moves at group velocity (v_g = dω/dk). For sound/light in vacuum ω ∝ k so v_p = v_g; for water waves or matter waves, they differ!
- **🔵 Standard Exam Explanation:** 1D wave equation: ∂²y/∂x² = (1/v²)∂²y/∂t². General traveling wave: f(x ± vt). Standing wave: 2A cos(kx) sin(ωt) has nodes at kx = (n+½)π and antinodes at kx = nπ; node-to-node spacing = λ/2. String speed v = √(T/μ); when wave enters denser string (same T), frequency f is constant while λ ∝ 1/√μ (pulse width scales as v ∝ 1/√μ!). v_p = ω/k, v_g = dω/dk = v_p + k(dv_p/dk) = v_p − λ(dv_p/dλ). Sound Doppler: f' = f(v ± v_o)/(v ∓ v_s).
- **⚠️ JAM Trap / Edge Case:** For a non-relativistic free particle: E = p²/(2m) ⇒ ω = ℏk²/(2m) ⇒ v_p = ½ v_g! For a relativistic free particle: v_p v_g = c². For ω = c√(k² + a²): v_g = ck/√(k²+a²) → c as k → ∞.

## 3. Fermat's Principle, Thin Lenses & Image Formation

- **🟢 Ultra-Simple Intuition:** Light is lazy — it picks the path that takes the shortest (or stationary) travel time. Every ray from an object point to its real image takes the EXACT same optical path length (∑ n·d).
- **🔵 Standard Exam Explanation:** Optical path length OPL = ∫n ds. Lens maker's equation: 1/f = (n−1)(1/R₁ − 1/R₂). Equivalent focal length of two thin lenses separated by d: 1/f_eq = 1/f₁ + 1/f₂ − d/(f₁f₂). Minimum distance between object and real image for convex lens = 4f (at u = 2f, v = 2f). Longitudinal magnification: L'/L = −m² = −(v/u)². Thick/curved refraction: n₂/v − n₁/u = (n₂ − n₁)/R.
- **⚠️ JAM Trap / Edge Case:** For Newton's rings or lens problems, double-check the π phase shift upon reflection from a denser medium (n₁ < n₂)! That flips constructive/destructive conditions.

## 4. Interference, Thin Films & Michelson Interferometer

- **🟢 Ultra-Simple Intuition:** Two waves meeting in step add up (bright); out of step cancel (dark). In a soap/oil film, the ray bouncing off the top gets an extra half-wavelength flip if the surface below is denser — so thin films follow the 'reversed' condition: 2μt cos r = (m + ½)λ for bright reflection!
- **🔵 Standard Exam Explanation:** Two-slit intensity: I = 4I₁ cos²(δ/2), δ = (2π/λ)Δx; fringe width β = λD/d. For N identical slits, principal max I_N = N² I₁ (so I₂/I₃ = 4/9!). Thin film in air (denser film, r inside film by Snell's law): reflected bright: 2μt cos r = (m + ½)λ; dark: 2μt cos r = mλ. Wedge film fringe spacing: w = λ/(2μθ). Michelson interferometer: moving mirror by d shifts Δx = 2d = mλ; coherence length L_c = c/Δν ⇒ mirror move for vanishing fringes d_min = L_c/2 = c/(2Δν) (JAM 2026 Q53!).
- **⚠️ JAM Trap / Edge Case:** In a thin film at oblique incidence angle i, ALWAYS compute cos r using Snell's law (sin r = sin i / μ) — NEVER plug cos i! And if film sits on denser glass (μ_air < μ_film < μ_glass), BOTH reflections flip by π, canceling out!

## 5. Fraunhofer Diffraction, Rayleigh Criterion & Gratings

- **🟢 Ultra-Simple Intuition:** When light squeezes through a narrow slit, it fans out like ripples from a harbor gate. The wider the slit or shorter the wavelength, the sharper the image — that's why huge telescopes see finer stars!
- **🔵 Standard Exam Explanation:** Single slit (width a): I(β) = I₀(sin β / β)², β = (πa sin θ)/λ. Minima at a sin θ = mλ (m = ±1, ±2, ...). Central maximum angular width = 2λ/a. Double slit with slit width a & separation d: missing orders when d/a = integer! Grating (N lines, spacing d): principal max d sin θ = mλ, resolving power R = λ/Δλ = mN. Rayleigh criterion: circular aperture θ_min = 1.22 λ/D; microscope lateral resolution d_min = 0.61λ/(n sin α) (NA = n sin α).
- **⚠️ JAM Trap / Edge Case:** Remember the 1.22 factor for CIRCULAR apertures (eye pupil, telescope) vs 1.00 for rectangular single slits! And for human eye in arc-minutes: 1 rad = (180/π)×60 ≈ 3437.75 arcmin.

## 6. Polarization, Brewster's Law, Retarders & Optical Rotation

- **🟢 Ultra-Simple Intuition:** Unpolarized light wiggles in all sideways directions; a polarizer keeps only one direction (halving unpolarized intensity first, then Malus's law cos²θ!). A quarter-wave plate (QWP) shifts one component by 90° (turns diagonal linear into circular); a half-wave plate (HWP) shifts by 180° (flips linear angle or turns LCP ↔ RCP!).
- **🔵 Standard Exam Explanation:** Malus's law: I = I₀ cos²θ (after first polarizer on unpolarized light: I₁ = I₀/2). Brewster angle: tan θ_B = n₂/n₁, and reflected ⊥ refracted rays (angle between them = 90°!). Critical angle: sin θ_c = n_rarer/n_denser. Retarder phase shift: δ = (2π/λ)|n_e − n_o|t. QWP: δ = π/2 ⇒ t = λ/(4Δn). HWP: δ = π ⇒ t = λ/(2Δn). Optical rotation: θ = (πd/λ)|n_L − n_R| (radians!).
- **⚠️ JAM Trap / Edge Case:** In optical rotation θ = (πd/λ)|n_L − n_R|, ALWAYS convert θ from degrees to radians before solving for Δn! (Classic trap tested in JAM 2026 Q1!)

## 7. Doppler Effect & Beat Frequency / Superposition

- **🟢 Ultra-Simple Intuition:** Sound waves bunch up in front of a moving siren (shorter λ, higher pitch) and stretch behind it (lower pitch). Unlike light, sound cares about WHO moves relative to the air!
- **🔵 Standard Exam Explanation:** Sound: f' = f(v ± v_o)/(v ∓ v_s) (top signs = approaching, bottom = receding). Note: moving observer changes wavelength? NO — only f'; moving source changes λ = (v ∓ v_s)/f! Beat frequency = |f₁ − f₂|. Amplitude modulation E = a(1 + cos ω₁t)cos ω₂t contains frequencies ω₂ and ω₂ ± ω₁ (sidebands!).
- **⚠️ JAM Trap / Edge Case:** In cos ω₁t · cos ω₂t, the original carrier frequencies ω₁, ω₂ vanish unless there is a '1 +' DC term — only ω₂ ± ω₁ survive!

### Retarders & Polarization Output (Incident Linear at angle α to Optic Axis)

| Element | Phase δ | Min Thickness t | α = 0° / 90° | α = 45° | Other α |
|---|---|---|---|---|---|
| Quarter-Wave Plate (QWP) | π/2 | λ / (4|nₑ−nₒ|) | Linear | Circular | Elliptical |
| Half-Wave Plate (HWP) | π | λ / (2|nₑ−nₒ|) | Linear | Linear (rotated 90°) | Linear (rotated 2α) |
| Full-Wave Plate | 2π | λ / |nₑ−nₒ| | Linear | Linear | Linear |

## ⚡ Formula Lock Card

- `Damped SHM: ω_d = √(ω₀² − γ²),  Critical: b² = 4km,  Q = ω₀m/b`
- `v_p = ω/k,  v_g = dω/dk  |  N-slit max: I_N = N² I₁`
- `Thin film (n_air < n_film > n_sub) bright: 2μt cos r = (m + ½)λ`
- `Michelson coherence: L_c = c/Δν,  vanishing shift d = c/(2Δν)`
- `Rayleigh: θ_min = 1.22λ/D (circle)  |  Grating RP = λ/Δλ = mN`
- `Brewster: tan θ_B = n₂/n₁  |  Optical rot: θ(rad) = (πd/λ)|n_L − n_R|`

---
→ Practice solved questions for this module: [Waves & Optics Question Bank](../question-bank/02_oscillations_waves_optics.md) | [1,250 Verified Drills](../drills-md/02_oscillations_waves_optics_drills.md)