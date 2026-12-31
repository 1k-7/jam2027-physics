# -*- coding: utf-8 -*-
"""
Clean, resolution-independent scientific SVG diagram & chart generator.
Uses pure Python stdlib so every plot, circuit, crystal, wavefunction, and
weightage chart renders razor-sharp in light/dark themes, browsers, and print PDFs.
"""
import math

def _esc(s):
    return (str(s)
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;"))

def svg_wrap(w, h, body, title=""):
    t = f'<title>{_esc(title)}</title>' if title else ''
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="100%" style="max-width:{w}px;height:auto;display:block;margin:0.6rem auto;" '
        f'role="img" aria-label="{_esc(title)}">{t}'
        f'<rect width="{w}" height="{h}" rx="10" fill="#fcfcfa" stroke="#e2e0d8" stroke-width="1.2"/>'
        f'{body}</svg>'
    )

# ─── ANALYTICS CHARTS ────────────────────────────────────────────────────────

def chart_unit_weightage(modules):
    w, h = 680, 310
    left, right, top = 235, 70, 44
    bar_h = 22
    gap = 9
    max_pct = 18.0
    plot_w = w - left - right
    parts = [
        f'<text x="20" y="26" font-family="Inter,system-ui,sans-serif" font-size="14" font-weight="700" fill="#1b2430">Official PYQ Weightage by Module (2018–2026, n = 540 Questions)</text>'
    ]
    for tick in [0, 5, 10, 15]:
        x = left + (tick / max_pct) * plot_w
        parts.append(f'<line x1="{x:.1f}" y1="{top-4}" x2="{x:.1f}" y2="{top + len(modules)*(bar_h+gap)}" stroke="#e8e6df" stroke-dasharray="3,3"/>')
        parts.append(f'<text x="{x:.1f}" y="{top + len(modules)*(bar_h+gap) + 16}" text-anchor="middle" font-size="10" fill="#64748b" font-family="Inter,sans-serif">{tick}%</text>')
    for i, m in enumerate(modules):
        y = top + i * (bar_h + gap)
        bw = (m["share_pct"] / max_pct) * plot_w
        parts.append(f'<text x="{left-10}" y="{y+15}" text-anchor="end" font-size="11.5" font-weight="600" fill="#1e293b" font-family="Inter,sans-serif">{_esc(m["short"])}</text>')
        parts.append(f'<rect x="{left}" y="{y}" width="{bw:.1f}" height="{bar_h}" rx="5" fill="{m["color"]}" opacity="0.9"/>')
        trend = "↑" if m["trend"] in ("growing", "surging") else "•"
        parts.append(f'<text x="{left+bw+8:.1f}" y="{y+15}" font-size="11" font-weight="600" fill="#334155" font-family="Inter,sans-serif">{m["share_pct"]}% ({m["total_q_9yr"]} Q) {trend}</text>')
    parts.append(f'<text x="20" y="{h-10}" font-size="9.5" fill="#64748b" font-family="Inter,sans-serif">Source: 9 official IIT JAM PH papers (2018–2026). ↑ = growing share in latest 3 years.</text>')
    return svg_wrap(w, h, "".join(parts), "Official JAM PH weightage by module")

def chart_cutoffs(cutoffs):
    w, h = 680, 278
    pad_l, pad_r, pad_t, pad_b = 52, 26, 64, 42
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    max_y = 30.0
    n = len(cutoffs)
    def sx(i): return pad_l + (i / (n - 1)) * pw
    def sy(v): return pad_t + ph - (v / max_y) * ph
    parts = [
        f'<text x="20" y="24" font-family="Inter,system-ui,sans-serif" font-size="13.5" font-weight="700" fill="#1b2430">Official JAM Physics (PH) Qualifying Cutoffs (2019–2026, out of 100)</text>'
    ]
    for yv in [0, 10, 20, 30]:
        yy = sy(yv)
        parts.append(f'<line x1="{pad_l}" y1="{yy:.1f}" x2="{w-pad_r}" y2="{yy:.1f}" stroke="#e8e6df" stroke-dasharray="3,3"/>')
        parts.append(f'<text x="{pad_l-8}" y="{yy+4:.1f}" text-anchor="end" font-size="10" fill="#64748b" font-family="Inter,sans-serif">{yv}</text>')
    series = [("gen", "#1d4ed8", "General"), ("obc_ews", "#d97706", "OBC-NCL / EWS"), ("sc_st_pwd", "#059669", "SC / ST / PwD")]
    for key, col, lbl in series:
        pts = " ".join(f"{sx(i):.1f},{sy(c[key]):.1f}" for i, c in enumerate(cutoffs))
        parts.append(f'<polyline fill="none" stroke="{col}" stroke-width="2.4" points="{pts}"/>')
        for i, c in enumerate(cutoffs):
            cx, cy = sx(i), sy(c[key])
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.6" fill="{col}" stroke="#fff" stroke-width="1"/>')
            if key == "gen":
                parts.append(f'<text x="{cx:.1f}" y="{cy-9:.1f}" text-anchor="middle" font-size="9.5" font-weight="700" fill="{col}" font-family="Inter,sans-serif">{c[key]:.2f}</text>')
    for i, c in enumerate(cutoffs):
        parts.append(f'<text x="{sx(i):.1f}" y="{h-pad_b+18}" text-anchor="middle" font-size="10.5" fill="#334155" font-family="Inter,sans-serif">{c["year"]}</text>')
    # Legend on its own dedicated row between title (y=24) and plot top (y=64)
    lx = 22
    for idx, (_, col, lbl) in enumerate(series):
        xx = lx + idx * 124
        parts.append(f'<line x1="{xx}" y1="43" x2="{xx+16}" y2="43" stroke="{col}" stroke-width="2.6"/>')
        parts.append(f'<text x="{xx+21}" y="46.5" font-size="10.5" fill="#334155" font-family="Inter,sans-serif">{lbl}</text>')
    parts.append(f'<text x="20" y="{h-8}" font-size="9.5" fill="#64748b" font-family="Inter,sans-serif">Note: Lower cutoff = tougher paper (2026 GEN cutoff hit 12.04). Qualifying ≠ IIT seat; target 55–70+ for Top 100.</text>')
    return svg_wrap(w, h, "".join(parts), "Official JAM PH cutoffs 2019-2026")

