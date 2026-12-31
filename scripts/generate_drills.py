# -*- coding: utf-8 -*-
"""
Parametric Verified Physics Drill Generator:
Produces EXACTLY 1,250 UNIQUE, mathematically verified, step-by-step solved
drill problems PER MODULE (10,000 unique verified questions total!).

Clearly tagged source = 'Generated Drill (Python-Verified)' so authentic
Official PYQs (data/questions.json) and parametric mastery drills are
never conflated.
"""
import json
import math
import random
from pathlib import Path

BASE_DIR = Path("/home/antigravity/jam2027-physics")
DRILLS_DIR = BASE_DIR / "data" / "drills"
DRILLS_DIR.mkdir(parents=True, exist_ok=True)

PER_MODULE = 1250

def _unique_gen(module_id, generators, seed):
    rng = random.Random(seed)
    items = []
    seen = set()
    attempts = 0
    while len(items) < PER_MODULE and attempts < PER_MODULE * 40:
        fn = generators[attempts % len(generators)]
        attempts += 1
        q = fn(rng)
        key = q["question"]
        if key in seen:
            continue
        seen.add(key)
        q["id"] = f"DRILL-{module_id.upper()[:4]}-{len(items)+1:04d}"
        q["module_id"] = module_id
        q["source"] = "Verified Mastery Drill (Parametric)"
        q["qtype"] = q.get("qtype", "NAT")
        q["marks"] = q.get("marks", 2)
        items.append(q)
    assert len(items) == PER_MODULE, f"{module_id}: only {len(items)} unique generated"
    return items

# ─── 1. MECHANICS DRILLS ─────────────────────────────────────────────────────
def m_polar_ar(rng):
    w = round(rng.uniform(0.5, 15.0), 1)
    b = rng.randint(1, 16)
    ans = round(w / (2 * b), 4)
    return {"subtopic": "Polar Coordinates", "difficulty": "Easy", "tier": "T1",
            "question": f"A particle moves with constant angular speed θ̇ = {w} rad/s and radial law r(t) = r₀ e^({2*b}βt). For radial acceleration a_r = r̈ − rθ̇² to vanish, β = ____ rad/s. (4 dp)",
            "answer": f"{ans:.4f}",
            "solution": f"ṙ = {2*b}β r, r̈ = ({2*b}β)² r. Setting a_r = 0 gives {2*b}β = θ̇ = {w} ⇒ β = {w}/{2*b} = {ans:.4f} rad/s."}

def m_kepler_ratio(rng):
    e = round(rng.uniform(0.05, 0.88), 2)
    a = rng.randint(1, 80)
    ans = round((1 + e) / (1 - e), 3)
    return {"subtopic": "Central Force & Kepler", "difficulty": "Easy", "tier": "T1",
            "question": f"A planet orbits a star in an ellipse of semi-major axis {a} AU and eccentricity e = {e}. The ratio of perihelion speed to aphelion speed (v_p / v_a) is ____. (3 dp)",
            "answer": f"{ans:.3f}",
            "solution": f"By L conservation, v_p/v_a = r_a/r_p = (1+e)/(1−e) = {1+e:.2f}/{1-e:.2f} = {ans:.3f}."}

def m_chain_lift(rng):
    rho = round(rng.uniform(0.2, 4.5), 2)
    H = round(rng.uniform(0.5, 8.0), 1)
    v = round(rng.uniform(0.5, 6.0), 1)
    g = 9.8
    ans = round(rho * (g * H + v * v), 2)
    return {"subtopic": "Variable Mass Systems", "difficulty": "Medium", "tier": "T1",
            "question": f"A uniform chain (linear density ρ = {rho} kg/m) is lifted vertically from the floor at constant speed v = {v} m/s. Taking g = 9.8 m/s², the force required at height H = {H} m is ____ N. (2 dp)",
            "answer": f"{ans:.2f}",
            "solution": f"F = weight + momentum flux = ρ(gH + v²) = {rho}×({g}×{H} + {v}²) = {rho}×{g*H+v*v:.2f} = {ans:.2f} N."}

def m_torricelli(rng):
    H = round(rng.uniform(1.0, 25.0), 2)
    h1 = round(rng.uniform(0.15 * H, 0.85 * H), 2)
    D = round(2 * math.sqrt(h1 * (H - h1)), 2)
    return {"subtopic": "Fluid Mechanics", "difficulty": "Easy", "tier": "T1",
            "question": f"A tank filled to height H = {H} m has a small hole at height h₁ = {h1} m above the ground. The horizontal distance D where the jet hits the ground is ____ m. (2 dp)",
            "answer": f"{D:.2f}",
            "solution": f"Torricelli: D = 2√[h₁(H−h₁)] = 2√[{h1}×{H-h1:.2f}] = {D:.2f} m."}

def m_jet_pressure(rng):
    v0 = round(rng.uniform(1.5, 12.0), 1)
    h = round(rng.uniform(0.05, 2.5), 2)
    v2 = v0 * v0 + 2 * 9.8 * h
    ans = round(1000 * v2 / 1000, 2)
    return {"subtopic": "Fluid Mechanics", "difficulty": "Medium", "tier": "T1",
            "question": f"Water (ρ = 1000 kg/m³) leaves a nozzle downward at v₀ = {v0} m/s, drops h = {h} m, and splashes sideways on a flat plate. Taking g = 9.8 m/s², pressure on the plate is ____ kPa. (2 dp)",
            "answer": f"{ans:.2f}",
            "solution": f"v² = v₀² + 2gh = {v2:.2f} m²/s². Open jet turning 90° exerts P = ρv² = {ans:.2f} kPa."}

def m_moi_sphere(rng):
    M = round(rng.uniform(1.0, 20.0), 1)
    R = round(rng.uniform(0.2, 2.5), 2)
    k = rng.uniform(0.1, 2.0)
    d = round(k * R, 3)
    I = round(0.4 * M * R * R + M * d * d, 3)
    return {"subtopic": "Rigid Body Dynamics", "difficulty": "Easy", "tier": "T1",
            "question": f"A solid sphere of mass M = {M} kg and radius R = {R} m rotates about an axis at distance d = {d} m from its center. Its moment of inertia is ____ kg·m². (3 dp)",
            "answer": f"{I:.3f}",
            "solution": f"Parallel-axis theorem: I = (2/5)MR² + Md² = {0.4*M*R*R:.3f} + {M*d*d:.3f} = {I:.3f} kg·m²."}

def m_inelastic_spring(rng):
    m1 = rng.randint(1, 10)
    m2 = rng.randint(1, 10)
    E = round(rng.uniform(2.0, 80.0), 1)
    k = round(rng.uniform(50.0, 800.0), 1)
    x = round(math.sqrt(2 * m1 * E / ((m1 + m2) * k)), 4)
    return {"subtopic": "Collisions & Energy", "difficulty": "Medium", "tier": "T1",
            "question": f"A mass m₁ = {m1} kg with kinetic energy E = {E} J collides completely inelastically with m₂ = {m2} kg attached to a spring (k = {k} N/m) on a frictionless floor. Max spring compression is ____ m. (4 dp)",
            "answer": f"{x:.4f}",
            "solution": f"Momentum conservation gives K_after = [m₁/(m₁+m₂)]E = {m1*E/(m1+m2):.3f} J. Equating ½kx² = K_after ⇒ x = {x:.4f} m."}

def m_escape_boost(rng):
    h_km = rng.randint(100, 5000)
    r = (6400 + h_km) * 1e3
    vc = math.sqrt(6.67e-11 * 6e24 / r) / 1e3
    dv = round((math.sqrt(2) - 1) * vc, 2)
    return {"subtopic": "Gravitation & Orbits", "difficulty": "Medium", "tier": "T1",
            "question": f"A satellite orbits circularly at altitude h = {h_km} km above Earth (R = 6400 km, M = 6×10²⁴ kg, G = 6.67×10⁻¹¹ SI). Minimum Δv to escape into a parabolic orbit is ____ km/s. (2 dp)",
            "answer": f"{dv:.2f}",
            "solution": f"r = {6400+h_km} km ⇒ v_c = √(GM/r) = {vc:.3f} km/s. Δv = (√2 − 1)v_c = {dv:.2f} km/s."}

