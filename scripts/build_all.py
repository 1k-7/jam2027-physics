# -*- coding: utf-8 -*-
"""
Master Compiler for the IIT JAM 2027 Physics (PH) Complete Study System.
Builds:
  1. JSON data files (metadata, notes, core questions)
  2. Standalone SVG charts & scientific physics diagrams
  3. Complete Markdown workspace (README, analytics, 8 Dual-Mode Notes, 8 Core QBanks, 8×1000 Drills MD)
  4. Interactive HTML Study Portal (multi-file + self-contained single-file artifact!)
  5. Dedicated Print-Ready PDF Book HTML files (Notes Book + Question Bank)
"""
import html
import json
import sys
from pathlib import Path

BASE = Path("/home/antigravity/jam2027-physics")
sys.path.insert(0, str(BASE / "scripts"))

from copy import deepcopy
from data_metadata import EXAM_INFO, CUTOFFS, AIR_TARGETS, MODULES, YEARS, SPRINT_45_DAY_PLAN
from svg_lib import chart_unit_weightage, chart_cutoffs, DIAGRAMS
import re
from svg_extra import EXTRA_DIAGRAMS
from svg_more import MORE_DIAGRAMS
from explanations_dual_m12 import DUAL_M12
from explanations_dual_m34 import DUAL_M34
from explanations_dual_m56 import DUAL_M56
from explanations_dual_m78 import DUAL_M78
from build_notes import NOTES_MODULES
from build_notes_deep import DEEP_NOTES_ADDENDUM
from build_questions_part1 import QUESTIONS_PART1
from build_questions_part2 import QUESTIONS_PART2
from build_questions_part3 import QUESTIONS_PART3
from build_questions_part4 import QUESTIONS_PART4
from build_questions_part5 import QUESTIONS_PART5
from build_questions_part6 import QUESTIONS_PART6
from build_portal_assets import PORTAL_CSS, PORTAL_JS

ARTIFACT_PATH = Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/1e9d1799-6753-4c24-b0a8-abd74ecf017d/jam2027_physics_portal.html")

def merge_deep_notes():
    merged = deepcopy(NOTES_MODULES)
    for n in merged:
        add = DEEP_NOTES_ADDENDUM.get(n["module_id"])
        if not add:
            continue
        existing_svgs = list(n.get("svg_keys", []))
        for sk in add.get("extra_svgs", []):
            if sk not in existing_svgs:
                existing_svgs.append(sk)
        n["svg_keys"] = existing_svgs
        n["concepts"] = list(n["concepts"]) + list(add.get("extra_concepts", []))
    return merged

NOTES_DEEP = merge_deep_notes()
ALL_QUESTIONS = (
    QUESTIONS_PART1 + QUESTIONS_PART2 + QUESTIONS_PART3
    + QUESTIONS_PART4 + QUESTIONS_PART5 + QUESTIONS_PART6
)

def esc(s):
    return html.escape(str(s if s is not None else ""))

# Attach specific, relevant diagrams everywhere applicable (total 59 SVGs!)
EXPLICIT_SVG_MAP = {
    "PH-MECH-001": "circ_vel_dv",
    "PH-MECH-003": "polar", "PH-MECH-022": "polar",
    "PH-MECH-004": "kepler_ellipse", "PH-MECH-024": "kepler_ellipse", "PH-MECH-027": "kepler_ellipse",
    "PH-MECH-005": "eff_potential", "PH-MECH-012": "eff_potential", "PH-MECH-014": "eff_potential", "PH-MECH-020": "eff_potential",
    "PH-MECH-007": "moi_shapes", "PH-MECH-011": "moi_shapes", "PH-MECH-018": "moi_shapes", "PH-MECH-023": "moi_shapes", "PH-MECH-026": "moi_shapes",
    "PH-MECH-008": "torricelli_jet", "PH-MECH-010": "torricelli_jet",
    "PH-MECH-009": "collision_2d", "PH-MECH-019": "collision_2d",
    "PH-MECH-013": "sho_qc", "PH-MECH-028": "polar",
    "PH-OPT-001": "malus_brewster", "PH-OPT-006": "malus_brewster", "PH-OPT-008": "malus_brewster", "PH-OPT-013": "malus_brewster", "PH-OPT-019": "malus_brewster", "PH-OPT-023": "malus_brewster", "PH-OPT-024": "malus_brewster",
    "PH-OPT-002": "thin_film_wedge", "PH-OPT-003": "thin_film_wedge", "PH-OPT-017": "thin_film_wedge", "PH-OPT-020": "thin_film_wedge",
    "PH-OPT-022": "newtons_rings",
    "PH-OPT-004": "fraunhofer", "PH-OPT-010": "fraunhofer", "PH-OPT-028": "fraunhofer",
    "PH-OPT-007": "damped_shm", "PH-OPT-015": "damped_shm", "PH-OPT-025": "damped_shm", "PH-OPT-027": "damped_shm",
    "PH-OPT-011": "standing_pipe", "PH-OPT-016": "standing_pipe", "PH-OPT-021": "standing_pipe",
    "PH-OPT-012": "thin_lens_4f",
    "PH-EM-001": "concentric_shells", "PH-EM-027": "concentric_shells",
    "PH-EM-003": "gauss_sphere", "PH-EM-014": "gauss_sphere", "PH-EM-022": "gauss_sphere",
    "PH-EM-005": "em_wave_triad", "PH-EM-010": "em_wave_triad", "PH-EM-016": "em_wave_triad", "PH-EM-019": "em_wave_triad",
    "PH-EM-006": "rlc_phasor", "PH-EM-013": "rlc_phasor", "PH-EM-023": "rlc_phasor",
    "PH-EM-008": "em_bc", "PH-EM-009": "em_bc",
    "PH-EM-024": "rl_transient",
    "PH-EM-028": "image_charge",
    "PH-MATH-001": "error_bell", "PH-MATH-012": "error_bell", "PH-MATH-028": "error_bell",
    "PH-MATH-005": "complex_plane", "PH-MATH-017": "complex_plane", "PH-MATH-018": "complex_plane",
    "PH-MATH-007": "vec_thms", "PH-MATH-009": "vec_thms", "PH-MATH-019": "vec_thms", "PH-MATH-027": "vec_thms",
    "PH-MATH-008": "fourier_parity", "PH-MATH-022": "fourier_parity",
    "PH-MATH-010": "damped_shm", "PH-MATH-013": "damped_shm",
    "PH-THM-001": "carnot", "PH-THM-014": "carnot", "PH-THM-015": "carnot", "PH-THM-020": "carnot", "PH-THM-021": "carnot", "PH-THM-023": "carnot", "PH-THM-024": "carnot", "PH-THM-025": "carnot", "PH-THM-026": "carnot",
    "PH-THM-003": "thermo_square", "PH-THM-004": "thermo_square", "PH-THM-027": "thermo_square",
    "PH-THM-006": "mb_dist", "PH-THM-008": "mb_dist", "PH-THM-016": "mb_dist", "PH-THM-022": "mb_dist",
    "PH-THM-011": "blackbody_wien", "PH-THM-019": "blackbody_wien",
    "PH-THM-012": "phase1",
    "PH-THM-010": "fermi_p",
    "PH-QM-001": "sho_qc", "PH-QM-002": "sho_qc", "PH-QM-014": "sho_qc", "PH-QM-026": "sho_qc",
    "PH-QM-004": "inf_well", "PH-QM-005": "inf_well", "PH-QM-013": "inf_well", "PH-QM-025": "inf_well",
    "PH-QM-007": "step_above", "PH-QM-021": "step_pot",
    "PH-QM-010": "minkowski", "PH-QM-020": "minkowski", "PH-QM-023": "minkowski",
    "PH-QM-012": "radio_decay", "PH-QM-024": "radio_decay",
    "PH-QM-018": "fraunhofer",
    "PH-QM-022": "binding_curve",
    "PH-QM-027": "compton_scatter", "PH-QM-028": "compton_scatter",
    "PH-EL-013": "bjt_ce", "PH-EL-021": "bjt_divider", "PH-EL-027": "bjt_ce",
    "PH-EL-014": "zener",
    "PH-EL-015": "opamp", "PH-EL-020": "opamp", "PH-EL-026": "opamp",
    "PH-EL-016": "logic_nand_xor", "PH-EL-017": "logic_nand_xor",
    "PH-EL-019": "diode_clipper", "PH-EL-025": "diode_clipper",
    "PH-EL-022": "pn_junction_e", "PH-EL-023": "pn_junction_e",
    "PH-EL-024": "ln_sigma_inv_t", "PH-EL-028": "ln_sigma_inv_t",
    "PH-SSP-001": "crystal_cells", "PH-SSP-002": "crystal_cells", "PH-SSP-006": "crystal_cells", "PH-SSP-007": "crystal_cells", "PH-SSP-014": "crystal_cells", "PH-SSP-016": "crystal_cells", "PH-SSP-018": "crystal_cells", "PH-SSP-023": "crystal_cells", "PH-SSP-028": "crystal_cells",
    "PH-SSP-005": "miller_planes", "PH-SSP-010": "miller_planes", "PH-SSP-015": "miller_planes", "PH-SSP-019": "miller_planes", "PH-SSP-022": "miller_planes",
    "PH-SSP-008": "bragg", "PH-SSP-009": "bragg", "PH-SSP-020": "bragg", "PH-SSP-021": "bragg",
    "PH-SSP-011": "fermi_dos_3d", "PH-SSP-025": "fermi_dos_3d",
    "PH-SSP-017": "cv_low_t",
    "PH-SSP-024": "hall_effect",
    "PH-SSP-026": "compton_scatter",
    "PH-SSP-027": "sc_bc_curve",
    "PH-SSP-003": "ln_sigma_inv_t",
}