# ─── PHYSICS DIAGRAMS ────────────────────────────────────────────────────────

def svg_sho_quantum_vs_classical():
    w, h = 440, 220
    cx, base_y = 220, 185
    scale_x, scale_y = 62, 130
    # Quantum ground state P(x) = (1/sqrt(pi)) exp(-x^2)
    qpts = []
    for k in range(-280, 281, 4):
        x = k / 100.0
        p = (1.0 / math.sqrt(math.pi)) * math.exp(-x * x)
        qpts.append(f"{cx + x*scale_x:.1f},{base_y - p*scale_y*1.3:.1f}")
    # Classical P(x) = 1 / (pi * sqrt(1 - x^2)) for |x| < 1 (turn pts at +-1)
    cpts = []
    for k in range(-96, 97, 3):
        x = k / 100.0
        p = min(1.05, 1.0 / (math.pi * math.sqrt(max(0.02, 1 - x*x))))
        cpts.append(f"{cx + x*scale_x:.1f},{base_y - p*scale_y*1.3:.1f}")
    body = f'''
    <text x="16" y="22" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">1D Harmonic Oscillator: Ground State (n=0) vs Classical P(x)</text>
    <line x1="36" y1="{base_y}" x2="408" y2="{base_y}" stroke="#334155" stroke-width="1.4"/>
    <line x1="{cx}" y1="36" x2="{cx}" y2="{base_y+4}" stroke="#334155" stroke-width="1.2"/>
    <line x1="{cx-scale_x}" y1="42" x2="{cx-scale_x}" y2="{base_y}" stroke="#94a3b8" stroke-dasharray="4,3"/>
    <line x1="{cx+scale_x}" y1="42" x2="{cx+scale_x}" y2="{base_y}" stroke="#94a3b8" stroke-dasharray="4,3"/>
    <text x="{cx-scale_x}" y="{base_y+14}" text-anchor="middle" font-size="10" fill="#475569">-x₀</text>
    <text x="{cx+scale_x}" y="{base_y+14}" text-anchor="middle" font-size="10" fill="#475569">+x₀</text>
    <text x="{cx}" y="{base_y+14}" text-anchor="middle" font-size="10" fill="#475569">0</text>
    <text x="412" y="{base_y+4}" font-size="11" font-style="italic" fill="#334155">x</text>
    <text x="{cx-10}" y="44" font-size="10.5" fill="#334155" text-anchor="end">P(x)</text>
    <polyline fill="none" stroke="#b45309" stroke-width="2.1" stroke-dasharray="6,4" points="{' '.join(cpts)}"/>
    <polyline fill="none" stroke="#0284c7" stroke-width="2.6" points="{' '.join(qpts)}"/>
    <rect x="280" y="38" width="142" height="44" rx="6" fill="#fff" stroke="#e2e0d8"/>
    <line x1="290" y1="53" x2="312" y2="53" stroke="#0284c7" stroke-width="2.5"/>
    <text x="318" y="56" font-size="10.5" fill="#1e293b">Quantum (n=0)</text>
    <line x1="290" y1="70" x2="312" y2="70" stroke="#b45309" stroke-width="2" stroke-dasharray="5,3"/>
    <text x="318" y="73" font-size="10.5" fill="#1e293b">Classical</text>
    <text x="220" y="210" text-anchor="middle" font-size="9.5" fill="#64748b">Quantum peaks at x=0 and tunnels past ±x₀ (P ≈ 15.7% outside!); Classical diverges at ±x₀.</text>
    '''
    return svg_wrap(w, h, body, "SHO quantum vs classical probability density")

def svg_infinite_well():
    w, h = 440, 225
    x0, x1 = 90, 350
    L = x1 - x0
    body = [
        '<text x="16" y="22" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">1D Infinite Potential Well: Eigenstates ψₙ(x) &amp; Energies Eₙ ∝ n²</text>',
        f'<line x1="{x0}" y1="36" x2="{x0}" y2="195" stroke="#1e293b" stroke-width="3"/>',
        f'<line x1="{x1}" y1="36" x2="{x1}" y2="195" stroke="#1e293b" stroke-width="3"/>',
        f'<line x1="{x0}" y1="195" x2="{x1}" y2="195" stroke="#1e293b" stroke-width="2.5"/>',
        f'<text x="{x0}" y="210" text-anchor="middle" font-size="10.5" fill="#334155">0</text>',
        f'<text x="{x1}" y="210" text-anchor="middle" font-size="10.5" fill="#334155">L</text>',
        f'<text x="48" y="115" text-anchor="middle" font-size="10.5" fill="#64748b">V = ∞</text>',
        f'<text x="392" y="115" text-anchor="middle" font-size="10.5" fill="#64748b">V = ∞</text>',
    ]
    levels = [(1, 178, "#0284c7", "E₁ (0 nodes)"), (2, 134, "#0f766e", "4E₁ (1 node)"), (3, 74, "#b45309", "9E₁ (2 nodes)")]
    for n, yb, col, lbl in levels:
        body.append(f'<line x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}" stroke="#cbd5e1" stroke-dasharray="4,3"/>')
        pts = []
        for k in range(0, 101):
            frac = k / 100.0
            px = x0 + frac * L
            py = yb - 24 * math.sin(n * math.pi * frac)
            pts.append(f"{px:.1f},{py:.1f}")
        body.append(f'<polyline fill="none" stroke="{col}" stroke-width="2.3" points="{" ".join(pts)}"/>')
        body.append(f'<text x="{x1+8}" y="{yb+4}" font-size="9.5" font-weight="600" fill="{col}">n={n}: {lbl}</text>')
    return svg_wrap(w, h, "".join(body), "1D infinite square well eigenstates")