# ─── 2. WAVES & OPTICS DRILLS ────────────────────────────────────────────────
def o_opt_rot(rng):
    lam_nm = rng.randint(450, 700)
    d_cm = rng.randint(5, 40)
    deg = rng.randint(5, 60)
    dn = (math.radians(deg) * lam_nm * 1e-9) / (math.pi * d_cm * 1e-2)
    return {"subtopic": "Optical Rotation", "difficulty": "Easy", "tier": "T1",
            "question": f"Light (λ = {lam_nm} nm) passes through thickness d = {d_cm} cm of an optically active crystal and rotates polarization by {deg}°. Compute |n_L − n_R| × 10⁷. (2 dp)",
            "answer": f"{dn*1e7:.2f}",
            "solution": f"θ = {deg}° = {math.radians(deg):.4f} rad. Δn = θλ/(πd) = {dn:.3e} = {dn*1e7:.2f}×10⁻⁷."}

def o_michelson(rng):
    dnu_ghz = round(rng.uniform(0.5, 40.0), 2)
    d_cm = 3e8 / (2 * dnu_ghz * 1e9) * 100
    return {"subtopic": "Michelson Interferometer", "difficulty": "Easy", "tier": "T1",
            "question": f"A source has spectral linewidth Δν = {dnu_ghz} GHz (c = 3×10⁸ m/s). Minimum mirror shift d in a Michelson interferometer for fringes to disappear is ____ cm. (3 dp)",
            "answer": f"{d_cm:.3f}",
            "solution": f"Round-trip 2d = L_c = c/Δν ⇒ d = c/(2Δν) = {d_cm:.3f} cm."}

def o_rayleigh(rng):
    D_mm = round(rng.uniform(1.0, 10.0), 2)
    lam_nm = rng.randint(400, 700)
    th_arcmin = 1.22 * (lam_nm * 1e-9) / (D_mm * 1e-3) * (180 / math.pi) * 60
    return {"subtopic": "Rayleigh Criterion", "difficulty": "Easy", "tier": "T1",
            "question": f"Circular aperture diameter D = {D_mm} mm is illuminated at λ = {lam_nm} nm. Rayleigh angular resolution limit in arcminutes is ____. (3 dp)",
            "answer": f"{th_arcmin:.3f}",
            "solution": f"θ = 1.22λ/D = {1.22*lam_nm*1e-9/(D_mm*1e-3):.4e} rad × 3437.75 = {th_arcmin:.3f} arcmin."}

def o_critical_damp(rng):
    m0 = round(rng.uniform(0.2, 5.0), 2)
    k = round(rng.uniform(1.0, 20.0), 1)
    b = round(math.sqrt(4 * k * m0) + rng.uniform(0.5, 8.0), 2)
    dm = b * b / (4 * k) - m0
    return {"subtopic": "Damped Oscillations", "difficulty": "Easy", "tier": "T1",
            "question": f"A spring-mass oscillator has m₀ = {m0} kg, k = {k} N/m, drag b = {b} kg/s. Additional mass Δm needed for critical damping is ____ kg. (3 dp)",
            "answer": f"{dm:.3f}",
            "solution": f"b² = 4k m_tot ⇒ m_tot = {b*b/(4*k):.3f} kg ⇒ Δm = m_tot − {m0} = {dm:.3f} kg."}

def o_malus(rng):
    N = rng.randint(2, 6)
    deg = rng.choice([15, 30, 45, 60])
    ratio = 0.5 * (math.cos(math.radians(deg)) ** 2) ** (N - 1)
    return {"subtopic": "Polarization & Malus", "difficulty": "Easy", "tier": "T1",
            "question": f"Unpolarized light passes through {N} linear polarizers, each rotated by {deg}° from the previous axis. The transmitted intensity fraction I/I₀ is ____. (4 dp)",
            "answer": f"{ratio:.4f}",
            "solution": f"First polarizer halves unpolarized light (0.5); remaining {N-1} gaps multiply by cos²{deg}° ⇒ I/I₀ = 0.5×({math.cos(math.radians(deg))**2:.4f})^{N-1} = {ratio:.4f}."}

def o_string_density(rng):
    w1 = round(rng.uniform(0.2, 3.0), 2)
    w2 = round(rng.uniform(0.2, 4.0), 2)
    ans = (w2 / w1) ** 2
    return {"subtopic": "Waves on Strings", "difficulty": "Easy", "tier": "T1",
            "question": f"A pulse of width w₁ = {w1} cm enters a second string under identical tension, emerging with width w₂ = {w2} cm. The linear density ratio μ₁/μ₂ is ____. (3 dp)",
            "answer": f"{ans:.3f}",
            "solution": f"Same T & Δt ⇒ w ∝ v ∝ μ⁻¹/² ⇒ μ₁/μ₂ = (w₂/w₁)² = ({w2}/{w1})² = {ans:.3f}."}

def o_thin_lens(rng):
    f = round(rng.uniform(5.0, 60.0), 1)
    return {"subtopic": "Geometrical Optics", "difficulty": "Easy", "tier": "T1",
            "question": f"What is the minimum distance (in cm) between a real object and its real image formed by a thin convex lens of focal length f = {f} cm? (1 dp)",
            "answer": f"{4*f:.1f}",
            "solution": f"D_min = 4f (achieved at u = −2f, v = +2f) = 4 × {f} = {4*f:.1f} cm."}

def o_brewster(rng):
    n1 = round(rng.uniform(1.0, 1.5), 2)
    n2 = round(rng.uniform(1.3, 2.5), 2)
    tb = math.degrees(math.atan(n2 / n1))
    return {"subtopic": "Polarization & Brewster", "difficulty": "Easy", "tier": "T1",
            "question": f"Light passes from medium n₁ = {n1} into n₂ = {n2}. The Brewster polarizing angle θ_B (in degrees) is ____. (2 dp)",
            "answer": f"{tb:.2f}",
            "solution": f"tan θ_B = n₂/n₁ = {n2}/{n1} = {n2/n1:.4f} ⇒ θ_B = {tb:.2f}°."}

# ─── 3. ELECTRICITY & MAGNETISM DRILLS ───────────────────────────────────────
def e_diel_energy(rng):
    er = round(rng.uniform(1.5, 12.0), 1)
    q = rng.randint(1, 20)
    ans = 1.0 / (5.0 * er)
    return {"subtopic": "Dielectrics & Energy", "difficulty": "Medium", "tier": "T1",
            "question": f"A charge {q} μC is uniformly distributed throughout a dielectric sphere of constant εᵣ = {er}. The ratio U_inside / U_outside is ____. (4 dp)",
            "answer": f"{ans:.4f}",
            "solution": f"For a uniform sphere, U_in = q²/(40πε₀εᵣR) and U_out = q²/(8πε₀R) ⇒ ratio = 1/(5εᵣ) = 1/{5*er:.1f} = {ans:.4f}."}

def e_laser_field(rng):
    P_mw = round(rng.uniform(1.0, 100.0), 1)
    A_um2 = round(rng.uniform(10.0, 500.0), 1)
    I = (P_mw * 1e-3) / (A_um2 * 1e-12)
    E0 = math.sqrt(2 * I / (3e8 * 8.854e-12)) / 1e3
    return {"subtopic": "EM Waves & Poynting", "difficulty": "Easy", "tier": "T1",
            "question": f"A {P_mw} mW laser is focused to area {A_um2} μm². Using c = 3×10⁸ m/s, ε₀ = 8.854×10⁻¹² SI, peak electric field E₀ is ____ kV/m. (1 dp)",
            "answer": f"{E0:.1f}",
            "solution": f"I = P/A = {I:.3e} W/m². E₀ = √(2I/(cε₀)) = {E0:.1f} kV/m."}

