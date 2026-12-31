# -*- coding: utf-8 -*-
"""
Extra 30 Publication-Grade Scientific SVG Diagrams for IIT JAM 2027 Physics (v3).
Brings total SVG library from 29 -> 59 diagrams so virtually every applicable
question in the 224-Q Bank & Dual-Mode Notes has a crisp visual diagram!
"""

def _svg(w, h, title, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="100%" style="max-width:{w}px;height:auto;display:block;margin:10px auto;'
        f'background:#ffffff;border:1px solid #dfdace;border-radius:8px;padding:6px;" '
        f'role="img" aria-label="{title}">'
        f'<title>{title}</title>'
        f'<style>'
        f'text{{font-family:Georgia,"Segoe UI",sans-serif;fill:#1e293b;}}'
        f'.lbl{{font-size:11.5px;font-weight:700;fill:#0f172a;}}'
        f'.sm{{font-size:10.5px;fill:#475569;}}'
        f'.eq{{font-size:11px;font-weight:700;fill:#1d4ed8;}}'
        f'.ax{{stroke:#64748b;stroke-width:1.4;fill:none;}}'
        f'.cv{{stroke:#1d4ed8;stroke-width:2.3;fill:none;stroke-linecap:round;}}'
        f'.cv2{{stroke:#dc2626;stroke-width:2;fill:none;stroke-dasharray:5,3;}}'
        f'.ok{{stroke:#059669;stroke-width:2.1;fill:none;}}'
        f'</style>'
        f'{body}</svg>'
    )

def svg_circ_vel_dv():
    return _svg(460, 210, "Circular Motion Velocity Change P to Q", '''
    <defs>
      <marker id="ahB" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#1d4ed8"/></marker>
      <marker id="ahR" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#dc2626"/></marker>
      <marker id="ahG" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#059669"/></marker>
    </defs>
    <!-- Left: Circle P -> Q -->
    <text x="115" y="18" text-anchor="middle" class="lbl">Circular Path (Speed v constant)</text>
    <circle cx="115" cy="118" r="64" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.6"/>
    <circle cx="115" cy="118" r="3" fill="#0f172a"/><text x="104" y="132" class="sm">O</text>
    <line x1="115" y1="118" x2="179" y2="118" stroke="#475569" stroke-width="1.4" stroke-dasharray="4,3"/>
    <line x1="115" y1="118" x2="147" y2="62.6" stroke="#475569" stroke-width="1.4" stroke-dasharray="4,3"/>
    <path d="M137,118 A22,22 0 0,0 126,99" fill="none" stroke="#b45309" stroke-width="1.8"/>
    <text x="140" y="109" class="sm" style="fill:#b45309;font-weight:700">θ</text>
    <circle cx="179" cy="118" r="4" fill="#1d4ed8"/><text x="186" y="122" class="lbl">P</text>
    <circle cx="147" cy="62.6" r="4" fill="#dc2626"/><text x="150" y="55" class="lbl">Q</text>
    <line x1="179" y1="118" x2="179" y2="64" stroke="#1d4ed8" stroke-width="2.3" marker-end="url(#ahB)"/>
    <text x="186" y="88" class="eq">v_P</text>
    <line x1="147" y1="62.6" x2="100" y2="35.6" stroke="#dc2626" stroke-width="2.3" marker-end="url(#ahR)"/>
    <text x="72" y="42" class="sm" style="fill:#dc2626;font-weight:700">v_Q</text>
    <!-- Right: Tail-to-tail triangle -->
    <text x="345" y="18" text-anchor="middle" class="lbl">Tail-to-Tail Vector Triangle</text>
    <line x1="350" y1="168" x2="350" y2="68" stroke="#1d4ed8" stroke-width="2.3" marker-end="url(#ahB)"/>
    <line x1="350" y1="168" x2="264" y2="118" stroke="#dc2626" stroke-width="2.3" marker-end="url(#ahR)"/>
    <line x1="350" y1="68" x2="264" y2="118" stroke="#059669" stroke-width="2.5" marker-end="url(#ahG)"/>
    <path d="M350,140 A28,28 0 0,0 326,154" fill="none" stroke="#b45309" stroke-width="1.8"/>
    <text x="328" y="142" class="sm" style="fill:#b45309;font-weight:700">θ</text>
    <text x="360" y="122" class="eq">v_P (v)</text>
    <text x="274" y="158" class="sm" style="fill:#dc2626;font-weight:700">v_Q (v)</text>
    <text x="236" y="75" class="sm" style="fill:#059669;font-weight:700">Δv = v_Q − v_P</text>
    <text x="345" y="196" text-anchor="middle" class="eq">|Δv| = 2v sin(θ/2)</text>
    ''')

def svg_kepler_ellipse():
    return _svg(440, 195, "Kepler Elliptical Orbit Geometry", '''
    <text x="220" y="18" text-anchor="middle" class="lbl">Elliptical Orbit — Energy &amp; Angular Momentum Conservation</text>
    <ellipse cx="220" cy="102" rx="145" ry="66" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2.2"/>
    <line x1="65" y1="102" x2="375" y2="102" class="ax" stroke-dasharray="4,3"/>
    <circle cx="305" cy="102" r="9" fill="#f59e0b" stroke="#b45309" stroke-width="1.6"/>
    <text x="305" y="124" text-anchor="middle" class="sm" style="font-weight:700">Sun (F)</text>
    <circle cx="365" cy="102" r="4.5" fill="#dc2626"/><text x="372" y="96" class="sm" style="fill:#dc2626;font-weight:700">P (r_p)</text>
    <circle cx="75" cy="102" r="4.5" fill="#059669"/><text x="45" y="96" class="sm" style="fill:#059669;font-weight:700">A (r_a)</text>
    <line x1="365" y1="102" x2="365" y2="52" stroke="#dc2626" stroke-width="2.2"/>
    <text x="372" y="64" class="sm" style="fill:#dc2626;font-weight:700">v_p (max)</text>
    <line x1="75" y1="102" x2="75" y2="130" stroke="#059669" stroke-width="2.2"/>
    <text x="28" y="132" class="sm" style="fill:#059669;font-weight:700">v_a (min)</text>
    <line x1="220" y1="102" x2="305" y2="102" stroke="#1e293b" stroke-width="1.8"/>
    <text x="262" y="95" text-anchor="middle" class="sm">ae</text>
    <text x="145" y="95" text-anchor="middle" class="sm">semi-major axis a</text>
    <text x="220" y="185" text-anchor="middle" class="eq">r_p = a(1−e)  |  r_a = a(1+e)  |  v_p / v_a = (1+e)/(1−e)  |  T² ∝ a³</text>
    ''')