def svg_fraunhofer_slit():
    w, h = 440, 200
    cx, by = 220, 162
    pts = []
    for k in range(-320, 321, 3):
        b = (k / 100.0) * math.pi
        val = 1.0 if abs(b) < 1e-6 else (math.sin(b) / b) ** 2
        pts.append(f"{cx + k*0.58:.1f},{by - val*115:.1f}")
    body = f'''
    <text x="16" y="22" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Single-Slit Fraunhofer Diffraction: I(β) = I₀ (sin β / β)²</text>
    <line x1="28" y1="{by}" x2="412" y2="{by}" stroke="#334155" stroke-width="1.3"/>
    <line x1="{cx}" y1="36" x2="{cx}" y2="{by+4}" stroke="#94a3b8" stroke-dasharray="3,3"/>
    <polyline fill="rgba(15,118,110,0.12)" stroke="#0f766e" stroke-width="2.4" points="{' '.join(pts)}"/>
    <text x="{cx}" y="{by+16}" text-anchor="middle" font-size="9.5" fill="#334155">0</text>
    <text x="{cx-58:.1f}" y="{by+16}" text-anchor="middle" font-size="9.5" fill="#334155">-π</text>
    <text x="{cx+58:.1f}" y="{by+16}" text-anchor="middle" font-size="9.5" fill="#334155">+π</text>
    <text x="{cx-116:.1f}" y="{by+16}" text-anchor="middle" font-size="9.5" fill="#334155">-2π</text>
    <text x="{cx+116:.1f}" y="{by+16}" text-anchor="middle" font-size="9.5" fill="#334155">+2π</text>
    <text x="{cx+8}" y="50" font-size="9.5" font-weight="600" fill="#0f766e">I₀</text>
    <text x="{cx+84}" y="148" font-size="9" fill="#475569">≈4.7% I₀</text>
    <text x="220" y="191" text-anchor="middle" font-size="9.5" fill="#64748b">Minima at a sin θ = mλ (m = ±1, ±2, ...). Central max width = 2λ/a (twice side maxima!)</text>
    '''
    return svg_wrap(w, h, body, "Single-slit Fraunhofer diffraction intensity curve")