ALL_DUAL = {**DUAL_M12, **DUAL_M34, **DUAL_M56, **DUAL_M78}

def apply_svg_map(questions):
    out = []
    for q in questions:
        qc = dict(q)
        if qc["id"] in EXPLICIT_SVG_MAP:
            qc["svg_key"] = EXPLICIT_SVG_MAP[qc["id"]]
        du = ALL_DUAL.get(qc["id"])
        if du:
            qc["simple_exp"] = du["simple"]
            qc["standard_exp"] = du["standard"]
        out.append(qc)
    return out

ALL_QUESTIONS = apply_svg_map(ALL_QUESTIONS)

_UNI_SUP = str.maketrans({"⁰":"0","¹":"1","²":"2","³":"3","⁴":"4","⁵":"5","⁶":"6","⁷":"7","⁸":"8","⁹":"9","⁺":"+","⁻":"−","ⁿ":"n"})
_UNI_SUB = str.maketrans({"₀":"0","₁":"1","₂":"2","₃":"3","₄":"4","₅":"5","₆":"6","₇":"7","₈":"8","₉":"9","₊":"+","₋":"−","ₙ":"n","ᵢ":"i","ᵣ":"r"})

def fmt_math_html(s):
    t = esc(s)
    t = re.sub(r"([A-Za-zΑ-Ωα-ω])\u0308", r'<span class="m-acc m-ddot">\1</span>', t)
    t = re.sub(r"([A-Za-zΑ-Ωα-ω])\u0307", r'<span class="m-acc m-dot">\1</span>', t)
    t = re.sub(r"([A-Za-zΑ-Ωα-ω])\u0302", r'<span class="m-acc m-hat">\1</span>', t)
    t = re.sub(r"([A-Za-z0-9])\u0304", r'<span class="m-acc m-bar">\1</span>', t)
    t = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿ]+", lambda m: f"<sup>{m.group(0).translate(_UNI_SUP)}</sup>", t)
    t = re.sub(r"[₀₁₂₃₄₅₆₇₈₉₊₋ₙᵢᵣ]+", lambda m: f"<sub>{m.group(0).translate(_UNI_SUB)}</sub>", t)
    t = re.sub(r"\^\{([^{}]+)\}", r"<sup>\1</sup>", t)
    t = re.sub(r"\^\(([^()]+)\)", r"<sup>\1</sup>", t)
    t = re.sub(r"_\{([^{}]+)\}", r"<sub>\1</sub>", t)
    t = re.sub(r"([A-Za-z0-9α-ωΑ-Ω°\)\]])\^(-?[A-Za-z0-9]+(?:\.[0-9]+)?)", r"\1<sup>\2</sup>", t)
    t = re.sub(r"([A-Za-zα-ωΑ-ΩΔ∂σπεμβλρταγΦΨ])_([A-Za-z0-9]+(?:,[A-Za-z0-9]+)?(?:\([a-z]+\))?)", r"\1<sub>\2</sub>", t)
    t = re.sub(r"√\[([^\[\]]+)\]", r'<span class="m-sqrt"><span class="m-sqrt-sym">√</span><span class="m-sqrt-body">\1</span></span>', t)
    t = re.sub(r"√\(([^()]+)\)", r'<span class="m-sqrt"><span class="m-sqrt-sym">√</span><span class="m-sqrt-body">\1</span></span>', t)
    t = t.replace("</sup><sup>", "").replace("</sub><sub>", "")
    return t


def build_svgs():
    svg_dir = BASE / "assets" / "svg"
    svg_dir.mkdir(parents=True, exist_ok=True)
    svgs = {
        "chart_weightage": chart_unit_weightage(MODULES),
        "chart_cutoffs": chart_cutoffs(CUTOFFS),
    }
    for k, fn in DIAGRAMS.items():
        svgs[k] = fn()
    for k, fn in EXTRA_DIAGRAMS.items():
        svgs[k] = fn()
    for k, fn in MORE_DIAGRAMS.items():
        svgs[k] = fn()
    for k, content in svgs.items():
        (svg_dir / f"{k}.svg").write_text(content, encoding="utf-8")
    print(f"  [1/5] Wrote {len(svgs)} standalone SVG charts & physics diagrams.")
    return svgs