def svg_eff_potential():
    return _svg(430, 195, "Effective Potential U_eff(r)", '''
    <text x="215" y="18" text-anchor="middle" class="lbl">Effective Potential U_eff(r) = L²/(2mr²) − GMm/r</text>
    <line x1="48" y1="92" x2="400" y2="92" class="ax"/>
    <line x1="48" y1="26" x2="48" y2="176" class="ax"/>
    <text x="394" y="106" class="sm">r</text><text x="20" y="34" class="sm">U_eff</text>
    <path d="M62,28 Q78,162 118,158 T230,114 Q310,98 392,95" class="cv"/>
    <line x1="48" y1="130" x2="380" y2="130" stroke="#059669" stroke-width="1.5" stroke-dasharray="5,3"/>
    <text x="315" y="125" class="sm" style="fill:#059669">Bound (E &lt; 0)</text>
    <line x1="48" y1="68" x2="380" y2="68" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="5,3"/>
    <text x="312" y="63" class="sm" style="fill:#dc2626">Hyperbola (E &gt; 0)</text>
    <circle cx="118" cy="158" r="4.5" fill="#1d4ed8"/>
    <line x1="118" y1="158" x2="118" y2="92" stroke="#1d4ed8" stroke-width="1.1" stroke-dasharray="3,2"/>
    <text x="118" y="86" text-anchor="middle" class="eq">r₀</text>
    <text x="118" y="175" text-anchor="middle" class="sm">Circular orbit min (U_eff' = 0)</text>
    <text x="280" y="160" class="sm">E = 0 → Parabola (escape)</text>
    ''')

def svg_torricelli_jet():
    return _svg(420, 195, "Torricelli Tank Jet Trajectory", '''
    <text x="210" y="18" text-anchor="middle" class="lbl">Torricelli's Law &amp; Horizontal Jet Range</text>
    <rect x="60" y="42" width="90" height="122" fill="#dbeafe" stroke="#1e3a8a" stroke-width="2"/>
    <line x1="35" y1="164" x2="395" y2="164" stroke="#334155" stroke-width="2.2"/>
    <rect x="148" y="114" width="6" height="8" fill="#ffffff"/>
    <path d="M150,118 Q250,118 335,164" class="cv" stroke="#0284c7"/>
    <line x1="46" y1="42" x2="46" y2="164" stroke="#475569" stroke-width="1.3"/>
    <text x="30" y="106" class="sm">H</text>
    <line x1="162" y1="118" x2="162" y2="164" stroke="#b45309" stroke-width="1.3"/>
    <text x="167" y="144" class="sm" style="fill:#b45309">h₁</text>
    <line x1="162" y1="42" x2="162" y2="118" stroke="#dc2626" stroke-width="1.3"/>
    <text x="167" y="82" class="sm" style="fill:#dc2626">H−h₁</text>
    <line x1="150" y1="176" x2="335" y2="176" stroke="#059669" stroke-width="1.6"/>
    <text x="242" y="190" text-anchor="middle" class="eq">v = √[2g(H−h₁)]  |  Range D = 2√[h₁(H−h₁)]</text>
    <text x="285" y="128" class="sm">Max D = H at h₁ = H/2</text>
    ''')

def svg_collision_2d():
    return _svg(420, 185, "2D Elastic Collision Momentum Conservation", '''
    <defs><marker id="ac2" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#1d4ed8"/></marker></defs>
    <text x="210" y="18" text-anchor="middle" class="lbl">2D Equal-Mass Elastic Collision → θ₁ + θ₂ = 90°</text>
    <line x1="35" y1="100" x2="385" y2="100" class="ax" stroke-dasharray="4,3"/>
    <circle cx="170" cy="100" r="10" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
    <line x1="65" y1="100" x2="156" y2="100" stroke="#1d4ed8" stroke-width="2.4" marker-end="url(#ac2)"/>
    <text x="108" y="90" text-anchor="middle" class="eq">m, u₁</text>
    <line x1="176" y1="93" x2="275" y2="42" stroke="#059669" stroke-width="2.2"/>
    <text x="260" y="38" class="sm" style="fill:#059669;font-weight:700">v₁ (θ₁)</text>
    <line x1="176" y1="107" x2="245" y2="158" stroke="#dc2626" stroke-width="2.2"/>
    <text x="248" y="162" class="sm" style="fill:#dc2626;font-weight:700">v₂ (θ₂)</text>
    <path d="M206,100 A36,36 0 0,0 198,82" fill="none" stroke="#059669" stroke-width="1.5"/>
    <path d="M202,100 A32,32 0 0,1 194,120" fill="none" stroke="#dc2626" stroke-width="1.5"/>
    <text x="210" y="178" text-anchor="middle" class="eq">m₁u₁ = m₁v₁cosθ₁ + m₂v₂cosθ₂  |  0 = m₁v₁sinθ₁ − m₂v₂sinθ₂</text>
    ''')

def svg_moi_shapes():
    return _svg(460, 175, "Standard Moment of Inertia Shapes", '''
    <text x="230" y="18" text-anchor="middle" class="lbl">Core MOI Table + Parallel Axis: I = I_cm + Md²</text>
    <!-- Ring -->
    <circle cx="65" cy="82" r="32" fill="none" stroke="#1d4ed8" stroke-width="6"/>
    <text x="65" y="135" text-anchor="middle" class="sm" style="font-weight:700">Ring</text>
    <text x="65" y="152" text-anchor="middle" class="eq">MR²</text>
    <!-- Disc -->
    <circle cx="165" cy="82" r="32" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
    <text x="165" y="135" text-anchor="middle" class="sm" style="font-weight:700">Disc / Cyl</text>
    <text x="165" y="152" text-anchor="middle" class="eq">½ MR²</text>
    <!-- Solid sphere -->
    <circle cx="270" cy="82" r="32" fill="#bfdbfe" stroke="#1e3a8a" stroke-width="2"/>
    <ellipse cx="270" cy="82" rx="32" ry="9" fill="none" stroke="#1e3a8a" stroke-width="1" stroke-dasharray="3,2"/>
    <text x="270" y="135" text-anchor="middle" class="sm" style="font-weight:700">Solid Sphere</text>
    <text x="270" y="152" text-anchor="middle" class="eq">⅖ MR²</text>
    <!-- Hollow sphere -->
    <circle cx="380" cy="82" r="32" fill="none" stroke="#dc2626" stroke-width="3.5"/>
    <ellipse cx="380" cy="82" rx="32" ry="9" fill="none" stroke="#dc2626" stroke-width="1" stroke-dasharray="3,2"/>
    <text x="380" y="135" text-anchor="middle" class="sm" style="font-weight:700">Shell</text>
    <text x="380" y="152" text-anchor="middle" class="eq">⅔ MR²</text>
    <text x="230" y="168" text-anchor="middle" class="sm">Rod: ML²/12 (center), ML²/3 (end)  |  Perp Axis (2D lamina): I_z = I_x + I_y</text>
    ''')

