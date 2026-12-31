# -*- coding: utf-8 -*-
"""
12 additional publication-grade scientific SVG diagrams for deep JAM 2027 PH mastery.
Appended to svg_lib.DIAGRAMS by build_all.py -> 29 total SVGs!
"""
import math
from svg_lib import svg_wrap

def svg_gauss_sphere():
    w, h = 440, 195
    ox, by = 60, 155
    R_px = 110
    pts_in = f"{ox},{by} {ox+R_px},55"
    pts_out = []
    for k in range(100, 310, 8):
        x = k / 100.0
        y = 100.0 / (x * x)
        pts_out.append(f"{ox + x*R_px:.1f},{by - y:.1f}")
    body = f'''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Uniformly Charged Sphere: E(r) Inside (∝ r) vs Outside (∝ 1/r²)</text>
    <line x1="{ox}" y1="{by}" x2="412" y2="{by}" stroke="#334155" stroke-width="1.3"/>
    <line x1="{ox}" y1="36" x2="{ox}" y2="{by+5}" stroke="#334155" stroke-width="1.3"/>
    <line x1="{ox+R_px}" y1="55" x2="{ox+R_px}" y2="{by}" stroke="#94a3b8" stroke-dasharray="4,3"/>
    <polyline fill="none" stroke="#1d4ed8" stroke-width="2.6" points="{pts_in}"/>
    <polyline fill="none" stroke="#b45309" stroke-width="2.6" points="{' '.join(pts_out)}"/>
    <circle cx="{ox+R_px}" cy="55" r="4" fill="#dc2626"/>
    <text x="{ox+R_px}" y="{by+16}" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">r = R</text>
    <text x="{ox+55}" y="112" font-size="9.5" font-weight="700" fill="#1d4ed8" transform="rotate(-42 {ox+55} 112)">E ∝ r (inside)</text>
    <text x="{ox+175}" y="102" font-size="9.5" font-weight="700" fill="#b45309">E = kQ/r² (outside)</text>
    <text x="{ox-8}" y="58" text-anchor="end" font-size="9" fill="#dc2626">kQ/R²</text>
    <text x="415" y="{by+4}" font-size="10.5" font-style="italic" fill="#334155">r</text>
    <text x="220" y="185" text-anchor="middle" font-size="9.2" fill="#475569">Solid sphere energy: U_in = Q²/(40πε₀εᵣR), U_out = Q²/(8πε₀R) ⇒ U_in/U_out = 1/(5εᵣ). Shell: E_in = 0!</text>
    '''
    return svg_wrap(w, h, body, "Uniformly charged sphere E(r)")

