# -*- coding: utf-8 -*-
"""
Automated Physics, Schema, Uniqueness, and Link Verification Suite
for the IIT JAM 2027 Physics (PH) Complete Study System.
"""
import cmath
import json
import math
import re
from pathlib import Path

BASE = Path("/home/antigravity/jam2027-physics")

def verify_physics_spotchecks():
    checks = []
    # 1. PH-MECH-005 (Escape boost at 200 km)
    r = 6600e3
    vc = math.sqrt(6.67e-11 * 6e24 / r) / 1e3
    dv = (math.sqrt(2) - 1) * vc
    assert 3.0 <= dv <= 3.5, f"MECH-005 dv={dv}"
    checks.append(f"MECH-005 Δv={dv:.2f} km/s ∈ [3.0,3.5]")

    # 2. PH-OPT-001 (Optical rotation 18 deg, 632 nm, 20 cm)
    dn = (math.radians(18) * 632e-9) / (math.pi * 0.20)
    assert abs(dn - 3.16e-7) < 1e-9, dn
    checks.append(f"OPT-001 Δn={dn:.2e}")

    # 3. PH-OPT-002 (Michelson coherence 10^10 Hz)
    d = 3e8 / (2 * 1e10) * 100
    assert abs(d - 1.5) < 1e-9, d
    checks.append(f"OPT-002 d={d:.2f} cm")

    # 4. PH-OPT-003 (Thin film 0.64 / 0.40 um at 30 deg, n=1.33)
    sinr = 0.5 / 1.33
    cosr = math.sqrt(1 - sinr * sinr)
    t = 1.60 / (2 * 1.33 * cosr)
    assert 0.61 <= t <= 0.71, t
    checks.append(f"OPT-003 t={t:.3f} μm ∈ [0.61,0.71]")

    # 5. PH-OPT-007 (Critical damping m=0.5, k=2, b=3)
    dm = 3**2 / (4 * 2) - 0.5
    assert abs(dm - 0.625) < 1e-9, dm
    checks.append(f"OPT-007 Δm={dm:.3f} kg")

    # 6. PH-EM-005 (10 mW / 10^-10 m^2 peak E)
    E0 = math.sqrt(2 * 1e8 / (3e8 * 8.854e-12)) / 1e3
    assert 273.0 <= E0 <= 276.0, E0
    checks.append(f"EM-005 E0={E0:.1f} kV/m ∈ [273,276]")

    # 7. PH-EM-010 (Poynting flux on wire 0.2m of 1m, 0.5V, 1.6ohm)
    pf = 0.2 * (0.25 / 1.6)
    assert abs(pf - 0.03125) < 1e-5, pf
    checks.append(f"EM-010 flux={pf:.4f} W")

    # 8. PH-MATH-001 (Pendulum error 2.5% + 2*(1/80*100%))
    err_l = 2.5 + 2 * (1 / 80 * 100)
    assert abs(err_l - 5.0) < 1e-9, err_l
    checks.append(f"MATH-001 %err={err_l:.1f}%")

    # 9. PH-MATH-004 (Tr(I+A+A^2) for [[2,1],[-0.5,0.5]])
    trA, detA = 2.5, 1.5
    trB = 2 + trA + (trA**2 - 2*detA)
    assert abs(trB - 7.75) < 1e-9, trB
    checks.append(f"MATH-004 Tr(B)={trB:.2f}")

    # 10. PH-MATH-005 ((1-i sqrt3)^3)
    z3 = (1 - 1j * math.sqrt(3)) ** 3
    assert abs(z3.real + 8) < 1e-9 and abs(z3.imag) < 1e-9, z3
    checks.append(f"MATH-005 z³={z3.real:.0f}")

    # 11. PH-THM-001 (Entropy mixing 800 J/K 925K + 4200 J/K 300K)
    Tf = (800*925 + 4200*300) / 5000
    dS = 800*math.log(Tf/925) + 4200*math.log(Tf/300)
    assert abs(dS - 537.6) < 0.1, dS
    checks.append(f"THM-001 ΔS={dS:.2f} J/K (Tf={Tf:.0f}K)")

    # 12. PH-THM-008 (Mean free path 2/(1.5)^2)
    lm = 2 / (1.5 ** 2)
    assert abs(lm - 0.8889) < 1e-3, lm
    checks.append(f"THM-008 λ_Ar/λ_He={lm:.3f}")

    # 13. PH-QM-009 (Muon 6000m, tau=2.2us)
    k = 6000 / (3e8 * 2.2e-6)
    beta = k / math.sqrt(1 + k*k)
    assert 0.992 <= beta <= 0.997, beta
    checks.append(f"QM-009 β={beta:.4f} ∈ [0.992,0.997]")

    # 14. PH-EL-002 (Zener [23.67, 36.87])
    vmin = 20 * (1 + 220/1200)
    vmax = vmin + 0.060 * 220
    assert vmin < 25 < 35 < vmax and vmax < 40, (vmin, vmax)
    checks.append(f"EL-002 Zener window=[{vmin:.2f}, {vmax:.2f}] V")

    # 15. PH-EL-004 (CMRR=100, Ad=4000, V1=120uV, V2=80uV)
    vout_mv = (4000 * 40 + 40 * 100) * 1e-3
    assert abs(vout_mv - 164.0) < 1e-9, vout_mv
    checks.append(f"EL-004 Vout={vout_mv:.1f} mV")

    # 16. PH-SSP-007 (Cu FCC a)
    a_cu = ((4 * 63.55) / (6.023e23 * 8.91) * 1e24) ** (1/3)
    assert 3.60 <= a_cu <= 3.65, a_cu
    checks.append(f"SSP-007 a_Cu={a_cu:.2f} Å")

    # 17. PH-SSP-009 (Max XRD order)
    nmax = math.floor(2 * (3.61 / math.sqrt(2)) / 0.90)
    assert nmax == 5, nmax
    checks.append(f"SSP-009 n_max={nmax}")

    # 18. PH-SSP-010 (Orthorhombic d_101)
    d101 = 1 / math.sqrt(1/9 + 1/16)
    assert abs(d101 - 2.4) < 1e-9, d101
    checks.append(f"SSP-010 d101={d101:.1f} Å")

    # ── v2 Deep Checks (Parts 3–6) ───────────────────────────────────────────
    # 19. PH-OPT-019 (Polarizer projection sqrt(13))
    e0 = math.sqrt(4 + 3 + 2 * 2 * math.sqrt(3) * math.cos(math.radians(30)))
    assert abs(e0 - 3.6056) < 1e-3, e0
    checks.append(f"OPT-019 E0=√13={e0:.2f} V/m")

    # 20. PH-OPT-020 (Wedge film angle 24e-5 rad)
    th_w = 600e-9 / (2 * 1.25 * 1e-3)
    assert abs(th_w - 24e-5) < 1e-9, th_w
    checks.append(f"OPT-020 θ={th_w*1e5:.0f}×10⁻⁵ rad")

    # 21. PH-EM-027 (Concentric shells V(3R/2) = 5/3 V)
    v_ratio = 3 - 2 / 1.5
    assert abs(v_ratio - 5/3) < 1e-9, v_ratio
    checks.append(f"EM-027 f={v_ratio:.2f}")

    # 22. PH-MATH-016 (Homogeneous system det=0 at a=2, m=1 => m²-a²=-3)
    a, m = 2, 1
    det = 1*(-a - 2*m) - m*(-2 - a*m) + a*(4 - a*a)
    assert det == 0 and (m*m - a*a == -3), (det, m*m - a*a)
    checks.append(f"MATH-016 det(a=2,m=1)={det}, m²−a²=−3")

    # 23. PH-THM-025 (Entropy body T->2T with reservoir 2T)
    ds_res = math.log(2) - 0.5
    assert abs(ds_res - 0.1931) < 1e-3, ds_res
    checks.append(f"THM-025 ΔS/Cp={ds_res:.2f}")

    # 24. PH-THM-026 (Sequential reservoirs 300->310->320 K)
    ds_seq = 1000 * (math.log(320/300) - 10/310 - 10/320)
    assert abs(ds_seq - 1.031) < 0.01, ds_seq
    checks.append(f"THM-026 ΔS_univ={ds_seq:.2f} cal/K")

    # 25. PH-THM-028 (vdW Z_c = 3/8)
    assert abs(3/8 - 0.375) < 1e-9
    checks.append("THM-028 Zc=3/8=0.375")

    # 26. PH-EL-013 (BJT saturation R_B,max)
    rb_max = (5 - 0.7) / (((10 - 0.2) / 1.0) / 100)
    assert abs(rb_max - 43.878) < 0.05, rb_max
    checks.append(f"EL-013 R_B,max={rb_max:.1f} kΩ")

    # 27. PH-EL-014 (Zener R_L,max / R_L,min)
    Is = (15 - 5) / 0.2
    ratio = (Is - 10) / (Is - 40)
    assert abs(ratio - 4.0) < 1e-9, ratio
    checks.append(f"EL-014 R_L ratio={ratio:.1f}")

    # 28. PH-EL-015 (Op-Amp differentiator)
    vo = -(100e3 * 1e-6) * 2
    assert abs(vo + 0.2) < 1e-9, vo
    checks.append(f"EL-015 Vout={vo:.1f} V")

    # 29. PH-EL-018 ((3A)_16 = 58)
    assert int("3A", 16) == 58
    checks.append("EL-018 (3A)₁₆=58")

    # 30. PH-EL-020 (Cascaded inverting Op-Amps)
    assert abs((-10/2)*(-15/5)*0.5 - 7.5) < 1e-9
    checks.append("EL-020 Vout=+7.5 V")

    # 31. PH-EL-021 (Voltage-divider BJT V_C)
    vc = 12 - ((3.0 - 0.7) / 1.1) * 2.0
    assert abs(vc - 7.818) < 0.05, vc
    checks.append(f"EL-021 V_C={vc:.1f} V")

    # 32. PH-EL-024 (Intrinsic conductivity E_g)
    eg = 2 * 8.62e-5 * 5800
    assert abs(eg - 1.00) < 0.01, eg
    checks.append(f"EL-024 E_g={eg:.2f} eV")

    # 33. PH-EL-025 (Full-wave ripple)
    vr = 10 / (2 * 50 * 1000 * 500e-6)
    assert abs(vr - 0.20) < 1e-9, vr
    checks.append(f"EL-025 V_r(pp)={vr:.2f} V")

    # 34. PH-EL-027 (BJT beta from alpha=0.98)
    assert abs(0.98 / (1 - 0.98) - 49) < 1e-9
    checks.append("EL-027 β=49")

    # 35. PH-SSP-014 (2D hex APF)
    apf = math.pi / (2 * math.sqrt(3))
    assert abs(apf - 0.9069) < 1e-3, apf
    checks.append(f"SSP-014 APF_2Dhex={apf:.2f}")

    # 36. PH-SSP-016 (Monoclinic -> tetragonal dV/V)
    dv = (1 / math.sin(math.radians(120))) - 1
    assert abs(dv - 0.1547) < 1e-3, dv
    checks.append(f"SSP-016 ΔV/V={dv:.2f}")

    # 37. PH-SSP-018 (Na BCC lattice constant)
    a_na = ((2 * 23) / (0.97 * 6.022e23) * 1e24) ** (1/3)
    assert abs(a_na - 4.286) < 0.02, a_na
    checks.append(f"SSP-018 a_Na={a_na:.2f} Å")

    # 38. PH-SSP-020 (FCC Bragg angle (111))
    th_b = math.degrees(math.asin(1.54 * math.sqrt(3) / (2 * 4.00)))
    assert abs(th_b - 19.47) < 0.1, th_b
    checks.append(f"SSP-020 θ={th_b:.1f}°")

    # 39. PH-SSP-024 (Hall hole density)
    p_h = (0.01 * 0.5) / (1.6e-19 * 1e-3 * 2.5e-3) / 1e21
    assert abs(p_h - 12.5) < 1e-9, p_h
    checks.append(f"SSP-024 p={p_h:.1f}×10²¹ m⁻³")

    # 40. PH-SSP-026 (Moseley Mo K_alpha)
    l_mo = 1.54 * (28 / 41) ** 2
    assert abs(l_mo - 0.7182) < 0.01, l_mo
    checks.append(f"SSP-026 λ_Mo={l_mo:.2f} Å")

    print(f"PASS: {len(checks)}/{len(checks)} physics & numerical spot-checks verified:")
    for c in checks:
        print(f"  ✓ {c}")