def svg_thin_film_wedge():
    return _svg(440, 185, "Thin Film and Wedge Interference", '''
    <text x="220" y="18" text-anchor="middle" class="lbl">Thin-Film &amp; Wedge Interference (Reflected Rays)</text>
    <rect x="45" y="82" width="350" height="44" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>
    <text x="345" y="108" class="sm" style="font-weight:700">Film (n, t)</text>
    <polyline points="110,36 160,82 210,36" fill="none" stroke="#dc2626" stroke-width="2"/>
    <polyline points="160,82 185,126 210,82 260,36" fill="none" stroke="#059669" stroke-width="2"/>
    <line x1="160" y1="62" x2="160" y2="126" class="ax" stroke-dasharray="3,2"/>
    <text x="148" y="75" class="sm">i</text><text x="166" y="105" class="sm">r</text>
    <text x="206" y="34" class="sm" style="fill:#dc2626">Ray 1 (+λ/2 shift)</text>
    <text x="275" y="45" class="sm" style="fill:#059669">Ray 2</text>
    <text x="220" y="150" text-anchor="middle" class="eq">Δ = 2nt cos r  |  Bright: 2nt cos r = (m + ½)λ  |  Dark: mλ</text>
    <text x="220" y="170" text-anchor="middle" class="sm">Wedge fringe width: β = λ / (2nθ)  (θ in radians)</text>
    ''')

def svg_standing_pipe():
    return _svg(460, 180, "Standing Waves in Closed and Open Pipes", '''
    <text x="230" y="18" text-anchor="middle" class="lbl">Standing Waves — Displacement Nodes (N) &amp; Antinodes (A)</text>
    <!-- Closed pipe left -->
    <text x="120" y="40" text-anchor="middle" class="sm" style="font-weight:700">Closed Pipe (odd harmonics: f, 3f, 5f…)</text>
    <line x1="40" y1="54" x2="200" y2="54" stroke="#334155" stroke-width="2.2"/>
    <line x1="40" y1="114" x2="200" y2="114" stroke="#334155" stroke-width="2.2"/>
    <line x1="40" y1="54" x2="40" y2="114" stroke="#334155" stroke-width="3"/>
    <path d="M40,84 Q120,50 200,62" class="cv"/>
    <path d="M40,84 Q120,118 200,106" class="cv2"/>
    <text x="40" y="130" text-anchor="middle" class="sm">N</text><text x="200" y="130" text-anchor="middle" class="sm">A</text>
    <text x="120" y="150" text-anchor="middle" class="eq">L = (2n−1)λ/4  →  f_n = (2n−1)v/4L</text>
    <!-- Open pipe right -->
    <text x="345" y="40" text-anchor="middle" class="sm" style="font-weight:700">Open Pipe (all harmonics: f, 2f, 3f…)</text>
    <line x1="265" y1="54" x2="425" y2="54" stroke="#334155" stroke-width="2.2"/>
    <line x1="265" y1="114" x2="425" y2="114" stroke="#334155" stroke-width="2.2"/>
    <path d="M265,62 Q345,106 425,62" class="cv"/>
    <path d="M265,106 Q345,62 425,106" class="cv2"/>
    <text x="265" y="130" text-anchor="middle" class="sm">A</text><text x="345" y="130" text-anchor="middle" class="sm">N</text><text x="425" y="130" text-anchor="middle" class="sm">A</text>
    <text x="345" y="150" text-anchor="middle" class="eq">L = nλ/2  →  f_n = nv/2L</text>
    <text x="230" y="170" text-anchor="middle" class="sm">Distance between adjacent N–N or A–A = λ/2  |  N–A = λ/4</text>
    ''')

def svg_newtons_rings():
    return _svg(440, 180, "Newtons Rings Air Gap Geometry", '''
    <text x="220" y="18" text-anchor="middle" class="lbl">Newton's Rings — Plano-Convex Lens on Glass Plate</text>
    <rect x="45" y="122" width="210" height="16" fill="#cbd5e1" stroke="#334155" stroke-width="1.6"/>
    <path d="M60,55 Q150,152 240,55 Z" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
    <line x1="150" y1="36" x2="150" y2="122" class="ax" stroke-dasharray="3,2"/>
    <text x="195" y="114" class="sm">t ≈ r²/(2R)</text>
    <text x="150" y="156" text-anchor="middle" class="eq">Dark: D_m² = 4mλR / n</text>
    <!-- Right concentric rings -->
    <circle cx="355" cy="92" r="52" fill="#0f172a"/>
    <circle cx="355" cy="92" r="46" fill="#ffffff"/>
    <circle cx="355" cy="92" r="39" fill="#0f172a"/>
    <circle cx="355" cy="92" r="33" fill="#ffffff"/>
    <circle cx="355" cy="92" r="24" fill="#0f172a"/>
    <circle cx="355" cy="92" r="17" fill="#ffffff"/>
    <circle cx="355" cy="92" r="8" fill="#0f172a"/>
    <text x="355" y="160" text-anchor="middle" class="sm">Dark center (reflected)</text>
    ''')

def svg_malus_brewster():
    return _svg(450, 175, "Malus Law and Brewster Angle", '''
    <text x="115" y="18" text-anchor="middle" class="lbl">Malus's Law</text>
    <line x1="25" y1="88" x2="205" y2="88" stroke="#f59e0b" stroke-width="2.2"/>
    <rect x="68" y="42" width="12" height="92" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.6"/>
    <rect x="148" y="42" width="12" height="92" fill="#dcfce7" stroke="#059669" stroke-width="1.6"/>
    <text x="45" y="78" text-anchor="middle" class="sm">I₀</text>
    <text x="114" y="78" text-anchor="middle" class="sm">I₀/2</text>
    <text x="184" y="78" text-anchor="middle" class="sm">I₀/2 cos²θ</text>
    <text x="114" y="158" text-anchor="middle" class="eq">I = I₁ cos²θ</text>
    <!-- Brewster right -->
    <text x="340" y="18" text-anchor="middle" class="lbl">Brewster's Angle</text>
    <rect x="245" y="90" width="190" height="44" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.4"/>
    <line x1="340" y1="34" x2="340" y2="142" class="ax" stroke-dasharray="3,2"/>
    <line x1="275" y1="44" x2="340" y2="90" stroke="#f59e0b" stroke-width="2.2"/>
    <line x1="340" y1="90" x2="405" y2="44" stroke="#dc2626" stroke-width="2.2"/>
    <line x1="340" y1="90" x2="372" y2="136" stroke="#059669" stroke-width="2.2"/>
    <text x="382" y="78" class="sm" style="fill:#dc2626;font-weight:700">90°</text>
    <text x="340" y="158" text-anchor="middle" class="eq">tan θ_B = n₂ / n₁  (s-polarized)</text>
    ''')