def svg_rlc_phasor():
    w, h = 440, 195
    ox, oy = 70, 145
    # Resonance curve I(w) for high Q vs low Q
    pts_hi, pts_lo = [], []
    for px in range(0, 200, 4):
        x = 0.35 + (px / 200.0) * 1.45  # w/w0
        q_hi, q_lo = 5.0, 1.5
        i_hi = 1.0 / math.sqrt(1 + (q_hi * (x - 1/x)) ** 2)
        i_lo = 1.0 / math.sqrt(1 + (q_lo * (x - 1/x)) ** 2)
        pts_hi.append(f"{ox+px:.1f},{oy - i_hi*95:.1f}")
        pts_lo.append(f"{ox+px:.1f},{oy - i_lo*95:.1f}")
    body = f'''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Series LCR: Resonance Curve I(ω) (Left) &amp; Impedance Phasor (Right)</text>
    <line x1="{ox}" y1="{oy}" x2="278" y2="{oy}" stroke="#334155" stroke-width="1.3"/>
    <line x1="{ox}" y1="40" x2="{ox}" y2="{oy}" stroke="#334155" stroke-width="1.3"/>
    <polyline fill="none" stroke="#1d4ed8" stroke-width="2.4" points="{' '.join(pts_hi)}"/>
    <polyline fill="none" stroke="#d97706" stroke-width="2.1" stroke-dasharray="5,3" points="{' '.join(pts_lo)}"/>
    <line x1="{ox+89.7}" y1="50" x2="{ox+89.7}" y2="{oy}" stroke="#94a3b8" stroke-dasharray="3,2"/>
    <text x="{ox+90}" y="{oy+15}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#334155">ω₀ = 1/√LC</text>
    <text x="{ox+118}" y="58" font-size="9" font-weight="700" fill="#1d4ed8">High Q (small R)</text>
    <text x="{ox+138}" y="102" font-size="9" font-weight="700" fill="#d97706">Low Q (large R)</text>
    <text x="{ox-6}" y="52" text-anchor="end" font-size="9" fill="#334155">I_max</text>
    <!-- Phasor -->
    <line x1="315" y1="130" x2="405" y2="130" stroke="#059669" stroke-width="2.5"/>
    <line x1="315" y1="130" x2="315" y2="55" stroke="#1d4ed8" stroke-width="2.3"/>
    <line x1="315" y1="130" x2="315" y2="155" stroke="#dc2626" stroke-width="2.3"/>
    <line x1="315" y1="130" x2="395" y2="75" stroke="#1e293b" stroke-width="2.4"/>
    <line x1="395" y1="75" x2="395" y2="130" stroke="#94a3b8" stroke-dasharray="3,2"/>
    <text x="408" y="133" font-size="9.5" font-weight="700" fill="#059669">R (I)</text>
    <text x="319" y="54" font-size="9.5" font-weight="700" fill="#1d4ed8">X_L</text>
    <text x="319" y="162" font-size="9.5" font-weight="700" fill="#dc2626">X_C</text>
    <text x="364" y="92" font-size="10" font-weight="700" fill="#1e293b">Z</text>
    <text x="342" y="124" font-size="9" fill="#334155">φ</text>
    <text x="220" y="185" text-anchor="middle" font-size="9.2" fill="#475569">Q = (1/R)√(L/C) = ω₀/Δω  |  Z = √[R² + (X_L−X_C)²]  |  tan φ = (X_L−X_C)/R</text>
    '''
    return svg_wrap(w, h, body, "Series LCR resonance and phasor diagram")