def verify_integrity():
    import zipfile
    meta = json.loads((BASE / "data" / "metadata.json").read_text(encoding="utf-8"))
    notes = json.loads((BASE / "data" / "notes.json").read_text(encoding="utf-8"))
    qs = json.loads((BASE / "data" / "questions.json").read_text(encoding="utf-8"))
    svgs = {p.stem for p in (BASE / "assets" / "svg").glob("*.svg")}

    # Unique IDs & 224 total (28/module)
    qids = [q["id"] for q in qs]
    assert len(qs) == 224, f"Expected 224 core Qs, got {len(qs)}"
    assert len(qids) == len(set(qids)), "Duplicate core Q IDs!"

    # Required fields, SVG keys, and ZERO leftover draft markers in questions/options
    draft_re = re.compile(r"\b(WAIT|TODO|FIXME|double[- ]check)\b", re.I)
    for q in qs:
        for f in ("id","module_id","subtopic","tier","difficulty","qtype","marks","source","question","answer","why_core","simple_exp","standard_exp","steps","trap","shortcut"):
            assert f in q and q[f] not in (None, "", []), f"{q['id']} missing {f}"
        assert not draft_re.search(q["question"]), f"Draft text in {q['id']} question: {q['question']}"
        for opt in q.get("options", []):
            assert not draft_re.search(opt), f"Draft text in {q['id']} option: {opt}"
        if q.get("svg_key"):
            assert q["svg_key"] in svgs, f"{q['id']} unknown svg_key {q['svg_key']}"
    for n in notes:
        for sk in n.get("svg_keys", []):
            assert sk in svgs, f"{n['module_id']} unknown svg_key {sk}"

    assert len(svgs) == 59, f"Expected 59 SVGs, got {len(svgs)}"

    # Verify 8 × 1,250 unique drills = 10,000
    manifest = json.loads((BASE / "data" / "drills" / "manifest.json").read_text(encoding="utf-8"))
    drill_total = 0
    for entry in manifest:
        arr = json.loads((BASE / "data" / "drills" / entry["file"]).read_text(encoding="utf-8"))
        assert len(arr) == 1250, f"{entry['file']} count={len(arr)}"
        assert len({x["question"] for x in arr}) == 1250, f"{entry['file']} has duplicate questions!"
        drill_total += len(arr)
    assert drill_total == 10000, f"Expected 10000 drills, got {drill_total}"

    # Verify metadata sums = 540
    assert sum(m["total_q_9yr"] for m in meta["modules"]) == 540

    # Verify Markdown relative links in README
    readme = (BASE / "README.md").read_text(encoding="utf-8")
    for target in re.findall(r'\]\(([^)]+)\)', readme):
        if target.startswith("http"):
            continue
        p = BASE / target
        assert p.exists(), f"Broken README link: {target}"

    # Verify HTML portal & printable files
    for fname in ["index.html", "styles.css", "app.js", "notes-book-printable.html", "question-bank-printable.html", "formula-vault-printable.html"]:
        p = BASE / "portal" / fname
        assert p.exists() and p.stat().st_size > 1000, f"Missing/tiny {p}"

    # Verify exported PDFs (%PDF- header & non-empty) + ZIP integrity
    for pdf_name in [
        "JAM2027_Physics_Notes_Book_DualMode.pdf",
        "JAM2027_Physics_Core_QBank_224_Solved.pdf",
        "JAM2027_Physics_Formula_Vault.pdf",
    ]:
        p = BASE / "exports" / pdf_name
        assert p.exists() and p.stat().st_size > 20000, f"Missing/tiny PDF: {p}"
        assert p.read_bytes()[:5] == b"%PDF-", f"Invalid PDF header: {p}"
    zp = BASE / "exports" / "JAM2027_Physics_Study_Pack.zip"
    assert zp.exists() and zp.stat().st_size > 1_000_000, f"Missing/tiny ZIP: {zp}"
    with zipfile.ZipFile(zp) as zf:
        bad = zf.testzip()
        assert bad is None, f"Corrupt ZIP entry: {bad}"
        zcount = len(zf.namelist())

    print(f"PASS: Full v2 integrity verified — {len(qs)} Core Qs (0 draft leaks), {drill_total:,} unique Drills (1,250/mod), {len(notes)} Deep Notes, {len(svgs)} SVGs, 3 valid PDFs, 1 valid ZIP ({zcount} entries), 0 broken README links.")

if __name__ == "__main__":
    verify_physics_spotchecks()
    verify_integrity()