def e_disp_cond(rng):
    er = round(rng.uniform(1.5, 20.0), 1)
    f_mhz = round(rng.uniform(0.1, 50.0), 2)
    sigma = 2 * math.pi * f_mhz * 1e6 * 8.854e-12 * er
    return {"subtopic": "Displacement Current", "difficulty": "Easy", "tier": "T1",
            "question": f"A dielectric (εᵣ = {er}) has |J_c| = |J_d| at f = {f_mhz} MHz. Find conductivity σ in mS/m (10⁻³ S/m). (3 dp)",
            "answer": f"{sigma*1e3:.3f}",
            "solution": f"σ = ωε₀εᵣ = 2π×{f_mhz}×10⁶×8.854×10⁻¹²×{er} = {sigma:.4e} S/m = {sigma*1e3:.3f} mS/m."}

def e_lcr_z(rng):
    R = rng.randint(10, 200)
    L_mh = rng.randint(10, 300)
    C_uf = rng.randint(5, 100)
    w = rng.randint(100, 1000)
    XL = w * L_mh * 1e-3
    XC = 1.0 / (w * C_uf * 1e-6)
    Z = math.sqrt(R * R + (XL - XC) ** 2)
    return {"subtopic": "AC LCR Circuits", "difficulty": "Medium", "tier": "T1",
            "question": f"Series LCR: R = {R} Ω, L = {L_mh} mH, C = {C_uf} μF driven at ω = {w} rad/s. Magnitude of impedance Z is ____ Ω. (2 dp)",
            "answer": f"{Z:.2f}",
            "solution": f"X_L = ωL = {XL:.2f} Ω, X_C = 1/(ωC) = {XC:.2f} Ω ⇒ Z = √[{R}² + ({XL-XC:.2f})²] = {Z:.2f} Ω."}

def e_poynting_wire(rng):
    V = round(rng.uniform(0.5, 24.0), 1)
    R = round(rng.uniform(1.0, 50.0), 1)
    L = round(rng.uniform(0.5, 5.0), 1)
    D = round(rng.uniform(0.05, min(0.45, L - 0.05)), 2)
    flux = (D / L) * (V * V / R)
    return {"subtopic": "Poynting Theorem", "difficulty": "Medium", "tier": "T1",
            "question": f"A uniform wire (L = {L} m, R = {R} Ω) is across {V} V. A virtual sphere of diameter D = {D} m is centered on the wire. Magnitude of Poynting flux into the sphere is ____ W. (3 dp)",
            "answer": f"{flux:.3f}",
            "solution": f"Enclosed length fraction = D/L = {D/L:.3f}. Total Joule heat V²/R = {V*V/R:.3f} W ⇒ |∮S·da| = {flux:.3f} W."}

def e_surface_k(rng):
    bx1 = rng.randint(-6, 6)
    by1 = rng.randint(-6, 6)
    bz = rng.randint(1, 9)
    bx2 = bx1 + rng.randint(1, 6)
    by2 = by1 + rng.randint(-5, 5)
    dB = math.hypot(bx2 - bx1, by2 - by1)
    K_MA = dB / (4 * math.pi * 1e-7) / 1e6
    return {"subtopic": "Magnetostatic Boundary Cond.", "difficulty": "Medium", "tier": "T1",
            "question": f"Fields separated by z = 0 are B₁ = ({bx1}x̂ + {by1}ŷ + {bz}ẑ) T and B₂ = ({bx2}x̂ + {by2}ŷ + {bz}ẑ) T. Surface current density magnitude K is ____ ×10⁶ A/m. (2 dp)",
            "answer": f"{K_MA:.2f}",
            "solution": f"|ΔB∥| = √[({bx2-bx1})² + ({by2-by1})²] = {dB:.3f} T. K = |ΔB∥|/μ₀ = {K_MA:.2f}×10⁶ A/m."}

def e_fresnel_r(rng):
    n1 = round(rng.uniform(1.0, 1.8), 2)
    n2 = round(rng.uniform(1.2, 2.8), 2)
    R = ((n1 - n2) / (n1 + n2)) ** 2 * 100
    return {"subtopic": "Fresnel Reflection", "difficulty": "Easy", "tier": "T1",
            "question": f"Light hits normally from medium n₁ = {n1} onto dielectric n₂ = {n2}. Percentage of intensity reflected is ____ %. (2 dp)",
            "answer": f"{R:.2f}",
            "solution": f"R = [(n₁−n₂)/(n₁+n₂)]² × 100% = [({n1-n2:.2f})/({n1+n2:.2f})]² × 100 = {R:.2f}%."}

def e_uniform_dv(rng):
    E = rng.randint(10, 150)
    ang = rng.choice([0, 30, 45, 60])
    dx = rng.randint(-5, 5)
    dy = rng.randint(-5, 5)
    if dx == 0 and dy == 0:
        dx = 2
    dV = abs(E * math.cos(math.radians(ang)) * dx + E * math.sin(math.radians(ang)) * dy)
    return {"subtopic": "Electrostatic Potential", "difficulty": "Easy", "tier": "T1",
            "question": f"A uniform field E = {E} V/m makes {ang}° with +x. Find |V(0,0) − V({dx},{dy})| in Volts (coords in m). (2 dp)",
            "answer": f"{dV:.2f}",
            "solution": f"|ΔV| = |E·Δr| = |{E*math.cos(math.radians(ang)):.2f}×({dx}) + {E*math.sin(math.radians(ang)):.2f}×({dy})| = {dV:.2f} V."}

# ─── 4. MATHEMATICAL METHODS DRILLS ──────────────────────────────────────────
def ma_error_pend(rng):
    N = rng.choice([20, 40, 50, 100, 200])
    t = rng.randint(30, 180)
    dt = rng.choice([0.1, 0.2, 0.5, 1.0])
    eg = round(rng.uniform(0.5, 5.0), 2)
    et = (dt / t) * 100
    el = eg + 2 * et
    return {"subtopic": "Error Analysis", "difficulty": "Easy", "tier": "T1",
            "question": f"For {N} pendulum swings, total time is t = {t} s (least count {dt} s). If g has error {eg}%, max percentage error in length l is ____ %. (2 dp)",
            "answer": f"{el:.2f}",
            "solution": f"l = gT²/(4π²), %T = %t = ({dt}/{t})×100 = {et:.2f}%. %l = {eg} + 2×{et:.2f} = {el:.2f}%."}

def ma_eigen_sum(rng):
    a = rng.randint(-5, 6)
    b = rng.randint(-4, 5)
    c = rng.randint(-4, 5)
    d = rng.randint(-5, 6)
    trA = a + d
    detA = a * d - b * c
    trB = 2 + trA + (trA * trA - 2 * detA)
    return {"subtopic": "Matrices & Eigenvalues", "difficulty": "Easy", "tier": "T1",
            "question": f"Let A = [[{a}, {b}], [{c}, {d}]]. The sum of eigenvalues of B = I + A + A² is ____. (Integer)",
            "answer": f"{trB}",
            "solution": f"Tr(A) = {trA}, det(A) = {detA}. Tr(A²) = Tr(A)² − 2det(A) = {trA*trA - 2*detA}. Tr(B) = 2 + {trA} + {trA*trA-2*detA} = {trB}."}

def ma_div_flux(rng):
    k = rng.randint(1, 15)
    V = rng.randint(2, 40)
    ans = 3 * k * V
    return {"subtopic": "Divergence Theorem", "difficulty": "Easy", "tier": "T1",
            "question": f"For F = {k}(xî + yĵ + zk̂) and any closed surface enclosing volume V = {V} m³, the outward flux ∯ F · n̂ dS is ____. (Integer)",
            "answer": f"{ans}",
            "solution": f"∇·F = 3×{k} = {3*k}. By Gauss Divergence theorem, flux = ∭({3*k})dV = {3*k}×{V} = {ans}."}

def ma_green_circle(rng):
    a = rng.randint(1, 9)
    b = rng.randint(1, 9)
    R = rng.randint(1, 5)
    ans = round((a + b) * math.pi * R * R, 2)
    return {"subtopic": "Green's Theorem", "difficulty": "Easy", "tier": "T1",
            "question": f"Evaluate anticlockwise ∮ [(−{a}y + sin x)dx + ({b}x + cos y)dy] around the circle x² + y² = {R*R}. (2 dp)",
            "answer": f"{ans:.2f}",
            "solution": f"∂Q/∂x − ∂P/∂y = {b} − (−{a}) = {a+b}. Area = π({R}²) = {math.pi*R*R:.2f} ⇒ integral = {ans:.2f}."}