def svg_damped_shm():
    return _svg(440, 185, "Damped Harmonic Oscillator Regimes", '''
    <text x="220" y="18" text-anchor="middle" class="lbl">Damped SHM: ẍ + 2γẋ + ω₀²x = 0  (γ = b/2m)</text>
    <line x1="46" y1="100" x2="412" y2="100" class="ax"/>
    <line x1="46" y1="30" x2="46" y2="165" class="ax"/>
    <text x="410" y="114" class="sm">t</text><text x="26" y="40" class="sm">x(t)</text>
    <!-- Underdamped -->
    <path d="M46,42 Q76,42 96,138 T156,74 T216,118 T276,88 T336,106 T396,97" class="cv"/>
    <!-- Critically damped -->
    <path d="M46,42 Q98,42 150,85 T265,99 T396,100" class="ok"/>
    <!-- Overdamped -->
    <path d="M46,42 Q125,44 210,76 T396,95" class="cv2"/>
    <text x="252" y="48" class="sm" style="fill:#1d4ed8;font-weight:700">— Underdamped (γ &lt; ω₀)</text>
    <text x="252" y="64" class="sm" style="fill:#059669;font-weight:700">— Critical (γ = ω₀, b² = 4mk)</text>
    <text x="252" y="80" class="sm" style="fill:#dc2626;font-weight:700">-- Overdamped (γ &gt; ω₀)</text>
    <text x="220" y="176" text-anchor="middle" class="eq">Quality Factor Q = ω₀ / (2γ) = √(km) / b</text>
    ''')

def svg_image_charge():
    return _svg(420, 185, "Method of Images Grounded Conducting Plane", '''
    <text x="210" y="18" text-anchor="middle" class="lbl">Method of Images — Charge +q Above Grounded Plane</text>
    <rect x="200" y="34" width="12" height="122" fill="#94a3b8" stroke="#334155" stroke-width="1.5"/>
    <text x="206" y="170" text-anchor="middle" class="sm" style="font-weight:700">V = 0 (Grounded)</text>
    <circle cx="115" cy="95" r="14" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
    <text x="115" y="100" text-anchor="middle" class="lbl" style="fill:#991b1b">+q</text>
    <circle cx="297" cy="95" r="14" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2" stroke-dasharray="4,2"/>
    <text x="297" y="100" text-anchor="middle" class="lbl" style="fill:#1e3a8a">−q</text>
    <line x1="129" y1="95" x2="200" y2="95" class="ax" stroke-dasharray="3,2"/>
    <line x1="212" y1="95" x2="283" y2="95" class="ax" stroke-dasharray="3,2"/>
    <text x="165" y="88" text-anchor="middle" class="sm">d</text>
    <text x="247" y="88" text-anchor="middle" class="sm">d (image)</text>
    <text x="115" y="130" text-anchor="middle" class="sm">Real region</text>
    <text x="297" y="130" text-anchor="middle" class="sm">Fictitious image</text>
    <text x="210" y="182" text-anchor="middle" class="eq">F = −q²/(16πε₀d²)  |  U = −q²/(16πε₀d)  |  Q_ind = −q</text>
    ''')

def svg_em_wave_triad():
    return _svg(430, 185, "Electromagnetic Wave Right-Hand Triad E B k", '''
    <defs>
      <marker id="emK" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#0f172a"/></marker>
      <marker id="emE" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#1d4ed8"/></marker>
      <marker id="emB" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#dc2626"/></marker>
    </defs>
    <text x="215" y="18" text-anchor="middle" class="lbl">Plane EM Wave — E × B Points Along +k (c = E₀/B₀)</text>
    <line x1="40" y1="104" x2="395" y2="104" stroke="#0f172a" stroke-width="1.8" marker-end="url(#emK)"/>
    <text x="392" y="96" class="lbl">k̂</text>
    <path d="M40,104 Q85,32 130,104 T220,104 T310,104 T380,104" class="cv"/>
    <path d="M40,104 Q95,126 130,104 Q165,82 220,104 Q255,126 310,104 Q345,82 380,104" class="cv2"/>
    <line x1="85" y1="104" x2="85" y2="52" stroke="#1d4ed8" stroke-width="2" marker-end="url(#emE)"/>
    <text x="92" y="54" class="eq">E</text>
    <line x1="175" y1="104" x2="155" y2="136" stroke="#dc2626" stroke-width="2" marker-end="url(#emB)"/>
    <text x="142" y="146" class="sm" style="fill:#dc2626;font-weight:700">B</text>
    <text x="215" y="172" text-anchor="middle" class="eq">B = (1/c)(k̂ × E)  |  S = (E × B)/μ₀  |  I = ½ cε₀E₀²</text>
    ''')

def svg_rl_transient():
    return _svg(440, 185, "Series RL Circuit Transient Current", '''
    <text x="220" y="18" text-anchor="middle" class="lbl">Series RL Transient — I(t) = (V/R)(1 − e^(−t/τ)),  τ = L/R</text>
    <!-- Circuit left -->
    <rect x="35" y="60" width="120" height="72" fill="none" stroke="#334155" stroke-width="2"/>
    <rect x="65" y="52" width="40" height="16" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>
    <text x="85" y="64" text-anchor="middle" class="sm" style="font-weight:700">R</text>
    <rect x="115" y="80" width="48" height="28" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.6"/>
    <text x="139" y="98" text-anchor="middle" class="sm" style="font-weight:700">L</text>
    <text x="24" y="100" class="sm" style="font-weight:700">V</text>
    <text x="95" y="152" text-anchor="middle" class="sm">t = 0 switch closed</text>
    <!-- Plot right -->
    <line x1="210" y1="142" x2="412" y2="142" class="ax"/>
    <line x1="210" y1="142" x2="210" y2="42" class="ax"/>
    <line x1="210" y1="54" x2="402" y2="54" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4,3"/>
    <text x="200" y="58" text-anchor="end" class="sm">V/R</text>
    <path d="M210,142 Q240,68 398,55" class="cv"/>
    <line x1="258" y1="142" x2="258" y2="86" stroke="#059669" stroke-width="1.4" stroke-dasharray="3,2"/>
    <text x="258" y="156" text-anchor="middle" class="sm" style="fill:#059669;font-weight:700">τ = L/R</text>
    <text x="315" y="92" class="sm" style="fill:#059669">0.632 I₀</text>
    <text x="310" y="176" text-anchor="middle" class="eq">Decay: I(t) = I₀ e^(−t/τ)</text>
    ''')