def svg_pn_junction_e():
    w, h = 440, 195
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">p–n Junction at Equilibrium: Space Charge ρ(x) &amp; Electric Field E(x)</text>
    <!-- rho(x) -->
    <line x1="35" y1="90" x2="205" y2="90" stroke="#334155" stroke-width="1.2"/>
    <line x1="120" y1="42" x2="120" y2="145" stroke="#94a3b8" stroke-dasharray="3,2"/>
    <rect x="65" y="90" width="55" height="34" fill="rgba(220,38,38,0.18)" stroke="#dc2626" stroke-width="1.8"/>
    <rect x="120" y="56" width="55" height="34" fill="rgba(29,78,216,0.18)" stroke="#1d4ed8" stroke-width="1.8"/>
    <text x="92" y="111" text-anchor="middle" font-size="9.5" font-weight="700" fill="#991b1b">−qN_A</text>
    <text x="147" y="77" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1e3a8a">+qN_D</text>
    <text x="65" y="141" text-anchor="middle" font-size="8.5" fill="#475569">−x_p</text>
    <text x="175" y="141" text-anchor="middle" font-size="8.5" fill="#475569">+x_n</text>
    <text x="120" y="156" text-anchor="middle" font-size="9" font-weight="600" fill="#334155">ρ(x): N_A x_p = N_D x_n</text>
    <!-- E(x) -->
    <line x1="235" y1="56" x2="412" y2="56" stroke="#334155" stroke-width="1.2"/>
    <line x1="325" y1="42" x2="325" y2="145" stroke="#94a3b8" stroke-dasharray="3,2"/>
    <polygon points="270,56 325,132 380,56" fill="rgba(15,118,110,0.14)" stroke="#0f766e" stroke-width="2.2"/>
    <text x="325" y="146" text-anchor="middle" font-size="9" font-weight="700" fill="#0f766e">E_max at x = 0</text>
    <text x="270" y="50" text-anchor="middle" font-size="8.5" fill="#475569">−x_p</text>
    <text x="380" y="50" text-anchor="middle" font-size="8.5" fill="#475569">+x_n</text>
    <text x="325" y="160" text-anchor="middle" font-size="9" font-weight="600" fill="#334155">E(x) = ∫(ρ/ε)dx (triangle!)</text>
    <text x="220" y="184" text-anchor="middle" font-size="9.2" fill="#475569">E points n → p (always negative in standard orientation), peaks at junction x = 0, area = −V_bi.</text>
    '''
    return svg_wrap(w, h, body, "pn junction space charge and electric field")

def svg_vdw_isotherm():
    w, h = 440, 195
    ox, by = 52, 160
    body = f'''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">van der Waals Gas P–V Isotherms &amp; Critical Point (P_c, V_c, T_c)</text>
    <line x1="{ox}" y1="{by}" x2="408" y2="{by}" stroke="#334155" stroke-width="1.3"/>
    <line x1="{ox}" y1="38" x2="{ox}" y2="{by}" stroke="#334155" stroke-width="1.3"/>
    <!-- T > Tc -->
    <path d="M 85 45 Q 150 75 230 98 T 395 130" fill="none" stroke="#1d4ed8" stroke-width="2.1"/>
    <!-- T = Tc -->
    <path d="M 78 60 Q 130 92 185 98 Q 225 100 285 118 T 395 142" fill="none" stroke="#dc2626" stroke-width="2.5"/>
    <!-- T < Tc -->
    <path d="M 70 85 Q 105 152 140 120 Q 175 88 220 125 Q 290 148 395 153" fill="none" stroke="#059669" stroke-width="2.0" stroke-dasharray="5,3"/>
    <circle cx="185" cy="98" r="4.5" fill="#dc2626"/>
    <line x1="{ox}" y1="98" x2="185" y2="98" stroke="#94a3b8" stroke-dasharray="3,2"/>
    <line x1="185" y1="98" x2="185" y2="{by}" stroke="#94a3b8" stroke-dasharray="3,2"/>
    <text x="{ox-6}" y="102" text-anchor="end" font-size="9.5" font-weight="700" fill="#dc2626">P_c</text>
    <text x="185" y="{by+15}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#dc2626">V_c = 3b</text>
    <text x="330" y="114" font-size="9.5" font-weight="700" fill="#1d4ed8">T &gt; T_c (gas)</text>
    <text x="330" y="132" font-size="9.5" font-weight="700" fill="#dc2626">T = T_c (inflection!)</text>
    <text x="315" y="150" font-size="9" font-weight="700" fill="#059669">T &lt; T_c (liquid+vapor)</text>
    <text x="295" y="64" font-size="9.5" fill="#334155" font-weight="600">T_c = 8a/(27Rb)</text>
    <text x="295" y="80" font-size="9.5" fill="#334155" font-weight="600">P_c = a/(27b²)</text>
    <text x="295" y="96" font-size="9.5" fill="#059669" font-weight="700">Z_c = P_cV_c/(RT_c) = 3/8</text>
    <text x="220" y="187" text-anchor="middle" font-size="9" fill="#64748b">At critical point: (∂P/∂V)_T = 0 AND (∂²P/∂V²)_T = 0 (horizontal inflection point).</text>
    '''
    return svg_wrap(w, h, body, "van der Waals isotherms and critical point")

def svg_binding_curve():
    w, h = 440, 195
    ox, by = 52, 158
    pts = [(2,1.1),(4,7.1),(12,7.7),(16,8.0),(28,8.4),(56,8.79),(90,8.7),(120,8.5),(160,8.2),(200,7.9),(238,7.57)]
    poly = " ".join(f"{ox + (A/250)*345:.1f},{by - (B/10)*112:.1f}" for A, B in pts)
    fx, fy = ox + (56/250)*345, by - (8.79/10)*112
    body = f'''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Nuclear Binding Energy per Nucleon (B/A vs Mass Number A)</text>
    <line x1="{ox}" y1="{by}" x2="408" y2="{by}" stroke="#334155" stroke-width="1.3"/>
    <line x1="{ox}" y1="36" x2="{ox}" y2="{by}" stroke="#334155" stroke-width="1.3"/>
    <polyline fill="none" stroke="#1d4ed8" stroke-width="2.5" points="{poly}"/>
    <circle cx="{fx:.1f}" cy="{fy:.1f}" r="4.5" fill="#dc2626"/>
    <text x="{fx:.1f}" y="{fy-10:.1f}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#dc2626">⁵⁶Fe (~8.8 MeV)</text>
    <text x="{ox+(4/250)*345+14:.1f}" y="{by-(7.1/10)*112-4:.1f}" font-size="8.8" fill="#059669" font-weight="700">⁴He (magic!)</text>
    <text x="{ox+20}" y="128" font-size="9" fill="#059669" font-weight="700">Fusion →</text>
    <text x="{ox+255}" y="96" font-size="9" fill="#b45309" font-weight="700">← Fission</text>
    <text x="{ox-6}" y="{by-(8/10)*112+3:.1f}" text-anchor="end" font-size="9" fill="#475569">8</text>
    <text x="{ox-6}" y="{by-(4/10)*112+3:.1f}" text-anchor="end" font-size="9" fill="#475569">4</text>
    <text x="{ox+345*(238/250):.1f}" y="{by+14}" text-anchor="middle" font-size="8.5" fill="#475569">238U</text>
    <text x="{ox+345*(56/250):.1f}" y="{by+14}" text-anchor="middle" font-size="8.5" fill="#475569">56</text>
    <text x="220" y="185" text-anchor="middle" font-size="9" fill="#64748b">SEMF: B = a_v A − a_s A^(2/3) − a_c Z²/A^(1/3) − a_a(A−2Z)²/A ± δ  |  R = R₀ A^(1/3) (const density!)</text>
    '''
    return svg_wrap(w, h, body, "Nuclear binding energy per nucleon curve")

def svg_ln_sigma_inv_t():
    w, h = 440, 195
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">n-Type Semiconductor: ln(σ) vs 1/T (3 Characteristic Regimes)</text>
    <line x1="56" y1="158" x2="404" y2="158" stroke="#334155" stroke-width="1.3"/>
    <line x1="56" y1="38" x2="56" y2="158" stroke="#334155" stroke-width="1.3"/>
    <rect x="60" y="42" width="102" height="114" fill="rgba(220,38,38,0.06)"/>
    <rect x="162" y="42" width="118" height="114" fill="rgba(5,150,105,0.07)"/>
    <rect x="280" y="42" width="118" height="114" fill="rgba(29,78,216,0.06)"/>
    <polyline fill="none" stroke="#1e293b" stroke-width="2.6" points="66,46 162,92 280,96 392,144"/>
    <text x="111" y="56" text-anchor="middle" font-size="9.2" font-weight="700" fill="#dc2626">I: Intrinsic</text>
    <text x="111" y="138" text-anchor="middle" font-size="8.4" fill="#7f1d1d">|slope|=E_g/(2k_B)</text>
    <text x="221" y="56" text-anchor="middle" font-size="9.2" font-weight="700" fill="#059669">II: Saturation</text>
    <text x="221" y="114" text-anchor="middle" font-size="8.5" fill="#065f46">n ≈ N_d (flat!)</text>
    <text x="339" y="56" text-anchor="middle" font-size="9.2" font-weight="700" fill="#1d4ed8">III: Freeze-out</text>
    <text x="339" y="138" text-anchor="middle" font-size="8.4" fill="#1e3a8a">|slope|=E_d/(2k_B)</text>
    <text x="408" y="162" font-size="9.5" font-weight="700" fill="#334155">1/T →</text>
    <text x="46" y="46" text-anchor="end" font-size="9.5" fill="#334155">ln σ</text>
    <text x="220" y="185" text-anchor="middle" font-size="9" fill="#64748b">High T (left) = band-to-band excitation; Room T (mid) = all donors ionized; Low T (right) = carrier freeze-out.</text>
    '''
    return svg_wrap(w, h, body, "Extrinsic semiconductor ln sigma vs 1/T")