def build_json(questions):
    data_dir = BASE / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    meta = {
        "exam_info": EXAM_INFO,
        "cutoffs": CUTOFFS,
        "air_targets": AIR_TARGETS,
        "modules": MODULES,
        "years": YEARS,
        "sprint_plan": SPRINT_45_DAY_PLAN,
    }
    (data_dir / "metadata.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    (data_dir / "notes.json").write_text(json.dumps(NOTES_DEEP, ensure_ascii=False, indent=2), encoding="utf-8")
    (data_dir / "questions.json").write_text(json.dumps(questions, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  [2/5] Wrote JSON datasets ({len(MODULES)} modules, {len(NOTES_DEEP)} deep notes, {len(questions)} core questions).")
    return meta

def build_markdown(questions, svgs):
    mod_map = {m["id"]: m for m in MODULES}

    # Analytics Markdown
    lines = [
        "# IIT JAM Physics (PH) — Official 9-Year Weightage, Trends & Cutoffs (2018–2026)",
        "",
        "![Official Weightage by Module](../assets/svg/chart_weightage.svg)",
        "",
        "![Official Cutoffs 2019-2026](../assets/svg/chart_cutoffs.svg)",
        "",
        "## 1. Unit-Wise Priority Order (n = 540 Official Questions, 2018–2026)",
        "",
        "| Priority | Module | Share | 9-Yr Q | Avg Q/Paper | Trend | Difficulty | Study Order (Prereq) |",
        "|---:|---|---:|---:|---:|---|---|---:|",
    ]
    for m in MODULES:
        lines.append(f"| #{m['num']} | [{m['title']}](../notes/{m['slug']}.md) | **{m['share_pct']}%** | {m['total_q_9yr']} | {m['avg_q_per_paper']} | {m['trend'].title()} | {m['difficulty']} | Step {m['study_order_prereq']} |")

    lines += ["", "## 2. Complete 29-Chapter Year-by-Year Matrix (2018–2026)", "",
              "| Chapter | Module | " + " | ".join(str(y) for y in YEARS) + " | Total | Share |",
              "|---|---|" + ":---:|"*len(YEARS) + ":---:|:---:|"]
    for m in MODULES:
        for c in m["chapters"]:
            yr_cells = " | ".join(str(v) if v else "·" for v in c["years"])
            lines.append(f"| {c['name']} | {m['short']} | {yr_cells} | **{c['total']}** | {c['total']/540*100:.1f}% |")

    lines += ["", "## 3. Official Qualifying Cutoffs (2019–2026)", "",
              "| Year | Organizing Institute | General | OBC-NCL / EWS | SC / ST / PwD |",
              "|:---:|---|:---:|:---:|:---:|"]
    for c in CUTOFFS:
        lines.append(f"| {c['year']} | {c['org']} | **{c['gen']:.2f}** | {c['obc_ews']:.2f} | {c['sc_st_pwd']:.2f} |")

    lines += ["", "## 4. Target Marks vs Expected AIR (Out of 100)", "",
              "| Target Rank | Easy Paper | Moderate Paper | Tough Paper | Likely Outcome |",
              "|---|:---:|:---:|:---:|---|"]
    for r in AIR_TARGETS:
        lines.append(f"| **{r['band']}** | {r['easy_paper']} | {r['mod_paper']} | {r['hard_paper']} | {r['outcome']} |")

    (BASE / "analytics" / "weightage-and-cutoffs.md").write_text("\n".join(lines), encoding="utf-8")

    # Deep Dual-Mode Notes Markdown (8 modules)
    for n in NOTES_DEEP:
        m = mod_map[n["module_id"]]
        ml = [
            f"# Priority #{m['num']}: {m['title']}",
            "",
            f"> **Weightage:** {m['share_pct']}% ({m['total_q_9yr']} Q across 2018–2026, ~{m['avg_q_per_paper']} Q/paper) &nbsp;|&nbsp; **Difficulty:** {m['difficulty']} &nbsp;|&nbsp; **Trend:** {m['trend'].title()} &nbsp;|&nbsp; **Best Textbook:** {m['recommended_book']}",
            "",
            f"**Official Syllabus ({m['official_section']}):** {m['syllabus']}",
            "",
            n["summary"],
            "",
        ]
        for sk in n.get("svg_keys", []):
            ml += [f"![{sk}](../assets/svg/{sk}.svg)", ""]
        for i, c in enumerate(n["concepts"], 1):
            ml += [
                f"## {i}. {c['topic']}",
                "",
                f"- **Simple explanation:** {c['simple']}",
                f"- **🔵 Standard Exam Explanation:** {c['standard']}",
                f"- **⚠️ JAM Trap / Edge Case:** {c['trap']}",
                "",
            ]
        for t in n.get("tables", []):
            ml += [f"### {t['caption']}", "",
                   "| " + " | ".join(t["headers"]) + " |",
                   "|" + "---|"*len(t["headers"])]
            for row in t["rows"]:
                ml.append("| " + " | ".join(row) + " |")
            ml.append("")
        ml += ["## Formula Reference", ""]
        for f in n["formula_card"]:
            ml.append(f"- `{f}`")
        ml += ["", "---", f"→ Practice solved questions for this module: [{m['short']} Question Bank](../question-bank/{m['slug']}.md) | [1,250 Verified Drills](../drills-md/{m['slug']}_drills.md)"]
        (BASE / "notes" / f"{m['slug']}.md").write_text("\n".join(ml), encoding="utf-8")

    # Core Question Bank Markdown (8 modules, 224 Q total)
    for m in MODULES:
        qs = [q for q in questions if q["module_id"] == m["id"]]
        ql = [
            f"# Question Bank #{m['num']}: {m['title']}",
            "",
            f"> **{len(qs)} Core Bespoke Solved Questions** (Official JAM PH PYQs 2020–2026 + JAM 2027 Expected) &nbsp;|&nbsp; **Weightage:** {m['share_pct']}% &nbsp;|&nbsp; **+ 1,250 Verified Drills:** [{m['slug']}_drills.md](../drills-md/{m['slug']}_drills.md)",
            "",
        ]
        for q in qs:
            ql += [
                f"### {q['id']} — {q['subtopic']} ({q['source']})",
                f"**Tags:** Tier `{q['tier']}` · Difficulty `{q['difficulty']}` · Type `{q['qtype']}` · `{q['marks']}M` · Relevance `{'★'*q['relevance']}`",
                "",
                q["question"],
                "",
            ]
            for opt in q.get("options", []):
                ql.append(f"- {opt}")
            if q.get("options"):
                ql.append("")
            if q.get("svg_key"):
                ql += [f"![{q['svg_key']}](../assets/svg/{q['svg_key']}.svg)", ""]
            ql += [
                "<details><summary><strong>Show Detailed Solution &amp; Reasoning</strong></summary>",
                "",
                f"**Verified Answer:** `{q['answer']}`",
                "",
                f"**Simple explanation (Plain Intuition):** {q.get('simple_exp', q['why_core'])}", "", f"**Standard formulation (Exam-Grade):** {q.get('standard_exp', q['why_core'])}",
                "",
                "**Step-by-Step Reasoning:**",
            ]
            for s_i, step in enumerate(q["steps"], 1):
                ql.append(f"{s_i}. {step}")
            if q.get("eliminations"):
                ql += ["", "**Why Wrong Options Fail:**"]
                for k, v in q["eliminations"].items():
                    ql.append(f"- **({k})** {v}")
            ql += [
                "",
                f"**⚠️ Exam Trap:** {q['trap']}",
                "",
                f"**⚡ AIR-1 Shortcut:** {q['shortcut']}",
                "",
                "</details>",
                "", "---", "",
            ]
        (BASE / "question-bank" / f"{m['slug']}.md").write_text("\n".join(ql), encoding="utf-8")

    # 10,000 Drills Markdown files
    drills_dir = BASE / "data" / "drills"
    total_drills = 0
    for m in MODULES:
        dp = drills_dir / f"{m['slug']}_drills.json"
        drills = json.loads(dp.read_text(encoding="utf-8"))
        total_drills += len(drills)
        dl = [
            f"# {len(drills):,} Verified Mastery Drills — {m['title']}",
            "",
            f"> **Count:** {len(drills):,} unique Python-verified parametric problems with worked derivations.",
            "> Generated reproducibly by `scripts/generate_drills.py` and clearly labeled separate from Official PYQs.",
            "",
        ]
        for d in drills:
            dl += [
                f"**{d['id']}** `[{d['subtopic']} · {d['difficulty']}]` — {d['question']}",
                f"<details><summary>Answer &amp; Derivation</summary><strong>{d['answer']}</strong> — {d['solution']}</details>",
                "",
            ]
        (BASE / "drills-md" / f"{m['slug']}_drills.md").write_text("\n".join(dl), encoding="utf-8")

    # Master README.md
    pyq_count = sum(1 for q in questions if "official pyq" in q["source"].lower())
    exp_count = len(questions) - pyq_count
    rm = [
        "# IIT JAM 2027 Physics (PH) — Deep Master Study System, Dual Notes & 10,224-Q Bank",
        "",
        f"> **Organizing Institute:** {EXAM_INFO['organizing_institute']} ([jam.iitkgp.ac.in]({EXAM_INFO['official_site']})) &nbsp;|&nbsp; **Exam Date:** {EXAM_INFO['exam_date_label']} &nbsp;|&nbsp; **Admit Card:** {EXAM_INFO['admit_card_date']} &nbsp;|&nbsp; **Result:** {EXAM_INFO['result_date']}",
        "",
        "## Downloadable Books, Bundle & Single-Command Deploy",
        "",
        "| Deliverable | Path | Contents |",
        "|---|---|---|",
        "| **Dual-Mode Notes Book (PDF)** | [`exports/JAM2027_Physics_Notes_Book_DualMode.pdf`](exports/JAM2027_Physics_Notes_Book_DualMode.pdf) | All 8 deep priority-ordered modules, Ultra-Simple + Standard wording, tables & SVGs |",
        f"| **Core Solved Question Bank (PDF)** | [`exports/JAM2027_Physics_Core_QBank_224_Solved.pdf`](exports/JAM2027_Physics_Core_QBank_224_Solved.pdf) | All {len(questions)} ultra-detailed solved PYQs & expected problems with SVGs, traps & shortcuts |",
        "| **One-Page Formula Vault (PDF)** | [`exports/JAM2027_Physics_Formula_Vault.pdf`](exports/JAM2027_Physics_Formula_Vault.pdf) | Final-48-hour compact revision sheet across all 8 modules |",
        "| **Complete Study Pack (ZIP)** | [`exports/JAM2027_Physics_Study_Pack.zip`](exports/JAM2027_Physics_Study_Pack.zip) | Full offline workspace + PDFs + portal + 10,000 drills JSON/MD |",
        "| **Single-Command Deployer (No Files Needed)** | [`scripts/jam2027_deploy.py`](scripts/jam2027_deploy.py) | Self-contained embedded portal script — unpacks & serves locally with one command |",
        "| **Interactive Study Portal** | [`portal/index.html`](portal/index.html) | Searchable 224-Q Bank, 10,000-drill engine, Dual Notes toggle, Timed Mock, **AIR Rank Estimator**, **Mistake Blackbook**, Mastery Bars & Download Shelf |",
        f"| **Core Verified Question Bank (MD)** | [`question-bank/`](question-bank/) | **{len(questions)} bespoke questions** ({pyq_count} Official PYQs 2020–2026 + {exp_count} JAM 2027 Expected) |",
        f"| **{total_drills:,} Verified Mastery Drills (MD + JSON)** | [`drills-md/`](drills-md/) & [`data/drills/`](data/drills/) | **1,250 UNIQUE Python-verified problems per module ({total_drills:,} total!)** |",
        "| **Deep Dual-Mode Notes Book (MD)** | [`notes/`](notes/) | All 8 modules ordered by weightage & difficulty with deep addenda |",
        "| **9-Year Weightage & Cutoff Analytics** | [`analytics/weightage-and-cutoffs.md`](analytics/weightage-and-cutoffs.md) | 29 chapters × 9 official papers (2018–2026, n=540 Q), cutoffs 2019–2026, AIR target table |",
        f"| **{len(svgs)} Standalone SVG Visuals** | [`assets/svg/`](assets/svg/) | Resolution-independent physics diagrams, circuits, phase plots & analytics charts |",
        "",
        "## Honest Sourcing & Scope Note",
        "- Official PYQs are drawn directly from authentic 2020–2026 IIT JAM PH papers (`jam.iitkgp.ac.in`, `jam2026.iitb.ac.in`, `physicsbyfiziks.com`, `snboseplc.com`) and independently verified mathematically.",
        f"- The {total_drills:,} extra drill problems (1,250 per module) are **programmatically generated & Python-verified** parametric problems — clearly tagged `[Verified Mastery Drill]` and NEVER disguised as official PYQs.",
        "- Important JAM 2027 syllabus update: **Error Analysis of Experimental Data** (added in JAM 2026 under Mathematical Methods) is fully covered in Notes Module 4, Core QBank (`PH-MATH-001`), and the drill bank!",
        "",
        "## Module Priority Index (Ordered by Official Weightage)",
        "",
        "| # | Module | Weightage | Notes (Dual-Mode) | Core Solved QBank | 1,250 Drills |",
        "|---:|---|:---:|---|---|---|",
    ]
    for m in MODULES:
        rm.append(f"| #{m['num']} | **{m['title']}** | {m['share_pct']}% | [Notes](notes/{m['slug']}.md) | [QBank (28 Q)](question-bank/{m['slug']}.md) | [1,250 Drills](drills-md/{m['slug']}_drills.md) |")

    rm += ["", "## 45-Day High-Yield Sprint Roadmap (Jan 1 – Feb 14, 2027)", "",
           "| Dates | Phase | Modules | Focus | Daily Target |",
           "|---|---|---|---|---|"]
    for s in SPRINT_45_DAY_PLAN:
        rm.append(f"| **{s['days']}** | {s['phase']} | {s['modules']} | {s['focus']} | {s['daily_target']} |")

    (BASE / "README.md").write_text("\n".join(rm), encoding="utf-8")
    print(f"  [3/5] Wrote README, analytics, 8 Deep Notes, 8 Core QBanks ({len(questions)} Q) & 8×1,250 Drills ({total_drills:,}) MD files.")

def _nav_items_html(total_core):
    icons = {
        "overview": '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/></svg>',
        "qbank": '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>',
        "drills": '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="17 1 21 5 17 9"/><path d="M3 11V9a4 4 0 0 1 4-4h14"/><polyline points="7 23 3 19 7 15"/><path d="M21 13v2a4 4 0 0 1-4 4H3"/></svg>',
        "notes": '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>',
        "mock": '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><polyline points="12 7 12 12 15 15"/></svg>',
        "estimator": '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>',
        "blackbook": '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" y1="22" x2="4" y2="15"/></svg>',
        "vault": '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="16" y2="17"/></svg>',
    }
    return f"""
      <button type="button" class="nav-btn active" data-tab="overview">{icons['overview']}<span>Overview</span></button>
      <button type="button" class="nav-btn" data-tab="qbank">{icons['qbank']}<span>Question Bank</span><span class="nav-count">{total_core}</span></button>
      <button type="button" class="nav-btn" data-tab="drills">{icons['drills']}<span>Practice Drills</span><span class="nav-count">10k</span></button>
      <button type="button" class="nav-btn" data-tab="notes">{icons['notes']}<span>Study Notes</span><span class="nav-count">8</span></button>
      <button type="button" class="nav-btn" data-tab="mock">{icons['mock']}<span>Timed Mock</span></button>
      <button type="button" class="nav-btn" data-tab="estimator">{icons['estimator']}<span>Rank Estimator</span></button>
      <button type="button" class="nav-btn" data-tab="blackbook">{icons['blackbook']}<span>Error Log</span><span class="nav-count" id="navBbCount">0</span></button>
      <button type="button" class="nav-btn" data-tab="vault">{icons['vault']}<span>Formula Sheet</span></button>
    """

def portal_body_html(meta, svgs, standalone=False):
    pyq_cnt = sum(1 for q in ALL_QUESTIONS if "official pyq" in q["source"].lower())
    total_core = len(ALL_QUESTIONS)
    total_svgs = len(svgs)
    nav_html = _nav_items_html(total_core)
    theme_svg = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>'
    print_svg = '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/></svg>'
    dl_html = (
        f"""<div class="dl-grid">
          <a class="dl-card" href="../exports/JAM2027_Physics_Notes_Book_DualMode.pdf" download><div class="dl-title">Study Notes (PDF)</div><div class="dl-meta">8 modules, simple + standard wording, 59 diagrams</div></a>
          <a class="dl-card" href="../exports/JAM2027_Physics_Core_QBank_224_Solved.pdf" download><div class="dl-title">Question Bank — {total_core} Solved (PDF)</div><div class="dl-meta">2020–26 PYQs &amp; expected set with full solutions</div></a>
          <a class="dl-card" href="../exports/JAM2027_Physics_Formula_Vault.pdf" download><div class="dl-title">Formula Sheet (PDF)</div><div class="dl-meta">Compact revision reference across all modules</div></a>
          <a class="dl-card" href="../exports/JAM2027_Physics_Study_Pack.zip" download><div class="dl-title">Full Offline Archive (ZIP)</div><div class="dl-meta">PDFs, Markdown, JSON drills, SVGs &amp; web portal</div></a>
        </div>"""
        if not standalone
        else """<div class="dl-grid">
          <div class="dl-card" onclick="window.print()" style="cursor:pointer;"><div class="dl-title">Print / Export Current View</div><div class="dl-meta">Uses browser print-to-PDF cleanly offline</div></div>
          <div class="dl-card"><div class="dl-title">Notes &amp; Question Bank PDFs</div><div class="dl-meta">Available in <code>exports/</code> and inside <code>JAM2027_Physics_Study_Pack.zip</code></div></div>
          <div class="dl-card"><div class="dl-title">Self-Contained Launcher</div><div class="dl-meta">Run <code>python3 scripts/jam2027_deploy.py</code> locally</div></div>
          <div class="dl-card"><div class="dl-title">Keyboard Navigation</div><div class="dl-meta">Press <code>1–8</code> tabs, <code>/</code> search, <code>T</code> theme</div></div>
        </div>"""
    )
    return f"""
<div class="app-shell">
  <!-- Desktop Sidebar -->
  <aside class="sidebar no-print" aria-label="Primary navigation">
    <div class="sb-brand">
      <div class="sb-title">JAM 2027 Physics</div>
      <div class="sb-sub">PH · IIT Kharagpur · Feb 14, 2027</div>
    </div>
    <div class="sb-section-lbl">Workspace</div>
    <nav class="nav-list">{nav_html}</nav>
    <div class="sb-footer">
      <div class="sb-stat"><span>Exam countdown</span><strong data-countdown>—</strong></div>
      <div class="sb-stat"><span>Mastered</span><strong data-progress>0/{total_core}</strong></div>
      <div class="sb-actions">
        <button type="button" class="btn btn-sm" data-theme-toggle>{theme_svg}<span class="theme-lbl">Dark</span></button>
        <button type="button" class="btn btn-sm" onclick="window.print()">{print_svg}<span>Print</span></button>
      </div>
      <div class="sb-stat" style="font-size:0.7rem;margin-top:2px;"><span>Shortcuts</span><span><span class="kbd">/</span> <span class="kbd">T</span> <span class="kbd">1-8</span></span></div>
    </div>
  </aside>

  <!-- Mobile / Tablet Header -->
  <header class="mobile-header no-print">
    <div class="mobile-top">
      <div>
        <div class="sb-title">JAM 2027 Physics</div>
        <div class="sb-sub"><span data-countdown>—</span> · <span data-progress>0/{total_core}</span></div>
      </div>
      <div class="mobile-actions">
        <button type="button" class="btn btn-sm" data-theme-toggle>{theme_svg}<span class="theme-lbl">Dark</span></button>
        <button type="button" class="btn btn-sm" onclick="window.print()" aria-label="Print">{print_svg}</button>
        <button type="button" class="auth-trigger" data-auth-trigger aria-label="Sign in" title="Sign in">Sign in</button>
      </div>
    </div>
    <nav class="mobile-nav" aria-label="Mobile navigation">{nav_html}</nav>
  </header>

  <!-- Main Content Pane -->
  <div class="main-pane">
    <div class="top-bar no-print">
      <div class="top-bar-left"><span id="topBarTitle">Overview</span></div>
      <div class="top-bar-right">
        <span id="syncChip" class="sync-chip" hidden></span>
        <button type="button" class="auth-trigger" data-auth-trigger aria-label="Sign in" title="Sign in">Sign in</button>
      </div>
    </div>
    <main class="container">
      <!-- TAB 1: OVERVIEW -->
      <section id="tab-overview" class="tab-panel active">
        <div class="page-head">
          <div>
            <h1>Overview &amp; Preparation Plan</h1>
            <p class="lead">Built from official 2018–2026 JAM Physics papers (540 questions), 2020–2026 PYQs, {total_svgs} vector diagrams, and 10,000 verified practice drills.</p>
          </div>
        </div>

        <div class="grid-4">
          <div class="kpi"><div class="kpi-lbl">Exam Format</div><div class="kpi-val">60 Q / 100 M</div><div class="kpi-sub">3 hrs CBT · Virtual calculator</div></div>
          <div class="kpi"><div class="kpi-lbl">Question Pool</div><div class="kpi-val">{10000 + total_core:,}</div><div class="kpi-sub">{total_core} core + 10,000 drills</div></div>
          <div class="kpi"><div class="kpi-lbl">Vector Diagrams</div><div class="kpi-val">{total_svgs}</div><div class="kpi-sub">Plots, circuits, crystals &amp; waves</div></div>
          <div class="kpi"><div class="kpi-lbl">Target (Top 50)</div><div class="kpi-val">57–66 M</div><div class="kpi-sub">Tough to moderate paper</div></div>
        </div>

        <div class="notice-honest">
          <strong>Content provenance:</strong> The <strong>Core Question Bank ({total_core} items, 28/module)</strong> contains <strong>{pyq_cnt} official PYQs (2020–2026)</strong> plus targeted expected problems, each with simple and standard explanations, step-by-step reasoning, pitfalls, and shortcuts. The <strong>Practice Drills (10,000 unique items, 1,250/module)</strong> are parametrically generated and mathematically verified — kept strictly separate from official PYQs.
        </div>

        <div class="card no-print">
          <h2>Downloads &amp; Exports</h2>
          {dl_html}
        </div>

        <div class="card">
          <h2>Module Progress</h2>
          <div class="mastery-grid" id="masteryGrid"></div>
        </div>

        <div class="grid-2">
          <div class="card">{svgs["chart_weightage"]}</div>
          <div class="card">{svgs["chart_cutoffs"]}</div>
        </div>

        <div class="card">
          <h2>Exam Pattern &amp; Section Strategy</h2>
          <div class="table-wrap"><table>
            <thead><tr><th>Section</th><th>Type</th><th>Questions</th><th class="num">Marks</th><th>Negative</th><th>Strategy</th></tr></thead>
            <tbody>
              {"".join(f"<tr><td><strong>{s['section']}</strong></td><td>{esc(s['type'])}</td><td>{esc(s['questions'])}</td><td class='num'>{s['marks']}</td><td>{esc(s['negative'])}</td><td>{esc(s['strategy'])}</td></tr>" for s in EXAM_INFO['sections'])}
            </tbody>
          </table></div>
          <p class="muted" style="margin:10px 0 0;"><strong>Syllabus note:</strong> {esc(EXAM_INFO['note_on_2026_syllabus'])}</p>
        </div>

        <div class="grid-2">
          <div class="card">
            <h2>Score Targets vs Expected Rank</h2>
            <div class="table-wrap"><table>
              <thead><tr><th>Rank Band</th><th class="num">Easy</th><th class="num">Moderate</th><th class="num">Tough</th><th>Outcome</th></tr></thead>
              <tbody id="airBody"></tbody>
            </table></div>
          </div>
          <div class="card">
            <h2>45-Day Study Schedule</h2>
            <div class="table-wrap"><table>
              <thead><tr><th>Dates</th><th>Phase</th><th>Modules</th><th>Focus</th><th>Daily</th></tr></thead>
              <tbody id="sprintBody"></tbody>
            </table></div>
          </div>
        </div>

        <div class="card">
          <h2>Chapter Weightage Matrix (2018–2026, n = 540)</h2>
          <div class="table-wrap"><table>
            <thead><tr><th>Chapter</th>{"".join(f"<th class='num'>{y}</th>" for y in YEARS)}<th class="num">Total</th><th class="num">Share</th></tr></thead>
            <tbody id="heatmapBody"></tbody>
          </table></div>
        </div>
      </section>

      <!-- TAB 2: CORE QBANK -->
      <section id="tab-qbank" class="tab-panel">
        <div class="page-head">
          <div>
            <h1>Question Bank</h1>
            <p class="lead">{total_core} solved questions (official 2020–2026 PYQs and expected problems). Wrong attempts are logged automatically to the Error Log.</p>
          </div>
        </div>
        <div class="filter-bar">
          <select id="fMod" aria-label="Filter by module"></select>
          <select id="fDiff" aria-label="Filter by difficulty">
            <option value="all">All difficulties</option><option value="Easy">Easy</option><option value="Medium">Medium</option><option value="Hard">Hard</option>
          </select>
          <select id="fType" aria-label="Filter by type">
            <option value="all">All types</option><option value="MCQ">MCQ</option><option value="MSQ">MSQ</option><option value="NAT">NAT</option>
          </select>
          <select id="fSrc" aria-label="Filter by source">
            <option value="all">All sources</option><option value="pyq">Official PYQs</option><option value="exp">Expected</option>
          </select>
          <select id="fStatus" aria-label="Filter by status">
            <option value="all">All status</option><option value="unsolved">Unsolved</option><option value="solved">Mastered</option><option value="saved">Saved</option><option value="blackbook">Flagged</option>
          </select>
          <input type="search" id="fSearch" placeholder="Search topic, year, concept...  (/)">
        </div>
        <div class="muted" style="font-weight:500;margin-bottom:10px;" id="qCount"></div>
        <div id="qList"></div>
      </section>

      <!-- TAB 3: 10,000 DRILLS -->
      <section id="tab-drills" class="tab-panel">
        <div class="page-head">
          <div>
            <h1>Practice Drills</h1>
            <p class="lead">10,000 unique verified numerical problems (1,250 per module) with dual-mode explanations and diagrams. Kept separate from official PYQs.</p>
          </div>
        </div>
        <div class="filter-bar">
          <select id="dMod" aria-label="Select drill module"></select>
          <input type="search" id="dSearch" placeholder="Filter by subtopic or keyword...  (/)">
        </div>
        <div class="muted" style="font-weight:500;margin-bottom:10px;" id="dCount"></div>
        <div id="dList"></div>
        <div class="pagination">
          <button type="button" class="btn" id="dPrev">Previous 20</button>
          <span id="dPageInfo" class="muted" style="font-weight:600;"></span>
          <button type="button" class="btn" id="dNext">Next 20</button>
        </div>
      </section>

      <!-- TAB 4: DUAL-MODE NOTES -->
      <section id="tab-notes" class="tab-panel">
        <div class="page-head">
          <div>
            <h1>Study Notes</h1>
            <p class="lead">All 8 syllabus modules ordered by official weightage. Toggle between plain intuition, formal exam wording, or side-by-side.</p>
          </div>
          <div class="no-print">
            <div class="seg-group" role="tablist" aria-label="Explanation mode">
              <button type="button" class="seg-btn active" data-notes-mode="both">Both</button>
              <button type="button" class="seg-btn" data-notes-mode="simple">Simple</button>
              <button type="button" class="seg-btn" data-notes-mode="standard">Standard</button>
            </div>
            <select id="notesMode" style="display:none;" aria-hidden="true">
              <option value="both">Both</option>
              <option value="simple">Simple</option>
              <option value="standard">Standard</option>
            </select>
          </div>
        </div>
        <div class="notes-layout">
          <aside class="notes-sidebar" id="notesSidebar"></aside>
          <div id="notesContent"></div>
        </div>
      </section>

      <!-- TAB 5: TIMED MOCK -->
      <section id="tab-mock" class="tab-panel">
        <div class="page-head">
          <div>
            <h1>Timed Mock Test</h1>
            <p class="lead">Exact JAM marking scheme: MCQ carries −1/3 (1M) or −2/3 (2M) penalty; MSQ and NAT carry zero negative marking. Pace is 3 min/question.</p>
          </div>
        </div>
        <div class="filter-bar">
          <select id="mockLen">
            <option value="10">10 questions (30 min)</option>
            <option value="20" selected>20 questions (60 min)</option>
            <option value="30">30 questions (90 min)</option>
            <option value="60">60 questions (180 min)</option>
          </select>
          <select id="mockMod"></select>
          <button type="button" class="btn btn-primary" id="startMockBtn">Start Test</button>
        </div>
        <div id="mockArea"><div class="card muted">Select length and scope above, then click <strong>Start Test</strong>.</div></div>
      </section>

      <!-- TAB 6: AIR RANK ESTIMATOR -->
      <section id="tab-estimator" class="tab-panel">
        <div class="page-head">
          <div>
            <h1>Rank Estimator</h1>
            <p class="lead">Model your section-wise attempts and accuracy against official 2019–2026 difficulty bands (with exact MCQ negative marking).</p>
          </div>
        </div>
        <div class="card">
          <div class="est-row" style="font-weight:600;border-bottom:1px solid var(--border-strong);color:var(--ink-muted);font-size:0.74rem;text-transform:uppercase;letter-spacing:0.04em;">
            <span>Section</span><span>Attempted</span><span>Count</span><span>Accuracy</span><span>Pct</span>
          </div>
          <div class="est-row"><strong>Sec A · MCQ (1M)</strong><input type="range" id="e_m1a" min="0" max="10" value="9"><span id="v_m1a">9</span><input type="range" id="e_m1p" min="0" max="100" value="85"><span id="v_m1p">85%</span></div>
          <div class="est-row"><strong>Sec A · MCQ (2M)</strong><input type="range" id="e_m2a" min="0" max="20" value="16"><span id="v_m2a">16</span><input type="range" id="e_m2p" min="0" max="100" value="80"><span id="v_m2p">80%</span></div>
          <div class="est-row"><strong>Sec B · MSQ (2M)</strong><input type="range" id="e_msa" min="0" max="10" value="8"><span id="v_msa">8</span><input type="range" id="e_msp" min="0" max="100" value="65"><span id="v_msp">65%</span></div>
          <div class="est-row"><strong>Sec C · NAT (1M)</strong><input type="range" id="e_n1a" min="0" max="10" value="9"><span id="v_n1a">9</span><input type="range" id="e_n1p" min="0" max="100" value="85"><span id="v_n1p">85%</span></div>
          <div class="est-row" style="border-bottom:none;"><strong>Sec C · NAT (2M)</strong><input type="range" id="e_n2a" min="0" max="10" value="8"><span id="v_n2a">8</span><input type="range" id="e_n2p" min="0" max="100" value="70"><span id="v_n2p">70%</span></div>
          <div id="estResult" class="est-result"></div>
        </div>
      </section>

      <!-- TAB 7: ERROR LOG -->
      <section id="tab-blackbook" class="tab-panel">
        <div class="page-head">
          <div>
            <h1>Error Log</h1>
            <p class="lead">Every incorrect attempt in Question Bank or Timed Mock is captured here locally. Tag root causes, save personal rules, and export JSON backups.</p>
          </div>
        </div>
        <div class="filter-bar">
          <select id="bbTagFilter">
            <option value="all">All root causes</option>
            <option value="Formula Recall">Formula Recall</option>
            <option value="Algebra / Unit Error">Algebra / Unit Error</option>
            <option value="Sign / Unit Error">Sign / Unit Error</option>
            <option value="Conceptual Gap">Conceptual Gap</option>
            <option value="Misread / Trap">Misread / Trap</option>
            <option value="Mock Error">Mock Error</option>
          </select>
          <button type="button" class="btn" id="bbExportBtn">Export JSON</button>
          <button type="button" class="btn btn-danger" id="bbClearBtn">Clear All</button>
        </div>
        <div id="bbCount" class="muted" style="font-weight:500;margin-bottom:10px;"></div>
        <div id="bbList"></div>
      </section>

      <!-- TAB 8: FORMULA SHEET -->
      <section id="tab-vault" class="tab-panel">
        <div class="page-head">
          <div>
            <h1>Formula Sheet</h1>
            <p class="lead">Consolidated final-revision reference covering all 8 priority-ordered modules. Also exported as <code>exports/JAM2027_Physics_Formula_Vault.pdf</code>.</p>
          </div>
          <button type="button" class="btn no-print" onclick="window.print()">Print Sheet</button>
        </div>
        <div class="grid-2" id="vaultGrid"></div>
      </section>
    </main>
  </div>
</div>
<div id="authModal" class="auth-backdrop no-print" role="dialog" aria-modal="true" aria-labelledby="authModalTitle" hidden></div>
"""

def build_portals_and_printable(meta, questions, svgs):
    portal_dir = BASE / "portal"
    portal_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "exam_info": meta["exam_info"],
        "cutoffs": meta["cutoffs"],
        "air_targets": meta["air_targets"],
        "modules": meta["modules"],
        "years": meta["years"],
        "sprint_plan": meta["sprint_plan"],
        "notes": NOTES_DEEP,
        "questions": questions,
        "svgs": svgs,
    }
    json_blob = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    # Multi-file portal (with content-hash cache busting so CSS/JS always match HTML)
    import hashlib
    (portal_dir / "styles.css").write_text(PORTAL_CSS, encoding="utf-8")
    (portal_dir / "app.js").write_text(PORTAL_JS, encoding="utf-8")
    css_v = hashlib.sha256(PORTAL_CSS.encode("utf-8")).hexdigest()[:10]
    js_v = hashlib.sha256(PORTAL_JS.encode("utf-8")).hexdigest()[:10]
    index_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>JAM 2027 Physics — Study System &amp; Question Bank</title>
<meta name="description" content="Complete IIT JAM 2027 Physics preparation portal: official 9-year weightage analytics, deep Dual-Mode Notes Book, {len(questions)} ultra-detailed solved PYQs & expected problems, 10,000 verified drills, AIR Rank Estimator, Mistake Blackbook, and downloadable PDFs.">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23111827'/%3E%3Ctext x='16' y='21' font-family='Georgia,serif' font-size='15' font-weight='700' text-anchor='middle' fill='%23f9fafb'%3E%CF%88%3C/text%3E%3C/svg%3E">
<script>(function(){{try{{var t=localStorage.getItem("jam2027_theme");if(!t&&window.matchMedia&&window.matchMedia("(prefers-color-scheme: dark)").matches)t="dark";if(t==="dark")document.documentElement.setAttribute("data-theme","dark");}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="styles.css?v={css_v}">
</head>
<body>
{portal_body_html(meta, svgs, standalone=False)}
<script>window.JAM_DATA = {json_blob};</script>
<script src="app.js?v={js_v}"></script>
</body>
</html>"""
    (portal_dir / "index.html").write_text(index_html, encoding="utf-8")

    # Standalone single-file artifact (zero external deps!)
    ARTIFACT_PATH.parent.mkdir(parents=True, exist_ok=True)
    standalone_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>JAM 2027 Physics — Study System &amp; Question Bank</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23111827'/%3E%3Ctext x='16' y='21' font-family='Georgia,serif' font-size='15' font-weight='700' text-anchor='middle' fill='%23f9fafb'%3E%CF%88%3C/text%3E%3C/svg%3E">
<script>(function(){{try{{var t=localStorage.getItem("jam2027_theme");if(!t&&window.matchMedia&&window.matchMedia("(prefers-color-scheme: dark)").matches)t="dark";if(t==="dark")document.documentElement.setAttribute("data-theme","dark");}}catch(e){{}}}})();</script>
<style>{PORTAL_CSS}</style>
</head>
<body>
{portal_body_html(meta, svgs, standalone=True)}
<script>window.JAM_DATA = {json_blob};</script>
<script>{PORTAL_JS}</script>
</body>
</html>"""
    ARTIFACT_PATH.write_text(standalone_html, encoding="utf-8")

    # Shared printable module index rows
    mod_map = {m["id"]: m for m in MODULES}
    print_extra_css = """
      :root { --ink:#000; --ink-2:#000; --ink-muted:#000; --ink-subtle:#111; }
      body { background:#fff; color:#000; }
      .pdf-cover-head { border-bottom: 1.8pt solid #000; padding-bottom: 9pt; margin-bottom: 11pt; }
      .pdf-eyebrow { font-size: 7.4pt; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; color: #334155 !important; margin-bottom: 3pt; }
      .pdf-cover-head h1 { font-size: 18pt; margin: 0 0 4pt; letter-spacing: -0.02em; color: #000; }
      .pdf-chapter { page-break-before: always; break-before: page; }
      .pdf-chapter-head { border-bottom: 1.4pt solid #000; padding-bottom: 3pt; margin: 0 0 6pt; break-after: avoid; page-break-after: avoid; }
      .pdf-chapter-head h2 { border: none !important; padding: 0 !important; margin: 0 0 2pt !important; font-size: 12pt !important; }
      .pdf-chapter-head .lead { margin: 0; font-size: 8.1pt !important; }
      .pdf-toc-table { width: 100%; border-collapse: collapse; margin: 8pt 0 11pt; font-size: 8pt; }
      .pdf-toc-table th { background: #eef1f5; font-weight: 700; border: 0.5pt solid #94a3b8; padding: 4pt 6pt; text-align: left; }
      .pdf-toc-table td { border: 0.5pt solid #cbd5e1; padding: 3.5pt 6pt; }
      .pdf-opts { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 2pt 12pt; margin: 3pt 0 4pt; padding-left: 14pt; font-size: 8pt; }
      .pdf-elim { margin: 3pt 0 4pt; padding-left: 14pt; font-size: 7.7pt; line-height: 1.32; }
      .pdf-elim li { margin-bottom: 1pt; }
      .pdf-ans { margin: 3pt 0 4pt; font-size: 8.2pt; }
      .pdf-qtext { margin: 2pt 0 3pt; font-size: 8.3pt; line-height: 1.36; }
      .pdf-chart-grid { display: grid; grid-template-columns: 1fr; gap: 8pt; margin-top: 6pt; }
      .pdf-chart-grid svg[role="img"] { max-height: 195pt !important; }
      @media print {
        .q-card { padding: 6pt 8pt !important; margin: 0 0 6pt !important; }
        .q-card svg[role="img"] { max-height: 132pt !important; margin: 3pt auto !important; }
        .q-card .box-simple, .q-card .box-std, .q-card .box-trap, .q-card .box-short { padding: 3.5pt 6pt !important; margin: 2.5pt 0 !important; font-size: 7.7pt !important; line-height: 1.32 !important; }
        .q-card .sol-steps { margin: 3pt 0 !important; padding-left: 14pt !important; font-size: 7.7pt !important; line-height: 1.32 !important; }
        .q-card .sol-steps li { margin-bottom: 1pt !important; }
        .q-card .dual-grid { gap: 5pt !important; margin: 3pt 0 !important; }
      }
    """

    # Printable Notes Book (PDF-ready source)
    notes_toc_rows = "".join(
        f"<tr><td><strong>#{m['num']}</strong></td><td><strong>{esc(m['title'])}</strong></td>"
        f"<td style='text-align:center'>{m['share_pct']}%</td><td style='text-align:center'>{esc(m['difficulty'])}</td>"
        f"<td style='text-align:center'>{len(next(x for x in NOTES_DEEP if x['module_id']==m['id'])['concepts'])} concepts</td></tr>"
        for m in MODULES
    )
    n_blocks = []
    for n in NOTES_DEEP:
        m = mod_map[n["module_id"]]
        svg_html = "".join(svgs.get(k, "") for k in n.get("svg_keys", []))
        c_html = "".join(f"""
          <div class="card">
            <h3>{i}. {esc(c['topic'])}</h3>
            <div class="dual-grid">
              <div class="box-simple"><span class="box-lbl">Simple explanation</span>{fmt_math_html(c['simple'])}</div>
              <div class="box-std"><span class="box-lbl">Standard formulation</span>{fmt_math_html(c['standard'])}</div>
            </div>
            <div class="box-trap"><span class="box-lbl">Common pitfall</span>{fmt_math_html(c['trap'])}</div>
          </div>""" for i, c in enumerate(n["concepts"], 1))
        t_html = "".join(f"""<div class="card"><h3>{esc(t['caption'])}</h3><table><thead><tr>{"".join(f"<th>{esc(h)}</th>" for h in t['headers'])}</tr></thead><tbody>{"".join("<tr>"+"".join(f"<td>{fmt_math_html(v)}</td>" for v in r)+"</tr>" for r in t['rows'])}</tbody></table></div>""" for t in n.get("tables", []))
        f_html = "".join(f"<li>{fmt_math_html(f)}</li>" for f in n["formula_card"])
        n_blocks.append(f"""<section class="pdf-chapter">
          <div class="pdf-chapter-head">
            <h2>Priority #{m['num']}: {esc(m['title'])} &nbsp;<span class="badge badge-pyq">{m['share_pct']}%</span> <span class="badge">{esc(m['difficulty'])}</span></h2>
            <p class="lead">{esc(n['summary'])}</p>
          </div>
          {svg_html}{c_html}{t_html}
          <div class="card"><h3>Formula Reference</h3><ul class="formula-list">{f_html}</ul></div>
        </section>""")
    notes_print = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>JAM 2027 Physics Deep Dual-Mode Notes Book</title><style>{PORTAL_CSS}{print_extra_css} .sol-box{{display:block!important;}}</style></head>
    <body><main class="container">
      <div class="no-print" style="margin-bottom:14px;"><button class="btn btn-primary" onclick="window.print()">Print / Save PDF</button></div>
      <div class="pdf-cover-head">
        <div class="pdf-eyebrow">IIT JAM 2027 · Physics (PH) · Organizing Institute: IIT Kharagpur</div>
        <h1>Deep Dual-Mode Notes Book</h1>
        <p class="lead">All 8 syllabus modules ordered by 9-year official weightage (2018–2026, n = 540 questions). Every concept is written in both plain intuition and standard exam wording, accompanied by {len(svgs)} vector diagrams.</p>
      </div>
      <table class="pdf-toc-table">
        <thead><tr><th>Priority</th><th>Module</th><th style="text-align:center">Weightage</th><th style="text-align:center">Difficulty</th><th style="text-align:center">Coverage</th></tr></thead>
        <tbody>{notes_toc_rows}</tbody>
      </table>
      <div class="pdf-chart-grid">{svgs['chart_weightage']}{svgs['chart_cutoffs']}</div>
      {"".join(n_blocks)}
    </main></body></html>"""
    (portal_dir / "notes-book-printable.html").write_text(notes_print, encoding="utf-8")

    # Printable Question Bank (PDF-ready source, 224 Q — compact ~2 Q per A4 page)
    qbank_toc_rows = []
    q_blocks = []
    for m in MODULES:
        qs = [q for q in questions if q["module_id"] == m["id"]]
        pyq_c = sum(1 for q in qs if "official pyq" in q["source"].lower())
        exp_c = len(qs) - pyq_c
        diag_c = sum(1 for q in qs if q.get("svg_key"))
        qbank_toc_rows.append(
            f"<tr><td><strong>#{m['num']}</strong></td><td><strong>{esc(m['title'])}</strong></td>"
            f"<td style='text-align:center'>{len(qs)}</td><td style='text-align:center'>{pyq_c} PYQ / {exp_c} Exp</td>"
            f"<td style='text-align:center'>{diag_c}</td><td style='text-align:center'>{m['share_pct']}%</td></tr>"
        )
        items = []
        for q in qs:
            opts = "".join(f"<li>{fmt_math_html(o)}</li>" for o in q.get("options", []))
            steps = "".join(f"<li>{fmt_math_html(s)}</li>" for s in q["steps"])
            elim = "".join(f"<li><strong>({esc(k)})</strong> {fmt_math_html(v)}</li>" for k, v in (q.get("eliminations") or {}).items())
            svg_h = svgs.get(q.get("svg_key",""), "") if q.get("svg_key") else ""
            items.append(f"""<div class="q-card">
              <div class="q-meta"><strong>{esc(q['id'])}</strong> <span class="badge badge-pyq">{esc(q['source'])}</span> <span class="badge">{esc(q['difficulty'])}</span> <span class="badge">{esc(q['qtype'])} {q['marks']}M</span></div>
              <p class="pdf-qtext"><strong>{esc(q['subtopic'])}:</strong> {fmt_math_html(q['question'])}</p>
              {f'<ul class="pdf-opts">{opts}</ul>' if opts else ''}
              {svg_h}
              <p class="pdf-ans"><strong>Answer:</strong> <strong>{esc(q['answer'])}</strong></p>
              <div class="dual-grid"><div class="box-simple"><span class="box-lbl">Simple explanation</span>{fmt_math_html(q.get('simple_exp', q['why_core']))}</div><div class="box-std"><span class="box-lbl">Standard formulation</span>{fmt_math_html(q.get('standard_exp', q['why_core']))}</div></div>
              <ol class="sol-steps">{steps}</ol>
              {f'<ul class="pdf-elim">{elim}</ul>' if elim else ''}
              <div class="dual-grid"><div class="box-trap"><span class="box-lbl">Trap</span>{fmt_math_html(q['trap'])}</div><div class="box-short"><span class="box-lbl">Shortcut</span>{fmt_math_html(q['shortcut'])}</div></div>
            </div>""")
        q_blocks.append(f"""<section class="pdf-chapter">
          <div class="pdf-chapter-head">
            <h2>#{m['num']} {esc(m['title'])} &nbsp;<span class="badge badge-pyq">{len(qs)} Questions</span> <span class="badge">{m['share_pct']}%</span></h2>
            <p class="lead">{pyq_c} official PYQs (2020–2026) + {exp_c} targeted expected problems · {diag_c} with diagrams.</p>
          </div>
          {"".join(items)}
        </section>""")
    qbank_print = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>JAM 2027 Physics Core Question Bank ({len(questions)} Solved)</title><style>{PORTAL_CSS}{print_extra_css}</style></head>
    <body><main class="container">
      <div class="no-print" style="margin-bottom:14px;"><button class="btn btn-primary" onclick="window.print()">Print / Save PDF</button></div>
      <div class="pdf-cover-head">
        <div class="pdf-eyebrow">IIT JAM 2027 · Physics (PH) · Exam: Feb 14, 2027</div>
        <h1>Core Solved Question Bank ({len(questions)} Q)</h1>
        <p class="lead">Complete solved collection combining 205 official 2020–2026 PYQs and 19 expected problems. Every question includes dual explanations (simple + standard), step-by-step derivation, option eliminations, common traps, and exam shortcuts.</p>
      </div>
      <div class="grid-4" style="margin-bottom:10pt;">
        <div class="kpi"><div class="kpi-lbl">Total Core Qs</div><div class="kpi-val">{len(questions)}</div><div class="kpi-sub">28 per module</div></div>
        <div class="kpi"><div class="kpi-lbl">Official PYQs</div><div class="kpi-val">{sum(1 for q in questions if 'official pyq' in q['source'].lower())}</div><div class="kpi-sub">2020–2026 papers</div></div>
        <div class="kpi"><div class="kpi-lbl">Diagrams</div><div class="kpi-val">{sum(1 for q in questions if q.get('svg_key'))}</div><div class="kpi-sub">Vector SVGs inline</div></div>
        <div class="kpi"><div class="kpi-lbl">Exam Format</div><div class="kpi-val">60 Q / 100 M</div><div class="kpi-sub">MCQ · MSQ · NAT</div></div>
      </div>
      <table class="pdf-toc-table">
        <thead><tr><th>#</th><th>Module</th><th style="text-align:center">Total</th><th style="text-align:center">Breakdown</th><th style="text-align:center">Diagrams</th><th style="text-align:center">Weightage</th></tr></thead>
        <tbody>{"".join(qbank_toc_rows)}</tbody>
      </table>
      <div class="notice-honest" style="margin-top:8pt;"><strong>How to use this book:</strong> Cover the Answer &amp; Solution section while attempting each question under exam timing (2 min for 1M, 3 min for 2M). Read both the <em>Simple explanation</em> (intuition check) and <em>Standard formulation</em> (exam terminology) after every attempt, and log recurring mistakes in your Error Log.</div>
      {svgs['chart_weightage']}
      {"".join(q_blocks)}
    </main></body></html>"""
    (portal_dir / "question-bank-printable.html").write_text(qbank_print, encoding="utf-8")

    # Printable Formula Vault (EXACT 1-page A4 rapid revision sheet!)
    vault_css = """
      @page { size: A4 portrait; margin: 8.5mm 9mm 8.5mm 9mm; @top-right { content: none; } @bottom-center { content: none; } }
      body { background:#fff !important; color:#000 !important; font-size:7.6pt !important; line-height:1.28 !important; }
      .vault-head { border-bottom: 1.5pt solid #000; padding-bottom: 4pt; margin-bottom: 7pt; display: flex; justify-content: space-between; align-items: baseline; gap: 10pt; }
      .vault-head h1 { font-size: 13.5pt !important; margin: 0 !important; line-height: 1.15 !important; }
      .vault-meta { font-size: 7pt; color: #000; white-space: nowrap; }
      .vault-grid { display: grid !important; grid-template-columns: repeat(2, minmax(0, 1fr)) !important; gap: 6pt !important; }
      .vault-card { border: 0.6pt solid #94a3b8; border-radius: 3.5pt; padding: 5.5pt 6.5pt; break-inside: avoid; background: #fff; }
      .vault-card-head { display: flex; justify-content: space-between; align-items: center; gap: 6pt; border-bottom: 0.6pt solid #cbd5e1; padding-bottom: 2.5pt; margin-bottom: 3.5pt; }
      .vault-card-head h3 { font-size: 7.7pt !important; margin: 0 !important; line-height: 1.2 !important; color: #000 !important; }
      .vault-card-head .badge { flex-shrink: 0; font-size: 6.4pt !important; padding: 0.8pt 3.5pt !important; }
      .vault-list { list-style: none; padding: 0; margin: 0; display: grid; gap: 2.2pt; }
      .vault-list li { background: #f6f7f9; border-left: 1.6pt solid #334155; padding: 2.2pt 4.5pt; font-size: 6.95pt; line-height: 1.26; color: #000 !important; }
      .vault-foot { margin-top: 6pt; border-top: 0.5pt solid #cbd5e1; padding-top: 3pt; display: flex; justify-content: space-between; font-size: 6.5pt; color: #334155; }
    """
    v_blocks = "".join(f"""<div class="vault-card">
      <div class="vault-card-head"><h3>#{mod_map[n['module_id']]['num']} {esc(mod_map[n['module_id']]['title'])}</h3><span class="badge badge-pyq">{mod_map[n['module_id']]['share_pct']}%</span></div>
      <ul class="vault-list">{"".join(f"<li>{fmt_math_html(f)}</li>" for f in n['formula_card'])}</ul>
    </div>""" for n in NOTES_DEEP)
    vault_print = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>JAM 2027 Physics Formula Lock Vault</title><style>{PORTAL_CSS}{vault_css}</style></head>
    <body><main class="container">
      <div class="no-print" style="margin-bottom:10px;"><button class="btn btn-primary" onclick="window.print()">Print / Save PDF</button></div>
      <div class="vault-head">
        <h1>IIT JAM 2027 Physics (PH) — Formula Lock Vault</h1>
        <div class="vault-meta">IIT Kharagpur · Feb 14, 2027 · 8 Priority Modules</div>
      </div>
      <div class="vault-grid">{v_blocks}</div>
      <div class="vault-foot"><span>One-page final revision sheet · All formulas verified against 2018–2026 JAM PH syllabus</span><span>jam.vlkrie.de</span></div>
    </main></body></html>"""
    (portal_dir / "formula-vault-printable.html").write_text(vault_print, encoding="utf-8")

    print(f"  [4/5] Built interactive portal (multi-file + single-file artifact) & 3 printable PDF-ready books.")

def main():
    print("Building IIT JAM 2027 Physics (PH) Deep Master Study System (v2)...")
    questions = ALL_QUESTIONS
    svgs = build_svgs()
    meta = build_json(questions)
    build_markdown(questions, svgs)
    build_portals_and_printable(meta, questions, svgs)
    print("  [5/5] Build complete!")
    print(f"    Artifact size: {ARTIFACT_PATH.stat().st_size / 1024:.1f} KB -> {ARTIFACT_PATH}")

if __name__ == "__main__":
    main()