def svg_concentric_shells():
    return _svg(430, 185, "Concentric Conducting Shells Potential", '''
    <text x="215" y="18" text-anchor="middle" class="lbl">Concentric Shells (R at V, 2R at 2V) → V(r) = A/r + B</text>
    <circle cx="115" cy="100" r="64" fill="#eff6ff" stroke="#1e3a8a" stroke-width="2.2"/>
    <circle cx="115" cy="100" r="32" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/>
    <text x="115" y="104" text-anchor="middle" class="sm" style="font-weight:700">R (V)</text>
    <text x="115" y="28" text-anchor="middle" class="sm" style="font-weight:700">2R (2V)</text>
    <line x1="225" y1="142" x2="405" y2="142" class="ax"/>
    <line x1="225" y1="142" x2="225" y2="42" class="ax"/>
    <line x1="225" y1="106" x2="285" y2="106" class="cv"/>
    <path d="M285,106 Q315,76 345,62" class="cv"/>
    <line x1="345" y1="62" x2="400" y2="62" class="cv"/>
    <text x="285" y="156" text-anchor="middle" class="sm">R</text>
    <text x="315" y="156" text-anchor="middle" class="sm">3R/2</text>
    <text x="345" y="156" text-anchor="middle" class="sm">2R</text>
    <text x="315" y="175" text-anchor="middle" class="eq">Not linear! V(3R/2) = 5V/3 = 1.67V</text>
    ''')

def svg_error_bell():
    return _svg(430, 180, "Gaussian Error Distribution and Propagation", '''
    <text x="215" y="18" text-anchor="middle" class="lbl">Gaussian Errors — 68% / 95% / 99.7% Rule &amp; Quadrature</text>
    <line x1="38" y1="132" x2="395" y2="132" class="ax"/>
    <path d="M45,131 Q110,130 148,90 T215,38 T282,90 Q320,130 385,131" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.2"/>
    <line x1="215" y1="38" x2="215" y2="132" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="3,2"/>
    <line x1="170" y1="66" x2="170" y2="132" stroke="#059669" stroke-width="1.3" stroke-dasharray="3,2"/>
    <line x1="260" y1="66" x2="260" y2="132" stroke="#059669" stroke-width="1.3" stroke-dasharray="3,2"/>
    <text x="215" y="147" text-anchor="middle" class="sm" style="font-weight:700">μ</text>
    <text x="170" y="147" text-anchor="middle" class="sm">μ−σ</text>
    <text x="260" y="147" text-anchor="middle" class="sm">μ+σ</text>
    <text x="215" y="102" text-anchor="middle" class="sm" style="font-weight:700">68.3%</text>
    <text x="215" y="168" text-anchor="middle" class="eq">For Z = A^p B^q:  δZ/Z = √[(p δA/A)² + (q δB/B)²]</text>
    ''')

def svg_complex_plane():
    return _svg(420, 185, "Complex Argand Plane and De Moivre", '''
    <text x="210" y="18" text-anchor="middle" class="lbl">Argand Plane — z = r e^(iθ) &amp; De Moivre's Theorem</text>
    <line x1="115" y1="98" x2="310" y2="98" class="ax"/>
    <line x1="210" y1="30" x2="210" y2="162" class="ax"/>
    <circle cx="210" cy="98" r="54" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4,3"/>
    <line x1="210" y1="98" x2="248" y2="60" stroke="#1d4ed8" stroke-width="2.4"/>
    <circle cx="248" cy="60" r="4.5" fill="#1d4ed8"/>
    <text x="260" y="57" class="eq">z = x + iy</text>
    <path d="M234,98 A24,24 0 0,0 227,81" fill="none" stroke="#b45309" stroke-width="1.6"/>
    <text x="236" y="88" class="sm" style="fill:#b45309;font-weight:700">θ</text>
    <text x="315" y="102" class="sm">Re</text><text x="216" y="38" class="sm">Im</text>
    <text x="210" y="177" text-anchor="middle" class="eq">z^n = r^n e^(inθ)  |  (1−i)/(1+i) = −i = e^(−iπ/2)</text>
    ''')

def svg_fourier_parity():
    return _svg(450, 175, "Fourier Series Even vs Odd Parity", '''
    <text x="115" y="18" text-anchor="middle" class="lbl">Even: f(−x) = f(x) → Only cos (b_n = 0)</text>
    <line x1="25" y1="100" x2="205" y2="100" class="ax"/>
    <line x1="115" y1="35" x2="115" y2="140" class="ax"/>
    <path d="M35,126 Q75,32 115,44 Q155,32 195,126" class="cv"/>
    <text x="335" y="18" text-anchor="middle" class="lbl">Odd: f(−x) = −f(x) → Only sin (a_n = 0)</text>
    <line x1="245" y1="92" x2="425" y2="92" class="ax"/>
    <line x1="335" y1="35" x2="335" y2="145" class="ax"/>
    <path d="M255,134 Q295,134 335,92 T415,50" class="cv2" stroke-dasharray="none"/>
    <text x="225" y="164" text-anchor="middle" class="eq">a₀ = (1/L)∫f dx  |  a_n = (1/L)∫f cos(nπx/L) dx  |  b_n = (1/L)∫f sin(nπx/L) dx</text>
    ''')

def svg_thermo_square():
    return _svg(400, 195, "Born Thermodynamic Square for Maxwell Relations", '''
    <text x="200" y="18" text-anchor="middle" class="lbl">Born Thermodynamic Square (S–P–T–V / U–F–G–H)</text>
    <rect x="115" y="45" width="170" height="110" fill="#f8fafc" stroke="#1d4ed8" stroke-width="2.2"/>
    <text x="102" y="48" text-anchor="end" class="lbl" style="fill:#dc2626">S</text>
    <text x="298" y="48" class="lbl" style="fill:#dc2626">P</text>
    <text x="102" y="158" text-anchor="end" class="lbl" style="fill:#059669">V</text>
    <text x="298" y="158" class="lbl" style="fill:#059669">T</text>
    <text x="200" y="40" text-anchor="middle" class="eq">H(S, P)</text>
    <text x="200" y="170" text-anchor="middle" class="eq">F(T, V)</text>
    <text x="102" y="104" text-anchor="end" class="eq">U(S, V)</text>
    <text x="298" y="104" class="eq">G(T, P)</text>
    <line x1="115" y1="45" x2="285" y2="155" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4,3"/>
    <line x1="285" y1="45" x2="115" y2="155" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4,3"/>
    <text x="200" y="188" text-anchor="middle" class="sm">Arrows: S→T and V→P  |  dU = TdS − PdV, dG = −SdT + VdP</text>
    ''')