def svg_lissajous():
    w, h = 440, 180
    # 1:1 circle, 1:1 oblique ellipse, 2:1 figure-8
    def curve(cx, cy, r, nx, ny, phi, col):
        pts = [f"{cx + r*math.sin(nx*t + phi):.1f},{cy - r*math.sin(ny*t):.1f}" for t in [i*0.08 for i in range(82)]]
        return f'<polyline fill="none" stroke="{col}" stroke-width="2.3" points="{" ".join(pts)}"/>'
    body = f'''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Lissajous Figures: x = a sin(ω₁t + φ), y = b sin(ω₂t)</text>
    {curve(78, 96, 44, 1, 1, math.pi/2, "#1d4ed8")}
    <text x="78" y="156" text-anchor="middle" font-size="9.2" font-weight="700" fill="#1d4ed8">ω₁:ω₂ = 1:1, φ = π/2</text>
    <text x="78" y="169" text-anchor="middle" font-size="8.4" fill="#64748b">Circle (a=b) / Ellipse</text>
    {curve(220, 96, 44, 1, 1, math.pi/4, "#0f766e")}
    <text x="220" y="156" text-anchor="middle" font-size="9.2" font-weight="700" fill="#0f766e">ω₁:ω₂ = 1:1, φ = π/4</text>
    <text x="220" y="169" text-anchor="middle" font-size="8.4" fill="#64748b">Tilted Ellipse</text>
    {curve(362, 96, 44, 2, 1, 0, "#b45309")}
    <text x="362" y="156" text-anchor="middle" font-size="9.2" font-weight="700" fill="#b45309">ω₁:ω₂ = 2:1, φ = 0</text>
    <text x="362" y="169" text-anchor="middle" font-size="8.4" fill="#64748b">Figure-8 (φ=π/2 → Parabola!)</text>
    '''
    return svg_wrap(w, h, body, "Lissajous figures comparison")