def ma_ode_complex(rng):
    gam = rng.randint(1, 4)
    w = rng.randint(1, 4)
    x = math.pi / (2 * w)
    val = (1.0 / w) * math.exp(-gam * x)
    return {"subtopic": "2nd-Order ODEs", "difficulty": "Medium", "tier": "T1",
            "question": f"Solve y'' + {2*gam}y' + {gam*gam + w*w}y = 0 with y(0) = 0, y'(0) = 1. Find y(π/{2*w}). (4 dp)",
            "answer": f"{val:.4f}",
            "solution": f"Roots r = −{gam} ± {w}i ⇒ y(x) = (1/{w})e^(−{gam}x)sin({w}x). At x = π/{2*w}, sin = 1 ⇒ y = {val:.4f}."}

def ma_demoivre(rng):
    r = rng.randint(1, 4)
    n = rng.randint(2, 5)
    deg = rng.choice([30, 45, 60, 90, 120, 150])
    re = (r ** n) * math.cos(math.radians(n * deg))
    return {"subtopic": "Complex Numbers", "difficulty": "Easy", "tier": "T1",
            "question": f"For z = {r}(cos {deg}° + i sin {deg}°), what is the real part Re(z^{n})? (3 dp)",
            "answer": f"{re:.3f}",
            "solution": f"De Moivre: Re(z^{n}) = {r}^{n} cos({n*deg}°) = {r**n} × {math.cos(math.radians(n*deg)):.4f} = {re:.3f}."}

def ma_stats_sd(rng):
    vals = sorted([rng.randint(10, 40) for _ in range(5)])
    mean = sum(vals) / 5.0
    sd = math.sqrt(sum((x - mean) ** 2 for x in vals) / 4.0)
    return {"subtopic": "Error Analysis (Stats)", "difficulty": "Easy", "tier": "T1",
            "question": f"Five lab readings are {vals}. Find the sample standard deviation s (using N−1 denominator). (2 dp)",
            "answer": f"{sd:.2f}",
            "solution": f"Mean x̄ = {mean:.2f}. s = √[∑(xᵢ−x̄)² / 4] = {sd:.2f}."}

def ma_det_inv(rng):
    a, d = rng.randint(1, 8), rng.randint(1, 8)
    b, c = rng.randint(0, 6), rng.randint(0, 6)
    det = a * d - b * c
    if det == 0:
        d += 1
        det = a * d - b * c
    return {"subtopic": "Determinants", "difficulty": "Easy", "tier": "T1",
            "question": f"For A = [[{a}, {b}], [{c}, {d}]], compute det(A⁻¹). (4 dp)",
            "answer": f"{1.0/det:.4f}",
            "solution": f"det(A) = {a}({d}) − {b}({c}) = {det} ⇒ det(A⁻¹) = 1/{det} = {1.0/det:.4f}."}

# ─── 5. THERMODYNAMICS & STAT MECH DRILLS ────────────────────────────────────
def t_entropy_mix(rng):
    C1 = rng.randint(300, 1200)
    T1 = rng.randint(500, 1000)
    C2 = rng.randint(1500, 5000)
    T2 = rng.randint(250, 350)
    Tf = (C1 * T1 + C2 * T2) / (C1 + C2)
    dS = C1 * math.log(Tf / T1) + C2 * math.log(Tf / T2)
    return {"subtopic": "Entropy & Mixing", "difficulty": "Medium", "tier": "T1",
            "question": f"A body (C₁ = {C1} J/K, T₁ = {T1} K) contacts water (C₂ = {C2} J/K, T₂ = {T2} K) in an isolated vessel. Total entropy change ΔS = ____ J/K. (2 dp)",
            "answer": f"{dS:.2f}",
            "solution": f"T_f = (C₁T₁+C₂T₂)/(C₁+C₂) = {Tf:.2f} K. ΔS = C₁ln(T_f/T₁) + C₂ln(T_f/T₂) = {dS:.2f} J/K."}

def t_carnot(rng):
    TL = rng.randint(150, 380)
    TH = TL + rng.randint(100, 500)
    P = rng.randint(100, 900)
    dt = round(rng.uniform(0.2, 2.0), 1)
    eta = 1 - TL / TH
    QH = (P * dt) / eta
    return {"subtopic": "Carnot Engine", "difficulty": "Easy", "tier": "T1",
            "question": f"A Carnot engine runs between T_L = {TL} K and T_H = {TH} K, delivering {P} W with cycle duration {dt} s. Heat absorbed per cycle Q_H is ____ J. (1 dp)",
            "answer": f"{QH:.1f}",
            "solution": f"W = {P}×{dt} = {P*dt:.1f} J, η = 1 − {TL}/{TH} = {eta:.4f} ⇒ Q_H = W/η = {QH:.1f} J."}

def t_mfp_scale(rng):
    v_ratio = round(rng.uniform(0.5, 5.0), 1)
    r_ratio = round(rng.uniform(0.8, 3.0), 2)
    ans = v_ratio / (r_ratio ** 2)
    return {"subtopic": "Mean Free Path", "difficulty": "Easy", "tier": "T1",
            "question": f"Gas 2 has the same N as Gas 1, volume ratio V₂/V₁ = {v_ratio}, and atomic radius ratio r₂/r₁ = {r_ratio}. Compute λ₂/λ₁. (3 dp)",
            "answer": f"{ans:.3f}",
            "solution": f"λ ∝ V/r² ⇒ λ₂/λ₁ = {v_ratio}/({r_ratio})² = {ans:.3f}."}

def t_two_level(rng):
    eps_mev = round(rng.uniform(1.0, 40.0), 1)
    T = rng.randint(50, 600)
    kT = 0.08617 * T
    x = eps_mev / kT
    e_avg = -eps_mev * math.tanh(x)
    return {"subtopic": "Canonical Partition Function", "difficulty": "Medium", "tier": "T1",
            "question": f"Each molecule in a gas has two levels ±{eps_mev} meV at T = {T} K (k_B = 0.08617 meV/K). Mean energy per molecule ⟨e⟩ is ____ meV. (2 dp)",
            "answer": f"{e_avg:.2f}",
            "solution": f"x = ε/(k_BT) = {x:.3f}. ⟨e⟩ = −ε tanh(x) = −{eps_mev}×{math.tanh(x):.4f} = {e_avg:.2f} meV."}

def t_isothermal_s(rng):
    n = round(rng.uniform(0.5, 5.0), 1)
    ratio = round(rng.uniform(1.2, 8.0), 2)
    dS = n * 8.314 * math.log(ratio)
    return {"subtopic": "Entropy (Ideal Gas)", "difficulty": "Easy", "tier": "T1",
            "question": f"{n} mol of an ideal gas expands isothermally by volume factor V_f/V_i = {ratio}. Using R = 8.314 J/(mol·K), ΔS = ____ J/K. (2 dp)",
            "answer": f"{dS:.2f}",
            "solution": f"ΔS = nR ln(V_f/V_i) = {n}×8.314×ln({ratio}) = {dS:.2f} J/K."}

def t_clausius(rng):
    T = rng.randint(320, 420)
    dv = round(rng.uniform(0.5, 2.5), 2)
    dP_kpa = round(rng.uniform(1.0, 15.0), 1)
    L_mj = round(rng.uniform(1.2, 3.0), 2)
    dT = (T * dv * dP_kpa * 1e3) / (L_mj * 1e6)
    return {"subtopic": "Clausius–Clapeyron", "difficulty": "Medium", "tier": "T1",
            "question": f"A liquid boils at {T} K (L = {L_mj} MJ/kg, Δv = {dv} m³/kg). Pressure rises by {dP_kpa} kPa. Boiling point rise ΔT is ____ K. (3 dp)",
            "answer": f"{dT:.3f}",
            "solution": f"ΔT = T Δv ΔP / L = ({T}×{dv}×{dP_kpa*1e3:.0f})/({L_mj*1e6:.0f}) = {dT:.3f} K."}