def svg_blackbody_wien():
    return _svg(430, 185, "Planck Blackbody Radiation and Wien Shift", '''
    <text x="215" y="18" text-anchor="middle" class="lbl">Blackbody Spectrum — Wien Shift &amp; Stefan–Boltzmann Law</text>
    <line x1="46" y1="142" x2="404" y2="142" class="ax"/>
    <line x1="46" y1="142" x2="46" y2="32" class="ax"/>
    <path d="M52,141 Q78,36 125,68 T245,126 T395,140" class="cv"/>
    <path d="M52,141 Q125,84 185,102 T310,134 T395,141" class="cv2" stroke-dasharray="none"/>
    <line x1="100" y1="42" x2="100" y2="142" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="3,2"/>
    <line x1="168" y1="90" x2="168" y2="142" stroke="#dc2626" stroke-width="1.2" stroke-dasharray="3,2"/>
    <text x="128" y="48" class="eq">T₂ (hotter)</text>
    <text x="205" y="96" class="sm" style="fill:#dc2626;font-weight:700">T₁ (cooler)</text>
    <text x="398" y="156" text-anchor="end" class="sm">λ</text>
    <text x="215" y="175" text-anchor="middle" class="eq">λ_m T = 2.898×10⁻³ m·K  |  u = aT⁴  |  P/A = σT⁴</text>
    ''')

def svg_cv_low_t():
    return _svg(420, 180, "Low Temperature Specific Heat Cv/T vs T^2", '''
    <text x="210" y="18" text-anchor="middle" class="lbl">Metal Specific Heat at T ≪ Θ_D: C_V/T = γ + βT²</text>
    <line x1="58" y1="138" x2="385" y2="138" class="ax"/>
    <line x1="58" y1="138" x2="58" y2="34" class="ax"/>
    <line x1="58" y1="104" x2="345" y2="42" class="cv"/>
    <line x1="58" y1="138" x2="345" y2="76" class="cv2"/>
    <circle cx="58" cy="104" r="4" fill="#1d4ed8"/>
    <text x="48" y="106" text-anchor="end" class="eq">γ</text>
    <text x="215" y="64" class="sm" style="fill:#1d4ed8;font-weight:700">Metal (slope = β, intercept = γ)</text>
    <text x="225" y="116" class="sm" style="fill:#dc2626">Insulator (γ = 0)</text>
    <text x="378" y="152" text-anchor="end" class="sm">T²</text>
    <text x="24" y="42" class="sm">C_V/T</text>
    <text x="210" y="171" text-anchor="middle" class="eq">γT = free electrons (Sommerfeld)  |  βT³ = phonons (Debye)</text>
    ''')

def svg_compton_scatter():
    return _svg(430, 185, "Compton Scattering Geometry", '''
    <text x="215" y="18" text-anchor="middle" class="lbl">Compton Scattering — Δλ = (h/m_e c)(1 − cos φ)</text>
    <line x1="40" y1="95" x2="385" y2="95" class="ax" stroke-dasharray="4,3"/>
    <circle cx="195" cy="95" r="9" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
    <text x="195" y="99" text-anchor="middle" class="sm" style="font-weight:700">e⁻</text>
    <line x1="65" y1="95" x2="183" y2="95" stroke="#f59e0b" stroke-width="2.6"/>
    <text x="115" y="84" text-anchor="middle" class="sm" style="fill:#b45309;font-weight:700">Incident λ</text>
    <line x1="202" y1="88" x2="305" y2="38" stroke="#dc2626" stroke-width="2.4"/>
    <text x="295" y="34" class="sm" style="fill:#dc2626;font-weight:700">Scattered λ' &gt; λ</text>
    <line x1="202" y1="102" x2="290" y2="146" stroke="#059669" stroke-width="2.2"/>
    <text x="315" y="148" class="sm" style="fill:#059669;font-weight:700">Recoil e⁻</text>
    <path d="M232,95 A37,37 0 0,0 226,76" fill="none" stroke="#dc2626" stroke-width="1.5"/>
    <text x="242" y="84" class="sm" style="fill:#dc2626;font-weight:700">φ</text>
    <text x="215" y="175" text-anchor="middle" class="eq">λ_C = 0.02426 Å  |  Max shift at φ = 180°: Δλ_max = 2λ_C = 0.0485 Å</text>
    ''')

def svg_crystal_cells():
    return _svg(460, 180, "SC BCC FCC Cubic Unit Cells Comparison", '''
    <text x="230" y="18" text-anchor="middle" class="lbl">Cubic Unit Cells — Atoms (Z), Coordination (CN), Packing (APF)</text>
    <!-- SC -->
    <rect x="42" y="48" width="66" height="66" fill="#f8fafc" stroke="#334155" stroke-width="1.6"/>
    <circle cx="42" cy="48" r="5" fill="#1d4ed8"/><circle cx="108" cy="48" r="5" fill="#1d4ed8"/>
    <circle cx="42" cy="114" r="5" fill="#1d4ed8"/><circle cx="108" cy="114" r="5" fill="#1d4ed8"/>
    <text x="75" y="136" text-anchor="middle" class="eq">SC</text>
    <text x="75" y="152" text-anchor="middle" class="sm">Z=1 · CN=6 · 0.52</text>
    <!-- BCC -->
    <rect x="195" y="48" width="66" height="66" fill="#f8fafc" stroke="#334155" stroke-width="1.6"/>
    <circle cx="195" cy="48" r="5" fill="#1d4ed8"/><circle cx="261" cy="48" r="5" fill="#1d4ed8"/>
    <circle cx="195" cy="114" r="5" fill="#1d4ed8"/><circle cx="261" cy="114" r="5" fill="#1d4ed8"/>
    <circle cx="228" cy="81" r="7" fill="#dc2626"/>
    <text x="228" y="136" text-anchor="middle" class="eq">BCC</text>
    <text x="228" y="152" text-anchor="middle" class="sm">Z=2 · CN=8 · 0.68</text>
    <!-- FCC -->
    <rect x="348" y="48" width="66" height="66" fill="#f8fafc" stroke="#334155" stroke-width="1.6"/>
    <circle cx="348" cy="48" r="5" fill="#1d4ed8"/><circle cx="414" cy="48" r="5" fill="#1d4ed8"/>
    <circle cx="348" cy="114" r="5" fill="#1d4ed8"/><circle cx="414" cy="114" r="5" fill="#1d4ed8"/>
    <circle cx="381" cy="48" r="4.5" fill="#059669"/><circle cx="381" cy="114" r="4.5" fill="#059669"/>
    <circle cx="348" cy="81" r="4.5" fill="#059669"/><circle cx="414" cy="81" r="4.5" fill="#059669"/>
    <circle cx="381" cy="81" r="5.5" fill="#059669"/>
    <text x="381" y="136" text-anchor="middle" class="eq">FCC</text>
    <text x="381" y="152" text-anchor="middle" class="sm">Z=4 · CN=12 · 0.74</text>
    <text x="230" y="171" text-anchor="middle" class="sm">Touch rule: SC a=2R | BCC √3a=4R | FCC √2a=4R | Diamond Z=8, CN=4, 0.34</text>
    ''')