def svg_carnot_ts_pv():
    w, h = 440, 200
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Carnot Cycle: P–V Diagram (Left) vs T–S Diagram (Right)</text>
    <!-- P-V -->
    <line x1="40" y1="165" x2="195" y2="165" stroke="#334155" stroke-width="1.3"/>
    <line x1="40" y1="42" x2="40" y2="165" stroke="#334155" stroke-width="1.3"/>
    <text x="198" y="168" font-size="10" fill="#334155">V</text>
    <text x="28" y="47" font-size="10" fill="#334155">P</text>
    <path d="M 65 62 Q 95 72 130 92 Q 145 120 170 138 Q 130 144 95 148 Q 76 112 65 62 Z" fill="rgba(220,38,38,0.08)" stroke="#dc2626" stroke-width="2.1"/>
    <circle cx="65" cy="62" r="3" fill="#dc2626"/><text x="53" y="59" font-size="9.5" font-weight="700" fill="#1e293b">A</text>
    <circle cx="130" cy="92" r="3" fill="#dc2626"/><text x="135" y="88" font-size="9.5" font-weight="700" fill="#1e293b">B</text>
    <circle cx="170" cy="138" r="3" fill="#dc2626"/><text x="174" y="140" font-size="9.5" font-weight="700" fill="#1e293b">C</text>
    <circle cx="95" cy="148" r="3" fill="#dc2626"/><text x="82" y="159" font-size="9.5" font-weight="700" fill="#1e293b">D</text>
    <text x="108" y="118" text-anchor="middle" font-size="9" fill="#b91c1c">W = ∮PdV</text>
    <text x="112" y="69" font-size="8.5" fill="#475569">T₁ (iso)</text>
    <text x="134" y="158" font-size="8.5" fill="#475569">T₂ (iso)</text>
    <!-- T-S -->
    <line x1="255" y1="165" x2="412" y2="165" stroke="#334155" stroke-width="1.3"/>
    <line x1="255" y1="42" x2="255" y2="165" stroke="#334155" stroke-width="1.3"/>
    <text x="415" y="168" font-size="10" fill="#334155">S</text>
    <text x="243" y="47" font-size="10" fill="#334155">T</text>
    <rect x="290" y="66" width="90" height="72" fill="rgba(29,78,216,0.09)" stroke="#1d4ed8" stroke-width="2.1"/>
    <text x="281" y="63" font-size="9.5" font-weight="700" fill="#1e293b">A</text>
    <text x="383" y="63" font-size="9.5" font-weight="700" fill="#1e293b">B</text>
    <text x="383" y="148" font-size="9.5" font-weight="700" fill="#1e293b">C</text>
    <text x="281" y="148" font-size="9.5" font-weight="700" fill="#1e293b">D</text>
    <line x1="255" y1="66" x2="290" y2="66" stroke="#94a3b8" stroke-dasharray="3,2"/>
    <line x1="255" y1="138" x2="290" y2="138" stroke="#94a3b8" stroke-dasharray="3,2"/>
    <text x="251" y="70" text-anchor="end" font-size="9" fill="#334155">T₁</text>
    <text x="251" y="141" text-anchor="end" font-size="9" fill="#334155">T₂</text>
    <text x="335" y="106" text-anchor="middle" font-size="9.5" fill="#1d4ed8">W = (T₁−T₂)ΔS</text>
    <text x="290" y="179" text-anchor="middle" font-size="9" fill="#475569">S₁</text>
    <text x="380" y="179" text-anchor="middle" font-size="9" fill="#475569">S₂</text>
    <text x="220" y="193" text-anchor="middle" font-size="9.5" fill="#64748b">Efficiency η = 1 − T₂/T₁ = (T₁−T₂)ΔS / (T₁ΔS). Note: Adiabats BC &amp; DA are vertical on T–S (ΔS = 0)!</text>
    '''
    return svg_wrap(w, h, body, "Carnot cycle PV and TS diagrams")

def svg_first_order_phase():
    w, h = 440, 175
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">First-Order Phase Transition at T_c (Melting / Boiling)</text>
    <!-- g(T) -->
    <line x1="36" y1="145" x2="145" y2="145" stroke="#334155" stroke-width="1.2"/>
    <line x1="36" y1="40" x2="36" y2="145" stroke="#334155" stroke-width="1.2"/>
    <polyline fill="none" stroke="#1d4ed8" stroke-width="2.2" points="42,58 90,82 138,132"/>
    <line x1="90" y1="82" x2="90" y2="145" stroke="#94a3b8" stroke-dasharray="3,2"/>
    <text x="90" y="158" text-anchor="middle" font-size="9.5" fill="#334155">T_c</text>
    <text x="26" y="48" font-size="10" fill="#334155">g</text>
    <text x="90" y="170" text-anchor="middle" font-size="8.8" fill="#64748b">Continuous (kink!)</text>
    <!-- S(T) -->
    <line x1="172" y1="145" x2="282" y2="145" stroke="#334155" stroke-width="1.2"/>
    <line x1="172" y1="40" x2="172" y2="145" stroke="#334155" stroke-width="1.2"/>
    <polyline fill="none" stroke="#dc2626" stroke-width="2.2" points="178,128 226,112 226,64 274,48"/>
    <text x="226" y="158" text-anchor="middle" font-size="9.5" fill="#334155">T_c</text>
    <text x="160" y="48" font-size="10" fill="#334155">S</text>
    <text x="231" y="92" font-size="8.5" fill="#dc2626">ΔS=L/T_c</text>
    <text x="227" y="170" text-anchor="middle" font-size="8.8" fill="#64748b">Jump discontinuity</text>
    <!-- C_p(T) -->
    <line x1="310" y1="145" x2="420" y2="145" stroke="#334155" stroke-width="1.2"/>
    <line x1="310" y1="40" x2="310" y2="145" stroke="#334155" stroke-width="1.2"/>
    <polyline fill="none" stroke="#059669" stroke-width="2.2" points="316,120 361,116 363,44 367,44 369,112 414,108"/>
    <text x="365" y="158" text-anchor="middle" font-size="9.5" fill="#334155">T_c</text>
    <text x="296" y="48" font-size="10" fill="#334155">C_p</text>
    <text x="365" y="170" text-anchor="middle" font-size="8.8" fill="#64748b">δ-spike (C_p → ∞)</text>
    '''
    return svg_wrap(w, h, body, "First-order phase transition g, S, Cp vs T")