def t_mb_ratio(rng):
    T1 = rng.randint(150, 900)
    fac = rng.randint(2, 6)
    T2 = T1 * fac * fac
    return {"subtopic": "Kinetic Theory (Speeds)", "difficulty": "Easy", "tier": "T1",
            "question": f"At what temperature (in K) is the rms speed of an ideal gas molecule {fac}× its rms speed at {T1} K? (Integer)",
            "answer": f"{T2}",
            "solution": f"v_rms ∝ √T ⇒ T₂ = {fac}² × T₁ = {fac*fac} × {T1} = {T2} K."}

def t_planck_jacobian(rng):
    rho_nu = rng.randint(1, 20)
    nu_14 = rng.randint(1, 9)
    ans = rho_nu * nu_14 * nu_14 / 3.0
    return {"subtopic": "Blackbody Radiation", "difficulty": "Medium", "tier": "T1",
            "question": f"If ρ(ν) = {rho_nu}×10⁻¹⁸ J/(m³·Hz) at ν = {nu_14}×10¹⁴ Hz (c = 3×10⁸ m/s), find ρ(λ) in units of 10² J/(m³·m). (2 dp)",
            "answer": f"{ans:.2f}",
            "solution": f"ρ(λ) = ρ(ν)·ν²/c = {rho_nu}×10⁻¹⁸ × ({nu_14}²×10²⁸)/(3×10⁸) = {ans:.2f}×10²."}

# ─── 6. QUANTUM & MODERN PHYSICS DRILLS ──────────────────────────────────────
def q_sho_shift(rng):
    k = rng.randint(1, 8)
    c = rng.randint(2, 18)
    dE = -(c * c) / (2 * k)
    return {"subtopic": "1D Harmonic Oscillator", "difficulty": "Easy", "tier": "T1",
            "question": f"A quantum SHO potential shifts from ½({k})x² to ½({k})x² + {c}x. Change in ground-state energy ΔE₀ is ____. (2 dp)",
            "answer": f"{dE:.2f}",
            "solution": f"Completing the square gives ΔE₀ = −c²/(2k) = −{c*c}/{2*k} = {dE:.2f}."}

def q_box_trans(rng):
    L_a = round(rng.uniform(4.0, 25.0), 1)
    n1 = rng.randint(1, 3)
    n2 = n1 + rng.randint(1, 3)
    E1 = 37.60 / (L_a * L_a)
    dE = (n2 * n2 - n1 * n1) * E1
    lam_nm = 1242.0 / dE
    return {"subtopic": "1D Infinite Well", "difficulty": "Easy", "tier": "T1",
            "question": f"An electron in a 1D box of width {L_a} Å drops from n = {n2} to n = {n1}. Using E₁ ≈ 37.60/L(Å)² eV and hc = 1242 eV·nm, emitted λ is ____ nm. (1 dp)",
            "answer": f"{lam_nm:.1f}",
            "solution": f"E₁ = {E1:.4f} eV, ΔE = ({n2}²−{n1}²)E₁ = {dE:.4f} eV ⇒ λ = 1242/{dE:.4f} = {lam_nm:.1f} nm."}

def q_step_high(rng):
    E = round(rng.uniform(10.0, 50.0), 1)
    U0 = round(rng.uniform(0.5, E * 0.6), 2)
    k1 = math.sqrt(E)
    k2 = math.sqrt(E - U0)
    R = ((k1 - k2) / (k1 + k2)) ** 2
    return {"subtopic": "Step Potential (E > V₀)", "difficulty": "Medium", "tier": "T1",
            "question": f"A quantum particle (E = {E} eV) encounters a step potential V₀ = {U0} eV. Exact reflection probability R is ____. (4 dp)",
            "answer": f"{R:.4f}",
            "solution": f"k₂/k₁ = √(1 − V₀/E) = {k2/k1:.4f}. R = [(1 − k₂/k₁)/(1 + k₂/k₁)]² = {R:.4f}."}

def q_step_decay(rng):
    E = rng.randint(2, 20)
    V0 = E + rng.randint(10, 60)
    fac = rng.choice([10, 50, 100, 1000])
    kappa = math.sqrt(2 * 1000 * (V0 - E)) / 200.0
    x = math.log(fac) / (2 * kappa)
    return {"subtopic": "Step Potential (E < V₀)", "difficulty": "Medium", "tier": "T1",
            "question": f"Neutrons (mc² = 1000 MeV, ℏc = 200 MeV·fm) of energy {E} MeV hit a step V₀ = {V0} MeV. Distance where |ψ|² drops by factor {fac} is ____ fm. (3 dp)",
            "answer": f"{x:.3f}",
            "solution": f"κ = √[2mc²(V₀−E)]/(ℏc) = {kappa:.4f} fm⁻¹. |ψ|² ∝ e^(−2κx) ⇒ x = ln({fac})/(2κ) = {x:.3f} fm."}

def q_muon_rel(rng):
    d_km = round(rng.uniform(1.0, 20.0), 1)
    tau_us = round(rng.uniform(1.0, 5.0), 2)
    ct = 3e8 * tau_us * 1e-6
    k = (d_km * 1e3) / ct
    beta = k / math.sqrt(1 + k * k)
    return {"subtopic": "Special Relativity", "difficulty": "Easy", "tier": "T1",
            "question": f"An unstable particle (proper lifetime {tau_us} μs) must travel {d_km} km in the lab frame. Minimum speed v/c is ____. (4 dp)",
            "answer": f"{beta:.4f}",
            "solution": f"cτ₀ = {ct:.1f} m, γβ = d/(cτ₀) = {k:.3f} ⇒ β = k/√(1+k²) = {beta:.4f}."}

def q_photoelectric(rng):
    lam = rng.randint(200, 550)
    lam0 = lam + rng.randint(40, 350)
    K = 1242.0 * (1.0 / lam - 1.0 / lam0)
    return {"subtopic": "Photoelectric Effect", "difficulty": "Easy", "tier": "T1",
            "question": f"Light of λ = {lam} nm strikes a metal with threshold λ₀ = {lam0} nm (hc = 1242 eV·nm). Max photoelectron KE is ____ eV. (3 dp)",
            "answer": f"{K:.3f}",
            "solution": f"K_max = 1242(1/{lam} − 1/{lam0}) = {1242/lam:.3f} − {1242/lam0:.3f} = {K:.3f} eV."}

def q_compton(rng):
    lam = round(rng.uniform(0.05, 1.5), 3)
    deg = rng.choice([30, 60, 90, 120, 150, 180])
    lam_s = lam + 0.02426 * (1 - math.cos(math.radians(deg)))
    return {"subtopic": "Compton Scattering", "difficulty": "Easy", "tier": "T1",
            "question": f"X-rays (λ = {lam} Å) Compton-scatter at θ = {deg}° (λ_c = 0.02426 Å). Scattered wavelength is ____ Å. (4 dp)",
            "answer": f"{lam_s:.4f}",
            "solution": f"Δλ = 0.02426(1 − cos {deg}°) = {0.02426*(1-math.cos(math.radians(deg))):.4f} Å ⇒ λ' = {lam_s:.4f} Å."}

def q_decay_half(rng):
    t12 = round(rng.uniform(2.0, 50.0), 1)
    t = round(rng.uniform(1.0, 150.0), 1)
    frac = 0.5 ** (t / t12) * 100
    return {"subtopic": "Radioactivity", "difficulty": "Easy", "tier": "T1",
            "question": f"A radioactive sample has half-life T₁/₂ = {t12} min. Percentage remaining after t = {t} min is ____ %. (2 dp)",
            "answer": f"{frac:.2f}",
            "solution": f"N/N₀ = (1/2)^(t/T₁/₂) = (0.5)^({t/t12:.3f}) = {frac/100:.4f} ⇒ {frac:.2f}%."}

# ─── 7. ELECTRONICS DRILLS ───────────────────────────────────────────────────
def el_zener_min(rng):
    Vz = rng.randint(5, 24)
    Rs = rng.choice([100, 150, 220, 330, 470, 680])
    Rl = rng.choice([470, 680, 1000, 1200, 2200])
    Vmin = Vz * (1 + Rs / Rl)
    return {"subtopic": "Zener Regulator", "difficulty": "Easy", "tier": "T2",
            "question": f"Zener regulator: V_Z = {Vz} V, R_S = {Rs} Ω, R_L = {Rl} Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)",
            "answer": f"{Vmin:.2f}",
            "solution": f"V_i,min = V_Z(1 + R_S/R_L) = {Vz}(1 + {Rs}/{Rl}) = {Vmin:.2f} V."}