def svg_diode_clipper():
    return _svg(440, 180, "Shunt Diode Clipper Circuit and Clipped Output", '''
    <text x="220" y="18" text-anchor="middle" class="lbl">Biased Shunt Silicon Clipper (Clips Above V_B + 0.7 V)</text>
    <line x1="30" y1="62" x2="178" y2="62" stroke="#334155" stroke-width="2"/>
    <rect x="64" y="54" width="38" height="16" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>
    <text x="83" y="66" text-anchor="middle" class="sm">R</text>
    <line x1="128" y1="62" x2="128" y2="142" stroke="#334155" stroke-width="2"/>
    <polygon points="118,80 138,80 128,96" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.6"/>
    <line x1="118" y1="96" x2="138" y2="96" stroke="#1d4ed8" stroke-width="2"/>
    <rect x="115" y="110" width="26" height="18" fill="#dcfce7" stroke="#059669" stroke-width="1.4"/>
    <text x="128" y="123" text-anchor="middle" class="sm">+V_B</text>
    <line x1="30" y1="142" x2="178" y2="142" stroke="#334155" stroke-width="2"/>
    <!-- Output waveform right -->
    <line x1="215" y1="104" x2="412" y2="104" class="ax"/>
    <line x1="215" y1="42" x2="215" y2="152" class="ax"/>
    <line x1="215" y1="74" x2="405" y2="74" stroke="#dc2626" stroke-width="1.3" stroke-dasharray="4,3"/>
    <text x="398" y="69" text-anchor="end" class="sm" style="fill:#dc2626;font-weight:700">V_B + 0.7 V</text>
    <path d="M215,104 L235,74 L285,74 L305,104 Q345,158 385,104 L400,82" class="cv"/>
    <text x="310" y="168" text-anchor="middle" class="eq">Flat-topped at +V_B + V_γ; negative swing passes untouched</text>
    ''')

def svg_hall_effect():
    return _svg(420, 180, "Hall Effect Slab Schematic", '''
    <text x="210" y="18" text-anchor="middle" class="lbl">Hall Effect — Transverse Voltage V_H = IB / (net)</text>
    <rect x="105" y="56" width="210" height="72" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2"/>
    <line x1="45" y1="92" x2="105" y2="92" stroke="#dc2626" stroke-width="2.5"/>
    <line x1="315" y1="92" x2="375" y2="92" stroke="#dc2626" stroke-width="2.5"/>
    <text x="68" y="84" text-anchor="middle" class="sm" style="fill:#dc2626;font-weight:700">Current I</text>
    <text x="210" y="96" text-anchor="middle" class="lbl">B ⊗ (into page, thickness t)</text>
    <text x="210" y="48" text-anchor="middle" class="sm" style="fill:#059669;font-weight:700">+ + + + +  (p-type top)</text>
    <text x="210" y="144" text-anchor="middle" class="sm" style="fill:#1d4ed8;font-weight:700">− − − − −  (Hall V_H across width)</text>
    <text x="210" y="170" text-anchor="middle" class="eq">R_H = 1/(nq)  |  p-type: R_H &gt; 0  |  n-type: R_H &lt; 0</text>
    ''')

def svg_fermi_dos_3d():
    return _svg(420, 180, "3D Free Electron Density of States and Fermi Energy", '''
    <text x="210" y="18" text-anchor="middle" class="lbl">3D Free-Electron Gas: g(E) ∝ √E  &amp;  E_F ∝ n^(2/3)</text>
    <line x1="48" y1="138" x2="388" y2="138" class="ax"/>
    <line x1="48" y1="138" x2="48" y2="34" class="ax"/>
    <path d="M48,138 Q120,62 248,46 L248,138 Z" fill="#dbeafe" stroke="none"/>
    <path d="M48,138 Q120,62 365,36" class="cv"/>
    <line x1="248" y1="46" x2="248" y2="138" stroke="#dc2626" stroke-width="2" stroke-dasharray="4,3"/>
    <text x="248" y="153" text-anchor="middle" class="eq">E_F</text>
    <text x="155" y="114" text-anchor="middle" class="sm" style="font-weight:700">Occupied (T = 0)</text>
    <text x="380" y="153" text-anchor="end" class="sm">Energy E</text>
    <text x="28" y="42" class="sm">g(E)</text>
    <text x="210" y="171" text-anchor="middle" class="eq">3D: E_F ∝ n^(2/3)  |  2D: E_F ∝ n  |  1D: E_F ∝ n²</text>
    ''')

def svg_sc_bc_curve():
    return _svg(410, 175, "Superconductor Critical Field Curve", '''
    <text x="205" y="18" text-anchor="middle" class="lbl">Type-I Superconductor — B_c(T) = B_c(0)[1 − (T/T_c)²]</text>
    <line x1="56" y1="134" x2="375" y2="134" class="ax"/>
    <line x1="56" y1="134" x2="56" y2="36" class="ax"/>
    <path d="M56,46 Q200,46 310,134 Z" fill="#dcfce7" stroke="#059669" stroke-width="2.4"/>
    <text x="155" y="106" text-anchor="middle" class="sm" style="fill:#065f46;font-weight:700">Superconducting</text>
    <text x="155" y="121" text-anchor="middle" class="sm" style="fill:#065f46">(Meissner, B=0)</text>
    <text x="295" y="72" text-anchor="middle" class="sm" style="fill:#475569;font-weight:700">Normal State</text>
    <text x="48" y="50" text-anchor="end" class="eq">B_c(0)</text>
    <text x="310" y="149" text-anchor="middle" class="eq">T_c</text>
    <text x="205" y="168" text-anchor="middle" class="sm">At T = T_c/2:  B_c = (3/4) B_c(0)</text>
    ''')

def svg_radio_decay():
    return _svg(420, 175, "Radioactive Exponential Decay Curve", '''
    <text x="210" y="18" text-anchor="middle" class="lbl">Radioactive Decay: N(t) = N₀ e^(−λt)</text>
    <line x1="50" y1="136" x2="388" y2="136" class="ax"/>
    <line x1="50" y1="136" x2="50" y2="34" class="ax"/>
    <path d="M50,42 Q120,108 375,134" class="cv"/>
    <line x1="50" y1="89" x2="128" y2="89" stroke="#dc2626" stroke-width="1.3" stroke-dasharray="4,3"/>
    <line x1="128" y1="89" x2="128" y2="136" stroke="#dc2626" stroke-width="1.3" stroke-dasharray="4,3"/>
    <text x="44" y="92" text-anchor="end" class="sm">N₀/2</text>
    <text x="128" y="150" text-anchor="middle" class="eq">T₁/₂</text>
    <text x="206" y="150" text-anchor="middle" class="sm">2T₁/₂</text>
    <text x="210" y="169" text-anchor="middle" class="eq">T₁/₂ = ln 2 / λ = 0.693 τ  |  Activity A = λN</text>
    ''')