def svg_bragg_crystal():
    w, h = 440, 190
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Bragg Diffraction: 2d sin θ = nλ (Path Difference = AB + BC)</text>
    <line x1="60" y1="88" x2="380" y2="88" stroke="#64748b" stroke-width="1.5"/>
    <line x1="60" y1="138" x2="380" y2="138" stroke="#64748b" stroke-width="1.5"/>
    <!-- Atoms -->
    <g fill="#1d4ed8">
      <circle cx="110" cy="88" r="5"/><circle cx="165" cy="88" r="5"/><circle cx="220" cy="88" r="5"/><circle cx="275" cy="88" r="5"/><circle cx="330" cy="88" r="5"/>
      <circle cx="110" cy="138" r="5"/><circle cx="165" cy="138" r="5"/><circle cx="220" cy="138" r="5"/><circle cx="275" cy="138" r="5"/><circle cx="330" cy="138" r="5"/>
    </g>
    <!-- Incident & reflected rays -->
    <polyline fill="none" stroke="#dc2626" stroke-width="2" points="105,36 220,88 335,36"/>
    <polyline fill="none" stroke="#0f766e" stroke-width="2" points="55,62 220,138 385,62"/>
    <line x1="220" y1="88" x2="220" y2="138" stroke="#1e293b" stroke-dasharray="3,2"/>
    <line x1="220" y1="88" x2="184" y2="122" stroke="#b45309" stroke-width="1.5" stroke-dasharray="3,2"/>
    <line x1="220" y1="88" x2="256" y2="122" stroke="#b45309" stroke-width="1.5" stroke-dasharray="3,2"/>
    <text x="155" y="133" font-size="9.5" font-weight="700" fill="#b45309">d sinθ</text>
    <text x="250" y="133" font-size="9.5" font-weight="700" fill="#b45309">d sinθ</text>
    <text x="226" y="114" font-size="10" font-weight="700" fill="#1e293b">d</text>
    <text x="180" y="83" font-size="10" fill="#dc2626">θ</text>
    <text x="254" y="83" font-size="10" fill="#dc2626">θ</text>
    <text x="220" y="172" text-anchor="middle" font-size="9.5" fill="#475569">Cubic spacing: d_hkl = a / √(h²+k²+l²) | SC: all | BCC: h+k+l even | FCC: h,k,l all even or all odd</text>
    '''
    return svg_wrap(w, h, body, "Bragg X-ray diffraction geometry")

def svg_zener_regulator():
    w, h = 440, 175
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Zener Voltage Regulator: ON-State Bounds (V_in,min &amp; V_in,max)</text>
    <line x1="40" y1="62" x2="115" y2="62" stroke="#1e293b" stroke-width="2"/>
    <rect x="115" y="50" width="58" height="24" rx="3" fill="#fff" stroke="#1e293b" stroke-width="2"/>
    <text x="144" y="66" text-anchor="middle" font-size="10" font-weight="700" fill="#1e293b">R_S</text>
    <line x1="173" y1="62" x2="335" y2="62" stroke="#1e293b" stroke-width="2"/>
    <line x1="40" y1="140" x2="335" y2="140" stroke="#1e293b" stroke-width="2"/>
    <!-- Zener branch -->
    <line x1="230" y1="62" x2="230" y2="92" stroke="#1e293b" stroke-width="2"/>
    <polygon points="218,112 242,112 230,92" fill="#059669" stroke="#1e293b" stroke-width="1.5"/>
    <polyline fill="none" stroke="#1e293b" stroke-width="2" points="214,88 218,92 242,92 246,96"/>
    <line x1="230" y1="112" x2="230" y2="140" stroke="#1e293b" stroke-width="2"/>
    <text x="200" y="106" text-anchor="end" font-size="9.5" font-weight="700" fill="#059669">V_Z</text>
    <!-- Load branch -->
    <line x1="335" y1="62" x2="335" y2="80" stroke="#1e293b" stroke-width="2"/>
    <rect x="323" y="80" width="24" height="44" rx="3" fill="#fff" stroke="#1e293b" stroke-width="2"/>
    <text x="335" y="106" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1e293b">R_L</text>
    <line x1="335" y1="124" x2="335" y2="140" stroke="#1e293b" stroke-width="2"/>
    <text x="36" y="106" text-anchor="end" font-size="11" font-weight="700" fill="#1d4ed8">V_i</text>
    <circle cx="40" cy="62" r="3.5" fill="#fff" stroke="#1e293b" stroke-width="1.8"/>
    <circle cx="40" cy="140" r="3.5" fill="#fff" stroke="#1e293b" stroke-width="1.8"/>
    <text x="358" y="106" font-size="10" font-weight="700" fill="#b45309">V_L = V_Z</text>
    <text x="220" y="162" text-anchor="middle" font-size="9.5" fill="#475569">V_i,min = V_Z(1 + R_S/R_L)  |  V_i,max = V_Z + R_S(V_Z/R_L + I_ZM)</text>
    '''
    return svg_wrap(w, h, body, "Zener diode voltage regulator circuit")