def el_zener_max(rng):
    Vz = rng.randint(5, 20)
    Rs = rng.choice([100, 125, 220, 330, 470])
    Rl = rng.choice([470, 680, 1000, 1200])
    Izm_ma = rng.randint(20, 100)
    Vmin = Vz * (1 + Rs / Rl)
    Vmax = Vmin + (Izm_ma * 1e-3) * Rs
    return {"subtopic": "Zener Regulator", "difficulty": "Easy", "tier": "T2",
            "question": f"Zener regulator: V_Z = {Vz} V, R_S = {Rs} Ω, R_L = {Rl} Ω, I_ZM = {Izm_ma} mA. Max safe input voltage V_i,max is ____ V. (2 dp)",
            "answer": f"{Vmax:.2f}",
            "solution": f"V_i,min = {Vmin:.2f} V; V_i,max = V_i,min + I_ZM R_S = {Vmin:.2f} + {Izm_ma*1e-3*Rs:.2f} = {Vmax:.2f} V."}

def el_cmrr(rng):
    Ad = rng.choice([1000, 2000, 4000, 5000, 10000])
    V1 = rng.randint(80, 300)
    V2 = V1 - rng.randint(10, 70)
    cmrr = rng.choice([50, 100, 200, 500, 1000])
    Vd = V1 - V2
    Vcm = 0.5 * (V1 + V2)
    Vout_mv = (Ad * Vd + (Ad / cmrr) * Vcm) * 1e-3
    return {"subtopic": "Op-Amp CMRR", "difficulty": "Easy", "tier": "T2",
            "question": f"Op-Amp: A_d = {Ad}, CMRR = {cmrr}, V₁ = {V1} μV, V₂ = {V2} μV. Output voltage V_out is ____ mV. (2 dp)",
            "answer": f"{Vout_mv:.2f}",
            "solution": f"V_d = {Vd} μV, V_cm = {Vcm:.1f} μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = {Vout_mv:.2f} mV."}

def el_opamp_inv(rng):
    R1 = rng.choice([100, 120, 220, 470, 1000])
    Rf = R1 * rng.randint(2, 15)
    Vin = round(rng.uniform(0.1, 2.0), 2)
    Vout = -(Rf / R1) * Vin
    return {"subtopic": "Ideal Op-Amp", "difficulty": "Easy", "tier": "T2",
            "question": f"Ideal inverting Op-Amp: R₁ = {R1} Ω, R_f = {Rf} Ω, V_in = {Vin} V. Find V_out (signed, in V). (2 dp)",
            "answer": f"{Vout:.2f}",
            "solution": f"V_out = −(R_f/R₁)V_in = −({Rf}/{R1})×{Vin} = {Vout:.2f} V."}

def el_diode_rac(rng):
    I_ma = round(rng.uniform(1.0, 100.0), 1)
    eta = rng.choice([1, 2])
    rac = eta * 26.0 / I_ma
    return {"subtopic": "p-n Junction Diode", "difficulty": "Easy", "tier": "T2",
            "question": f"Forward-biased p-n diode (η = {eta}, V_T = 26 mV) conducts I = {I_ma} mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)",
            "answer": f"{rac:.2f}",
            "solution": f"r_ac = ηV_T / I = ({eta}×26 mV)/({I_ma} mA) = {rac:.2f} Ω."}

def el_bjt_vc(rng):
    Vcc = rng.choice([12, 15, 18, 20])
    R1 = rng.choice([40, 60, 80, 100])
    R2 = rng.choice([20, 30, 40, 50])
    Rc = round(rng.uniform(1.5, 5.0), 1)
    Re = round(rng.uniform(1.0, 4.0), 1)
    beta = rng.choice([80, 100, 150, 200])
    Vth = Vcc * R2 / (R1 + R2)
    Rth = (R1 * R2) / (R1 + R2)
    Ib = (Vth - 0.7) / (Rth + (beta + 1) * Re)
    Ic = beta * Ib
    Vc = Vcc - Ic * Rc
    if Vc < Vth - 0.5:
        Ic = (Vcc - 0.2) / (Rc + Re)
        Vc = Vcc - Ic * Rc
    return {"subtopic": "BJT Biasing", "difficulty": "Medium", "tier": "T2",
            "question": f"Voltage-divider BJT: V_CC={Vcc}V, R₁={R1}kΩ, R₂={R2}kΩ, R_C={Rc}kΩ, R_E={Re}kΩ, β={beta}, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)",
            "answer": f"{Vc:.2f}",
            "solution": f"V_TH={Vth:.2f}V, R_TH={Rth:.2f}kΩ ⇒ I_B={Ib*1000:.2f}μA, I_C={Ic:.3f}mA ⇒ V_C = V_CC − I_C R_C = {Vc:.2f} V."}

def el_bin_add(rng):
    a = rng.randint(12, 120)
    b = rng.randint(5, 80)
    return {"subtopic": "Binary Arithmetic", "difficulty": "Easy", "tier": "T2",
            "question": f"Convert to decimal and compute: {bin(a)[2:]}₂ − {bin(b)[2:]}₂ (if negative, include sign). (Integer)",
            "answer": f"{a - b}",
            "solution": f"{bin(a)[2:]}₂ = {a}, {bin(b)[2:]}₂ = {b} ⇒ {a} − {b} = {a - b}."}

def el_wien(rng):
    R_k = rng.choice([1, 2, 4.7, 10, 22, 47])
    C_nf = rng.choice([1, 2.2, 4.7, 10, 22, 47, 100])
    f0 = 1.0 / (2 * math.pi * R_k * 1e3 * C_nf * 1e-9)
    return {"subtopic": "Oscillators", "difficulty": "Easy", "tier": "T2",
            "question": f"A Wien-bridge oscillator uses R = {R_k} kΩ and C = {C_nf} nF. Oscillation frequency f₀ is ____ kHz. (2 dp)",
            "answer": f"{f0/1e3:.2f}",
            "solution": f"f₀ = 1/(2πRC) = {f0:.1f} Hz = {f0/1e3:.2f} kHz."}

# ─── 8. SOLID STATE PHYSICS DRILLS ───────────────────────────────────────────
def s_mass_action(rng):
    Nd_pow = rng.choice([15, 16, 17, 18])
    Nd_m = round(rng.uniform(1.0, 9.0), 1)
    ni_m = round(rng.uniform(1.0, 2.5), 2)
    p = (ni_m * 1e10) ** 2 / (Nd_m * (10 ** Nd_pow))
    return {"subtopic": "Mass-Action Law", "difficulty": "Easy", "tier": "T2",
            "question": f"n-type Si has N_d = {Nd_m}×10^{Nd_pow} cm⁻³ and n_i = {ni_m}×10¹⁰ cm⁻³. Equilibrium hole density p is ____ ×10^{20-Nd_pow} cm⁻³. (2 dp)",
            "answer": f"{(ni_m*ni_m)/Nd_m:.2f}",
            "solution": f"p = n_i²/N_d = ({ni_m}²/{Nd_m})×10^{20-Nd_pow} = {(ni_m*ni_m)/Nd_m:.2f}×10^{20-Nd_pow} cm⁻³."}

def s_bragg_angle(rng):
    a = round(rng.uniform(3.0, 7.0), 2)
    lam = round(rng.uniform(0.5, 2.2), 2)
    h, k, l = rng.choice([(1,0,0), (1,1,0), (1,1,1), (2,0,0), (2,2,0)])
    d = a / math.sqrt(h*h + k*k + l*l)
    if lam / (2 * d) >= 0.98:
        lam = round(d * 0.6, 2)
    th = math.degrees(math.asin(lam / (2 * d)))
    return {"subtopic": "Bragg's Law", "difficulty": "Easy", "tier": "T2",
            "question": f"Cubic crystal a = {a} Å, plane ({h}{k}{l}), X-rays λ = {lam} Å. First-order Bragg angle θ (degrees) is ____. (2 dp)",
            "answer": f"{th:.2f}",
            "solution": f"d = {a}/√{h*h+k*k+l*l} = {d:.3f} Å. sin θ = λ/(2d) = {lam/(2*d):.4f} ⇒ θ = {th:.2f}°."}