def svg_logic_nand_xor():
    return _svg(450, 175, "4-NAND Implementation of 2-Input XOR Gate", '''
    <text x="225" y="18" text-anchor="middle" class="lbl">Minimal 2-Input XOR Using 4 NAND Gates (A ⊕ B)</text>
    <rect x="92" y="66" width="54" height="36" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>
    <text x="119" y="88" text-anchor="middle" class="sm" style="font-weight:700">N1</text>
    <rect x="196" y="34" width="54" height="36" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>
    <text x="223" y="56" text-anchor="middle" class="sm" style="font-weight:700">N2</text>
    <rect x="196" y="98" width="54" height="36" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>
    <text x="223" y="120" text-anchor="middle" class="sm" style="font-weight:700">N3</text>
    <rect x="304" y="66" width="54" height="36" rx="8" fill="#dcfce7" stroke="#059669" stroke-width="2"/>
    <text x="331" y="88" text-anchor="middle" class="sm" style="font-weight:700">N4</text>
    <line x1="35" y1="44" x2="196" y2="44" stroke="#334155" stroke-width="1.7"/>
    <line x1="35" y1="124" x2="196" y2="124" stroke="#334155" stroke-width="1.7"/>
    <line x1="65" y1="44" x2="65" y2="76" stroke="#334155" stroke-width="1.7"/>
    <line x1="65" y1="76" x2="92" y2="76" stroke="#334155" stroke-width="1.7"/>
    <line x1="65" y1="124" x2="65" y2="92" stroke="#334155" stroke-width="1.7"/>
    <line x1="65" y1="92" x2="92" y2="92" stroke="#334155" stroke-width="1.7"/>
    <polyline points="146,84 170,84 170,60 196,60" fill="none" stroke="#334155" stroke-width="1.7"/>
    <polyline points="170,84 170,108 196,108" fill="none" stroke="#334155" stroke-width="1.7"/>
    <polyline points="250,52 278,52 278,76 304,76" fill="none" stroke="#334155" stroke-width="1.7"/>
    <polyline points="250,116 278,116 278,92 304,92" fill="none" stroke="#334155" stroke-width="1.7"/>
    <line x1="358" y1="84" x2="412" y2="84" stroke="#059669" stroke-width="2.2"/>
    <text x="26" y="48" class="lbl">A</text><text x="26" y="128" class="lbl">B</text>
    <text x="418" y="88" class="eq">A⊕B</text>
    <text x="225" y="160" text-anchor="middle" class="sm">NAND counts: NOT=1 | AND=2 | OR=3 | XOR=4 | XNOR=5</text>
    ''')

def svg_bjt_divider():
    return _svg(400, 195, "BJT Voltage-Divider Bias Circuit", '''
    <text x="200" y="18" text-anchor="middle" class="lbl">BJT Voltage-Divider Bias (Stiff Divider Approx.)</text>
    <line x1="95" y1="36" x2="310" y2="36" stroke="#dc2626" stroke-width="2"/>
    <text x="202" y="31" text-anchor="middle" class="sm" style="fill:#dc2626;font-weight:700">+V_CC</text>
    <!-- R1, R2 -->
    <line x1="120" y1="36" x2="120" y2="162" stroke="#334155" stroke-width="1.8"/>
    <rect x="108" y="54" width="24" height="32" fill="#fef3c7" stroke="#b45309" stroke-width="1.5"/>
    <text x="120" y="74" text-anchor="middle" class="sm">R₁</text>
    <rect x="108" y="114" width="24" height="32" fill="#fef3c7" stroke="#b45309" stroke-width="1.5"/>
    <text x="120" y="134" text-anchor="middle" class="sm">R₂</text>
    <!-- Base wire -->
    <line x1="120" y1="98" x2="215" y2="98" stroke="#1d4ed8" stroke-width="2"/>
    <text x="165" y="92" text-anchor="middle" class="eq">V_B</text>
    <!-- Transistor circle -->
    <circle cx="235" cy="98" r="22" fill="#f8fafc" stroke="#0f172a" stroke-width="2"/>
    <line x1="226" y1="84" x2="226" y2="112" stroke="#0f172a" stroke-width="2.6"/>
    <line x1="226" y1="90" x2="262" y2="70" stroke="#0f172a" stroke-width="1.8"/>
    <line x1="226" y1="106" x2="262" y2="126" stroke="#0f172a" stroke-width="1.8"/>
    <!-- RC, RE -->
    <line x1="262" y1="36" x2="262" y2="70" stroke="#334155" stroke-width="1.8"/>
    <rect x="250" y="42" width="24" height="22" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5"/>
    <text x="262" y="57" text-anchor="middle" class="sm">R_C</text>
    <line x1="262" y1="126" x2="262" y2="162" stroke="#334155" stroke-width="1.8"/>
    <rect x="250" y="132" width="24" height="22" fill="#dcfce7" stroke="#059669" stroke-width="1.5"/>
    <text x="262" y="147" text-anchor="middle" class="sm">R_E</text>
    <line x1="95" y1="162" x2="310" y2="162" stroke="#334155" stroke-width="2.2"/>
    <text x="295" y="76" class="eq">V_C</text>
    <text x="295" y="128" class="sm" style="fill:#059669;font-weight:700">V_E</text>
    <text x="200" y="183" text-anchor="middle" class="eq">V_B = V_CC R₂/(R₁+R₂)  |  V_E = V_B − 0.7  |  V_C = V_CC − I_C R_C</text>
    ''')

MORE_DIAGRAMS = {
    "circ_vel_dv": svg_circ_vel_dv,
    "kepler_ellipse": svg_kepler_ellipse,
    "eff_potential": svg_eff_potential,
    "torricelli_jet": svg_torricelli_jet,
    "collision_2d": svg_collision_2d,
    "moi_shapes": svg_moi_shapes,
    "thin_film_wedge": svg_thin_film_wedge,
    "standing_pipe": svg_standing_pipe,
    "newtons_rings": svg_newtons_rings,
    "malus_brewster": svg_malus_brewster,
    "damped_shm": svg_damped_shm,
    "image_charge": svg_image_charge,
    "em_wave_triad": svg_em_wave_triad,
    "rl_transient": svg_rl_transient,
    "concentric_shells": svg_concentric_shells,
    "error_bell": svg_error_bell,
    "complex_plane": svg_complex_plane,
    "fourier_parity": svg_fourier_parity,
    "thermo_square": svg_thermo_square,
    "blackbody_wien": svg_blackbody_wien,
    "cv_low_t": svg_cv_low_t,
    "compton_scatter": svg_compton_scatter,
    "crystal_cells": svg_crystal_cells,
    "diode_clipper": svg_diode_clipper,
    "hall_effect": svg_hall_effect,
    "fermi_dos_3d": svg_fermi_dos_3d,
    "sc_bc_curve": svg_sc_bc_curve,
    "radio_decay": svg_radio_decay,
    "logic_nand_xor": svg_logic_nand_xor,
    "bjt_divider": svg_bjt_divider,
}