def svg_opamp_diff():
    w, h = 440, 175
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Ideal Op-Amp Golden Rules: V₊ = V₋  &amp;  I₊ = I₋ = 0</text>
    <polygon points="180,52 180,142 290,97" fill="#f8fafc" stroke="#1e293b" stroke-width="2.2"/>
    <text x="192" y="84" font-size="14" font-weight="700" fill="#dc2626">−</text>
    <text x="192" y="120" font-size="13" font-weight="700" fill="#059669">+</text>
    <!-- Inverting input -->
    <line x1="42" y1="79" x2="90" y2="79" stroke="#1e293b" stroke-width="1.8"/>
    <rect x="90" y="70" width="44" height="18" fill="#fff" stroke="#1e293b" stroke-width="1.6"/>
    <text x="112" y="83" text-anchor="middle" font-size="9" font-weight="700">R₁</text>
    <line x1="134" y1="79" x2="180" y2="79" stroke="#1e293b" stroke-width="1.8"/>
    <text x="36" y="83" text-anchor="end" font-size="10" font-weight="700" fill="#1d4ed8">V₁</text>
    <!-- Feedback -->
    <line x1="158" y1="79" x2="158" y2="42" stroke="#1e293b" stroke-width="1.8"/>
    <line x1="158" y1="42" x2="210" y2="42" stroke="#1e293b" stroke-width="1.8"/>
    <rect x="210" y="33" width="46" height="18" fill="#fff" stroke="#1e293b" stroke-width="1.6"/>
    <text x="233" y="46" text-anchor="middle" font-size="9" font-weight="700">R_f</text>
    <line x1="256" y1="42" x2="320" y2="42" stroke="#1e293b" stroke-width="1.8"/>
    <line x1="320" y1="42" x2="320" y2="97" stroke="#1e293b" stroke-width="1.8"/>
    <!-- Non-inverting -->
    <line x1="42" y1="115" x2="90" y2="115" stroke="#1e293b" stroke-width="1.8"/>
    <rect x="90" y="106" width="44" height="18" fill="#fff" stroke="#1e293b" stroke-width="1.6"/>
    <text x="112" y="119" text-anchor="middle" font-size="9" font-weight="700">R₂</text>
    <line x1="134" y1="115" x2="180" y2="115" stroke="#1e293b" stroke-width="1.8"/>
    <text x="36" y="119" text-anchor="end" font-size="10" font-weight="700" fill="#059669">V₂</text>
    <line x1="158" y1="115" x2="158" y2="128" stroke="#1e293b" stroke-width="1.6"/>
    <rect x="147" y="128" width="22" height="22" fill="#fff" stroke="#1e293b" stroke-width="1.5"/>
    <text x="158" y="143" text-anchor="middle" font-size="8">R₃</text>
    <line x1="158" y1="150" x2="158" y2="160" stroke="#1e293b" stroke-width="1.6"/>
    <line x1="149" y1="160" x2="167" y2="160" stroke="#1e293b" stroke-width="1.8"/>
    <!-- Out -->
    <line x1="290" y1="97" x2="365" y2="97" stroke="#1e293b" stroke-width="2"/>
    <text x="372" y="101" font-size="10.5" font-weight="700" fill="#b45309">V_out</text>
    <text x="332" y="152" text-anchor="middle" font-size="9.5" fill="#475569">If R_f/R₁ = R₃/R₂:</text>
    <text x="332" y="165" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1e293b">V_out = (R_f/R₁)(V₂ − V₁)</text>
    '''
    return svg_wrap(w, h, body, "Ideal Op-Amp difference amplifier")

def svg_mb_speed_dist():
    w, h = 440, 200
    x0, by = 46, 162
    def fmb(v, a):
        return (v*v / (a**3)) * math.exp(-(v*v)/(2*a*a))
    # T1 (a=0.7) vs T2 (a=1.1)
    pts1, pts2 = [], []
    for k in range(0, 320, 4):
        v = k / 80.0
        pts1.append(f"{x0 + k*1.12:.1f},{by - fmb(v,0.7)*140:.1f}")
        pts2.append(f"{x0 + k*1.12:.1f},{by - fmb(v,1.1)*140:.1f}")
    body = f'''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Maxwell–Boltzmann Speed Distribution: v_p &lt; v_avg &lt; v_rms</text>
    <line x1="{x0}" y1="{by}" x2="412" y2="{by}" stroke="#334155" stroke-width="1.3"/>
    <line x1="{x0}" y1="36" x2="{x0}" y2="{by}" stroke="#334155" stroke-width="1.3"/>
    <polyline fill="none" stroke="#1d4ed8" stroke-width="2.4" points="{' '.join(pts1)}"/>
    <polyline fill="none" stroke="#dc2626" stroke-width="2.2" stroke-dasharray="6,3" points="{' '.join(pts2)}"/>
    <text x="172" y="54" font-size="9.5" font-weight="700" fill="#1d4ed8">Lower T (sharper peak)</text>
    <text x="275" y="102" font-size="9.5" font-weight="700" fill="#dc2626">Higher T (broader, flatter)</text>
    <line x1="{x0+1.414*0.7*89.6:.1f}" y1="62" x2="{x0+1.414*0.7*89.6:.1f}" y2="{by}" stroke="#059669" stroke-dasharray="2,2"/>
    <line x1="{x0+1.596*0.7*89.6:.1f}" y1="68" x2="{x0+1.596*0.7*89.6:.1f}" y2="{by}" stroke="#d97706" stroke-dasharray="2,2"/>
    <line x1="{x0+1.732*0.7*89.6:.1f}" y1="74" x2="{x0+1.732*0.7*89.6:.1f}" y2="{by}" stroke="#7c3aed" stroke-dasharray="2,2"/>
    <text x="220" y="191" text-anchor="middle" font-size="9.5" fill="#475569">Ratio v_p : v_avg : v_rms = √2 : √(8/π) : √3  ≈  1.00 : 1.13 : 1.22</text>
    '''
    return svg_wrap(w, h, body, "Maxwell-Boltzmann speed distribution")

def svg_minkowski_lightcone():
    w, h = 440, 200
    cx, cy = 220, 128
    body = f'''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Minkowski Spacetime Interval: Δs² = c²Δt² − (Δx² + Δy² + Δz²)</text>
    <polygon points="{cx},{cy} {cx-82},46 {cx+82},46" fill="rgba(2,132,199,0.12)"/>
    <line x1="80" y1="{cy}" x2="360" y2="{cy}" stroke="#334155" stroke-width="1.3"/>
    <line x1="{cx}" y1="36" x2="{cx}" y2="174" stroke="#334155" stroke-width="1.3"/>
    <line x1="{cx-86}" y1="42" x2="{cx+46}" y2="174" stroke="#d97706" stroke-width="2"/>
    <line x1="{cx+86}" y1="42" x2="{cx-46}" y2="174" stroke="#d97706" stroke-width="2"/>
    <text x="{cx}" y="58" text-anchor="middle" font-size="10" font-weight="700" fill="#0284c7">Time-like (Δs² &gt; 0)</text>
    <text x="{cx+108}" y="106" text-anchor="middle" font-size="10" font-weight="700" fill="#dc2626">Space-like (Δs² &lt; 0)</text>
    <text x="{cx-108}" y="106" text-anchor="middle" font-size="10" font-weight="700" fill="#dc2626">Space-like</text>
    <text x="{cx+68}" y="47" font-size="9" font-weight="700" fill="#d97706">Light-like (Δs²=0)</text>
    <text x="366" y="{cy+4}" font-size="10.5" font-style="italic" fill="#334155">x</text>
    <text x="{cx+8}" y="40" font-size="10.5" font-style="italic" fill="#334155">ct</text>
    <text x="220" y="191" text-anchor="middle" font-size="9.5" fill="#64748b">Causal signals travel only inside/on the light cone (v ≤ c). Spacetime interval Δs² is Lorentz invariant!</text>
    '''
    return svg_wrap(w, h, body, "Minkowski spacetime diagram and light cone")

def svg_polar_coords():
    w, h = 440, 195
    ox, oy = 115, 152
    r = 95
    ang = math.radians(36)
    px, py = ox + r * math.cos(ang), oy - r * math.sin(ang)
    rx, ry = px + 36 * math.cos(ang), py - 36 * math.sin(ang)
    tx, ty = px - 36 * math.sin(ang), py - 36 * math.cos(ang)
    body = f'''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Plane Polar Coordinates: Rotating Unit Vectors r̂(θ), θ̂(θ)</text>
    <line x1="65" y1="{oy}" x2="260" y2="{oy}" stroke="#334155" stroke-width="1.3"/>
    <line x1="{ox}" y1="{oy+18}" x2="{ox}" y2="42" stroke="#334155" stroke-width="1.3"/>
    <line x1="{ox}" y1="{oy}" x2="{px:.1f}" y2="{py:.1f}" stroke="#1d4ed8" stroke-width="2.2"/>
    <circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="#1d4ed8"/>
    <line x1="{px:.1f}" y1="{py:.1f}" x2="{rx:.1f}" y2="{ry:.1f}" stroke="#dc2626" stroke-width="2.4"/>
    <line x1="{px:.1f}" y1="{py:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="#059669" stroke-width="2.4"/>
    <text x="{rx+5:.1f}" y="{ry:.1f}" font-size="11" font-weight="700" fill="#dc2626">r̂</text>
    <text x="{tx-12:.1f}" y="{ty-2:.1f}" font-size="11" font-weight="700" fill="#059669">θ̂</text>
    <text x="{ox+42}" y="{oy-10}" font-size="10.5" fill="#1e293b">θ</text>
    <text x="275" y="70" font-size="10.5" font-weight="700" fill="#1e293b">Key Identities:</text>
    <text x="275" y="92" font-size="10" fill="#dc2626">dr̂/dθ = +θ̂  |  dθ̂/dθ = −r̂</text>
    <text x="275" y="114" font-size="10" fill="#1e293b">v = ṙ r̂ + rθ̇ θ̂</text>
    <text x="275" y="136" font-size="10" fill="#1e293b">a = (r̈ − rθ̇²) r̂ + (rθ̈ + 2ṙθ̇) θ̂</text>
    <text x="275" y="158" font-size="9.5" fill="#64748b">2ṙθ̇ = Coriolis | −rθ̇² = Centripetal</text>
    '''
    return svg_wrap(w, h, body, "Plane polar coordinates and unit vectors")

def svg_em_boundary():
    w, h = 440, 180
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Electrostatic Boundary Conditions at Dielectric Interface (σ_f = 0)</text>
    <rect x="40" y="42" width="360" height="58" fill="rgba(29,78,216,0.06)"/>
    <rect x="40" y="100" width="360" height="58" fill="rgba(180,83,9,0.07)"/>
    <line x1="40" y1="100" x2="400" y2="100" stroke="#1e293b" stroke-width="2.2"/>
    <text x="52" y="62" font-size="10.5" font-weight="700" fill="#1d4ed8">Medium 1 (ε₁ = ε₀εᵣ₁)</text>
    <text x="52" y="148" font-size="10.5" font-weight="700" fill="#b45309">Medium 2 (ε₂ = ε₀εᵣ₂)</text>
    <!-- Continuous arrows -->
    <rect x="200" y="48" width="188" height="44" rx="5" fill="#fff" stroke="#cbd5e1"/>
    <text x="294" y="66" text-anchor="middle" font-size="10" font-weight="700" fill="#059669">E₁∥ = E₂∥  (Continuous)</text>
    <text x="294" y="82" text-anchor="middle" font-size="10" font-weight="700" fill="#059669">D₁⊥ = D₂⊥  (if σ_f = 0)</text>
    <rect x="200" y="108" width="188" height="44" rx="5" fill="#fff" stroke="#cbd5e1"/>
    <text x="294" y="126" text-anchor="middle" font-size="9.5" fill="#dc2626">D₁∥ ≠ D₂∥  |  E₁⊥ ≠ E₂⊥</text>
    <text x="294" y="142" text-anchor="middle" font-size="9.5" fill="#dc2626">P₁⊥ ≠ P₂⊥  (bound charge σ_b)</text>
    <line x1="125" y1="74" x2="125" y2="126" stroke="#1e293b" stroke-width="1.8" stroke-dasharray="3,2"/>
    <text x="131" y="96" font-size="9.5" fill="#334155">n̂</text>
    '''
    return svg_wrap(w, h, body, "Electrostatic boundary conditions across two dielectrics")