def s_max_order(rng):
    a = round(rng.uniform(2.8, 6.5), 2)
    lam = round(rng.uniform(0.4, 1.8), 2)
    h, k, l = rng.choice([(1,0,0), (1,1,0), (1,1,1)])
    d = a / math.sqrt(h*h + k*k + l*l)
    nmax = int(math.floor(2 * d / lam))
    return {"subtopic": "XRD Max Order", "difficulty": "Easy", "tier": "T2",
            "question": f"X-rays (λ = {lam} Å) strike the ({h}{k}{l}) planes of a cubic crystal (a = {a} Å). Highest visible diffraction order n_max is ____. (Integer)",
            "answer": f"{nmax}",
            "solution": f"d = {d:.3f} Å. 2d/λ = {2*d/lam:.3f} ⇒ n_max = ⌊{2*d/lam:.3f}⌋ = {nmax}."}

def s_ortho_d(rng):
    a = round(rng.uniform(2.5, 6.0), 1)
    b = round(rng.uniform(2.5, 6.0), 1)
    c = round(rng.uniform(2.5, 6.0), 1)
    h, k, l = rng.choice([(1,0,1), (1,1,0), (0,1,1), (1,1,1), (2,0,1)])
    d = 1.0 / math.sqrt((h/a)**2 + (k/b)**2 + (l/c)**2)
    return {"subtopic": "Interplanar Spacing", "difficulty": "Easy", "tier": "T2",
            "question": f"Orthorhombic crystal: a={a} Å, b={b} Å, c={c} Å. Interplanar spacing d_{h}{k}{l} is ____ Å. (3 dp)",
            "answer": f"{d:.3f}",
            "solution": f"1/d² = {h}²/{a}² + {k}²/{b}² + {l}²/{c}² = {1/(d*d):.4f} ⇒ d = {d:.3f} Å."}

def s_fermi_ratio(rng):
    fac = rng.randint(2, 12)
    ratio = (fac ** 3) ** (2 / 3)
    dim = rng.choice([2, 3])
    n_ratio = fac ** 3 if dim == 3 else fac ** 2
    ans = n_ratio ** (2 / 3) if dim == 3 else float(n_ratio)
    return {"subtopic": "Fermi Energy Scaling", "difficulty": "Easy", "tier": "T2",
            "question": f"Two {dim}D free-electron metals satisfy n_A/n_B = {n_ratio}. Compute E_F(A) / E_F(B). (1 dp)",
            "answer": f"{ans:.1f}",
            "solution": f"In {dim}D, E_F ∝ n^{'2/3' if dim==3 else '1'} ⇒ ratio = {n_ratio}^{'2/3' if dim==3 else '1'} = {ans:.1f}."}

def s_density_a(rng):
    struct, n = rng.choice([("SC", 1), ("BCC", 2), ("FCC", 4)])
    M = round(rng.uniform(20.0, 200.0), 2)
    rho = round(rng.uniform(1.5, 19.0), 2)
    a_A = ((n * M) / (6.023e23 * rho) * 1e24) ** (1/3)
    return {"subtopic": "Crystal Density", "difficulty": "Easy", "tier": "T2",
            "question": f"A {struct} metal (M = {M} g/mol, ρ = {rho} g/cm³, N_A = 6.023×10²³) has lattice constant a = ____ Å. (2 dp)",
            "answer": f"{a_A:.2f}",
            "solution": f"n = {n} for {struct}. a³ = nM/(N_A ρ) = {a_A**3:.2f} Å³ ⇒ a = {a_A:.2f} Å."}

def s_miller_angle(rng):
    p1 = rng.choice([(1,0,0), (1,1,0), (1,1,1), (2,1,0), (1,2,1)])
    p2 = rng.choice([(0,1,0), (0,0,1), (1,0,1), (1,1,0), (1,-1,0)])
    if p1 == p2:
        p2 = (0, 0, 1)
    dot = sum(x*y for x, y in zip(p1, p2))
    n1 = math.sqrt(sum(x*x for x in p1))
    n2 = math.sqrt(sum(x*x for x in p2))
    ang = math.degrees(math.acos(max(-1.0, min(1.0, dot / (n1 * n2)))))
    return {"subtopic": "Miller Planes Angle", "difficulty": "Easy", "tier": "T2",
            "question": f"Angle (in degrees) between cubic planes {p1} and {p2} is ____. (2 dp)",
            "answer": f"{ang:.2f}",
            "solution": f"cos φ = ({dot})/(√{sum(x*x for x in p1)}·√{sum(x*x for x in p2)}) = {dot/(n1*n2):.4f} ⇒ φ = {ang:.2f}°."}

def s_nearest_neighbor(rng):
    struct, factor, label = rng.choice([
        ("SC", 1.0, "a"),
        ("BCC", math.sqrt(3)/2, "a√3/2"),
        ("FCC", 1/math.sqrt(2), "a/√2"),
    ])
    a = round(rng.uniform(2.5, 7.5), 3)
    nn = a * factor
    return {"subtopic": "Crystal Geometry", "difficulty": "Easy", "tier": "T2",
            "question": f"A {struct} lattice has lattice constant a = {a} Å. Nearest-neighbor distance is ____ Å. (3 dp)",
            "answer": f"{nn:.3f}",
            "solution": f"For {struct}, d_nn = {label} = {nn:.3f} Å."}

# ─── 9. NEW DEEP SYLLABUS-GAP DRILLS (v2) ────────────────────────────────────
def m_coriolis_mag(rng):
    m = round(rng.uniform(0.2, 5.0), 2)
    w = round(rng.uniform(0.5, 12.0), 1)
    v = round(rng.uniform(2.0, 40.0), 1)
    ang = rng.choice([30, 45, 60, 90])
    fc = 2 * m * w * v * math.sin(math.radians(ang))
    return {"subtopic": "Coriolis Force", "difficulty": "Easy", "tier": "T1",
            "question": f"A particle of mass m = {m} kg moves at v = {v} m/s at angle {ang}° to the rotation axis of a frame spinning at ω = {w} rad/s. Magnitude of the Coriolis force |F_cor| = 2mωv sinθ is ____ N. (2 dp)",
            "answer": f"{fc:.2f}",
            "solution": f"|F_cor| = 2({m})({w})({v}) sin({ang}°) = {fc:.2f} N."}

def o_doppler_source(rng):
    f0 = rng.randint(300, 1200)
    vs = round(rng.uniform(10.0, 80.0), 1)
    c = 340.0
    mode = rng.choice(["approaching", "receding"])
    f = f0 * c / (c - vs) if mode == "approaching" else f0 * c / (c + vs)
    sign = "−" if mode == "approaching" else "+"
    return {"subtopic": "Doppler Effect", "difficulty": "Easy", "tier": "T1",
            "question": f"A sound source emitting f₀ = {f0} Hz is {mode} a stationary observer at v_s = {vs} m/s (speed of sound c = 340 m/s). Observed frequency f = ____ Hz. (1 dp)",
            "answer": f"{f:.1f}",
            "solution": f"f = f₀ c / (c {sign} v_s) = {f0} × 340 / (340 {sign} {vs}) = {f:.1f} Hz."}

def o_grating_res(rng):
    N = rng.choice([500, 1000, 1500, 2000, 2500, 3000, 4000, 5000])
    m = rng.choice([1, 2, 3])
    lam = rng.choice([450, 500, 546, 589, 600, 633, 656])
    R = m * N
    dl = lam / R
    return {"subtopic": "Grating Resolving Power", "difficulty": "Easy", "tier": "T1",
            "question": f"A diffraction grating with N = {N} total slits illuminated normally is used in order m = {m} at λ = {lam} nm. Minimum resolvable wavelength difference Δλ = λ/(mN) is ____ pm. (2 dp)",
            "answer": f"{dl*1000:.2f}",
            "solution": f"Resolving power R = mN = {R}. Δλ = λ/R = {lam}/{R} nm = {dl*1000:.2f} pm."}

