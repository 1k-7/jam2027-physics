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
                f"- **🟢 Ultra-Simple Intuition:** {c['simple']}",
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
        ml += ["## ⚡ Formula Lock Card", ""]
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
                f"**🟢 In Simple Terms (Plain Intuition):** {q.get('simple_exp', q['why_core'])}", "", f"**🔵 Standard Terminology (Exam-Grade):** {q.get('standard_exp', q['why_core'])}",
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

def portal_body_html(meta, svgs, standalone=False):
    pyq_cnt = sum(1 for q in ALL_QUESTIONS if "official pyq" in q["source"].lower())
    total_core = len(ALL_QUESTIONS)
    total_svgs = len(svgs)
    dl_html = (
        """<div class="dl-grid">
          <a class="dl-card" href="../exports/JAM2027_Physics_Notes_Book_DualMode.pdf" download><div class="dl-title">📘 Dual-Mode Notes Book (PDF)</div><div class="dl-meta">All 8 deep modules · Simple + Standard + SVGs</div></a>
          <a class="dl-card" href="../exports/JAM2027_Physics_Core_QBank_224_Solved.pdf" download><div class="dl-title">🎯 Core QBank — 224 Solved (PDF)</div><div class="dl-meta">PYQs 2020–26 + Expected · Full reasoning</div></a>
          <a class="dl-card" href="../exports/JAM2027_Physics_Formula_Vault.pdf" download><div class="dl-title">⚡ Formula Lock Vault (PDF)</div><div class="dl-meta">Final-48-hour compact revision sheet</div></a>
          <a class="dl-card" href="../exports/JAM2027_Physics_Study_Pack.zip" download><div class="dl-title">📦 Full Study Pack (ZIP)</div><div class="dl-meta">Everything offline: PDFs + MD + 10k JSON + Portal</div></a>
        </div>"""
        if not standalone
        else """<div class="dl-grid">
          <div class="dl-card" onclick="window.print()" style="cursor:pointer;"><div class="dl-title">🖨 Save Current Portal / Tab as PDF</div><div class="dl-meta">Instant browser PDF print (zero server needed)</div></div>
          <div class="dl-card"><div class="dl-title">📘 Notes PDF · 224-Q PDF · Formula PDF</div><div class="dl-meta">Pre-compiled in <code>exports/</code> &amp; bundled inside <code>JAM2027_Physics_Study_Pack.zip</code></div></div>
          <div class="dl-card"><div class="dl-title">🚀 Single-Command Deploy</div><div class="dl-meta">Run <code>python3 scripts/jam2027_deploy.py</code> (zero external files required!)</div></div>
        </div>"""
    )
    return f"""
<header class="topbar">
  <div class="topbar-inner">
    <div class="brand">
      <div class="brand-title">IIT JAM 2027 Physics (PH) — Deep Master Study System</div>
      <div class="brand-sub">IIT Kharagpur · Feb 14, 2027 · {total_svgs} SVGs · {total_core} Core Q + 10,000 Verified Drills</div>
    </div>
    <div class="topbar-right">
      <span class="countdown-chip" id="countdownChip">JAM 2027: Feb 14</span>
      <span class="progress-chip" id="progressChip">Mastered: 0/{total_core}</span>
      <button type="button" class="btn btn-sm no-print" onclick="window.print()" style="background:#334155;color:#fff;border-color:#475569;">🖨 Print / Save PDF</button>
    </div>
  </div>
</header>

<nav class="nav-bar" aria-label="Study portal sections">
  <div class="nav-inner">
    <button type="button" class="nav-btn active" data-tab="overview">Overview &amp; Downloads</button>
    <button type="button" class="nav-btn" data-tab="qbank">Core QBank ({total_core} Q)</button>
    <button type="button" class="nav-btn" data-tab="drills">10,000 Drills (1,250/Mod)</button>
    <button type="button" class="nav-btn" data-tab="notes">Dual-Mode Notes</button>
    <button type="button" class="nav-btn" data-tab="mock">Timed Mock</button>
    <button type="button" class="nav-btn" data-tab="estimator">AIR Rank Estimator</button>
    <button type="button" class="nav-btn" data-tab="blackbook">Mistake Blackbook</button>
    <button type="button" class="nav-btn" data-tab="vault">Formula Vault</button>
  </div>
</nav>

<main class="container">
  <!-- TAB 1: OVERVIEW -->
  <section id="tab-overview" class="tab-panel active">
    <h1>AIR-Focused Deep Preparation Blueprint — JAM 2027 Physics</h1>
    <p class="lead">Built from official 2018–2026 JAM PH weightage data (<strong>540 real questions</strong>), authentic 2020–2026 PYQ papers, {total_svgs} scientific SVG visuals, and 10,000 Python/JS-verified parametric drills. Exam day: <strong>Sunday, February 14, 2027</strong> (Organizing Institute: <strong>IIT Kharagpur</strong>).</p>

    <div class="notice-honest">
      <strong>Transparent Scope &amp; Sourcing:</strong> The <strong>Core QBank ({total_core} bespoke questions — 28 per module)</strong> combines <strong>{pyq_cnt} verified authentic Official PYQs (2020–2026)</strong> with targeted JAM 2027 Expected problems — each with full step-by-step reasoning, distractor elimination, exam traps, shortcuts, and SVG visuals. The <strong>Drill Bank (10,000 unique problems — 1,250 per module)</strong> uses verified parametric templates clearly separated from official PYQs.
    </div>

    <div class="card no-print">
      <h2 style="margin-bottom:4px;">Downloadable PDFs, Study Pack &amp; Offline Exports</h2>
      {dl_html}
    </div>

    <div class="grid-4" style="margin-bottom:16px;">
      <div class="kpi"><div class="kpi-lbl">Exam Format</div><div class="kpi-val">60 Q / 100 M</div><div class="kpi-sub">3 hrs CBT · Virtual Calculator</div></div>
      <div class="kpi"><div class="kpi-lbl">Total Bank</div><div class="kpi-val">{10000 + total_core:,}</div><div class="kpi-sub">{total_core} Core + 10,000 Verified Drills</div></div>
      <div class="kpi"><div class="kpi-lbl">Scientific Visuals</div><div class="kpi-val">{total_svgs} SVGs</div><div class="kpi-sub">Plots, circuits, crystals &amp; waves</div></div>
      <div class="kpi"><div class="kpi-lbl">AIR &lt; 50 Target</div><div class="kpi-val">57 – 66 M</div><div class="kpi-sub">Hard–Mod paper (Safe: 70+)</div></div>
    </div>

    <div class="card">
      <h2>Live Module Mastery Progress (Auto-Saved Locally)</h2>
      <div class="mastery-grid" id="masteryGrid"></div>
    </div>

    <div class="grid-2">
      <div class="card">{svgs["chart_weightage"]}</div>
      <div class="card">{svgs["chart_cutoffs"]}</div>
    </div>

    <div class="card">
      <h2>Exam Pattern &amp; Section Strategy (Official JAM 2027)</h2>
      <div class="table-wrap"><table>
        <thead><tr><th>Section</th><th>Type</th><th>Questions</th><th>Marks</th><th>Negative</th><th>AIR-1 Strategy</th></tr></thead>
        <tbody>
          {"".join(f"<tr><td><strong>{s['section']}</strong></td><td>{esc(s['type'])}</td><td>{esc(s['questions'])}</td><td class='num'>{s['marks']}</td><td>{esc(s['negative'])}</td><td>{esc(s['strategy'])}</td></tr>" for s in EXAM_INFO['sections'])}
        </tbody>
      </table></div>
      <p style="font-size:0.82rem;color:#92400e;margin:8px 0 0;"><strong>New Syllabus Reminder:</strong> {esc(EXAM_INFO['note_on_2026_syllabus'])}</p>
    </div>

    <div class="card">
      <h2>Target Marks vs Expected AIR (Out of 100)</h2>
      <div class="table-wrap"><table>
        <thead><tr><th>Rank Band</th><th class="num">Easy Paper</th><th class="num">Moderate Paper</th><th class="num">Tough Paper</th><th>Typical Outcome</th></tr></thead>
        <tbody id="airBody"></tbody>
      </table></div>
    </div>

    <div class="card">
      <h2>45-Day High-Yield Sprint Plan (Jan 1 – Feb 14, 2027)</h2>
      <div class="table-wrap"><table>
        <thead><tr><th>Timeline</th><th>Phase</th><th>Modules</th><th>High-Yield Focus</th><th>Daily Target</th></tr></thead>
        <tbody id="sprintBody"></tbody>
      </table></div>
    </div>

    <div class="card">
      <h2>29-Chapter Year-by-Year Heatmap (Official 2018–2026, n = 540 Q)</h2>
      <div class="table-wrap"><table>
        <thead><tr><th>Chapter</th>{"".join(f"<th class='num'>{y}</th>" for y in YEARS)}<th class="num">Total</th><th class="num">Share</th></tr></thead>
        <tbody id="heatmapBody"></tbody>
      </table></div>
    </div>
  </section>

  <!-- TAB 2: CORE QBANK -->
  <section id="tab-qbank" class="tab-panel">
    <h1>Core Verified Question Bank ({total_core} Bespoke Solved Questions)</h1>
    <p class="lead">Filter by module, weightage tier, difficulty, question type (MCQ/MSQ/NAT), or source. Wrong attempts auto-log to your Mistake Blackbook so you never repeat a trap twice.</p>
    <div class="filter-bar">
      <select id="fMod" aria-label="Filter by module"></select>
      <select id="fDiff" aria-label="Filter by difficulty">
        <option value="all">All Difficulties</option><option value="Easy">Easy</option><option value="Medium">Medium</option><option value="Hard">Hard</option>
      </select>
      <select id="fType" aria-label="Filter by type">
        <option value="all">All Types (MCQ/MSQ/NAT)</option><option value="MCQ">MCQ</option><option value="MSQ">MSQ</option><option value="NAT">NAT</option>
      </select>
      <select id="fSrc" aria-label="Filter by source">
        <option value="all">PYQs + Expected</option><option value="pyq">Official PYQs Only</option><option value="exp">JAM 2027 Expected Only</option>
      </select>
      <select id="fStatus" aria-label="Filter by status">
        <option value="all">All Progress</option><option value="unsolved">Unsolved Only</option><option value="solved">Mastered Only</option><option value="saved">Saved/Bookmarked</option><option value="blackbook">In Mistake Blackbook</option>
      </select>
      <input type="search" id="fSearch" placeholder="Search topic, year, concept...">
    </div>
    <div style="font-size:0.82rem;color:#475569;font-weight:600;margin-bottom:10px;" id="qCount"></div>
    <div id="qList"></div>
  </section>

  <!-- TAB 3: 10,000 DRILLS -->
  <section id="tab-drills" class="tab-panel">
    <h1>10,000 Verified Mastery Drills (1,250 Unique Problems per Module)</h1>
    <p class="lead">Includes new syllabus-gap templates: Coriolis force, Doppler shift, grating resolving power, RL transients, error quadrature, van der Waals critical point, nuclear radius, BJT saturation, and Moseley's Law. Cleanly separated from Official PYQs.</p>
    <div class="filter-bar">
      <select id="dMod" aria-label="Select drill module"></select>
      <input type="search" id="dSearch" placeholder="Filter by subtopic or keyword...">
    </div>
    <div style="font-size:0.82rem;color:#475569;font-weight:600;margin-bottom:10px;" id="dCount"></div>
    <div id="dList"></div>
    <div class="pagination">
      <button type="button" class="btn" id="dPrev">← Previous 20</button>
      <span id="dPageInfo" style="font-size:0.85rem;font-weight:600;"></span>
      <button type="button" class="btn" id="dNext">Next 20 →</button>
    </div>
  </section>

  <!-- TAB 4: DUAL-MODE NOTES -->
  <section id="tab-notes" class="tab-panel">
    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:10px;">
      <div>
        <h1 style="margin-bottom:2px;">Deep Dual-Mode Physics Notes Book</h1>
        <p class="lead" style="margin-bottom:0;">All 8 modules ordered by weightage &amp; priority, enriched with {total_svgs} visual diagrams &amp; deep addenda. Switch modes instantly!</p>
      </div>
      <div class="no-print">
        <label for="notesMode" style="font-size:0.8rem;font-weight:600;margin-right:6px;">Explanation Mode:</label>
        <select id="notesMode" style="padding:6px 10px;border-radius:6px;border:1px solid #c8c1b0;font-weight:600;">
          <option value="both">Both (Side-by-Side)</option>
          <option value="simple">🟢 Ultra-Simple Only</option>
          <option value="standard">🔵 Standard Exam Only</option>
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
    <h1>Timed JAM Scoring Simulator</h1>
    <p class="lead">Uses the exact IIT JAM marking scheme: <strong>MCQ</strong> −1/3 (1M) or −2/3 (2M) wrong penalty · <strong>MSQ</strong> all-or-nothing, zero negative · <strong>NAT</strong> zero negative. Pace = 3 min/question (60 Q in 180 min).</p>
    <div class="filter-bar">
      <select id="mockLen">
        <option value="10">10-Q Quick Sprint (30 min)</option>
        <option value="20" selected>20-Q Sectional Test (60 min)</option>
        <option value="30">30-Q Half Paper (90 min)</option>
        <option value="60">60-Q Full Paper (180 min)</option>
      </select>
      <select id="mockMod"></select>
      <button type="button" class="btn btn-primary" id="startMockBtn">Start Timed Test</button>
    </div>
    <div id="mockArea"><div class="card">Choose length &amp; scope above, then hit <strong>Start Timed Test</strong>!</div></div>
  </section>

  <!-- TAB 6: AIR RANK ESTIMATOR -->
  <section id="tab-estimator" class="tab-panel">
    <h1>Interactive JAM 2027 AIR Rank &amp; Score Estimator</h1>
    <p class="lead">Dial in your attempted count and accuracy per section to see your exact net score (with real −1/3 and −2/3 MCQ penalties) and projected AIR band across Easy, Moderate, and Hard papers (calibrated against official 2019–2026 cutoffs).</p>
    <div class="card">
      <div class="est-row" style="font-weight:700;border-bottom:2px solid #dfdace;">
        <span>Section</span><span>Attempted</span><span>Count</span><span>Accuracy %</span><span>Acc</span>
      </div>
      <div class="est-row"><strong>Sec A: MCQ (1M)</strong><input type="range" id="e_m1a" min="0" max="10" value="9"><span id="v_m1a">9</span><input type="range" id="e_m1p" min="0" max="100" value="85"><span id="v_m1p">85%</span></div>
      <div class="est-row"><strong>Sec A: MCQ (2M)</strong><input type="range" id="e_m2a" min="0" max="20" value="16"><span id="v_m2a">16</span><input type="range" id="e_m2p" min="0" max="100" value="80"><span id="v_m2p">80%</span></div>
      <div class="est-row"><strong>Sec B: MSQ (2M)</strong><input type="range" id="e_msa" min="0" max="10" value="8"><span id="v_msa">8</span><input type="range" id="e_msp" min="0" max="100" value="65"><span id="v_msp">65%</span></div>
      <div class="est-row"><strong>Sec C: NAT (1M)</strong><input type="range" id="e_n1a" min="0" max="10" value="9"><span id="v_n1a">9</span><input type="range" id="e_n1p" min="0" max="100" value="85"><span id="v_n1p">85%</span></div>
      <div class="est-row"><strong>Sec C: NAT (2M)</strong><input type="range" id="e_n2a" min="0" max="10" value="8"><span id="v_n2a">8</span><input type="range" id="e_n2p" min="0" max="100" value="70"><span id="v_n2p">70%</span></div>
      <div id="estResult" class="est-result"></div>
    </div>
  </section>

  <!-- TAB 7: MISTAKE BLACKBOOK -->
  <section id="tab-blackbook" class="tab-panel">
    <h1>Mistake Blackbook (Auto-Tracked Error Log)</h1>
    <p class="lead">Every wrong attempt in the Core QBank or Timed Mock is automatically logged here. Tag the root cause, write a 1-line personal rule, and export your JSON backup anytime.</p>
    <div class="filter-bar">
      <select id="bbTagFilter">
        <option value="all">All Root Causes</option>
        <option value="Formula Recall">Formula Recall</option>
        <option value="Algebra / Unit Error">Algebra / Unit Error</option>
        <option value="Sign / Unit Error">Sign / Unit Error</option>
        <option value="Conceptual Gap">Conceptual Gap</option>
        <option value="Misread / Trap">Misread / Trap</option>
        <option value="Mock Error">Mock Error</option>
      </select>
      <button type="button" class="btn" id="bbExportBtn">Export JSON Backup</button>
      <button type="button" class="btn btn-danger" id="bbClearBtn">Clear Blackbook</button>
    </div>
    <div id="bbCount" style="font-size:0.82rem;color:#475569;font-weight:600;margin-bottom:10px;"></div>
    <div id="bbList"></div>
  </section>

  <!-- TAB 8: FORMULA VAULT -->
  <section id="tab-vault" class="tab-panel">
    <h1>One-Page Formula Lock Vault (All 8 Modules)</h1>
    <p class="lead">Your final-48-hour calm review sheet. Also available as a ready-to-download PDF inside <code>exports/JAM2027_Physics_Formula_Vault.pdf</code>!</p>
    <div class="grid-2" id="vaultGrid"></div>
  </section>
</main>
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

    # Multi-file portal
    (portal_dir / "styles.css").write_text(PORTAL_CSS, encoding="utf-8")
    (portal_dir / "app.js").write_text(PORTAL_JS, encoding="utf-8")
    index_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>IIT JAM 2027 Physics (PH) — Deep Master Study System</title>
<meta name="description" content="Complete IIT JAM 2027 Physics preparation portal: official 9-year weightage analytics, deep Dual-Mode Notes Book, {len(questions)} ultra-detailed solved PYQs & expected problems, 10,000 verified drills, AIR Rank Estimator, Mistake Blackbook, and downloadable PDFs.">
<link rel="stylesheet" href="styles.css">
</head>
<body>
{portal_body_html(meta, svgs, standalone=False)}
<script>window.JAM_DATA = {json_blob};</script>
<script src="app.js"></script>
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
<title>IIT JAM 2027 Physics (PH) — Deep Master Study System</title>
<style>{PORTAL_CSS}</style>
</head>
<body>
{portal_body_html(meta, svgs, standalone=True)}
<script>window.JAM_DATA = {json_blob};</script>
<script>{PORTAL_JS}</script>
</body>
</html>"""
    ARTIFACT_PATH.write_text(standalone_html, encoding="utf-8")

    # Printable Notes Book (PDF-ready source)
    mod_map = {m["id"]: m for m in MODULES}
    n_blocks = []
    for n in NOTES_DEEP:
        m = mod_map[n["module_id"]]
        svg_html = "".join(svgs.get(k, "") for k in n.get("svg_keys", []))
        c_html = "".join(f"""
          <div class="card">
            <h3>{i}. {esc(c['topic'])}</h3>
            <div class="dual-grid">
              <div class="box-simple"><span class="box-lbl">🟢 Ultra-Simple Intuition</span>{fmt_math_html(c['simple'])}</div>
              <div class="box-std"><span class="box-lbl">🔵 Standard Exam Wording</span>{fmt_math_html(c['standard'])}</div>
            </div>
            <div class="box-trap"><span class="box-lbl">⚠ Trap</span>{fmt_math_html(c['trap'])}</div>
          </div>""" for i, c in enumerate(n["concepts"], 1))
        t_html = "".join(f"""<div class="card"><h3>{esc(t['caption'])}</h3><table><thead><tr>{"".join(f"<th>{esc(h)}</th>" for h in t['headers'])}</tr></thead><tbody>{"".join("<tr>"+"".join(f"<td>{fmt_math_html(v)}</td>" for v in r)+"</tr>" for r in t['rows'])}</tbody></table></div>""" for t in n.get("tables", []))
        f_html = "".join(f"<li>{fmt_math_html(f)}</li>" for f in n["formula_card"])
        n_blocks.append(f"""<section style="page-break-before:always;">
          <h2>Priority #{m['num']}: {esc(m['title'])} ({m['share_pct']}% · {esc(m['difficulty'])})</h2>
          <p class="lead">{esc(n['summary'])}</p>
          {svg_html}{c_html}{t_html}
          <div class="card"><h3>⚡ Formula Lock Card</h3><ul class="formula-list">{f_html}</ul></div>
        </section>""")
    notes_print = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>JAM 2027 Physics Deep Dual-Mode Notes Book</title><style>{PORTAL_CSS} .sol-box{{display:block!important;}} body{{background:#fff;}}</style></head>
    <body><main class="container">
      <div class="no-print" style="margin-bottom:16px;"><button class="btn btn-primary" onclick="window.print()">🖨 Print / Save as PDF</button></div>
      <h1>IIT JAM 2027 Physics (PH) — Deep Dual-Mode Notes Book</h1>
      <p class="lead">All 8 modules ordered by official 9-year weightage &amp; priority. Every concept in BOTH Ultra-Simple Intuition and Standard Exam Wording, with {len(svgs)} scientific SVG diagrams.</p>
      {svgs['chart_weightage']}{svgs['chart_cutoffs']}{"".join(n_blocks)}
    </main></body></html>"""
    (portal_dir / "notes-book-printable.html").write_text(notes_print, encoding="utf-8")

    # Printable Question Bank (PDF-ready source, 224 Q)
    q_blocks = []
    for m in MODULES:
        qs = [q for q in questions if q["module_id"] == m["id"]]
        items = []
        for q in qs:
            opts = "".join(f"<li>{fmt_math_html(o)}</li>" for o in q.get("options", []))
            steps = "".join(f"<li>{fmt_math_html(s)}</li>" for s in q["steps"])
            elim = "".join(f"<li><strong>({esc(k)})</strong> {fmt_math_html(v)}</li>" for k, v in (q.get("eliminations") or {}).items())
            svg_h = svgs.get(q.get("svg_key",""), "") if q.get("svg_key") else ""
            items.append(f"""<div class="q-card">
              <div class="q-meta"><strong>{esc(q['id'])}</strong> · <span class="badge badge-pyq">{esc(q['source'])}</span> <span class="badge">{esc(q['difficulty'])}</span> <span class="badge">{esc(q['qtype'])} {q['marks']}M</span></div>
              <p><strong>{esc(q['subtopic'])}:</strong> {fmt_math_html(q['question'])}</p>
              {f'<ul>{opts}</ul>' if opts else ''}
              {svg_h}
              <p><strong>Answer:</strong> <span style="color:#059669;font-weight:700">{esc(q['answer'])}</span></p>
              <div class="dual-grid"><div class="box-simple"><span class="box-lbl">🟢 In Simple Terms</span>{fmt_math_html(q.get('simple_exp', q['why_core']))}</div><div class="box-std"><span class="box-lbl">🔵 Standard Terminology</span>{fmt_math_html(q.get('standard_exp', q['why_core']))}</div></div>
              <ol class="sol-steps">{steps}</ol>
              {f'<ul style="font-size:0.84rem;">{elim}</ul>' if elim else ''}
              <div class="box-trap"><span class="box-lbl">Trap</span>{fmt_math_html(q['trap'])}</div>
              <div class="box-short"><span class="box-lbl">Shortcut</span>{fmt_math_html(q['shortcut'])}</div>
            </div>""")
        q_blocks.append(f'<section style="page-break-before:always;"><h2>#{m["num"]} {esc(m["title"])} ({len(qs)} Core Questions)</h2>{"".join(items)}</section>')
    qbank_print = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>JAM 2027 Physics Core Question Bank ({len(questions)} Solved)</title><style>{PORTAL_CSS} body{{background:#fff;}}</style></head>
    <body><main class="container">
      <div class="no-print" style="margin-bottom:16px;"><button class="btn btn-primary" onclick="window.print()">🖨 Print / Save as PDF</button></div>
      <h1>IIT JAM 2027 Physics (PH) — Core Solved Question Bank ({len(questions)} Q)</h1>
      <p class="lead">{len(questions)} ultra-detailed solved questions (Official PYQs 2020–2026 + JAM 2027 Expected). Includes diagrams, reasoning, distractor elimination, traps &amp; shortcuts.</p>
      {"".join(q_blocks)}
    </main></body></html>"""
    (portal_dir / "question-bank-printable.html").write_text(qbank_print, encoding="utf-8")

    # Printable Formula Vault (PDF-ready source)
    v_blocks = "".join(f"""<div class="card" style="break-inside:avoid;">
      <h3 style="margin-bottom:4px;">#{mod_map[n['module_id']]['num']} {esc(mod_map[n['module_id']]['title'])} <span class="badge badge-pyq">{mod_map[n['module_id']]['share_pct']}%</span></h3>
      <ul class="formula-list">{"".join(f"<li>{fmt_math_html(f)}</li>" for f in n['formula_card'])}</ul>
    </div>""" for n in NOTES_DEEP)
    vault_print = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>JAM 2027 Physics Formula Lock Vault</title><style>{PORTAL_CSS} body{{background:#fff;font-size:9.5pt;}} .formula-list li{{padding:4px 8px;font-size:0.78rem;}}</style></head>
    <body><main class="container">
      <div class="no-print" style="margin-bottom:12px;"><button class="btn btn-primary" onclick="window.print()">🖨 Print / Save as PDF</button></div>
      <h1>IIT JAM 2027 Physics (PH) — Formula Lock Vault</h1>
      <p class="lead">Final-48-hour rapid revision sheet across all 8 priority-ordered modules. Organizing Institute: IIT Kharagpur · Exam: Sunday, Feb 14, 2027.</p>
      <div class="grid-2">{v_blocks}</div>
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