def svg_step_potential():
    w, h = 440, 185
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Quantum Step Potential (V₀): E &lt; V₀ (Total Reflection + Decay)</text>
    <line x1="40" y1="150" x2="405" y2="150" stroke="#334155" stroke-width="1.3"/>
    <polyline fill="none" stroke="#1e293b" stroke-width="2.4" points="40,150 220,150 220,58 405,58"/>
    <line x1="40" y1="104" x2="405" y2="104" stroke="#d97706" stroke-width="1.5" stroke-dasharray="5,3"/>
    <text x="48" y="99" font-size="9.5" font-weight="700" fill="#d97706">E &lt; V₀</text>
    <text x="382" y="52" font-size="10" font-weight="700" fill="#1e293b">V₀</text>
    <!-- Oscillating left + exponential decay right -->
    <path d="M 45 104 Q 65 72 85 104 T 125 104 T 165 104 T 205 104 Q 213 94 220 90 Q 252 103 310 104 L 395 104" fill="none" stroke="#0284c7" stroke-width="2.3"/>
    <text x="125" y="138" text-anchor="middle" font-size="9.5" fill="#0284c7">Oscillatory: e^{ik₁x} + r e^{-ik₁x}</text>
    <text x="315" y="90" text-anchor="middle" font-size="9.5" fill="#dc2626">Evanescent: e^{-κx}</text>
    <text x="220" y="172" text-anchor="middle" font-size="9.5" fill="#475569">E &lt; V₀: R = 1, T = 0, |ψ|² ∝ e^{-2κx} | E &gt; V₀: R = [(k₁−k₂)/(k₁+k₂)]²</text>
    '''
    return svg_wrap(w, h, body, "Quantum step potential E less than V0")

def svg_fermi_level_p():
    w, h = 440, 185
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">Fermi Energy E_F vs Temperature T (n-type vs p-type vs Intrinsic)</text>
    <line x1="58" y1="158" x2="395" y2="158" stroke="#334155" stroke-width="1.3"/>
    <line x1="58" y1="42" x2="58" y2="158" stroke="#334155" stroke-width="1.3"/>
    <line x1="58" y1="54" x2="390" y2="54" stroke="#1e293b" stroke-width="1.8"/>
    <text x="50" y="57" text-anchor="end" font-size="9.5" font-weight="700" fill="#1e293b">E_c</text>
    <line x1="58" y1="146" x2="390" y2="146" stroke="#1e293b" stroke-width="1.8"/>
    <text x="50" y="149" text-anchor="end" font-size="9.5" font-weight="700" fill="#1e293b">E_v</text>
    <line x1="58" y1="100" x2="390" y2="100" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4,3"/>
    <text x="50" y="103" text-anchor="end" font-size="9.5" fill="#64748b">E_i</text>
    <!-- n-type curve -->
    <path d="M 58 62 Q 160 66 240 86 T 385 98" fill="none" stroke="#1d4ed8" stroke-width="2.3"/>
    <text x="115" y="76" font-size="9.5" font-weight="700" fill="#1d4ed8">n-type (starts at (E_c+E_d)/2)</text>
    <!-- p-type curve -->
    <path d="M 58 138 Q 160 134 240 114 T 385 102" fill="none" stroke="#dc2626" stroke-width="2.3"/>
    <text x="115" y="131" font-size="9.5" font-weight="700" fill="#dc2626">p-type (starts at (E_v+E_a)/2)</text>
    <text x="398" y="162" font-size="10.5" fill="#334155">T</text>
    <text x="226" y="176" text-anchor="middle" font-size="9.5" fill="#64748b">As T → ∞ (intrinsic regime), both n-type and p-type E_F converge to mid-gap E_i = (E_c+E_v)/2.</text>
    '''
    return svg_wrap(w, h, body, "Fermi level vs temperature for semiconductors")