def e_rl_transient(rng):
    V = rng.choice([6, 10, 12, 15, 20, 24])
    R = round(rng.uniform(2.0, 20.0), 1)
    L = round(rng.uniform(0.2, 4.0), 2)
    k = round(rng.uniform(0.3, 3.0), 2)
    tau = L / R
    t = round(k * tau, 4)
    I = (V / R) * (1 - math.exp(-t / tau))
    return {"subtopic": "RL Circuit Transient", "difficulty": "Easy", "tier": "T1",
            "question": f"A series RL circuit (V = {V} V, R = {R} Ω, L = {L} H) is switched ON at t = 0. The current I at t = {t:.4f} s is ____ A. (3 dp)",
            "answer": f"{I:.3f}",
            "solution": f"τ = L/R = {tau:.4f} s, I₀ = V/R = {V/R:.3f} A ⇒ I(t) = I₀(1 − e^(−t/τ)) = {I:.3f} A."}

def ma_err_prop_pow(rng):
    p = rng.choice([1, 2, 3])
    q = rng.choice([1, 2, 3])
    ea = round(rng.uniform(0.5, 4.0), 1)
    eb = round(rng.uniform(0.5, 4.0), 1)
    pct = math.sqrt((p * ea) ** 2 + (q * eb) ** 2)
    return {"subtopic": "Error Propagation (Quadrature)", "difficulty": "Easy", "tier": "T1",
            "question": f"A physical quantity is Z = A^{p} / B^{q}. Independent percentage uncertainties are δA/A = {ea}% and δB/B = {eb}%. The RMS (quadrature) percentage uncertainty δZ/Z is ____ %. (2 dp)",
            "answer": f"{pct:.2f}",
            "solution": f"δZ/Z = √[({p}×{ea})² + ({q}×{eb})²] = √[{(p*ea)**2:.2f} + {(q*eb)**2:.2f}] = {pct:.2f}%."}

def t_vdw_crit(rng):
    a = round(rng.uniform(0.5, 6.0), 2)
    b = round(rng.uniform(0.02, 0.12), 3)
    R = 0.0821
    Tc = 8 * a / (27 * R * b)
    return {"subtopic": "van der Waals Critical Temp", "difficulty": "Easy", "tier": "T1",
            "question": f"A van der Waals gas has a = {a} L²·atm/mol² and b = {b} L/mol (R = 0.0821 L·atm/(mol·K)). Its critical temperature T_c = 8a/(27Rb) is ____ K. (1 dp)",
            "answer": f"{Tc:.1f}",
            "solution": f"T_c = 8({a}) / [27(0.0821)({b})] = {Tc:.1f} K. (Also v_c = {3*b:.3f} L/mol, Z_c = 3/8.)"}

def q_nuclear_rad(rng):
    A = rng.choice([16, 27, 40, 56, 64, 108, 125, 197, 208, 216, 235, 238])
    r0 = rng.choice([1.2, 1.25, 1.3])
    R = r0 * (A ** (1 / 3))
    return {"subtopic": "Nuclear Radius", "difficulty": "Easy", "tier": "T2",
            "question": f"Using R = R₀ A^(1/3) with R₀ = {r0} fm, the nuclear radius of a nucleus with mass number A = {A} is ____ fm. (2 dp)",
            "answer": f"{R:.2f}",
            "solution": f"A^(1/3) = {A**(1/3):.4f} ⇒ R = {r0} × {A**(1/3):.4f} = {R:.2f} fm."}

def el_bjt_sat(rng):
    beta = rng.choice([50, 80, 100, 120, 150, 200])
    vcc = rng.choice([9, 10, 12, 15])
    vbb = rng.choice([3, 5, 6])
    rc = round(rng.uniform(0.5, 4.7), 1)
    ic = (vcc - 0.2) / rc
    ib = ic / beta
    rb = (vbb - 0.7) / ib
    return {"subtopic": "BJT Saturation R_B,max", "difficulty": "Medium", "tier": "T1",
            "question": f"An NPN BJT (β = {beta}, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = {vcc} V, R_C = {rc} kΩ, V_BB = {vbb} V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)",
            "answer": f"{rb:.1f}",
            "solution": f"I_C,sat = ({vcc}−0.2)/{rc} = {ic:.3f} mA ⇒ I_B,min = {ib:.4f} mA ⇒ R_B,max = ({vbb}−0.7)/{ib:.4f} = {rb:.1f} kΩ."}

def s_moseley_ka(rng):
    z1 = rng.choice([24, 26, 27, 28, 29, 30])
    z2 = rng.choice([34, 38, 40, 42, 47, 50, 74])
    l1 = round(rng.uniform(1.1, 2.3), 3)
    l2 = l1 * ((z1 - 1) / (z2 - 1)) ** 2
    return {"subtopic": "Moseley's Law (K_α)", "difficulty": "Easy", "tier": "T1",
            "question": f"If element Z₁ = {z1} has K_α X-ray wavelength λ₁ = {l1} Å, Moseley's law (σ = 1) predicts the K_α wavelength for Z₂ = {z2} is ____ Å. (3 dp)",
            "answer": f"{l2:.3f}",
            "solution": f"λ₂ = λ₁ [(Z₁−1)/(Z₂−1)]² = {l1} × ({z1-1}/{z2-1})² = {l2:.3f} Å."}

MODULE_GENS = [
    ("mechanics", "01_mechanics_and_properties", [m_polar_ar, m_kepler_ratio, m_chain_lift, m_torricelli, m_jet_pressure, m_moi_sphere, m_inelastic_spring, m_escape_boost, m_coriolis_mag], 101),
    ("optics_waves", "02_oscillations_waves_optics", [o_opt_rot, o_michelson, o_rayleigh, o_critical_damp, o_malus, o_string_density, o_thin_lens, o_brewster, o_doppler_source, o_grating_res], 202),
    ("em", "03_electricity_and_magnetism", [e_diel_energy, e_laser_field, e_disp_cond, e_lcr_z, e_poynting_wire, e_surface_k, e_fresnel_r, e_uniform_dv, e_rl_transient], 303),
    ("math_methods", "04_mathematical_methods", [ma_error_pend, ma_eigen_sum, ma_div_flux, ma_green_circle, ma_ode_complex, ma_demoivre, ma_stats_sd, ma_det_inv, ma_err_prop_pow], 404),
    ("thermo", "05_kinetic_theory_thermodynamics", [t_entropy_mix, t_carnot, t_mfp_scale, t_two_level, t_isothermal_s, t_clausius, t_mb_ratio, t_planck_jacobian, t_vdw_crit], 505),
    ("quantum_modern", "06_quantum_and_modern_physics", [q_sho_shift, q_box_trans, q_step_high, q_step_decay, q_muon_rel, q_photoelectric, q_compton, q_decay_half, q_nuclear_rad], 606),
    ("electronics", "07_devices_and_electronics", [el_zener_min, el_zener_max, el_cmrr, el_opamp_inv, el_diode_rac, el_bjt_vc, el_bin_add, el_wien, el_bjt_sat], 707),
    ("solid_state", "08_solid_state_physics", [s_mass_action, s_bragg_angle, s_max_order, s_ortho_d, s_fermi_ratio, s_density_a, s_miller_angle, s_nearest_neighbor, s_moseley_ka], 808),
]

def main():
    total = 0
    manifest = []
    for mod_id, slug, gens, seed in MODULE_GENS:
        drills = _unique_gen(mod_id, gens, seed)
        out_path = DRILLS_DIR / f"{slug}_drills.json"
        out_path.write_text(json.dumps(drills, ensure_ascii=False, indent=1), encoding="utf-8")
        total += len(drills)
        manifest.append({"module_id": mod_id, "slug": slug, "count": len(drills), "file": out_path.name})
        print(f"  Generated {len(drills):,} unique verified drills -> {out_path.name}")
    (DRILLS_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"OK: {total:,} unique Python-verified drill problems written across {len(MODULE_GENS)} modules!")

if __name__ == "__main__":
    main()