def svg_step_above():
    w, h = 440, 180
    left = [f"{40+i*2.2:.1f},{88 - 22*math.sin(i*0.48):.1f}" for i in range(82)]
    right = [f"{220+i*2.2:.1f},{88 - 17*math.sin(i*0.24):.1f}" for i in range(82)]
    body = f'''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Step Potential (E &gt; V₀): Longer Wavelength λ₂ &gt; λ₁ &amp; Partial Reflection</text>
    <line x1="36" y1="145" x2="405" y2="145" stroke="#334155" stroke-width="1.3"/>
    <polyline fill="none" stroke="#1e293b" stroke-width="2.2" points="36,145 220,145 220,108 405,108"/>
    <line x1="36" y1="88" x2="405" y2="88" stroke="#94a3b8" stroke-dasharray="4,3"/>
    <polyline fill="none" stroke="#0284c7" stroke-width="2.2" points="{' '.join(left)}"/>
    <polyline fill="none" stroke="#059669" stroke-width="2.2" points="{' '.join(right)}"/>
    <text x="125" y="135" text-anchor="middle" font-size="9.2" font-weight="700" fill="#0284c7">Region I: k₁ = √(2mE)/ℏ</text>
    <text x="315" y="135" text-anchor="middle" font-size="9.2" font-weight="700" fill="#059669">Region II: k₂ &lt; k₁ (λ₂ &gt; λ₁)</text>
    <text x="220" y="168" text-anchor="middle" font-size="9.2" fill="#475569">R = [(k₁−k₂)/(k₁+k₂)]²  |  T = 4k₁k₂/(k₁+k₂)²  |  R + T = 1 (ALWAYS!)</text>
    '''
    return svg_wrap(w, h, body, "Step potential E greater than V0")