def svg_green_vector_box():
    w, h = 440, 170
    body = '''
    <text x="16" y="21" font-size="12.5" font-weight="700" fill="#1b2430" font-family="Inter,sans-serif">The Three Fundamental Integral Theorems (One Unified Idea!)</text>
    <rect x="18" y="40" width="128" height="104" rx="8" fill="#eef2ff" stroke="#4338ca" stroke-width="1.4"/>
    <text x="82" y="60" text-anchor="middle" font-size="10.5" font-weight="700" fill="#4338ca">Green's (2D)</text>
    <text x="82" y="84" text-anchor="middle" font-size="9.5" fill="#1e293b">∮(Pdx + Qdy)</text>
    <text x="82" y="102" text-anchor="middle" font-size="9.5" fill="#1e293b">= ∬(∂Q/∂x − ∂P/∂y)dA</text>
    <text x="82" y="128" text-anchor="middle" font-size="8.5" fill="#475569">Area = ½∮(xdy−ydx)</text>
    <rect x="156" y="40" width="128" height="104" rx="8" fill="#f0fdf4" stroke="#059669" stroke-width="1.4"/>
    <text x="220" y="60" text-anchor="middle" font-size="10.5" font-weight="700" fill="#059669">Stokes' (3D Loop)</text>
    <text x="220" y="84" text-anchor="middle" font-size="9.5" fill="#1e293b">∮ F · dr</text>
    <text x="220" y="102" text-anchor="middle" font-size="9.5" fill="#1e293b">= ∬(∇×F) · dS</text>
    <text x="220" y="128" text-anchor="middle" font-size="8.5" fill="#475569">Pick flattest surface S!</text>
    <rect x="294" y="40" width="128" height="104" rx="8" fill="#fffbeb" stroke="#b45309" stroke-width="1.4"/>
    <text x="358" y="60" text-anchor="middle" font-size="10.5" font-weight="700" fill="#b45309">Gauss Div (3D Vol)</text>
    <text x="358" y="84" text-anchor="middle" font-size="9.5" fill="#1e293b">∯ F · dS</text>
    <text x="358" y="102" text-anchor="middle" font-size="9.5" fill="#1e293b">= ∭(∇·F) dV</text>
    <text x="358" y="128" text-anchor="middle" font-size="8.5" fill="#475569">∯ r·n̂ dS = 3V!</text>
    <text x="220" y="160" text-anchor="middle" font-size="9.5" fill="#64748b">Closed-boundary integral of a field = interior integral of its derivative (curl / divergence).</text>
    '''
    return svg_wrap(w, h, body, "Fundamental vector calculus theorems comparison")

DIAGRAMS = {
    "sho_qc": svg_sho_quantum_vs_classical,
    "inf_well": svg_infinite_well,
    "fraunhofer": svg_fraunhofer_slit,
    "carnot": svg_carnot_ts_pv,
    "phase1": svg_first_order_phase,
    "bragg": svg_bragg_crystal,
    "zener": svg_zener_regulator,
    "opamp": svg_opamp_diff,
    "mb_dist": svg_mb_speed_dist,
    "minkowski": svg_minkowski_lightcone,
    "polar": svg_polar_coords,
    "em_bc": svg_em_boundary,
    "step_pot": svg_step_potential,
    "fermi_p": svg_fermi_level_p,
    "vec_thms": svg_green_vector_box,
}

if __name__ == "__main__":
    print(f"OK: {len(DIAGRAMS)} reusable scientific SVG generators ready.")