def svg_miller_planes():
    w, h = 440, 175
    def cube(ox, oy, label, poly, col):
        s = 56
        dx, dy = 22, -16
        return f'''
        <polygon points="{poly}" fill="{col}" opacity="0.28" stroke="{col}" stroke-width="2"/>
        <rect x="{ox}" y="{oy}" width="{s}" height="{s}" fill="none" stroke="#334155" stroke-width="1.4"/>
        <rect x="{ox+dx}" y="{oy+dy}" width="{s}" height="{s}" fill="none" stroke="#64748b" stroke-width="1.1" stroke-dasharray="3,2"/>
        <line x1="{ox}" y1="{oy}" x2="{ox+dx}" y2="{oy+dy}" stroke="#64748b" stroke-width="1.1"/>
        <line x1="{ox+s}" y1="{oy}" x2="{ox+s+dx}" y2="{oy+dy}" stroke="#64748b" stroke-width="1.1"/>
        <line x1="{ox+s}" y1="{oy+s}" x2="{ox+s+dx}" y2="{oy+s+dy}" stroke="#64748b" stroke-width="1.1"/>
        <line x1="{ox}" y1="{oy+s}" x2="{ox+dx}" y2="{oy+s+dy}" stroke="#64748b" stroke-width="1.1" stroke-dasharray="3,2"/>
        <text x="{ox+s/2+8}" y="{oy+s+22}" text-anchor="middle" font-size="10" font-weight="700" fill="#1e293b">{label}</text>'''
    body = (
        '<text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Classic Cubic Planes: (100), (110), and (111) — Reciprocal Intercept Rule</text>'
        + cube(42, 68, "(100): d = a", "98,68 120,52 120,108 98,124", "#1d4ed8")
        + cube(178, 68, "(110): d = a/√2", "234,124 178,68 200,52 256,108", "#0f766e")
        + cube(314, 68, "(111): d = a/√3", "370,124 314,68 336,52 370,124", "#dc2626")
        + '<text x="220" y="166" text-anchor="middle" font-size="9" fill="#64748b">SC planar density ratio σ₁₀₀ : σ₁₁₀ : σ₁₁₁ = 1 : 1/√2 : 1/√3  |  Allowed XRD: BCC (even h+k+l), FCC (all even/all odd).</text>'
    )
    return svg_wrap(w, h, body, "Cubic Miller planes 100 110 111")

def svg_bjt_ce():
    w, h = 440, 175
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">BJT Voltage-Divider Bias &amp; Thevenin Equivalent Shortcut</text>
    <rect x="24" y="46" width="192" height="106" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
    <text x="120" y="64" text-anchor="middle" font-size="10" font-weight="700" fill="#1d4ed8">Step 1: Base Thevenin</text>
    <text x="120" y="88" text-anchor="middle" font-size="9.5" fill="#1e293b">V_TH = V_CC · R₂ / (R₁ + R₂)</text>
    <text x="120" y="108" text-anchor="middle" font-size="9.5" fill="#1e293b">R_TH = R₁ R₂ / (R₁ + R₂)</text>
    <text x="120" y="132" text-anchor="middle" font-size="8.8" fill="#059669" font-weight="700">I_B = (V_TH − V_BE)/[R_TH + (β+1)R_E]</text>
    <rect x="230" y="46" width="190" height="106" rx="8" fill="#fffbeb" stroke="#fcd34d"/>
    <text x="325" y="64" text-anchor="middle" font-size="10" font-weight="700" fill="#b45309">Step 2: Collector KVL</text>
    <text x="325" y="88" text-anchor="middle" font-size="9.5" fill="#1e293b">I_C = β I_B,   I_E = (β+1) I_B</text>
    <text x="325" y="108" text-anchor="middle" font-size="9.5" fill="#1e293b">V_C = V_CC − I_C R_C</text>
    <text x="325" y="132" text-anchor="middle" font-size="8.8" fill="#dc2626" font-weight="700">Active iff V_CE = V_C − V_E &gt; 0.2 V!</text>
    <text x="220" y="167" text-anchor="middle" font-size="9" fill="#64748b">If V_CE ≤ 0.2 V, transistor is SATURATED: I_C,sat = (V_CC − 0.2)/(R_C + R_E) and I_B ≥ I_C,sat / β.</text>
    '''
    return svg_wrap(w, h, body, "BJT voltage divider bias method")

def svg_doppler_shift():
    w, h = 440, 175
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Sound Doppler Effect: Compressed Front Waves (Higher f')</text>
    <circle cx="150" cy="95" r="20" fill="none" stroke="#94a3b8" stroke-width="1.3"/>
    <circle cx="132" cy="95" r="38" fill="none" stroke="#94a3b8" stroke-width="1.3"/>
    <circle cx="114" cy="95" r="56" fill="none" stroke="#94a3b8" stroke-width="1.3"/>
    <circle cx="164" cy="95" r="5" fill="#dc2626"/>
    <line x1="164" y1="95" x2="195" y2="95" stroke="#dc2626" stroke-width="2.2"/>
    <polygon points="195,95 188,91 188,99" fill="#dc2626"/>
    <text x="176" y="84" font-size="9" font-weight="700" fill="#dc2626">v_s</text>
    <text x="195" y="114" font-size="8.6" fill="#059669" font-weight="700">λ shorter → f' higher!</text>
    <text x="72" y="114" font-size="8.6" fill="#1d4ed8" font-weight="700">λ longer → f' lower</text>
    <rect x="235" y="48" width="186" height="94" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
    <text x="328" y="72" text-anchor="middle" font-size="11" font-weight="700" fill="#1e293b">f' = f (v ± v_o) / (v ∓ v_s)</text>
    <text x="328" y="96" text-anchor="middle" font-size="8.9" fill="#059669" font-weight="700">Approaching → TOP signs (+v_o, −v_s)</text>
    <text x="328" y="114" text-anchor="middle" font-size="8.9" fill="#dc2626" font-weight="700">Receding → BOTTOM signs (−v_o, +v_s)</text>
    <text x="328" y="132" text-anchor="middle" font-size="8.4" fill="#64748b">Light: f' = f √[(1+β)/(1−β)] (no medium!)</text>
    '''
    return svg_wrap(w, h, body, "Doppler effect compressed wavefronts")

def svg_thin_lens_4f():
    w, h = 440, 175
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Thin Convex Lens: Minimum Object–Image Distance D_min = 4f (at 2f–2f)</text>
    <line x1="30" y1="108" x2="410" y2="108" stroke="#334155" stroke-width="1.3"/>
    <ellipse cx="220" cy="108" rx="7" ry="48" fill="rgba(2,132,199,0.18)" stroke="#0284c7" stroke-width="2"/>
    <!-- 2f object and image -->
    <line x1="90" y1="108" x2="90" y2="70" stroke="#1d4ed8" stroke-width="2.6"/>
    <line x1="350" y1="108" x2="350" y2="146" stroke="#dc2626" stroke-width="2.6"/>
    <polyline fill="none" stroke="#b45309" stroke-width="1.6" points="90,70 220,70 350,146"/>
    <polyline fill="none" stroke="#b45309" stroke-width="1.6" points="90,70 350,146"/>
    <circle cx="155" cy="108" r="3" fill="#1e293b"/><text x="155" y="122" text-anchor="middle" font-size="9">F</text>
    <circle cx="285" cy="108" r="3" fill="#1e293b"/><text x="285" y="122" text-anchor="middle" font-size="9">F'</text>
    <text x="90" y="123" text-anchor="middle" font-size="9" font-weight="700" fill="#1d4ed8">u = −2f</text>
    <text x="350" y="102" text-anchor="middle" font-size="9" font-weight="700" fill="#dc2626">v = +2f</text>
    <line x1="90" y1="158" x2="350" y2="158" stroke="#059669" stroke-width="1.8"/>
    <text x="220" y="170" text-anchor="middle" font-size="9.5" font-weight="700" fill="#059669">D_min = 4f  |  Newton's form: x_o · x_i = f²  |  Combo: 1/f = 1/f₁ + 1/f₂ − d/(f₁f₂)</text>
    '''
    return svg_wrap(w, h, body, "Convex lens minimum 4f distance")

EXTRA_DIAGRAMS = {
    "gauss_sphere": svg_gauss_sphere,
    "rlc_phasor": svg_rlc_phasor,
    "pn_junction_e": svg_pn_junction_e,
    "vdw_isotherm": svg_vdw_isotherm,
    "binding_curve": svg_binding_curve,
    "ln_sigma_inv_t": svg_ln_sigma_inv_t,
    "lissajous": svg_lissajous,
    "step_above": svg_step_above,
    "miller_planes": svg_miller_planes,
    "bjt_ce": svg_bjt_ce,
    "doppler_shift": svg_doppler_shift,
    "thin_lens_4f": svg_thin_lens_4f,
}

if __name__ == "__main__":
    print(f"OK: {len(EXTRA_DIAGRAMS)} extra scientific SVG diagrams ready.")
