# -*- coding: utf-8 -*-
"""
Clean academic editorial design system (styles.css) and interactive engine (app.js)
for the IIT JAM 2027 Physics (PH) Master Study Portal.
Warm paper palette, high legibility, serif headings + crisp sans body + monospace math/data.
"""

PORTAL_CSS = r"""
/* ── Design Tokens: Minimal Modern Academic (Light & Dark) ────────────────── */
:root {
  --bg: #f8f9fa;
  --surface: #ffffff;
  --surface-2: #f3f4f6;
  --surface-hover: #f9fafb;
  --border: #e5e7eb;
  --border-strong: #d1d5db;
  --ink: #0a0a0a;
  --ink-2: #111827;
  --ink-muted: #374151;
  --ink-subtle: #52525b;
  --accent: #1d4ed8;
  --accent-hover: #1e40af;
  --accent-soft: #eff6ff;
  --accent-border: #bfdbfe;
  --simple-accent: #15803d;
  --simple-bg: #f8faf9;
  --std-accent: #1d4ed8;
  --std-bg: #f8faff;
  --trap-accent: #b45309;
  --trap-bg: #fffcf7;
  --short-accent: #4b5563;
  --short-bg: #f9fafb;
  --ok: #15803d;
  --ok-soft: #f0fdf4;
  --ok-border: #bbf7d0;
  --bad: #b91c1c;
  --bad-soft: #fef2f2;
  --bad-border: #fecaca;
  --warn: #a16207;
  --warn-soft: #fefce8;
  --warn-border: #fde68a;
  --sidebar-w: 252px;
  --radius: 8px;
  --radius-sm: 6px;
  --font-sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --font-serif: "Newsreader", "Iowan Old Style", Georgia, "Cambria Math", "STIX Two Math", serif;
  --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

[data-theme="dark"] {
  --bg: #0c0d10;
  --surface: #14161b;
  --surface-2: #1c1f26;
  --surface-hover: #181b21;
  --border: #262a33;
  --border-strong: #363c48;
  --ink: #f3f4f6;
  --ink-2: #d1d5db;
  --ink-muted: #9ca3af;
  --ink-subtle: #6b7280;
  --accent: #60a5fa;
  --accent-hover: #93c5fd;
  --accent-soft: rgba(96, 165, 250, 0.12);
  --accent-border: rgba(96, 165, 250, 0.28);
  --simple-accent: #4ade80;
  --simple-bg: rgba(74, 222, 128, 0.05);
  --std-accent: #60a5fa;
  --std-bg: rgba(96, 165, 250, 0.06);
  --trap-accent: #fbbf24;
  --trap-bg: rgba(251, 191, 36, 0.05);
  --short-accent: #9ca3af;
  --short-bg: rgba(255, 255, 255, 0.03);
  --ok: #4ade80;
  --ok-soft: rgba(74, 222, 128, 0.1);
  --ok-border: rgba(74, 222, 128, 0.28);
  --bad: #f87171;
  --bad-soft: rgba(248, 113, 113, 0.1);
  --bad-border: rgba(248, 113, 113, 0.28);
  --warn: #fbbf24;
  --warn-soft: rgba(251, 191, 36, 0.08);
  --warn-border: rgba(251, 191, 36, 0.24);
}

*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; color-scheme: light; }
@media screen {
  html[data-theme="dark"] { color-scheme: dark; }
}
body {
  margin: 0;
  font-family: var(--font-sans);
  background: var(--bg);
  color: var(--ink);
  line-height: 1.55;
  font-size: 14px;
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}

/* ── App Shell (Desktop Sidebar + Content Pane) ───────────────────────────── */
.app-shell {
  display: flex;
  min-height: 100vh;
}
.sidebar {
  width: var(--sidebar-w);
  flex-shrink: 0;
  background: var(--surface);
  border-right: 1px solid var(--border);
  position: sticky;
  top: 0;
  height: 100vh;
  display: flex;
  flex-direction: column;
  padding: 20px 14px 16px;
  overflow-y: auto;
  z-index: 30;
}
.sb-brand {
  padding: 0 8px 16px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 14px;
}
.sb-title {
  font-size: 0.96rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: var(--ink);
  line-height: 1.25;
}
.sb-sub {
  font-size: 0.74rem;
  color: var(--ink-muted);
  margin-top: 2px;
  font-variant-numeric: tabular-nums;
}
.sb-section-lbl {
  font-size: 0.68rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--ink-subtle);
  padding: 8px 10px 4px;
}
.nav-list {
  display: flex;
  flex-direction: column;
  gap: 2px;
  flex: 1;
}
.nav-btn {
  appearance: none;
  width: 100%;
  display: flex;
  align-items: center;
  gap: 9px;
  background: transparent;
  border: 1px solid transparent;
  border-radius: var(--radius-sm);
  padding: 8px 10px;
  font-size: 0.84rem;
  font-weight: 500;
  color: var(--ink-2);
  cursor: pointer;
  text-align: left;
  transition: background 0.12s ease, color 0.12s ease, border-color 0.12s ease;
  white-space: nowrap;
  font-family: inherit;
}
.nav-btn svg { width: 15px; height: 15px; flex-shrink: 0; stroke: currentColor; opacity: 0.72; }
.nav-btn:hover { background: var(--surface-2); color: var(--ink); }
.nav-btn.active {
  background: var(--accent-soft);
  color: var(--accent);
  font-weight: 600;
}
.nav-btn.active svg { opacity: 1; }
.nav-count {
  margin-left: auto;
  font-size: 0.71rem;
  font-weight: 600;
  color: var(--ink-muted);
  font-variant-numeric: tabular-nums;
  padding: 1px 6px;
  border-radius: 999px;
  background: var(--surface-2);
}
.nav-btn.active .nav-count { color: var(--accent); background: transparent; }

.sb-footer {
  border-top: 1px solid var(--border);
  padding-top: 12px;
  margin-top: 12px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.sb-stat {
  display: flex;
  justify-content: space-between;
  font-size: 0.75rem;
  color: var(--ink-muted);
  padding: 0 4px;
  font-variant-numeric: tabular-nums;
}
.sb-stat strong { color: var(--ink); font-weight: 600; }
.sb-actions { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
.kbd {
  font-family: var(--font-mono);
  font-size: 0.67rem;
  padding: 1px 5px;
  border: 1px solid var(--border);
  border-radius: 4px;
  color: var(--ink-subtle);
  background: var(--surface-2);
}

/* Mobile Header (hidden on desktop) */
.mobile-header {
  display: none;
  position: sticky;
  top: 0;
  z-index: 40;
  background: var(--surface);
  border-bottom: 1px solid var(--border);
}
.mobile-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 14px;
  gap: 10px;
}
.mobile-nav {
  display: flex;
  overflow-x: auto;
  gap: 4px;
  padding: 0 10px 8px;
  scrollbar-width: none;
}
.mobile-nav::-webkit-scrollbar { display: none; }
.mobile-nav .nav-btn { width: auto; padding: 6px 10px; font-size: 0.8rem; }
.mobile-nav .nav-count { display: none; }

.main-pane {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
}
.container {
  width: 100%;
  max-width: 1180px;
  margin: 0 auto;
  padding: 32px 36px 72px;
}
.tab-panel { display: none; }
.tab-panel.active { display: block; }

/* ── Typography ───────────────────────────────────────────────────────────── */
h1, h2, h3 { color: var(--ink); letter-spacing: -0.02em; margin-top: 0; font-weight: 650; }
h1 { font-size: 1.55rem; line-height: 1.25; margin-bottom: 6px; }
h2 { font-size: 1.05rem; line-height: 1.35; margin-bottom: 10px; font-weight: 600; }
h3 { font-size: 0.94rem; line-height: 1.4; margin-bottom: 6px; font-weight: 600; }
.page-head {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 14px;
  margin-bottom: 22px;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--border);
}
.lead { color: var(--ink-muted); margin: 0; font-size: 0.89rem; line-height: 1.55; max-width: 72ch; }
.muted { color: var(--ink-muted); font-size: 0.82rem; }
code {
  font-family: var(--font-mono);
  font-size: 0.82em;
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 4px;
  padding: 1px 5px;
  color: var(--ink-2);
}

/* ── Surfaces & Grids ─────────────────────────────────────────────────────── */
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 20px;
  margin-bottom: 16px;
}
.card-tight { padding: 14px 16px; }
.grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; margin-bottom: 16px; }
.grid-2 > .card { margin-bottom: 0; }
.grid-4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; margin-bottom: 16px; }

.kpi {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 16px 18px;
}
.kpi-lbl { font-size: 0.72rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; color: var(--ink-muted); margin-bottom: 6px; }
.kpi-val { font-size: 1.4rem; font-weight: 700; color: var(--ink); letter-spacing: -0.025em; font-variant-numeric: tabular-nums; line-height: 1.15; }
.kpi-sub { font-size: 0.76rem; color: var(--ink-muted); margin-top: 4px; }

.notice-honest {
  background: var(--surface);
  border: 1px solid var(--border);
  border-left: 3px solid var(--ink-muted);
  border-radius: var(--radius-sm);
  padding: 12px 15px;
  font-size: 0.83rem;
  color: var(--ink-2);
  margin-bottom: 16px;
  line-height: 1.55;
}

/* ── Tables ───────────────────────────────────────────────────────────────── */
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; font-size: 0.82rem; font-variant-numeric: tabular-nums; }
th, td { border-bottom: 1px solid var(--border); padding: 9px 10px; text-align: left; vertical-align: top; }
th {
  background: var(--surface-2);
  font-weight: 600;
  font-size: 0.72rem;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--ink-muted);
  white-space: nowrap;
}
tbody tr:last-child td { border-bottom: none; }
tbody tr:hover td { background: var(--surface-hover); }
td.num, th.num { text-align: center; }

.heat-0 { color: var(--ink-subtle); }
.heat-1 { background: rgba(29, 78, 216, 0.07); color: var(--ink); }
.heat-2 { background: rgba(29, 78, 216, 0.14); color: var(--ink); font-weight: 500; }
.heat-3 { background: rgba(29, 78, 216, 0.24); color: var(--ink); font-weight: 600; }
.heat-4 { background: rgba(29, 78, 216, 0.42); color: #ffffff; font-weight: 600; }
.heat-5 { background: rgba(29, 78, 216, 0.68); color: #ffffff; font-weight: 700; }
[data-theme="dark"] .heat-1 { background: rgba(96, 165, 250, 0.10); }
[data-theme="dark"] .heat-2 { background: rgba(96, 165, 250, 0.20); }
[data-theme="dark"] .heat-3 { background: rgba(96, 165, 250, 0.32); }
[data-theme="dark"] .heat-4 { background: rgba(96, 165, 250, 0.50); color: #0c0d10; }
[data-theme="dark"] .heat-5 { background: rgba(96, 165, 250, 0.75); color: #0c0d10; }

/* ── Controls, Filters & Segmented Tabs ───────────────────────────────────── */
.filter-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 10px 12px;
  margin-bottom: 14px;
}
.filter-bar select, .filter-bar input[type="text"], .filter-bar input[type="search"], .filter-bar input[type="number"],
select, .nat-input, .bb-note {
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-sm);
  padding: 6px 10px;
  font-size: 0.82rem;
  background: var(--surface);
  color: var(--ink);
  font-family: inherit;
  transition: border-color 0.12s ease, box-shadow 0.12s ease;
}
.filter-bar select:focus, .filter-bar input:focus, .nat-input:focus, .bb-note:focus, button:focus-visible {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px var(--accent-soft);
}
.filter-bar input[type="search"] { min-width: 210px; flex: 1; }

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  border: 1px solid var(--border-strong);
  background: var(--surface);
  color: var(--ink-2);
  padding: 6px 12px;
  border-radius: var(--radius-sm);
  font-size: 0.81rem;
  font-weight: 500;
  cursor: pointer;
  font-family: inherit;
  transition: background 0.12s ease, border-color 0.12s ease, color 0.12s ease;
  white-space: nowrap;
}
.btn svg { width: 14px; height: 14px; stroke: currentColor; }
.btn:hover { background: var(--surface-2); color: var(--ink); border-color: var(--border-strong); }
.btn-primary { background: var(--accent); color: #fff; border-color: var(--accent); font-weight: 600; }
.btn-primary:hover { background: var(--accent-hover); border-color: var(--accent-hover); color: #fff; }
[data-theme="dark"] .btn-primary { color: #0c0d10; }
[data-theme="dark"] .btn-primary:hover { color: #0c0d10; }
.btn-ok { background: var(--ok-soft); color: var(--ok); border-color: var(--ok-border); font-weight: 600; }
.btn-danger { background: var(--bad-soft); color: var(--bad); border-color: var(--bad-border); }
.btn-danger:hover { opacity: 0.88; }
.btn-sm { padding: 5px 10px; font-size: 0.77rem; }

.seg-group {
  display: inline-flex;
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  padding: 2px;
  gap: 2px;
}
.seg-btn {
  border: none;
  background: transparent;
  color: var(--ink-muted);
  padding: 5px 11px;
  border-radius: 4px;
  font-size: 0.78rem;
  font-weight: 500;
  cursor: pointer;
  font-family: inherit;
  transition: all 0.12s ease;
}
.seg-btn.active { background: var(--surface); color: var(--ink); font-weight: 600; box-shadow: 0 1px 2px rgba(0,0,0,0.06); }

/* ── Minimal Neutral Badges ───────────────────────────────────────────────── */
.badge {
  display: inline-flex;
  align-items: center;
  padding: 2px 7px;
  border-radius: 4px;
  font-size: 0.7rem;
  font-weight: 500;
  background: var(--surface-2);
  border: 1px solid var(--border);
  color: var(--ink-2);
  margin-right: 4px;
  white-space: nowrap;
}
.badge-pyq { background: var(--accent-soft); border-color: var(--accent-border); color: var(--accent); font-weight: 600; }
.badge-exp { background: var(--warn-soft); border-color: var(--warn-border); color: var(--warn); }
.badge-drill { background: var(--surface-2); color: var(--ink-muted); }
.badge-t1 { border-color: var(--border-strong); color: var(--ink); font-weight: 600; }
.badge-t2 { color: var(--ink-muted); }
.badge-easy { color: var(--ok); border-color: var(--ok-border); background: var(--ok-soft); }
.badge-medium { color: var(--warn); border-color: var(--warn-border); background: var(--warn-soft); }
.badge-hard { color: var(--bad); border-color: var(--bad-border); background: var(--bad-soft); }

/* ── Question Cards ───────────────────────────────────────────────────────── */
.q-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 18px 20px;
  margin-bottom: 12px;
  transition: border-color 0.15s ease;
}
.q-card:hover { border-color: var(--border-strong); }
.q-meta { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 8px; }
.q-id { font-family: var(--font-mono); font-size: 0.75rem; font-weight: 600; color: var(--ink-muted); margin-right: 6px; }
.q-sub { font-size: 0.76rem; color: var(--ink-muted); font-weight: 600; text-transform: uppercase; letter-spacing: 0.03em; margin-bottom: 6px; }
.q-text {
  font-family: var(--font-serif);
  font-size: 1.04rem;
  line-height: 1.68;
  color: var(--ink);
  margin: 6px 0 14px;
}

.opt-list { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin: 10px 0 12px; }
.opt-btn {
  text-align: left;
  padding: 9px 12px;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  background: var(--surface-hover);
  color: var(--ink);
  cursor: pointer;
  font-size: 0.87rem;
  line-height: 1.5;
  font-family: inherit;
  transition: border-color 0.12s ease, background 0.12s ease;
}
.opt-btn:hover { background: var(--surface-2); border-color: var(--border-strong); }
.opt-btn.selected { background: var(--accent-soft); border-color: var(--accent); color: var(--ink); font-weight: 500; }
.opt-btn.correct { background: var(--ok-soft); border-color: var(--ok); color: var(--ok); font-weight: 600; }
.opt-btn.wrong { background: var(--bad-soft); border-color: var(--bad); color: var(--bad); }

.nat-row { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; margin: 8px 0; }
.nat-input { width: 170px; font-family: var(--font-mono); font-size: 0.88rem; font-variant-numeric: tabular-nums; }
.feedback { font-size: 0.83rem; font-weight: 500; margin-top: 6px; min-height: 0; }
.feedback.ok { color: var(--ok); }
.feedback.bad { color: var(--bad); }

.q-actions { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 12px; padding-top: 10px; border-top: 1px solid var(--border); align-items: center; }
.sol-box { display: none; margin-top: 14px; padding-top: 14px; border-top: 1px dashed var(--border-strong); }
.sol-box.open { display: block; }

/* Subtle Editorial Callouts (hairline left accent, zero loud rainbow fills) */
.dual-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin: 8px 0; }
.box-simple, .box-std, .box-trap, .box-short {
  border: 1px solid var(--border);
  border-left-width: 3px;
  border-radius: var(--radius-sm);
  padding: 11px 14px;
  margin: 8px 0;
  color: var(--ink-2);
  font-size: 0.88rem;
  line-height: 1.62;
}
.dual-grid .box-simple, .dual-grid .box-std { margin: 0; }
.box-simple { background: var(--simple-bg); border-left-color: var(--simple-accent); }
.box-std { background: var(--std-bg); border-left-color: var(--std-accent); }
.box-trap { background: var(--trap-bg); border-left-color: var(--trap-accent); }
.box-short { background: var(--short-bg); border-left-color: var(--short-accent); }
.box-lbl {
  display: block;
  font-size: 0.69rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.055em;
  margin-bottom: 4px;
}
.box-simple .box-lbl { color: var(--simple-accent); }
.box-std .box-lbl { color: var(--std-accent); }
.box-trap .box-lbl { color: var(--trap-accent); }
.box-short .box-lbl { color: var(--ink-muted); }

.sol-steps { margin: 8px 0; padding-left: 20px; font-size: 0.88rem; color: var(--ink-2); }
.sol-steps li { margin-bottom: 5px; line-height: 1.6; }

/* Keep embedded scientific SVGs ultra-crisp in both Light and Dark themes */
svg[role="img"] {
  background: #ffffff !important;
  border: 1px solid var(--border) !important;
  border-radius: 6px !important;
  padding: 8px !important;
  margin: 10px auto !important;
  display: block;
  max-width: 100%;
  height: auto;
}
[data-theme="dark"] svg[role="img"] {
  background: #f1f5f9 !important;
  border-color: #363c48 !important;
  opacity: 0.96;
}

/* ── Dual-Mode Notes Layout ───────────────────────────────────────────────── */
.notes-layout { display: grid; grid-template-columns: 236px minmax(0, 1fr); gap: 20px; align-items: start; }
.notes-sidebar {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 8px;
  position: sticky;
  top: 20px;
}
.mod-nav-item {
  display: block;
  width: 100%;
  text-align: left;
  background: transparent;
  border: none;
  padding: 8px 10px;
  border-radius: var(--radius-sm);
  cursor: pointer;
  font-size: 0.81rem;
  font-weight: 500;
  color: var(--ink-2);
  margin-bottom: 2px;
  font-family: inherit;
  transition: background 0.12s ease;
}
.mod-nav-item:hover { background: var(--surface-2); color: var(--ink); }
.mod-nav-item.active { background: var(--accent-soft); color: var(--accent); font-weight: 600; }
.mode-simple-only .box-std { display: none; }
.mode-simple-only .dual-grid { grid-template-columns: 1fr; }
.mode-std-only .box-simple { display: none; }
.mode-std-only .dual-grid { grid-template-columns: 1fr; }

.formula-list { list-style: none; padding: 0; margin: 8px 0 0; display: grid; gap: 6px; }
.formula-list li {
  font-family: var(--font-serif);
  font-size: 0.93rem;
  line-height: 1.58;
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  padding: 8px 12px;
  color: var(--ink);
}

/* ── Mastery Bars, Downloads, Estimator, Mock, Blackbook ─────────────────── */
.mastery-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; }
.mastery-item { background: var(--surface-hover); border: 1px solid var(--border); border-radius: var(--radius-sm); padding: 11px 12px; }
.mastery-head { display: flex; justify-content: space-between; font-size: 0.79rem; font-weight: 600; margin-bottom: 7px; color: var(--ink); font-variant-numeric: tabular-nums; }
.prog-track { height: 5px; background: var(--border); border-radius: 999px; overflow: hidden; }
.prog-fill { height: 100%; background: var(--accent); border-radius: 999px; transition: width 0.25s ease; }

.dl-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; margin-top: 8px; }
.dl-card {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 5px;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  padding: 13px 14px;
  background: var(--surface-hover);
  text-decoration: none;
  color: var(--ink);
  transition: border-color 0.14s ease, background 0.14s ease;
}
.dl-card:hover { border-color: var(--accent); background: var(--accent-soft); }
.dl-title { font-weight: 600; font-size: 0.84rem; color: var(--ink); }
.dl-meta { font-size: 0.74rem; color: var(--ink-muted); line-height: 1.4; }

.est-row { display: grid; grid-template-columns: 160px 1fr 56px 1fr 56px; gap: 12px; align-items: center; padding: 10px 0; border-bottom: 1px solid var(--border); font-size: 0.84rem; font-variant-numeric: tabular-nums; }
.est-row input[type="range"] { accent-color: var(--accent); width: 100%; }
.est-result {
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 18px;
  margin-top: 14px;
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 14px;
}
.est-big { font-size: 1.65rem; font-weight: 700; letter-spacing: -0.025em; color: var(--ink); font-variant-numeric: tabular-nums; margin-top: 2px; }

.timer-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
  background: var(--surface);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius);
  padding: 12px 16px;
  margin-bottom: 14px;
}
.timer-clock { font-family: var(--font-mono); font-size: 1.15rem; font-weight: 700; color: var(--accent); font-variant-numeric: tabular-nums; }
.bb-note { width: 100%; margin-top: 8px; min-height: 54px; resize: vertical; }
.pagination { display: flex; justify-content: center; align-items: center; gap: 12px; margin: 20px 0; font-variant-numeric: tabular-nums; }

/* ── Offline Textbook Math Typography ─────────────────────────────────────── */
.m-sub, .m-sup, sub, sup { font-size: 0.72em; line-height: 0; position: relative; vertical-align: baseline; }
sup { top: -0.45em; }
sub { bottom: -0.22em; }
.m-acc { display: inline-block; position: relative; font-style: italic; line-height: 1.05; padding-top: 0.24em; }
.m-acc::before { position: absolute; left: 50%; transform: translateX(-50%); top: -0.18em; font-style: normal; font-weight: 700; line-height: 1; font-size: 0.85em; pointer-events: none; }
.m-dot::before { content: "\02d9"; top: -0.16em; font-size: 1.05em; }
.m-ddot::before { content: "\00a8"; top: -0.12em; font-size: 0.92em; letter-spacing: -0.05em; }
.m-hat::before { content: "\02c6"; top: -0.14em; font-size: 0.95em; }
.m-bar::before { content: "\00af"; top: -0.05em; font-size: 0.92em; }
.m-sqrt { display: inline-flex; align-items: stretch; vertical-align: baseline; }
.m-sqrt-sym { font-family: "Cambria Math", "STIX Two Math", Georgia, serif; font-size: 1.05em; line-height: 1.1; margin-right: 0.05em; }
.m-sqrt-body { border-top: 1.3px solid currentColor; padding: 0 0.14em; line-height: 1.18; }

/* ── Top Bar & Account / PFP UI ───────────────────────────────────────────── */
.top-bar {
  position: sticky;
  top: 0;
  z-index: 30;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 52px;
  padding: 0 32px;
  background: var(--bg);
  border-bottom: 1px solid var(--border);
}
.top-bar-left {
  font-size: 0.84rem;
  font-weight: 600;
  color: var(--ink-2);
  letter-spacing: -0.01em;
}
.top-bar-right {
  display: flex;
  align-items: center;
  gap: 10px;
}
.mobile-actions {
  display: flex;
  align-items: center;
  gap: 6px;
}
.sync-chip {
  font-size: 0.72rem;
  font-weight: 500;
  color: var(--ink-muted);
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 3px 8px;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: var(--surface);
}
.sync-chip[hidden] { display: none !important; }
.sync-chip::before {
  content: "";
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--ok);
}
.sync-chip.saving::before { background: var(--warn); }
.sync-chip.err::before { background: var(--bad); }

.auth-trigger {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 32px;
  padding: 0 13px;
  border: 1px solid var(--border-strong);
  border-radius: 7px;
  background: var(--surface);
  color: var(--ink);
  font-family: inherit;
  font-size: 0.8rem;
  font-weight: 500;
  letter-spacing: -0.005em;
  white-space: nowrap;
  cursor: pointer;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.05);
  transition: border-color 0.16s ease, background 0.16s ease, box-shadow 0.16s ease, transform 0.16s ease;
}
.auth-trigger:hover {
  background: var(--surface-2);
  border-color: var(--ink-subtle);
}
.auth-trigger:focus-visible {
  outline: none;
  box-shadow: 0 0 0 2px var(--bg), 0 0 0 4px var(--accent);
}
.auth-trigger.is-user {
  width: 40px;
  height: 40px;
  padding: 2.5px;
  border-radius: 50%;
  background: var(--bg);
  border: 1.5px solid #c7cdd6;
  box-shadow:
    0 1px 3px rgba(15, 23, 42, 0.12),
    inset 0 1px 0 rgba(255, 255, 255, 0.95),
    inset 0 -1px 1px rgba(15, 23, 42, 0.08);
  flex-shrink: 0;
}
[data-theme="dark"] .auth-trigger.is-user {
  border-color: #464e5c;
  box-shadow:
    0 2px 5px rgba(0, 0, 0, 0.55),
    inset 0 1px 0 rgba(255, 255, 255, 0.18),
    inset 0 -1px 1px rgba(0, 0, 0, 0.45);
}
.auth-trigger.is-user:hover {
  background: var(--bg);
  border-color: #94a3b8;
  transform: translateY(-0.5px);
  box-shadow:
    0 3px 8px rgba(15, 23, 42, 0.16),
    inset 0 1px 0 rgba(255, 255, 255, 0.95),
    inset 0 -1px 1px rgba(15, 23, 42, 0.08);
}
[data-theme="dark"] .auth-trigger.is-user:hover {
  border-color: #6b7688;
  box-shadow:
    0 3px 10px rgba(0, 0, 0, 0.65),
    inset 0 1px 0 rgba(255, 255, 255, 0.22),
    inset 0 -1px 1px rgba(0, 0, 0, 0.45);
}
.auth-trigger.is-user:active {
  transform: translateY(0);
}
.mobile-header .auth-trigger.is-user {
  width: 36px;
  height: 36px;
  padding: 2px;
}
.mobile-header .auth-trigger:not(.is-user) {
  height: 30px;
  padding: 0 10px;
  font-size: 0.76rem;
}
.avatar-inner {
  width: 100%;
  height: 100%;
  border-radius: 50%;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(160deg, #27303f 0%, #111827 100%);
  color: #f9fafb;
  font-size: 0.76rem;
  font-weight: 600;
  letter-spacing: 0.03em;
  box-shadow: inset 0 0 0 1px rgba(0, 0, 0, 0.08), inset 0 1px 0 rgba(255, 255, 255, 0.12);
}
[data-theme="dark"] .avatar-inner {
  background: linear-gradient(160deg, #e5e7eb 0%, #cbd5e1 100%);
  color: #0c0d10;
  box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.18), inset 0 1px 0 rgba(255, 255, 255, 0.55);
}
.avatar-inner img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.auth-backdrop {
  position: fixed;
  inset: 0;
  z-index: 100;
  background: rgba(17, 24, 39, 0.48);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 16px;
  backdrop-filter: blur(2px);
}
.auth-backdrop[hidden] { display: none !important; }
.auth-modal {
  width: 100%;
  max-width: 410px;
  max-height: calc(100vh - 32px);
  overflow-y: auto;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.22);
  padding: 20px 22px 22px;
  color: var(--ink);
}
.auth-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 14px;
}
.auth-head h2 {
  font-size: 1.02rem;
  font-weight: 600;
  margin: 0;
  letter-spacing: -0.015em;
}
.auth-close {
  width: 28px;
  height: 28px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border: 1px solid transparent;
  border-radius: 6px;
  background: transparent;
  color: var(--ink-muted);
  cursor: pointer;
  font-size: 1.15rem;
  line-height: 1;
}
.auth-close:hover { background: var(--surface-2); color: var(--ink); }
.auth-tabs {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 4px;
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 3px;
  margin-bottom: 16px;
}
.auth-tab {
  height: 30px;
  border: none;
  border-radius: 6px;
  background: transparent;
  color: var(--ink-muted);
  font-family: inherit;
  font-size: 0.8rem;
  font-weight: 500;
  cursor: pointer;
}
.auth-tab.active {
  background: var(--surface);
  color: var(--ink);
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.06);
}
.auth-field { margin-bottom: 12px; }
.auth-label {
  display: block;
  font-size: 0.76rem;
  font-weight: 600;
  color: var(--ink-2);
  margin-bottom: 5px;
}
.auth-input {
  width: 100%;
  box-sizing: border-box;
  height: 38px;
  padding: 0 11px;
  border: 1px solid var(--border-strong);
  border-radius: 7px;
  background: var(--bg);
  color: var(--ink);
  font-family: inherit;
  font-size: 0.88rem;
}
.auth-input:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 2px var(--accent-soft);
}
.auth-input.id-input {
  font-family: var(--font-mono);
  font-size: 0.98rem;
  letter-spacing: 0.06em;
  text-align: center;
}
.auth-pfp-row {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 14px;
}
.auth-pfp-preview {
  width: 68px;
  height: 68px;
  padding: 3px;
  border-radius: 50%;
  border: 1.5px solid #c7cdd6;
  background: var(--surface);
  box-shadow:
    0 2px 5px rgba(15, 23, 42, 0.12),
    inset 0 1px 0 rgba(255, 255, 255, 0.95),
    inset 0 -1px 1px rgba(15, 23, 42, 0.08);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
[data-theme="dark"] .auth-pfp-preview {
  border-color: #464e5c;
  box-shadow:
    0 2px 6px rgba(0, 0, 0, 0.55),
    inset 0 1px 0 rgba(255, 255, 255, 0.18),
    inset 0 -1px 1px rgba(0, 0, 0, 0.45);
}
.auth-pfp-preview .avatar-inner { font-size: 1.2rem; }
.auth-pfp-actions { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.auth-msg {
  font-size: 0.8rem;
  border-radius: 7px;
  padding: 8px 10px;
  margin-bottom: 12px;
  border: 1px solid transparent;
}
.auth-msg.err { background: var(--bad-soft); color: var(--bad); border-color: var(--bad-border); }
.auth-msg.ok  { background: var(--ok-soft); color: var(--ok); border-color: var(--ok-border); }
.auth-msg.info { background: var(--surface-2); color: var(--ink-2); border-color: var(--border); }
.id-reveal {
  background: var(--bg);
  border: 1px solid var(--border-strong);
  border-radius: 8px;
  padding: 14px 12px;
  text-align: center;
  margin: 12px 0;
}
.id-reveal-code {
  font-family: var(--font-mono);
  font-size: 1.18rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: var(--ink);
  user-select: all;
  margin-bottom: 10px;
}
.auth-check {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  font-size: 0.8rem;
  color: var(--ink-2);
  margin: 12px 0 14px;
  cursor: pointer;
}
.auth-check input { margin-top: 2px; }
.auth-divider {
  border: none;
  border-top: 1px solid var(--border);
  margin: 14px 0;
}
.auth-row-between {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  font-size: 0.8rem;
  color: var(--ink-muted);
}
.auth-meta-id {
  font-family: var(--font-mono);
  font-size: 0.8rem;
  color: var(--ink-2);
}
.auth-btn-full { width: 100%; justify-content: center; height: 38px; }
.auth-hint { font-size: 0.75rem; color: var(--ink-muted); line-height: 1.45; margin: 6px 0 0; }
.auth-backup-row { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }

/* ── Inline Related Notes Drawer (Lazy-Rendered from Normalized Index) ────── */
.notes-drawer {
  display: none;
  margin-top: 10px;
  padding: 13px 15px;
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-left: 3px solid var(--accent);
  border-radius: var(--radius);
}
.notes-drawer.open { display: block; }
.notes-drawer-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  padding-bottom: 8px;
  margin-bottom: 10px;
  border-bottom: 1px solid var(--border);
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--ink-2);
}
.note-ref-item {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  padding: 11px 13px;
  margin-bottom: 10px;
}
.note-ref-item:last-child { margin-bottom: 0; }
.note-ref-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 6px;
  margin-bottom: 8px;
}
.note-ref-title {
  font-size: 0.9rem;
  font-weight: 650;
  color: var(--ink);
  letter-spacing: -0.01em;
}
.note-ref-formulas {
  margin-top: 8px;
  border-top: 1px dashed var(--border-strong);
  padding-top: 7px;
  font-size: 0.8rem;
}
.note-ref-formulas summary {
  cursor: pointer;
  font-weight: 600;
  color: var(--accent);
  user-select: none;
}
.note-ref-svgs {
  margin-top: 8px;
  display: grid;
  gap: 6px;
}
.btn-notes-active {
  background: var(--accent-soft);
  border-color: var(--accent-border);
  color: var(--accent);
  font-weight: 600;
}

/* ── Responsive Breakpoints ───────────────────────────────────────────────── */
@media (max-width: 1180px) {
  .mastery-grid, .dl-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .est-result { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 1023px) {
  .app-shell { flex-direction: column; }
  .sidebar, .top-bar { display: none; }
  .mobile-header { display: block; }
  .container { padding: 18px 16px 56px; }
  .notes-layout { grid-template-columns: 1fr; }
  .notes-sidebar { position: static; display: flex; overflow-x: auto; gap: 4px; }
  .mod-nav-item { white-space: nowrap; flex-shrink: 0; margin-bottom: 0; }
}
@media (max-width: 720px) {
  .grid-2, .grid-4, .dual-grid, .opt-list, .mastery-grid, .dl-grid, .est-result { grid-template-columns: 1fr; }
  .est-row { grid-template-columns: 1fr 1fr; gap: 6px; }
  .page-head { margin-bottom: 16px; }
}

/* ── Print Styles ─────────────────────────────────────────────────────────── */
@media print {
  :root, [data-theme="dark"], html, body {
    color-scheme: light !important;
    --bg: #fff !important;
    --surface: #fff !important;
    --surface-2: #f3f4f6 !important;
    --surface-hover: #f9fafb !important;
    --border: #e5e7eb !important;
    --border-strong: #d1d5db !important;
    --ink: #000000 !important;
    --ink-2: #000000 !important;
    --ink-muted: #000000 !important;
    --ink-subtle: #111111 !important;
    --accent: #1d4ed8 !important;
    --accent-soft: #eff6ff !important;
    --accent-border: #bfdbfe !important;
    --simple-accent: #14532d !important;
    --simple-bg: #f8faf9 !important;
    --std-accent: #1d4ed8 !important;
    --std-bg: #f8faff !important;
    --trap-accent: #92400e !important;
    --trap-bg: #fffcf7 !important;
    --short-accent: #111827 !important;
    --short-bg: #f9fafb !important;
    --ok: #14532d !important;
    --ok-soft: #f0fdf4 !important;
    --ok-border: #bbf7d0 !important;
    --bad: #991b1b !important;
    --bad-soft: #fef2f2 !important;
    --bad-border: #fecaca !important;
    --warn: #92400e !important;
    --warn-soft: #fefce8 !important;
    --warn-border: #fde68a !important;
    background: #fff !important;
    color: #000000 !important;
    font-size: 10pt;
  }
  .sidebar, .mobile-header, .top-bar, .auth-backdrop, .notes-drawer, .filter-bar, .notes-sidebar, .q-actions, .pagination, .no-print { display: none !important; }
  .app-shell { display: block; }
  .container { max-width: 100%; padding: 0; }
  .tab-panel { display: block !important; }
  .sol-box { display: block !important; }
  .card, .q-card { border-color: #cbd5e1 !important; break-inside: avoid; }
  svg[role="img"] { background: #fff !important; border-color: #cbd5e1 !important; opacity: 1 !important; }
  h1, h2, h3, p, li, td, th, strong, code, .q-text, .q-sub, .q-id,
  .sol-steps, .sol-steps li, .opt-btn, .box-simple, .box-std,
  .box-trap, .box-short, .formula-list li, .lead, .muted, .notice-honest {
    color: #000000 !important;
  }
}
"""

PORTAL_JS = r"""
(function() {
  const D = window.JAM_DATA;
  const MOD_MAP = {};
  D.modules.forEach(m => MOD_MAP[m.id] = m);

  // Normalized O(1) Note Index: each concept stored ONCE, referenced by ID across all 10,224 Qs!
  const NOTE_INDEX = {};
  (D.notes || []).forEach(n => {
    const m = MOD_MAP[n.module_id];
    (n.concepts || []).forEach(c => {
      if (c.id) {
        NOTE_INDEX[c.id] = {
          id: c.id,
          module_id: n.module_id,
          module_num: m ? m.num : 0,
          module_short: m ? m.short : n.module_id,
          module_title: m ? m.title : n.module_id,
          topic: c.topic,
          simple: c.simple,
          standard: c.standard,
          trap: c.trap,
          svg_keys: c.svg_keys || [],
          formula_card: n.formula_card || []
        };
      }
    });
  });
  const DRILL_NOTE_MAP = D.drill_note_refs || {};

  function getUniqueRefs(refs) {
    const seen = new Set();
    return (refs || []).filter(r => r && NOTE_INDEX[r] && !seen.has(r) && seen.add(r));
  }

  function renderNoteDrawerHtml(rawRefs, fallbackModId) {
    const refs = getUniqueRefs(rawRefs);
    if (!refs.length) {
      return `<div class="muted">No linked theory note found for this item.</div>`;
    }
    const primaryMod = NOTE_INDEX[refs[0]].module_id || fallbackModId;
    const label = refs.length === 1 ? "1 related topic" : `${refs.length} related topics`;
    const items = refs.map((rid, idx) => {
      const c = NOTE_INDEX[rid];
      const isCross = fallbackModId && c.module_id !== fallbackModId;
      const svgHtml = (c.svg_keys || []).map(k => D.svgs[k] || "").join("");
      const fHtml = c.formula_card.length
        ? `<details class="note-ref-formulas"><summary>Key formulas — #${c.module_num} ${esc(c.module_short)} (${c.formula_card.length})</summary><ul class="formula-list" style="margin-top:6px;">${c.formula_card.map(f => `<li>${fmtMath(f)}</li>`).join("")}</ul></details>`
        : "";
      return `<div class="note-ref-item">
        <div class="note-ref-head">
          <div class="note-ref-title">${idx + 1}. ${fmtMath(c.topic)}</div>
          <div style="display:flex;gap:5px;flex-wrap:wrap;align-items:center;">
            <span class="badge ${isCross ? 'badge-exp' : 'badge-pyq'}">#${c.module_num} ${esc(c.module_short)}</span>
            <button type="button" class="btn btn-sm" data-open-mod="${esc(c.module_id)}">Full module →</button>
          </div>
        </div>
        <div class="dual-grid">
          <div class="box-simple"><span class="box-lbl">Simple explanation</span>${fmtMath(c.simple)}</div>
          <div class="box-std"><span class="box-lbl">Standard formulation</span>${fmtMath(c.standard)}</div>
        </div>
        <div class="box-trap"><span class="box-lbl">Common pitfall</span>${fmtMath(c.trap)}</div>
        ${svgHtml ? `<div class="note-ref-svgs">${svgHtml}</div>` : ""}
        ${fHtml}
      </div>`;
    }).join("");
    return `<div class="notes-drawer-head">
      <span>Related Theory · ${label}</span>
      <button type="button" class="btn btn-sm" data-open-mod="${esc(primaryMod)}">Open Study Notes →</button>
    </div>${items}`;
  }

  function wireNoteJumpButtons(container) {
    container.querySelectorAll("[data-open-mod]").forEach(btn => {
      btn.addEventListener("click", () => {
        if (typeof window.__openNotesModule === "function") {
          window.__openNotesModule(btn.dataset.openMod);
        }
      });
    });
  }

  // LocalStorage state (safe migration from v1)
  const LS_KEY = "jam2027_ph_progress_v1";
  let state = { solved: {}, bookmarked: {}, blackbook: {} };
  try {
    const raw = localStorage.getItem(LS_KEY);
    if (raw) {
      const parsed = JSON.parse(raw);
      state = { solved: parsed.solved || {}, bookmarked: parsed.bookmarked || {}, blackbook: parsed.blackbook || {} };
    }
  } catch (e) {}
  let scheduleCloudSync = function() {};
  function saveState() {
    try { localStorage.setItem(LS_KEY, JSON.stringify(state)); } catch (e) {}
    updateProgressChip();
    renderMasteryBars();
    scheduleCloudSync();
  }
  function addToBlackbook(q, reasonTag) {
    if (!q) return;
    if (!state.blackbook[q.id]) {
      state.blackbook[q.id] = {
        tag: reasonTag || "Conceptual Gap",
        note: "",
        ts: new Date().toISOString().slice(0, 10),
        module_id: q.module_id,
        subtopic: q.subtopic,
        source: q.source
      };
      saveState();
      renderBlackbook();
    }
  }
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  // Offline Textbook Math Formatter (HTML-escapes first → 100% XSS-safe)
  const UNI_SUP = { "⁰":"0","¹":"1","²":"2","³":"3","⁴":"4","⁵":"5","⁶":"6","⁷":"7","⁸":"8","⁹":"9","⁺":"+","⁻":"−","ⁿ":"n" };
  const UNI_SUB = { "₀":"0","₁":"1","₂":"2","₃":"3","₄":"4","₅":"5","₆":"6","₇":"7","₈":"8","₉":"9","₊":"+","₋":"−","ₙ":"n","ᵢ":"i","ᵣ":"r" };
  function fmtMath(s) {
    let t = esc(s);
    // Normalize combining accents to clean CSS-centered spans (fixes shifted dots on Android/Termux!)
    t = t.replace(/([A-Za-zΑ-Ωα-ω])\u0308/g, '<span class="m-acc m-ddot">$1</span>');
    t = t.replace(/([A-Za-zΑ-Ωα-ω])\u0307/g, '<span class="m-acc m-dot">$1</span>');
    t = t.replace(/([A-Za-zΑ-Ωα-ω])\u0302/g, '<span class="m-acc m-hat">$1</span>');
    t = t.replace(/([A-Za-z0-9])\u0304/g, '<span class="m-acc m-bar">$1</span>');
    // Convert Unicode superscripts/subscripts into crisp, uniform <sup>/<sub>
    t = t.replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿ]+/g, m => `<sup>${m.split("").map(c => UNI_SUP[c] || c).join("")}</sup>`);
    t = t.replace(/[₀₁₂₃₄₅₆₇₈₉₊₋ₙᵢᵣ]+/g, m => `<sub>${m.split("").map(c => UNI_SUB[c] || c).join("")}</sub>`);
    // Braced & parenthesized superscripts/subscripts: e^{...}, e^(14βt), A^(1/3), x_{max}
    t = t.replace(/\^\{([^{}]+)\}/g, '<sup>$1</sup>');
    t = t.replace(/\^\(([^()]+)\)/g, '<sup>$1</sup>');
    t = t.replace(/\_\{([^{}]+)\}/g, '<sub>$1</sub>');
    // Simple exponents: 10^16, x^2, A^p, e^x, e^-5
    t = t.replace(/([A-Za-z0-9α-ωΑ-Ω°\)\]])\^(-?[A-Za-z0-9]+(?:\.[0-9]+)?)/g, '$1<sup>$2</sup>');
    // Physics subscripts: a_r, R_B,max, V_CE,sat, n_i, k_B, λ_Mo, d_101, I_0, V_r(pp), ΔS_univ
    t = t.replace(/([A-Za-zα-ωΑ-ΩΔ∂σπεμβλρταγΦΨ])_([A-Za-z0-9]+(?:,[A-Za-z0-9]+)?(?:\([a-z]+\))?)/g, '$1<sub>$2</sub>');
    // Clean square-root bars for √[...] and √(...)
    t = t.replace(/√\[([^\[\]]+)\]/g, '<span class="m-sqrt"><span class="m-sqrt-sym">√</span><span class="m-sqrt-body">$1</span></span>');
    t = t.replace(/√\(([^()]+)\)/g, '<span class="m-sqrt"><span class="m-sqrt-sym">√</span><span class="m-sqrt-body">$1</span></span>');
    // Merge adjacent </sup><sup> or </sub><sub> cleanly
    t = t.replace(/<\/sup><sup>/g, "").replace(/<\/sub><sub>/g, "");
    return t;
  }

  // Countdown to Feb 14, 2027
  function updateCountdown() {
    const target = new Date("2027-02-14T09:30:00+05:30").getTime();
    const diff = target - Date.now();
    const text = diff <= 0 ? "Exam day" : `${Math.floor(diff / 86400000)} days`;
    document.querySelectorAll("[data-countdown]").forEach(el => el.textContent = text);
  }
  function updateProgressChip() {
    const sc = Object.keys(state.solved).length;
    const mc = Object.keys(state.blackbook).length;
    document.querySelectorAll("[data-progress]").forEach(el => el.textContent = `${sc}/${D.questions.length}`);
    const bbNav = document.getElementById("navBbCount");
    if (bbNav) bbNav.textContent = mc;
  }

  // Per-module mastery bars
  function renderMasteryBars() {
    const el = document.getElementById("masteryGrid");
    if (!el) return;
    el.innerHTML = D.modules.map(m => {
      const qs = D.questions.filter(q => q.module_id === m.id);
      const done = qs.filter(q => !!state.solved[q.id]).length;
      const pct = qs.length ? Math.round((done / qs.length) * 100) : 0;
      const errs = qs.filter(q => !!state.blackbook[q.id]).length;
      return `<div class="mastery-item">
        <div class="mastery-head"><span>#${m.num} ${esc(m.short)}</span><span>${done}/${qs.length} (${pct}%)</span></div>
        <div class="prog-track"><div class="prog-fill" style="width:${pct}%"></div></div>
        <div style="font-size:0.74rem;color:var(--ink-muted);margin-top:4px;">Weightage ${m.share_pct}% · ${esc(m.difficulty)}${errs ? ` · <span style="color:var(--bad);font-weight:600">${errs} flagged</span>` : ""}</div>
      </div>`;
    }).join("");
  }

  // Theme (persisted in localStorage, respects OS preference)
  const THEME_KEY = "jam2027_theme";
  function applyTheme(t) {
    document.documentElement.setAttribute("data-theme", t);
    try { localStorage.setItem(THEME_KEY, t); } catch (e) {}
    const sunSvg = '<circle cx="12" cy="12" r="4"/><line x1="12" y1="2" x2="12" y2="4"/><line x1="12" y1="20" x2="12" y2="22"/><line x1="4.93" y1="4.93" x2="6.34" y2="6.34"/><line x1="17.66" y1="17.66" x2="19.07" y2="19.07"/><line x1="2" y1="12" x2="4" y2="12"/><line x1="20" y1="12" x2="22" y2="12"/><line x1="4.93" y1="19.07" x2="6.34" y2="17.66"/><line x1="17.66" y1="6.34" x2="19.07" y2="4.93"/>';
    const moonSvg = '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/>';
    document.querySelectorAll("[data-theme-toggle]").forEach(btn => {
      const label = btn.querySelector(".theme-lbl");
      if (label) label.textContent = t === "dark" ? "Light" : "Dark";
      const ic = btn.querySelector("svg");
      if (ic) ic.innerHTML = t === "dark" ? sunSvg : moonSvg;
      btn.setAttribute("aria-label", t === "dark" ? "Switch to light theme" : "Switch to dark theme");
    });
  }
  const initTheme = document.documentElement.getAttribute("data-theme") || "light";
  applyTheme(initTheme);
  document.querySelectorAll("[data-theme-toggle]").forEach(btn => {
    btn.addEventListener("click", () => {
      applyTheme(document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark");
      scheduleCloudSync();
    });
  });

  // Always print on a pure white light canvas even on Android Chrome dark mode
  let __prePrintTheme = null;
  window.addEventListener("beforeprint", () => {
    __prePrintTheme = document.documentElement.getAttribute("data-theme");
    if (__prePrintTheme === "dark") document.documentElement.setAttribute("data-theme", "light");
  });
  window.addEventListener("afterprint", () => {
    if (__prePrintTheme === "dark") document.documentElement.setAttribute("data-theme", "dark");
    __prePrintTheme = null;
  });

  // Tabs (synced across desktop sidebar & mobile horizontal bar)
  const TAB_ORDER = ["overview", "qbank", "drills", "notes", "mock", "estimator", "blackbook", "vault"];
  const TAB_TITLES = {
    overview: "Overview",
    qbank: "Question Bank",
    drills: "Practice Drills",
    notes: "Study Notes",
    mock: "Timed Mock",
    estimator: "Rank Estimator",
    blackbook: "Error Log",
    vault: "Formula Sheet"
  };
  function switchTab(tabId) {
    document.querySelectorAll(".nav-btn").forEach(b => b.classList.toggle("active", b.dataset.tab === tabId));
    document.querySelectorAll(".tab-panel").forEach(p => p.classList.toggle("active", p.id === "tab-" + tabId));
    const tbTitle = document.getElementById("topBarTitle");
    if (tbTitle) tbTitle.textContent = TAB_TITLES[tabId] || "JAM 2027 Physics";
    if (tabId === "blackbook") renderBlackbook();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }
  document.querySelectorAll(".nav-btn").forEach(btn => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
  });

  // Desktop keyboard shortcuts: '/' search, 't' theme, '1'-'8' tabs
  document.addEventListener("keydown", e => {
    const authModalEl = document.getElementById("authModal");
    if (authModalEl && !authModalEl.hidden) {
      if (e.key === "Escape" && typeof window.__closeAuthModal === "function") window.__closeAuthModal();
      return;
    }
    const tag = (e.target && e.target.tagName) || "";
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === "/") {
      const activeSearch = document.querySelector(".tab-panel.active input[type='search']");
      if (activeSearch) { e.preventDefault(); activeSearch.focus(); }
    } else if (e.key.toLowerCase() === "t") {
      applyTheme(document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark");
      scheduleCloudSync();
    } else if (e.key >= "1" && e.key <= "8") {
      const tabId = TAB_ORDER[Number(e.key) - 1];
      if (tabId) switchTab(tabId);
    }
  });

  // ── Populate Overview ──────────────────────────────────────────────────────
  function renderOverview() {
    renderMasteryBars();
    // 9-year chapter heatmap table
    const tb = document.getElementById("heatmapBody");
    if (tb) {
      let rows = "";
      D.modules.forEach(m => {
        m.chapters.forEach(c => {
          const share = ((c.total / 540) * 100).toFixed(1);
          rows += `<tr><td><strong>${esc(c.name)}</strong><br><span style="font-size:0.75rem;color:var(--ink-muted)">${esc(m.short)}</span></td>`;
          c.years.forEach(v => {
            const cls = v === 0 ? "heat-0" : v === 1 ? "heat-1" : v === 2 ? "heat-2" : v === 3 ? "heat-3" : v === 4 ? "heat-4" : "heat-5";
            rows += `<td class="num ${cls}">${v === 0 ? "·" : v}</td>`;
          });
          rows += `<td class="num"><strong>${c.total}</strong></td><td class="num">${share}%</td></tr>`;
        });
      });
      tb.innerHTML = rows;
    }

    // AIR targets
    const at = document.getElementById("airBody");
    if (at) {
      at.innerHTML = D.air_targets.map(r =>
        `<tr><td><strong>${esc(r.band)}</strong></td><td class="num">${esc(r.easy_paper)}</td><td class="num">${esc(r.mod_paper)}</td><td class="num">${esc(r.hard_paper)}</td><td>${esc(r.outcome)}</td></tr>`
      ).join("");
    }

    // 45-day sprint
    const sp = document.getElementById("sprintBody");
    if (sp) {
      sp.innerHTML = D.sprint_plan.map(s =>
        `<tr><td><strong>${esc(s.days)}</strong></td><td>${esc(s.phase)}</td><td>${esc(s.modules)}</td><td>${esc(s.focus)}</td><td>${esc(s.daily_target)}</td></tr>`
      ).join("");
    }
  }

  // ── Core Question Bank ─────────────────────────────────────────────────────
  function populateModSelect(id, includeAll = true) {
    const sel = document.getElementById(id);
    if (!sel) return;
    let html = includeAll ? `<option value="all">All 8 Modules</option>` : "";
    D.modules.forEach(m => {
      html += `<option value="${m.id}">#${m.num} ${esc(m.short)} (${m.share_pct}%)</option>`;
    });
    sel.innerHTML = html;
  }

  function renderQCard(q, idx) {
    const m = MOD_MAP[q.module_id] || { short: q.module_id };
    const isPyq = q.source.toLowerCase().includes("official pyq");
    const isBook = !!state.bookmarked[q.id];
    const isSolved = !!state.solved[q.id];
    const diffCls = q.difficulty === "Easy" ? "badge-easy" : q.difficulty === "Hard" ? "badge-hard" : "badge-medium";
    const tierCls = q.tier === "T1" ? "badge-t1" : "badge-t2";
    const svgHtml = q.svg_key && D.svgs[q.svg_key] ? `<div>${D.svgs[q.svg_key]}</div>` : "";

    let interactionHtml = "";
    if (q.qtype === "MCQ" || q.qtype === "MSQ") {
      const multi = q.qtype === "MSQ";
      interactionHtml = `<div class="opt-list" data-qid="${q.id}" data-type="${q.qtype}" data-ans="${esc(q.answer)}">` +
        q.options.map(opt => {
          const letter = opt.charAt(1);
          return `<button type="button" class="opt-btn" data-opt="${letter}">${fmtMath(opt)}</button>`;
        }).join("") +
        `</div>` +
        (multi ? `<div class="nat-row"><button type="button" class="btn btn-primary btn-sm" data-check-msq="${q.id}">Check MSQ Answer</button><span style="font-size:0.78rem;color:var(--ink-muted)">Select ALL correct options (no partial marks).</span></div>` : "") +
        `<div class="feedback" id="fb-${q.id}"></div>`;
    } else {
      interactionHtml = `<div class="nat-row">
        <input type="text" class="nat-input" id="nat-${q.id}" placeholder="Enter number..." aria-label="Numeric answer">
        <button type="button" class="btn btn-primary btn-sm" data-check-nat="${q.id}">Check NAT</button>
        <span style="font-size:0.78rem;color:var(--ink-muted)">No negative marking in Section C!</span>
      </div><div class="feedback" id="fb-${q.id}"></div>`;
    }

    const elimHtml = q.eliminations && Object.keys(q.eliminations).length
      ? `<div style="margin-top:8px;font-size:0.84rem;"><strong>Why Wrong Options Fail:</strong><ul style="margin:4px 0 0;padding-left:18px;">` +
        Object.entries(q.eliminations).map(([k,v]) => `<li><strong>(${esc(k)})</strong> ${fmtMath(v)}</li>`).join("") + `</ul></div>`
      : "";

    return `<article class="q-card" id="card-${q.id}">
      <div class="q-meta">
        <div>
          <span class="q-id">${esc(q.id)}</span>
          <span class="badge ${isPyq ? 'badge-pyq' : 'badge-exp'}">${esc(q.source)}</span>
          <span class="badge">${esc(m.short)}</span>
          <span class="badge ${tierCls}">${esc(q.tier)}</span>
          <span class="badge ${diffCls}">${esc(q.difficulty)}</span>
          <span class="badge">${esc(q.qtype)} · ${q.marks}M</span>
        </div>
        <span style="font-size:0.75rem;color:var(--ink-muted)">Relevance: ${"★".repeat(q.relevance)}${"☆".repeat(5-q.relevance)}</span>
      </div>
      <div style="font-size:0.78rem;color:var(--ink-muted);font-weight:600;margin-bottom:4px;">${fmtMath(q.subtopic)}</div>
      <div class="q-text">${fmtMath(q.question)}</div>
      ${svgHtml ? `<div class="sol-box" id="diag-${q.id}" style="border-top:none;padding-top:4px;margin-top:4px;">${svgHtml}</div>` : ""}
      ${interactionHtml}
      <div class="q-actions">
        <button type="button" class="btn btn-sm" data-toggle-sol="${q.id}">Show solution</button>
        <button type="button" class="btn btn-sm" data-toggle-notes="${q.id}">View notes${(q.note_refs && q.note_refs.length > 1) ? ` (${q.note_refs.length})` : ""}</button>
        ${svgHtml ? `<button type="button" class="btn btn-sm" data-toggle-diag="${q.id}">Show diagram</button>` : ""}
        <button type="button" class="btn btn-sm ${isSolved ? 'btn-ok' : ''}" data-mark-solved="${q.id}">${isSolved ? "Mastered" : "Mark Mastered"}</button>
        <button type="button" class="btn btn-sm" data-bookmark="${q.id}">${isBook ? "Saved" : "Save"}</button>
        <button type="button" class="btn btn-sm ${state.blackbook[q.id] ? 'btn-danger' : ''}" data-bb="${q.id}">${state.blackbook[q.id] ? "Flagged" : "Log mistake"}</button>
      </div>
      <div class="notes-drawer" id="qnotes-${q.id}"></div>
      <div class="sol-box" id="sol-${q.id}">
        <div style="font-weight:700;font-size:0.9rem;margin-bottom:6px;color:var(--ink);">Verified Answer: <span style="color:var(--ok)">${fmtMath(q.answer)}</span></div>
        <div class="dual-grid">
          <div class="box-simple"><span class="box-lbl">Simple explanation</span>${fmtMath(q.simple_exp || q.why_core)}</div>
          <div class="box-std"><span class="box-lbl">Standard formulation</span>${fmtMath(q.standard_exp || q.why_core)}</div>
        </div>
        ${svgHtml}
        <div style="margin-top:8px;font-size:0.86rem;"><strong>Step-by-Step Reasoning:</strong>
          <ol class="sol-steps">${q.steps.map(s => `<li>${fmtMath(s)}</li>`).join("")}</ol>
        </div>
        ${elimHtml}
        <div class="box-trap"><span class="box-lbl">Common pitfall</span>${fmtMath(q.trap)}</div>
        <div class="box-short"><span class="box-lbl">Shortcut</span>${fmtMath(q.shortcut)}</div>
      </div>
    </article>`;
  }

  function renderQBank() {
    const mod = document.getElementById("fMod").value;
    const diff = document.getElementById("fDiff").value;
    const type = document.getElementById("fType").value;
    const src = document.getElementById("fSrc").value;
    const status = document.getElementById("fStatus").value;
    const search = document.getElementById("fSearch").value.trim().toLowerCase();

    const filtered = D.questions.filter(q => {
      if (mod !== "all" && q.module_id !== mod) return false;
      if (diff !== "all" && q.difficulty !== diff) return false;
      if (type !== "all" && q.qtype !== type) return false;
      if (src === "pyq" && !q.source.toLowerCase().includes("official pyq")) return false;
      if (src === "exp" && q.source.toLowerCase().includes("official pyq")) return false;
      if (status === "solved" && !state.solved[q.id]) return false;
      if (status === "unsolved" && state.solved[q.id]) return false;
      if (status === "saved" && !state.bookmarked[q.id]) return false;
      if (status === "blackbook" && !state.blackbook[q.id]) return false;
      if (search && !(q.question + " " + q.subtopic + " " + q.source + " " + q.why_core).toLowerCase().includes(search)) return false;
      return true;
    });

    document.getElementById("qCount").textContent = `Showing ${filtered.length} of ${D.questions.length} Core Questions`;
    document.getElementById("qList").innerHTML = filtered.length
      ? filtered.map((q, i) => renderQCard(q, i)).join("")
      : `<div class="card">No questions match those filters. Try clearing search or filters.</div>`;
    bindQEvents(document.getElementById("qList"));
  }

  function parseNumericAnswer(s) {
    const m = String(s).match(/-?\d+(?:\.\d+)?/);
    return m ? parseFloat(m[0]) : NaN;
  }
  function checkNatValue(userStr, targetStr) {
    const u = parseFloat(userStr);
    if (isNaN(u)) return false;
    const rm = String(targetStr).match(/range\s*(-?\d+(?:\.\d+)?)[–-](-?\d+(?:\.\d+)?)/i);
    if (rm) {
      return u >= parseFloat(rm[1]) && u <= parseFloat(rm[2]);
    }
    const t = parseNumericAnswer(targetStr);
    if (isNaN(t)) return false;
    const tol = Math.max(0.02, Math.abs(t) * 0.025);
    return Math.abs(u - t) <= tol;
  }

  function bindQEvents(root) {
    if (!root) return;
    root.querySelectorAll(".opt-list").forEach(list => {
      const qid = list.dataset.qid;
      const type = list.dataset.type;
      const ansSet = new Set(list.dataset.ans.split(",").map(x => x.trim()));
      const fb = root.querySelector("#fb-" + qid);
      list.querySelectorAll(".opt-btn").forEach(btn => {
        btn.addEventListener("click", () => {
          if (type === "MCQ") {
            list.querySelectorAll(".opt-btn").forEach(b => b.classList.remove("correct","wrong","selected"));
            const ok = ansSet.has(btn.dataset.opt);
            btn.classList.add(ok ? "correct" : "wrong");
            if (!ok) {
              list.querySelectorAll(".opt-btn").forEach(b => { if (ansSet.has(b.dataset.opt)) b.classList.add("correct"); });
              addToBlackbook(D.questions.find(x => x.id === qid), "Misread / Trap");
            }
            if (fb) {
              fb.className = "feedback " + (ok ? "ok" : "bad");
              fb.textContent = ok ? "✓ Correct! Open solution below to lock in the reasoning & shortcut." : `✗ Incorrect (Correct: ${list.dataset.ans}). Auto-logged to Mistake Blackbook!`;
            }
          } else {
            btn.classList.toggle("selected");
          }
        });
      });
    });
    root.querySelectorAll("[data-check-msq]").forEach(btn => {
      btn.addEventListener("click", () => {
        const qid = btn.dataset.checkMsq;
        const list = root.querySelector(`.opt-list[data-qid="${qid}"]`);
        const ans = list.dataset.ans.split(",").map(x => x.trim()).sort().join(",");
        const picked = Array.from(list.querySelectorAll(".opt-btn.selected")).map(b => b.dataset.opt).sort().join(",");
        const fb = root.querySelector("#fb-" + qid);
        const ok = picked === ans;
        if (!ok) addToBlackbook(D.questions.find(x => x.id === qid), "Conceptual Gap");
        list.querySelectorAll(".opt-btn").forEach(b => {
          const isCorr = ans.split(",").includes(b.dataset.opt);
          b.classList.remove("correct","wrong");
          if (isCorr) b.classList.add("correct");
          else if (b.classList.contains("selected")) b.classList.add("wrong");
        });
        if (fb) {
          fb.className = "feedback " + (ok ? "ok" : "bad");
          fb.textContent = ok ? `✓ Exact match (${ans}) — +2 marks!` : `✗ You picked [${picked || "none"}]; exact key is [${ans}] (auto-logged to Blackbook).`;
        }
      });
    });
    root.querySelectorAll("[data-check-nat]").forEach(btn => {
      btn.addEventListener("click", () => {
        const qid = btn.dataset.checkNat;
        const q = D.questions.find(x => x.id === qid);
        const val = root.querySelector("#nat-" + qid).value;
        const fb = root.querySelector("#fb-" + qid);
        const ok = checkNatValue(val, q.answer);
        if (!ok) addToBlackbook(q, "Algebra / Unit Error");
        if (fb) {
          fb.className = "feedback " + (ok ? "ok" : "bad");
          fb.textContent = ok ? `✓ Spot on! Key: ${q.answer}` : `✗ Not quite. Key: ${q.answer} — auto-logged to Mistake Blackbook!`;
        }
      });
    });
    root.querySelectorAll("[data-toggle-sol]").forEach(btn => {
      btn.addEventListener("click", () => {
        const box = root.querySelector("#sol-" + btn.dataset.toggleSol);
        const open = box.classList.toggle("open");
        btn.textContent = open ? "Hide solution" : "Show solution";
      });
    });
    root.querySelectorAll("[data-toggle-notes]").forEach(btn => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.toggleNotes;
        const box = root.querySelector("#qnotes-" + id);
        if (!box) return;
        const q = D.questions.find(x => x.id === id);
        const refs = q ? (q.note_refs || []) : [];
        if (!box.dataset.rendered) {
          box.innerHTML = renderNoteDrawerHtml(refs, q ? q.module_id : "");
          wireNoteJumpButtons(box);
          box.dataset.rendered = "1";
        }
        const open = box.classList.toggle("open");
        btn.classList.toggle("btn-notes-active", open);
        const suffix = refs.length > 1 ? ` (${refs.length})` : "";
        btn.textContent = open ? "Hide notes" : `View notes${suffix}`;
      });
    });
    root.querySelectorAll("[data-toggle-diag]").forEach(btn => {
      btn.addEventListener("click", () => {
        const box = root.querySelector("#diag-" + btn.dataset.toggleDiag);
        if (!box) return;
        const open = box.classList.toggle("open");
        btn.textContent = open ? "Hide diagram" : "Show diagram";
      });
    });
    root.querySelectorAll("[data-mark-solved]").forEach(btn => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.markSolved;
        if (state.solved[id]) delete state.solved[id];
        else state.solved[id] = 1;
        saveState();
        btn.classList.toggle("btn-ok", !!state.solved[id]);
        btn.textContent = state.solved[id] ? "Mastered" : "Mark Mastered";
      });
    });
    root.querySelectorAll("[data-bookmark]").forEach(btn => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.bookmark;
        if (state.bookmarked[id]) delete state.bookmarked[id];
        else state.bookmarked[id] = 1;
        saveState();
        btn.textContent = state.bookmarked[id] ? "Saved" : "Save";
      });
    });
    root.querySelectorAll("[data-bb]").forEach(btn => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.bb;
        if (state.blackbook[id]) {
          delete state.blackbook[id];
          saveState();
          btn.classList.remove("btn-danger");
          btn.textContent = "Log mistake";
        } else {
          addToBlackbook(D.questions.find(x => x.id === id), "Formula Recall");
          btn.classList.add("btn-danger");
          btn.textContent = "Flagged";
        }
        renderBlackbook();
      });
    });
  }

  // ── Dual-Mode Notes Book ───────────────────────────────────────────────────
  let activeMod = D.modules[0].id;
  window.__openNotesModule = function(modId) {
    if (!MOD_MAP[modId]) return;
    activeMod = modId;
    renderNotesSidebar();
    renderNotesContent();
    switchTab("notes");
  };
  function renderNotesSidebar() {
    const sb = document.getElementById("notesSidebar");
    sb.innerHTML = `<div style="font-size:0.72rem;font-weight:700;text-transform:uppercase;color:var(--ink-muted);padding:4px 10px 6px;">Priority Order (High → Low)</div>` +
      D.modules.map(m =>
        `<button type="button" class="mod-nav-item ${m.id === activeMod ? 'active' : ''}" data-mod="${m.id}">
          #${m.num} ${esc(m.short)}<br><span style="font-size:0.71rem;color:var(--ink-muted)">${m.share_pct}% · ${esc(m.difficulty)}</span>
        </button>`
      ).join("");
    sb.querySelectorAll(".mod-nav-item").forEach(b => {
      b.addEventListener("click", () => {
        activeMod = b.dataset.mod;
        renderNotesSidebar();
        renderNotesContent();
      });
    });
  }
  function renderNotesContent() {
    const n = D.notes.find(x => x.module_id === activeMod);
    const m = MOD_MAP[activeMod];
    const mode = window.__notesMode || (document.getElementById("notesMode") ? document.getElementById("notesMode").value : "both");
    const area = document.getElementById("notesContent");
    area.className = mode === "simple" ? "mode-simple-only" : mode === "standard" ? "mode-std-only" : "";
    const svgs = (n.svg_keys || []).map(k => D.svgs[k] || "").join("");
    const conceptsHtml = n.concepts.map((c, idx) => `
      <div class="card">
        <h3>${idx+1}. ${fmtMath(c.topic)}</h3>
        <div class="dual-grid">
          <div class="box-simple"><span class="box-lbl">Simple explanation</span>${fmtMath(c.simple)}</div>
          <div class="box-std"><span class="box-lbl">Standard formulation</span>${fmtMath(c.standard)}</div>
        </div>
        <div class="box-trap"><span class="box-lbl">Common pitfall</span>${fmtMath(c.trap)}</div>
      </div>`).join("");
    const tablesHtml = (n.tables || []).map(t => `
      <div class="card">
        <h3>${esc(t.caption)}</h3>
        <div class="table-wrap"><table>
          <thead><tr>${t.headers.map(h => `<th>${esc(h)}</th>`).join("")}</tr></thead>
          <tbody>${t.rows.map(r => `<tr>${r.map(v => `<td>${fmtMath(v)}</td>`).join("")}</tr>`).join("")}</tbody>
        </table></div>
      </div>`).join("");
    area.innerHTML = `
      <div class="card">
        <div style="margin-bottom:6px;">
          <span class="badge badge-t1">Priority #${m.num} (${esc(m.priority)})</span>
          <span class="badge badge-pyq">${m.share_pct}% Weightage · ${m.total_q_9yr} Q (2018–26)</span>
          <span class="badge">${esc(m.difficulty)}</span>
        </div>
        <h2>${esc(m.title)}</h2>
        <p style="margin:6px 0 8px;color:var(--ink-2);">${fmtMath(n.summary)}</p>
        <p style="margin:0;font-size:0.8rem;color:var(--ink-muted);"><strong>Official Syllabus:</strong> ${esc(m.syllabus)}</p>
        <p style="margin:4px 0 0;font-size:0.8rem;color:var(--ink-muted);"><strong>Best Textbook:</strong> ${esc(m.recommended_book)}</p>
      </div>
      ${svgs ? `<div class="card"><h3>Visual Reference Diagrams</h3>${svgs}</div>` : ""}
      ${conceptsHtml}
      ${tablesHtml}
      <div class="card">
        <h3>Formulas — ${esc(m.short)}</h3>
        <ul class="formula-list">${n.formula_card.map(f => `<li>${fmtMath(f)}</li>`).join("")}</ul>
      </div>`;
  }

  // ── 10,000-Drill Deterministic Browser Generator (1,250 per module!) ───────
  function mulberry32(a) {
    return function() {
      let t = a += 0x6D2B79F5;
      t = Math.imul(t ^ t >>> 15, t | 1);
      t ^= t + Math.imul(t ^ t >>> 7, t | 61);
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  const ri = (r, a, b) => Math.floor(r() * (b - a + 1)) + a;
  const rf = (r, a, b, d=2) => +(a + r() * (b - a)).toFixed(d);
  const rc = (r, arr) => arr[Math.floor(r() * arr.length)];
  const rad = deg => deg * Math.PI / 180;

  const DRILL_TEMPLATES = {
    mechanics: [
      r => { const w=rf(r,0.5,15,1), b=ri(r,1,16), a=w/(2*b); return {sub:"Polar Coordinates",diff:"Easy",q:`Constant θ̇ = ${w} rad/s, r(t) = r₀ e^(${2*b}βt). For a_r = r̈ − rθ̇² = 0, β = ____ rad/s. (4 dp)`,ans:a.toFixed(4),sol:`r̈ = (${2*b}β)²r ⇒ ${2*b}β = ${w} ⇒ β = ${a.toFixed(4)}.`}; },
      r => { const e=rf(r,0.05,0.88,2), a=ri(r,1,80), ans=(1+e)/(1-e); return {sub:"Kepler Orbits",diff:"Easy",q:`Elliptical orbit with a = ${a} AU and eccentricity e = ${e}. Speed ratio v_p / v_a = ____. (3 dp)`,ans:ans.toFixed(3),sol:`L conserved ⇒ v_p/v_a = (1+e)/(1−e) = ${(1+e).toFixed(2)}/${(1-e).toFixed(2)} = ${ans.toFixed(3)}.`}; },
      r => { const rho=rf(r,0.2,4.5,2), H=rf(r,0.5,8,1), v=rf(r,0.5,6,1), F=rho*(9.8*H+v*v); return {sub:"Variable Mass",diff:"Medium",q:`Chain (ρ = ${rho} kg/m) lifted vertically at const v = ${v} m/s. Force at height H = ${H} m (g = 9.8) is ____ N. (2 dp)`,ans:F.toFixed(2),sol:`F = ρ(gH + v²) = ${rho}(${(9.8*H).toFixed(2)} + ${(v*v).toFixed(2)}) = ${F.toFixed(2)} N.`}; },
      r => { const H=rf(r,1,25,2), h1=rf(r,0.15*H,0.85*H,2), D=2*Math.sqrt(h1*(H-h1)); return {sub:"Fluid Mechanics",diff:"Easy",q:`Water tank height H = ${H} m, hole at h₁ = ${h1} m above ground. Horizontal jet range D = ____ m. (2 dp)`,ans:D.toFixed(2),sol:`D = 2√[h₁(H−h₁)] = 2√[${h1}×${(H-h1).toFixed(2)}] = ${D.toFixed(2)} m.`}; },
      r => { const M=rf(r,1,20,1), R=rf(r,0.2,2.5,2), d=rf(r,0.1*R,2*R,3), I=0.4*M*R*R+M*d*d; return {sub:"Rigid Body MOI",diff:"Easy",q:`Solid sphere M = ${M} kg, R = ${R} m. Moment of inertia about axis d = ${d} m from center is ____ kg·m². (3 dp)`,ans:I.toFixed(3),sol:`I = (2/5)MR² + Md² = ${I.toFixed(3)} kg·m².`}; },
      r => { const h=ri(r,100,5000), R=(6400+h)*1e3, vc=Math.sqrt(6.67e-11*6e24/R)/1e3, dv=(Math.SQRT2-1)*vc; return {sub:"Gravitation",diff:"Medium",q:`Circular orbit at h = ${h} km above Earth (R = 6400 km). Minimum Δv to escape into parabolic orbit = ____ km/s. (2 dp)`,ans:dv.toFixed(2),sol:`v_c = √(GM/r) = ${vc.toFixed(3)} km/s ⇒ Δv = (√2−1)v_c = ${dv.toFixed(2)} km/s.`}; },
      r => { const m=rf(r,0.2,5,2), w=rf(r,0.5,12,1), v=rf(r,2,40,1), ang=rc(r,[30,45,60,90]), fc=2*m*w*v*Math.sin(rad(ang)); return {sub:"Coriolis Force",diff:"Easy",q:`Mass m=${m} kg moves at v=${v} m/s at ${ang}° to spin axis (ω=${w} rad/s). |F_cor| = ____ N. (2 dp)`,ans:fc.toFixed(2),sol:`|F_cor| = 2mωv sin${ang}° = ${fc.toFixed(2)} N.`}; }
    ],
    optics_waves: [
      r => { const lam=ri(r,450,700), d=ri(r,5,40), deg=ri(r,5,60), dn=(rad(deg)*lam*1e-9)/(Math.PI*d*1e-2)*1e7; return {sub:"Optical Rotation",diff:"Easy",q:`λ = ${lam} nm through d = ${d} cm crystal rotates polarization by ${deg}°. |n_L − n_R| × 10⁷ = ____. (2 dp)`,ans:dn.toFixed(2),sol:`Δn = θ(rad)λ/(πd) = ${dn.toFixed(2)}×10⁻⁷.`}; },
      r => { const dnu=rf(r,0.5,40,2), d=3e8/(2*dnu*1e9)*100; return {sub:"Michelson",diff:"Easy",q:`Spectral linewidth Δν = ${dnu} GHz. Min mirror shift d for fringes to vanish = ____ cm. (3 dp)`,ans:d.toFixed(3),sol:`d = c/(2Δν) = ${d.toFixed(3)} cm.`}; },
      r => { const D=rf(r,1,10,2), lam=ri(r,400,700), th=1.22*(lam*1e-9)/(D*1e-3)*3437.7468; return {sub:"Rayleigh Criterion",diff:"Easy",q:`Circular aperture D = ${D} mm at λ = ${lam} nm. Angular resolution in arcminutes = ____. (3 dp)`,ans:th.toFixed(3),sol:`θ = 1.22λ/D × 3437.75 = ${th.toFixed(3)} arcmin.`}; },
      r => { const m0=rf(r,0.2,5,2), k=rf(r,1,20,1), b=rf(r,Math.sqrt(4*k*m0)+0.5,Math.sqrt(4*k*m0)+8,2), dm=b*b/(4*k)-m0; return {sub:"Damped SHM",diff:"Easy",q:`Oscillator m₀ = ${m0} kg, k = ${k} N/m, drag b = ${b} kg/s. Extra mass Δm for critical damping = ____ kg. (3 dp)`,ans:dm.toFixed(3),sol:`m_tot = b²/(4k) = ${(b*b/(4*k)).toFixed(3)} kg ⇒ Δm = ${dm.toFixed(3)} kg.`}; },
      r => { const N=ri(r,2,6), deg=ri(r,10,75), ans=0.5*Math.pow(Math.cos(rad(deg)),2*(N-1)); return {sub:"Malus's Law",diff:"Easy",q:`Unpolarized light passes through ${N} polarizers each rotated ${deg}°. Transmitted I/I₀ = ____. (4 dp)`,ans:ans.toFixed(4),sol:`I/I₀ = ½ (cos²${deg}°)^(${N-1}) = ${ans.toFixed(4)}.`}; },
      r => { const f=rf(r,5,60,1); return {sub:"Thin Lens",diff:"Easy",q:`Minimum distance between real object and real image for convex lens f = ${f} cm is ____ cm. (1 dp)`,ans:(4*f).toFixed(1),sol:`D_min = 4f = ${(4*f).toFixed(1)} cm.`}; },
      r => { const f0=ri(r,300,1200), vs=rf(r,10,80,1), ap=r()>0.5, f=f0*340/(ap?340-vs:340+vs); return {sub:"Doppler Effect",diff:"Easy",q:`Source f₀=${f0} Hz ${ap?'approaching':'receding'} at ${vs} m/s (c=340 m/s). Observed f = ____ Hz. (1 dp)`,ans:f.toFixed(1),sol:`f = f₀c/(c${ap?'−':'+'}v_s) = ${f.toFixed(1)} Hz.`}; },
      r => { const N=rc(r,[500,1000,1500,2000,2500,3000,4000,5000]), m=ri(r,1,3), lam=rc(r,[450,500,546,589,600,633,656]), dl=lam/(m*N)*1000; return {sub:"Grating Resolving Power",diff:"Easy",q:`Grating N=${N} slits, order m=${m}, λ=${lam} nm. Min Δλ = λ/(mN) = ____ pm. (2 dp)`,ans:dl.toFixed(2),sol:`R = ${m*N} ⇒ Δλ = ${dl.toFixed(2)} pm.`}; }
    ],
    em: [
      r => { const er=rf(r,1.5,12,1), q=ri(r,1,25), ans=1/(5*er); return {sub:"Dielectric Energy",diff:"Medium",q:`Uniformly charged dielectric sphere (q = ${q} μC, εᵣ = ${er}). Ratio U_in / U_out = ____. (4 dp)`,ans:ans.toFixed(4),sol:`U_in/U_out = 1/(5εᵣ) = ${ans.toFixed(4)}.`}; },
      r => { const P=rf(r,1,100,1), A=rf(r,10,500,1), I=(P*1e-3)/(A*1e-12), E0=Math.sqrt(2*I/(3e8*8.854e-12))/1e3; return {sub:"EM Waves",diff:"Easy",q:`Laser P = ${P} mW focused to area ${A} μm². Peak field E₀ = ____ kV/m. (1 dp)`,ans:E0.toFixed(1),sol:`E₀ = √(2I/(cε₀)) = ${E0.toFixed(1)} kV/m.`}; },
      r => { const R=ri(r,10,200), L=ri(r,10,300), C=ri(r,5,100), w=ri(r,100,1000), XL=w*L*1e-3, XC=1/(w*C*1e-6), Z=Math.hypot(R,XL-XC); return {sub:"AC LCR",diff:"Medium",q:`Series LCR: R=${R} Ω, L=${L} mH, C=${C} μF at ω=${w} rad/s. Impedance Z = ____ Ω. (2 dp)`,ans:Z.toFixed(2),sol:`X_L=${XL.toFixed(2)}, X_C=${XC.toFixed(2)} ⇒ Z = ${Z.toFixed(2)} Ω.`}; },
      r => { const er=rf(r,1.5,20,1), f=rf(r,0.1,50,2), s=2*Math.PI*f*1e6*8.854e-12*er*1e3; return {sub:"Displacement Current",diff:"Easy",q:`Medium εᵣ = ${er} has |J_c| = |J_d| at f = ${f} MHz. Conductivity σ = ____ mS/m. (3 dp)`,ans:s.toFixed(3),sol:`σ = 2πfε₀εᵣ = ${s.toFixed(3)} mS/m.`}; },
      r => { const V=rf(r,0.5,24,1), R=rf(r,1,50,1), L=rf(r,0.5,5,1), D=rf(r,0.05,Math.min(0.45,L-0.05),2), fl=(D/L)*(V*V/R); return {sub:"Poynting Theorem",diff:"Medium",q:`Wire (L=${L} m, R=${R} Ω) across ${V} V. Virtual sphere D=${D} m centered on wire. Poynting flux = ____ W. (3 dp)`,ans:fl.toFixed(3),sol:`(D/L)(V²/R) = ${fl.toFixed(3)} W.`}; },
      r => { const n1=rf(r,1,1.8,2), n2=rf(r,1.2,2.8,2), R=Math.pow((n1-n2)/(n1+n2),2)*100; return {sub:"Fresnel",diff:"Easy",q:`Normal incidence n₁=${n1} → n₂=${n2}. Reflected intensity % = ____ %. (2 dp)`,ans:R.toFixed(2),sol:`R = [(n₁−n₂)/(n₁+n₂)]² × 100 = ${R.toFixed(2)}%.`}; },
      r => { const V=rc(r,[6,10,12,15,20,24]), R=rf(r,2,20,1), L=rf(r,0.2,4,2), k=rf(r,0.3,3,2), tau=L/R, t=+(k*tau).toFixed(4), I=(V/R)*(1-Math.exp(-t/tau)); return {sub:"RL Transient",diff:"Easy",q:`Series RL (V=${V}V, R=${R}Ω, L=${L}H) switched ON at t=0. Current at t=${t} s = ____ A. (3 dp)`,ans:I.toFixed(3),sol:`τ=${tau.toFixed(4)} s ⇒ I = (V/R)(1−e^(−t/τ)) = ${I.toFixed(3)} A.`}; }
    ],
    math_methods: [
      r => { const N=rc(r,[20,40,50,100,200]), t=ri(r,30,180), dt=rc(r,[0.1,0.2,0.5,1]), eg=rf(r,0.5,5,2), el=eg+2*(dt/t)*100; return {sub:"Error Analysis",diff:"Easy",q:`${N} swings take t=${t} s (LC=${dt} s). %error(g)=${eg}%. Max %error in pendulum length l = ____ %. (2 dp)`,ans:el.toFixed(2),sol:`%l = %g + 2(Δt/t×100) = ${eg} + ${(2*dt/t*100).toFixed(2)} = ${el.toFixed(2)}%.`}; },
      r => { const a=ri(r,-5,6),b=ri(r,-4,5),c=ri(r,-4,5),d=ri(r,-5,6), tr=a+d, det=a*d-b*c, B=2+tr+(tr*tr-2*det); return {sub:"Eigenvalues & Trace",diff:"Easy",q:`A = [[${a},${b}],[${c},${d}]]. Sum of eigenvalues of B = I + A + A² is ____. (Integer)`,ans:String(B),sol:`Tr(B) = 2 + Tr(A) + Tr(A)² − 2det(A) = ${B}.`}; },
      r => { const k=ri(r,1,15), V=ri(r,2,40); return {sub:"Divergence Thm",diff:"Easy",q:`F = ${k}(xî+yĵ+zk̂). Outward flux from closed volume V = ${V} m³ is ____. (Integer)`,ans:String(3*k*V),sol:`∇·F = ${3*k} ⇒ flux = ${3*k}×${V} = ${3*k*V}.`}; },
      r => { const a=ri(r,1,9),b=ri(r,1,9),R=ri(r,1,5), ans=(a+b)*Math.PI*R*R; return {sub:"Green's Thm",diff:"Easy",q:`Anticlockwise ∮[(−${a}y+sin x)dx+(${b}x+cos y)dy] on x²+y²=${R*R}. (2 dp)`,ans:ans.toFixed(2),sol:`(∂Q/∂x−∂P/∂y)·Area = (${a+b})·π(${R}²) = ${ans.toFixed(2)}.`}; },
      r => { const g=ri(r,1,4),w=ri(r,1,4),val=(1/w)*Math.exp(-g*Math.PI/(2*w)); return {sub:"2nd-Order ODE",diff:"Medium",q:`y'' + ${2*g}y' + ${g*g+w*w}y = 0, y(0)=0, y'(0)=1. Value of y(π/${2*w}) = ____. (4 dp)`,ans:val.toFixed(4),sol:`y(x) = (1/${w})e^(−${g}x)sin(${w}x) ⇒ ${val.toFixed(4)}.`}; },
      r => { const a=ri(r,1,8),b=ri(r,0,6),c=ri(r,0,6); let d=ri(r,1,8); if(a*d===b*c) d++; const det=a*d-b*c; return {sub:"Determinants",diff:"Easy",q:`A = [[${a},${b}],[${c},${d}]]. Compute det(A⁻¹). (4 dp)`,ans:(1/det).toFixed(4),sol:`det(A) = ${det} ⇒ det(A⁻¹) = ${(1/det).toFixed(4)}.`}; },
      r => { const p=ri(r,1,3), q=ri(r,1,3), ea=rf(r,0.5,4,1), eb=rf(r,0.5,4,1), pct=Math.hypot(p*ea,q*eb); return {sub:"Error Quadrature",diff:"Easy",q:`Z = A^${p}/B^${q}, δA/A=${ea}%, δB/B=${eb}%. RMS δZ/Z = ____ %. (2 dp)`,ans:pct.toFixed(2),sol:`√[(${p}×${ea})²+(${q}×${eb})²] = ${pct.toFixed(2)}%.`}; }
    ],
    thermo: [
      r => { const C1=ri(r,300,1200),T1=ri(r,500,1000),C2=ri(r,1500,5000),T2=ri(r,250,350), Tf=(C1*T1+C2*T2)/(C1+C2), dS=C1*Math.log(Tf/T1)+C2*Math.log(Tf/T2); return {sub:"Entropy Mixing",diff:"Medium",q:`Body (C₁=${C1} J/K, ${T1} K) mixed with water (C₂=${C2} J/K, ${T2} K). ΔS_tot = ____ J/K. (2 dp)`,ans:dS.toFixed(2),sol:`T_f = ${Tf.toFixed(2)} K ⇒ ΔS = ${dS.toFixed(2)} J/K.`}; },
      r => { const TL=ri(r,150,380),TH=TL+ri(r,100,500),P=ri(r,100,900),dt=rf(r,0.2,2,1), QH=(P*dt)/(1-TL/TH); return {sub:"Carnot Engine",diff:"Easy",q:`Carnot engine (${TL} K to ${TH} K), power ${P} W, cycle ${dt} s. Heat absorbed Q_H = ____ J. (1 dp)`,ans:QH.toFixed(1),sol:`W=${(P*dt).toFixed(1)} J, η=${(1-TL/TH).toFixed(4)} ⇒ Q_H = ${QH.toFixed(1)} J.`}; },
      r => { const vr=rf(r,0.5,5,1), rr=rf(r,0.8,3,2), ans=vr/(rr*rr); return {sub:"Mean Free Path",diff:"Easy",q:`Same N: V₂/V₁ = ${vr}, radius ratio r₂/r₁ = ${rr}. Compute λ₂/λ₁. (3 dp)`,ans:ans.toFixed(3),sol:`λ ∝ V/r² ⇒ ${vr}/${rr}² = ${ans.toFixed(3)}.`}; },
      r => { const e=rf(r,1,40,1), T=ri(r,50,600), ans=-e*Math.tanh(e/(0.08617*T)); return {sub:"Partition Function",diff:"Medium",q:`Two-level system ±${e} meV at T = ${T} K (k_B = 0.08617 meV/K). ⟨e⟩ = ____ meV. (2 dp)`,ans:ans.toFixed(2),sol:`⟨e⟩ = −ε tanh(ε/k_BT) = ${ans.toFixed(2)} meV.`}; },
      r => { const T1=ri(r,150,900), f=ri(r,2,6); return {sub:"MB Speeds",diff:"Easy",q:`Temperature (K) where v_rms is ${f}× its value at ${T1} K is ____. (Integer)`,ans:String(T1*f*f),sol:`T₂ = ${f}²×${T1} = ${T1*f*f} K.`}; },
      r => { const T=ri(r,320,420), dv=rf(r,0.5,2.5,2), dp=rf(r,1,15,1), L=rf(r,1.2,3,2), dT=T*dv*dp*1e3/(L*1e6); return {sub:"Clausius–Clapeyron",diff:"Medium",q:`Liquid boils at ${T} K (L=${L} MJ/kg, Δv=${dv} m³/kg). ΔP = ${dp} kPa ⇒ ΔT = ____ K. (3 dp)`,ans:dT.toFixed(3),sol:`ΔT = TΔvΔP/L = ${dT.toFixed(3)} K.`}; },
      r => { const a=rf(r,0.5,6,2), b=rf(r,0.02,0.12,3), Tc=8*a/(27*0.0821*b); return {sub:"van der Waals",diff:"Easy",q:`vdW gas: a=${a} L²·atm/mol², b=${b} L/mol. Critical T_c = ____ K. (1 dp)`,ans:Tc.toFixed(1),sol:`T_c = 8a/(27Rb) = ${Tc.toFixed(1)} K.`}; }
    ],
    quantum_modern: [
      r => { const k=ri(r,1,8), c=ri(r,2,18), dE=-(c*c)/(2*k); return {sub:"1D SHO",diff:"Easy",q:`SHO potential changes from ½(${k})x² to ½(${k})x² + ${c}x. Ground energy shift ΔE₀ = ____. (2 dp)`,ans:dE.toFixed(2),sol:`ΔE₀ = −c²/(2k) = −${c*c}/${2*k} = ${dE.toFixed(2)}.`}; },
      r => { const L=rf(r,4,25,1), n1=ri(r,1,3), n2=n1+ri(r,1,3), E1=37.6/(L*L), dE=(n2*n2-n1*n1)*E1, lam=1242/dE; return {sub:"1D Box",diff:"Easy",q:`Electron in ${L} Å box drops n=${n2} → ${n1}. Emitted λ = ____ nm. (1 dp)`,ans:lam.toFixed(1),sol:`ΔE = ${dE.toFixed(3)} eV ⇒ λ = 1242/ΔE = ${lam.toFixed(1)} nm.`}; },
      r => { const E=rf(r,10,50,1), U=rf(r,0.5,0.6*E,2), r2=Math.sqrt(1-U/E), R=Math.pow((1-r2)/(1+r2),2); return {sub:"Step Potential",diff:"Medium",q:`Particle E = ${E} eV hits step V₀ = ${U} eV. Exact reflection R = ____. (4 dp)`,ans:R.toFixed(4),sol:`k₂/k₁ = ${r2.toFixed(4)} ⇒ R = [(1−k₂/k₁)/(1+k₂/k₁)]² = ${R.toFixed(4)}.`}; },
      r => { const d=rf(r,1,20,1), tau=rf(r,1,5,2), k=(d*1e3)/(3e8*tau*1e-6), b=k/Math.sqrt(1+k*k); return {sub:"Special Relativity",diff:"Easy",q:`Particle (τ₀=${tau} μs) travels ${d} km in lab frame. Min v/c = ____. (4 dp)`,ans:b.toFixed(4),sol:`γβ = d/(cτ₀) = ${k.toFixed(3)} ⇒ β = ${b.toFixed(4)}.`}; },
      r => { const l1=ri(r,200,550), l0=l1+ri(r,40,350), K=1242*(1/l1-1/l0); return {sub:"Photoelectric",diff:"Easy",q:`λ = ${l1} nm on metal with λ₀ = ${l0} nm. Max K_e = ____ eV. (3 dp)`,ans:K.toFixed(3),sol:`K = 1242(1/${l1} − 1/${l0}) = ${K.toFixed(3)} eV.`}; },
      r => { const l=rf(r,0.05,1.5,3), deg=rc(r,[30,60,90,120,150,180]), ls=l+0.02426*(1-Math.cos(rad(deg))); return {sub:"Compton",diff:"Easy",q:`X-rays λ = ${l} Å scatter at ${deg}°. Scattered λ' = ____ Å. (4 dp)`,ans:ls.toFixed(4),sol:`λ' = ${l} + 0.02426(1−cos ${deg}°) = ${ls.toFixed(4)} Å.`}; },
      r => { const A=rc(r,[16,27,40,56,64,108,125,197,208,216,235,238]), r0=rc(r,[1.2,1.25,1.3]), R=r0*Math.cbrt(A); return {sub:"Nuclear Radius",diff:"Easy",q:`R = ${r0} A^(1/3) fm for mass number A = ${A}. Radius R = ____ fm. (2 dp)`,ans:R.toFixed(2),sol:`R = ${r0} × ${Math.cbrt(A).toFixed(4)} = ${R.toFixed(2)} fm.`}; }
    ],
    electronics: [
      r => { const Vz=ri(r,5,24), Rs=rc(r,[100,150,220,330,470,680]), Rl=rc(r,[470,680,1000,1200,2200]), Vm=Vz*(1+Rs/Rl); return {sub:"Zener Regulator",diff:"Easy",q:`Zener: V_Z=${Vz}V, R_S=${Rs}Ω, R_L=${Rl}Ω. V_i,min (turn-on) = ____ V. (2 dp)`,ans:Vm.toFixed(2),sol:`V_i,min = V_Z(1+R_S/R_L) = ${Vm.toFixed(2)} V.`}; },
      r => { const Vz=ri(r,5,20), Rs=rc(r,[100,125,220,330,470]), Rl=rc(r,[470,680,1000,1200]), Izm=ri(r,20,100), Vm=Vz*(1+Rs/Rl)+Izm*1e-3*Rs; return {sub:"Zener Regulator",diff:"Easy",q:`Zener: V_Z=${Vz}V, R_S=${Rs}Ω, R_L=${Rl}Ω, I_ZM=${Izm} mA. Max safe V_i,max = ____ V. (2 dp)`,ans:Vm.toFixed(2),sol:`V_i,max = V_i,min + I_ZM R_S = ${Vm.toFixed(2)} V.`}; },
      r => { const Ad=rc(r,[1000,2000,4000,5000,10000]), V1=ri(r,80,300), V2=V1-ri(r,10,70), c=rc(r,[50,100,200,500,1000]), Vo=(Ad*(V1-V2)+(Ad/c)*0.5*(V1+V2))*1e-3; return {sub:"Op-Amp CMRR",diff:"Easy",q:`Op-Amp: A_d=${Ad}, CMRR=${c}, V₁=${V1} μV, V₂=${V2} μV. V_out = ____ mV. (2 dp)`,ans:Vo.toFixed(2),sol:`A_d(V_d + V_cm/CMRR) = ${Vo.toFixed(2)} mV.`}; },
      r => { const R1=rc(r,[100,120,220,470,1000]), Rf=R1*ri(r,2,15), Vi=rf(r,0.1,2,2), Vo=-(Rf/R1)*Vi; return {sub:"Ideal Op-Amp",diff:"Easy",q:`Inverting Op-Amp: R₁=${R1}Ω, R_f=${Rf}Ω, V_in=${Vi}V. V_out = ____ V. (2 dp)`,ans:Vo.toFixed(2),sol:`V_out = −(R_f/R₁)V_in = ${Vo.toFixed(2)} V.`}; },
      r => { const I=rf(r,1,100,1), eta=rc(r,[1,2]), rac=eta*26/I; return {sub:"Diode r_ac",diff:"Easy",q:`Forward Si diode (η=${eta}, V_T=26 mV) at I=${I} mA. Dynamic r_ac = ____ Ω. (2 dp)`,ans:rac.toFixed(2),sol:`r_ac = ηV_T/I = ${rac.toFixed(2)} Ω.`}; },
      r => { const a=ri(r,12,120), b=ri(r,5,80); return {sub:"Binary Math",diff:"Easy",q:`Decimal value of ${a.toString(2)}₂ − ${b.toString(2)}₂ = ____. (Integer)`,ans:String(a-b),sol:`${a} − ${b} = ${a-b}.`}; },
      r => { const beta=rc(r,[50,80,100,120,150,200]), vcc=rc(r,[9,10,12,15]), vbb=rc(r,[3,5,6]), rcVal=rf(r,0.5,4.7,1), rb=(vbb-0.7)/(((vcc-0.2)/rcVal)/beta); return {sub:"BJT Saturation",diff:"Medium",q:`NPN BJT (β=${beta}, V_CC=${vcc}V, R_C=${rcVal}kΩ, V_BB=${vbb}V). Max R_B for saturation = ____ kΩ. (1 dp)`,ans:rb.toFixed(1),sol:`R_B,max = βR_C(V_BB−0.7)/(V_CC−0.2) = ${rb.toFixed(1)} kΩ.`}; }
    ],
    solid_state: [
      r => { const p=rc(r,[15,16,17,18]), nd=rf(r,1,9,1), ni=rf(r,1,2.5,2), ans=(ni*ni)/nd; return {sub:"Mass-Action",diff:"Easy",q:`n-type Si: N_d=${nd}×10^${p} cm⁻³, n_i=${ni}×10¹⁰ cm⁻³. Hole density p = ____ ×10^${20-p} cm⁻³. (2 dp)`,ans:ans.toFixed(2),sol:`p = n_i²/N_d = ${ans.toFixed(2)}×10^${20-p}.`}; },
      r => { const a=rf(r,3,7,2), hkl=rc(r,[[1,0,0],[1,1,0],[1,1,1],[2,0,0],[2,2,0]]), d=a/Math.hypot(...hkl); let lam=rf(r,0.5,2.2,2); if(lam/(2*d)>=0.98) lam=+(d*0.6).toFixed(2); const th=Math.asin(lam/(2*d))*180/Math.PI; return {sub:"Bragg's Law",diff:"Easy",q:`Cubic a=${a} Å, plane (${hkl.join('')}), λ=${lam} Å. 1st-order Bragg angle θ = ____°. (2 dp)`,ans:th.toFixed(2),sol:`d=${d.toFixed(3)} Å ⇒ θ = arcsin(λ/2d) = ${th.toFixed(2)}°.`}; },
      r => { const a=rf(r,2.8,6.5,2), lam=rf(r,0.4,1.8,2), hkl=rc(r,[[1,0,0],[1,1,0],[1,1,1]]), d=a/Math.hypot(...hkl), nm=Math.floor(2*d/lam); return {sub:"XRD Max Order",diff:"Easy",q:`X-rays λ=${lam} Å on (${hkl.join('')}) of cubic a=${a} Å. Max order n_max = ____. (Integer)`,ans:String(nm),sol:`⌊2d/λ⌋ = ⌊${(2*d/lam).toFixed(2)}⌋ = ${nm}.`}; },
      r => { const a=rf(r,2.5,6,1),b=rf(r,2.5,6,1),c=rf(r,2.5,6,1), hkl=rc(r,[[1,0,1],[1,1,0],[0,1,1],[1,1,1]]), d=1/Math.sqrt((hkl[0]/a)**2+(hkl[1]/b)**2+(hkl[2]/c)**2); return {sub:"Orthorhombic d",diff:"Easy",q:`Orthorhombic a=${a}, b=${b}, c=${c} Å. Spacing d_${hkl.join('')} = ____ Å. (3 dp)`,ans:d.toFixed(3),sol:`1/d² = h²/a²+k²/b²+l²/c² ⇒ d = ${d.toFixed(3)} Å.`}; },
      r => { const f=ri(r,2,12), nR=f*f*f; return {sub:"Fermi Energy",diff:"Easy",q:`3D metals have n_A/n_B = ${nR}. Compute E_F(A)/E_F(B). (1 dp)`,ans:(f*f).toFixed(1),sol:`E_F ∝ n^(2/3) ⇒ ${nR}^(2/3) = ${f*f}.0.`}; },
      r => { const st=rc(r,[["SC",1],["BCC",2],["FCC",4]]), M=rf(r,20,200,2), rho=rf(r,1.5,19,2), a=Math.cbrt((st[1]*M)/(6.023e23*rho)*1e24); return {sub:"Crystal Density",diff:"Easy",q:`${st[0]} metal (M=${M} g/mol, ρ=${rho} g/cm³). Lattice constant a = ____ Å. (2 dp)`,ans:a.toFixed(2),sol:`a = [nM/(N_Aρ)]^(1/3) = ${a.toFixed(2)} Å.`}; },
      r => { const z1=rc(r,[24,26,27,28,29,30]), z2=rc(r,[34,38,40,42,47,50,74]), l1=rf(r,1.1,2.3,3), l2=l1*Math.pow((z1-1)/(z2-1),2); return {sub:"Moseley's Law",diff:"Easy",q:`Z₁=${z1} has K_α=${l1} Å. Predicted K_α for Z₂=${z2} = ____ Å. (3 dp)`,ans:l2.toFixed(3),sol:`λ₂ = ${l1}×(${z1-1}/${z2-1})² = ${l2.toFixed(3)} Å.`}; }
    ]
  };

  const DRILL_SVG_MAP = {
    "Polar Coordinates":"polar","Kepler Orbits":"kepler_ellipse","Rigid Body MOI":"moi_shapes",
    "Fluid Mechanics":"torricelli_jet","Gravitation":"eff_potential","Coriolis Force":"polar",
    "Optical Rotation":"malus_brewster","Michelson":"thin_film_wedge","Rayleigh Criterion":"fraunhofer",
    "Damped SHM":"damped_shm","Malus's Law":"malus_brewster","Thin Lens":"thin_lens_4f",
    "Doppler Effect":"doppler_shift","Grating Resolving Power":"fraunhofer",
    "Dielectric Energy":"gauss_sphere","EM Waves":"em_wave_triad","AC LCR":"rlc_phasor",
    "Displacement Current":"em_bc","Poynting Theorem":"em_wave_triad","Fresnel":"em_bc","RL Transient":"rl_transient",
    "Error Analysis":"error_bell","Error Quadrature":"error_bell","Divergence Thm":"vec_thms","Green's Thm":"vec_thms",
    "Entropy Mixing":"carnot","Carnot Engine":"carnot","Mean Free Path":"mb_dist","MB Speeds":"mb_dist",
    "Clausius–Clapeyron":"phase1","van der Waals":"vdw_isotherm","Partition Function":"mb_dist",
    "1D SHO":"sho_qc","1D Box":"inf_well","Step Potential":"step_above","Special Relativity":"minkowski",
    "Compton":"compton_scatter","Nuclear Radius":"binding_curve",
    "Zener Regulator":"zener","Op-Amp CMRR":"opamp","Ideal Op-Amp":"opamp","Diode r_ac":"pn_junction_e",
    "BJT Saturation":"bjt_ce",
    "Mass-Action":"ln_sigma_inv_t","Bragg's Law":"bragg","XRD Max Order":"bragg",
    "Orthorhombic d":"miller_planes","Fermi Energy":"fermi_dos_3d","Crystal Density":"crystal_cells","Moseley's Law":"compton_scatter"
  };
  const DRILL_DUAL_MAP = {
    "Polar Coordinates": ["Think of spinning outward like a spiral: the straight-out push (r̈) and the sideways fling (rθ̇²) have to balance cleanly.", "In plane polar coordinates, radial acceleration is a_r = r̈ − rθ̇²."],
    "Kepler Orbits": ["Close to the star = fast whip; far from the star = slow glide — just like a skater pulling arms in and out.", "Angular momentum conservation L = mr_p v_p = mr_a v_a gives v_p/v_a = (1+e)/(1−e)."],
    "Variable Mass": ["Your hand lifts the hanging chain's weight AND speeds up each resting link from 0 to v.", "By F = dp/dt = m_lifted g + v(dm/dt), F = ρ(gH + v²)."],
    "Fluid Mechanics": ["Halfway down the tank hits the sweet spot between fall time and water push — giving the farthest splash.", "Torricelli efflux v = √[2g(H−h₁)] and free-fall time t = √(2h₁/g) yield range D = 2√[h₁(H−h₁)]."],
    "Rigid Body MOI": ["Sliding a spin axis away from center adds Md² of extra heaviness to fight spinning.", "By the parallel-axis theorem, I = I_cm + Md² = (2/5)MR² + Md² for a solid sphere."],
    "Gravitation": ["An orbiting satellite only needs ~41% extra speed (×√2) to break free from Earth forever.", "Parabolic escape speed v_e = √2 v_c requires minimum delta-v Δv = (√2 − 1)√(GM/r)."],
    "Coriolis Force": ["Moving sideways on a spinning merry-go-round gives a phantom sideways push proportional to spin speed and your speed.", "In a frame rotating at ω, Coriolis force magnitude is |F_cor| = 2m|v × ω| = 2mωv sin θ."],
    "Optical Rotation": ["If a crystal slows left-twisting light slightly more than right-twisting light, flat light rotates as it travels.", "Circular birefringence rotates linear polarization by θ = πd|n_L − n_R|/λ."],
    "Michelson": ["Every real lamp has a tiny spread of colors that fall out of step over a short distance — beyond half that gap, stripes vanish.", "Temporal coherence length L_c = c/Δν sets vanishing mirror shift d = L_c/2 = c/(2Δν)."],
    "Rayleigh Criterion": ["Small holes blur stars into fuzzy blobs; wider holes or shorter colors let you separate closer pairs.", "First diffraction minimum of a circular aperture lies at θ_min = 1.22λ/D radians."],
    "Damped SHM": ["Critical damping is the Goldilocks drag (b² = 4mk) that stops bounce fastest without sluggish crawling.", "Setting discriminant b² − 4mk = 0 in mẍ + bẋ + kx = 0 yields m_crit = b²/(4k)."],
    "Malus's Law": ["First polarizer cuts unpolarized light in half; each tilted filter after it keeps cos²(angle).", "Unpolarized intensity becomes I₁ = I₀/2; (N−1) analyzers apply I = I₁(cos²θ)^{N−1}."],
    "Thin Lens": ["You can't put a real object and real screen closer than 4× focal length — closer runs out of bending room.", "Real-image condition D² − 4fD ≥ 0 from 1/v − 1/u = 1/f forces D_min = 4f."],
    "Doppler Effect": ["Moving toward you squeezes sound crests closer (higher pitch); moving away stretches them out (lower pitch).", "Acoustic Doppler formula for a moving source is f = f₀ c / (c ∓ v_s)."],
    "Grating Resolving Power": ["More slits and higher order slice closer colors cleanly apart.", "Chromatic resolving power of a diffraction grating is R = λ/Δλ = mN."],
    "Dielectric Energy": ["Dielectric softens electric field inside the ball, lowering stored energy inside while outside stays unchanged.", "Electrostatic energy ratio for a uniformly charged dielectric sphere is U_in/U_out = 1/(5εᵣ)."],
    "EM Waves": ["Squeezing even a tiny laser into a microscopic dot makes a huge electric field!", "Time-averaged Poynting intensity I = P/A = ½ cε₀ E₀² yields E₀ = √[2I/(cε₀)]."],
    "AC LCR": ["Coils fight fast AC and capacitors fight slow AC — subtract them, then mix with R via Pythagoras.", "Series RLC impedance magnitude is |Z| = √[R² + (ωL − 1/ωC)²]."],
    "Displacement Current": ["Conduction leaks through like wire current; displacement pushes the field back and forth like a capacitor.", "Crossover frequency where |J_c| = |J_d| satisfies σ = ωε₀εᵣ = 2πfε₀εᵣ."],
    "Poynting Theorem": ["Energy enters the wire from the surrounding air and turns into heat — grab fraction D/L of total power.", "By Poynting's theorem, inward flux across a sphere of diameter D equals I²R_seg = (D/L)(V²/R)."],
    "Fresnel": ["Bigger jump in refractive index means a stronger mirror bounce off the flat surface.", "Normal-incidence Fresnel reflectance is R = [(n₁ − n₂)/(n₁ + n₂)]²."],
    "RL Transient": ["A coil fights sudden jumps in current — it climbs smoothly toward V/R on timescale L/R.", "Solution of L di/dt + Ri = V gives i(t) = (V/R)(1 − e^{−t/τ}), τ = L/R."],
    "Error Analysis": ["Powers multiply % errors! Since l ∝ t², every 1% error in timing doubles to 2% in length.", "Worst-case relative error propagation adds weighted fractional uncertainties linearly: δl/l = δg/g + 2δt/t."],
    "Error Quadrature": ["Independent random errors don't all hit worst-case at once — add them like Pythagoras (square, add, root).", "For Z = A^p/B^q, RMS fractional uncertainty is δZ/Z = √[(p δA/A)² + (q δB/B)²]."],
    "Eigenvalues & Trace": ["Shortcut: sum of eigenvalues = diagonal sum (trace), saving you from multiplying full matrices!", "Similarity invariance yields Tr(I + A + A²) = 2 + Tr(A) + Tr(A)² − 2det(A)."],
    "Divergence Thm": ["Add up the outward 'push' inside the whole volume instead of checking every tiny patch of skin.", "Gauss's divergence theorem: ∬_S F·n̂ dS = ∭_V (∇·F) dV."],
    "Green's Thm": ["Swap a messy loop walk for a quick flat area integral of (∂Q/∂x − ∂P/∂y).", "Green's theorem in the plane: ∮_C (P dx + Q dy) = ∬_R (∂Q/∂x − ∂P/∂y) dA."],
    "2nd-Order ODE": ["Think of a damped spring: exponential shrink times a steady sine wave.", "Characteristic roots r = −γ ± iω give y(x) = (1/ω) e^{−γx} sin(ωx) for y(0)=0, y'(0)=1."],
    "Determinants": ["Flipping a matrix flips its determinant upside down: 1 ÷ det(A).", "Since det(AA⁻¹) = 1, det(A⁻¹) = 1/det(A)."],
    "Entropy Mixing": ["Hot loses some entropy, cool gains MORE entropy — mix temperature sits between them so total always rises.", "Equilibrium T_f = (C₁T₁+C₂T₂)/(C₁+C₂) yields ΔS_tot = C₁ ln(T_f/T₁) + C₂ ln(T_f/T₂) > 0."],
    "Carnot Engine": ["Best engine allowed by physics — efficiency depends ONLY on the cold and hot Kelvin temps.", "Reversible Carnot efficiency η = 1 − T_L/T_H = W/Q_H gives Q_H = (PΔt)/η."],
    "Mean Free Path": ["More room stretches distance between bumps (∝ V); fatter molecules bump way sooner (∝ 1/r²).", "Hard-sphere mean free path scales as λ = V/(√2 Nπd²) ∝ V/r²."],
    "Partition Function": ["Cold puts everyone on the bottom shelf (−ε); blazing hot splits 50–50 (0 average).", "Canonical two-level mean energy is ⟨e⟩ = −∂(ln Z₁)/∂β = −ε tanh(ε/k_BT)."],
    "MB Speeds": ["Speed grows only as √T — so to double speed you must quadruple Kelvin temperature!", "RMS molecular speed v_rms = √(3k_BT/m) ⇒ T₂/T₁ = (v₂/v₁)²."],
    "Clausius–Clapeyron": ["Higher pressure fights expansion into steam, pushing the boiling point upward.", "Clausius–Clapeyron relation dP/dT = L/(TΔv) gives ΔT ≈ (TΔv/L)ΔP."],
    "van der Waals": ["At the critical point the bumpy real-gas curve flattens right out at T_c = 8a/(27Rb).", "Inflection conditions (∂P/∂v)_T = (∂²P/∂v²)_T = 0 yield T_c = 8a/(27Rb), v_c = 3b, Z_c = 3/8."],
    "1D SHO": ["Adding a straight tilt slides the spring bowl sideways and drops its floor by −c²/(2k).", "Completing the square on ½kx² + cx shifts every eigenstate uniformly by ΔE_n = −c²/(2k)."],
    "1D Box": ["Jump down energy stairs and shoot out a photon whose wavelength is 1242 ÷ (energy drop in eV).", "Infinite-well eigenvalues E_n = n²h²/(8mL²) yield λ = hc/ΔE."],
    "Step Potential": ["Even when energy beats the step height, quantum waves still partially bounce back!", "Transmission/reflection matching gives R = [(k₁ − k₂)/(k₁ + k₂)]² with k₂/k₁ = √(1 − U₀/E)."],
    "Special Relativity": ["Fast particles carry a slowed-down clock — letting them fly far past cτ₀ before decaying.", "Time dilation gives lab distance d = γβcτ₀ ⇒ β = (d/cτ₀)/√[1 + (d/cτ₀)²]."],
    "Photoelectric": ["Photon energy (1242/λ) minus metal's exit toll (1242/λ₀) equals leftover electron speed energy.", "Einstein photoelectric equation: K_max = hc(1/λ − 1/λ₀)."],
    "Compton": ["X-ray bounces off a resting electron, loses energy, and stretches its wavelength by 0.0243 Å(1 − cos θ).", "Compton scattering relation: λ' − λ = (h/m_e c)(1 − cos θ)."],
    "Nuclear Radius": ["Nuclear matter has constant density like water — so volume ∝ A and radius ∝ cube root of A!", "Empirical nuclear radius formula: R = R₀ A^{1/3}."],
    "Zener Regulator": ["Zener snaps ON once the divider voltage reaches V_Z, and overheats if input passes V_i,max.", "Regulation limits: V_i,min = V_Z(1 + R_S/R_L) and V_i,max = V_i,min + I_ZM R_S."],
    "Op-Amp CMRR": ["Op-Amp boosts signal difference hugely while suppressing shared noise by 1/CMRR.", "Output voltage with finite CMRR is V_out = A_d(V_d + V_cm/CMRR)."],
    "Ideal Op-Amp": ["Virtual ground fixes V_− = 0, so output simply flips and scales input by −R_f/R₁.", "Closed-loop inverting voltage gain is A_v = −R_f/R₁."],
    "Diode r_ac": ["Higher DC current steepens the diode curve, shrinking its small-signal resistance (26 mV ÷ I_mA).", "Dynamic resistance from Shockley equation is r_ac = ηV_T/I_D."],
    "Binary Math": ["Convert both binary strings to normal base-10 first to subtract with zero borrow mistakes.", "Evaluate positional weights 2^k to perform radix-2 arithmetic in base 10."],
    "BJT Saturation": ["Full-ON switch mode: pin V_CE at 0.2 V, find min base current I_C/β, then pick max R_B.", "Saturation boundary requires I_B ≥ I_C,sat/β ⇒ R_B,max = βR_C(V_BB − V_BE)/(V_CC − V_CE,sat)."],
    "Mass-Action": ["Keep (electrons × holes) constant at n_i² — extra donors push minority holes way down.", "Thermal equilibrium mass-action law: n₀ p₀ = n_i² ⇒ p₀ ≈ n_i²/N_d."],
    "Bragg's Law": ["Stacked atomic floors reflect X-rays in step when extra path 2d sin θ = nλ.", "Bragg diffraction condition: sin θ = nλ/(2d_hkl)."],
    "XRD Max Order": ["Since sin θ never passes 1, the biggest order n is the whole-number part of 2d/λ.", "Constraint sin θ = nλ/(2d) ≤ 1 yields n_max = ⌊2d/λ⌋."],
    "Orthorhombic d": ["Stretched-box Pythagoras: sum (index/side)² and flip-root to get floor spacing.", "Orthogonal lattice spacing formula: 1/d² = h²/a² + k²/b² + l²/c²."],
    "Fermi Energy": ["3D quantum packing pushes top electron energy up as density to the 2/3 power.", "3D free-electron Fermi energy E_F = (ℏ²/2m)(3π²n)^{2/3} ∝ n^{2/3}."],
    "Crystal Density": ["Density is just (weight of atoms in one cube) ÷ (volume of one cube) — cube-root for side a.", "Crystal density ρ = nM/(N_A a³) ⇒ a = [nM/(N_A ρ)]^{1/3}."],
    "Moseley's Law": ["Heavier nuclei pull inner shells tighter, shrinking K_α X-ray wavelength as 1/(Z − 1)².", "Moseley's law (K_α screening σ = 1): λ₂/λ₁ = [(Z₁ − 1)/(Z₂ − 1)]²."]
  };
  let drillCache = {};
  let drillPage = 1;
  const DRILL_PAGE_SIZE = 20;
  function getModuleDrills(modId) {
    if (drillCache[modId]) return drillCache[modId];
    const tpls = DRILL_TEMPLATES[modId];
    const seed = modId.split("").reduce((acc, ch) => acc * 31 + ch.charCodeAt(0), 7);
    const rng = mulberry32(seed);
    const seen = new Set();
    const out = [];
    let att = 0;
    while (out.length < 1250 && att < 45000) {
      const item = tpls[att % tpls.length](rng);
      att++;
      if (seen.has(item.q)) continue;
      seen.add(item.q);
      out.push({ id: `D-${modId.slice(0,3).toUpperCase()}-${String(out.length+1).padStart(4,"0")}`, ...item });
    }
    drillCache[modId] = out;
    return out;
  }
  function renderDrills() {
    const modId = document.getElementById("dMod").value;
    const kw = document.getElementById("dSearch").value.trim().toLowerCase();
    const all = getModuleDrills(modId).filter(d => !kw || (d.q + " " + d.sub).toLowerCase().includes(kw));
    const totalPages = Math.max(1, Math.ceil(all.length / DRILL_PAGE_SIZE));
    if (drillPage > totalPages) drillPage = totalPages;
    const start = (drillPage - 1) * DRILL_PAGE_SIZE;
    const slice = all.slice(start, start + DRILL_PAGE_SIZE);
    document.getElementById("dCount").textContent = `${all.length.toLocaleString()} unique verified drills in ${MOD_MAP[modId].short} (Page ${drillPage}/${totalPages})`;
    document.getElementById("dList").innerHTML = slice.map(d => {
      const nRefs = DRILL_NOTE_MAP[d.sub] || [];
      const nSuffix = nRefs.length > 1 ? ` (${nRefs.length})` : "";
      return `
      <div class="q-card">
        <div class="q-meta">
          <div><span class="q-id">${d.id}</span> <span class="badge badge-drill">Verified Drill</span> <span class="badge">${fmtMath(d.sub)}</span> <span class="badge badge-easy">${d.diff}</span></div>
        </div>
        <div class="q-text">${fmtMath(d.q)}</div>
        <div class="nat-row">
          <input type="text" class="nat-input" id="dn-${d.id}" placeholder="Your answer...">
          <button type="button" class="btn btn-primary btn-sm" data-dc="${d.id}" data-da="${esc(d.ans)}">Check</button>
          <button type="button" class="btn btn-sm" data-ds="${d.id}">Show Solution</button>
          <button type="button" class="btn btn-sm" data-toggle-dnotes="${d.id}" data-dsub="${esc(d.sub)}" data-dmod="${esc(modId)}">View Notes${nSuffix}</button>
        </div>
        <div class="feedback" id="dfb-${d.id}"></div>
        <div class="notes-drawer" id="dnotes-${d.id}"></div>
        <div class="sol-box" id="dsol-${d.id}">
          <div style="font-weight:700;color:var(--ok);margin-bottom:6px;">Answer: ${fmtMath(d.ans)}</div>
          <div class="dual-grid">
            <div class="box-simple"><span class="box-lbl">Simple explanation</span>${fmtMath((DRILL_DUAL_MAP[d.sub] || [])[0] || d.sol)}</div>
            <div class="box-std"><span class="box-lbl">Standard formulation</span>${fmtMath((DRILL_DUAL_MAP[d.sub] || [])[1] ? DRILL_DUAL_MAP[d.sub][1] + " → " + d.sol : d.sol)}</div>
          </div>
          ${DRILL_SVG_MAP[d.sub] && D.svgs[DRILL_SVG_MAP[d.sub]] ? D.svgs[DRILL_SVG_MAP[d.sub]] : ""}
        </div>
      </div>`;
    }).join("");
    document.getElementById("dPageInfo").textContent = `Page ${drillPage} / ${totalPages}`;
    document.getElementById("dList").querySelectorAll("[data-dc]").forEach(btn => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.dc, ans = btn.dataset.da;
        const ok = checkNatValue(document.getElementById("dn-"+id).value, ans);
        const fb = document.getElementById("dfb-"+id);
        fb.className = "feedback " + (ok ? "ok" : "bad");
        fb.textContent = ok ? `✓ Correct! (${ans})` : `✗ Key: ${ans}`;
      });
    });
    document.getElementById("dList").querySelectorAll("[data-ds]").forEach(btn => {
      btn.addEventListener("click", () => {
        const el = document.getElementById("dsol-"+btn.dataset.ds);
        const open = el.classList.toggle("open");
        btn.textContent = open ? "Hide Solution" : "Show Solution";
      });
    });
    document.getElementById("dList").querySelectorAll("[data-toggle-dnotes]").forEach(btn => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.toggleDnotes;
        const sub = btn.dataset.dsub;
        const mod = btn.dataset.dmod;
        const box = document.getElementById("dnotes-" + id);
        if (!box) return;
        const refs = DRILL_NOTE_MAP[sub] || [];
        if (!box.dataset.rendered) {
          box.innerHTML = renderNoteDrawerHtml(refs, mod);
          wireNoteJumpButtons(box);
          box.dataset.rendered = "1";
        }
        const open = box.classList.toggle("open");
        btn.classList.toggle("btn-notes-active", open);
        const suffix = refs.length > 1 ? ` (${refs.length})` : "";
        btn.textContent = open ? "Hide Notes" : `View Notes${suffix}`;
      });
    });
  }

  // ── Timed Mock Test Engine ─────────────────────────────────────────────────
  let mockTimer = null, mockSecs = 0, mockItems = [];
  function startMock() {
    const n = parseInt(document.getElementById("mockLen").value, 10);
    const mod = document.getElementById("mockMod").value;
    let pool = mod === "all" ? [...D.questions] : D.questions.filter(q => q.module_id === mod);
    pool.sort(() => Math.random() - 0.5);
    mockItems = pool.slice(0, Math.min(n, pool.length));
    mockSecs = mockItems.length * 180;
    if (mockTimer) clearInterval(mockTimer);
    renderMock();
    tickMock();
    mockTimer = setInterval(tickMock, 1000);
  }
  function tickMock() {
    const el = document.getElementById("mockClock");
    if (!el) return;
    if (mockSecs <= 0) { clearInterval(mockTimer); el.textContent = "00:00 (Time Up!)"; return; }
    const m = Math.floor(mockSecs / 60), s = mockSecs % 60;
    el.textContent = `${String(m).padStart(2,"0")}:${String(s).padStart(2,"0")}`;
    mockSecs--;
  }
  function renderMock() {
    document.getElementById("mockArea").innerHTML = `
      <div class="timer-bar">
        <div><strong>Active JAM Sprint:</strong> ${mockItems.length} Questions (Real negative marking in MCQ only!)</div>
        <div class="timer-clock" id="mockClock">--:--</div>
        <button type="button" class="btn btn-primary btn-sm" id="mockGradeBtn">Submit &amp; Score</button>
      </div>
      <div id="mockScore"></div>` +
      mockItems.map((q, i) => `
        <div class="q-card" data-mq="${q.id}">
          <div class="q-meta"><span class="q-id">Q${i+1} · ${q.id}</span> <span class="badge badge-pyq">${esc(q.qtype)} · ${q.marks}M</span> <span class="badge">${esc(q.source)}</span></div>
          <div class="q-text">${fmtMath(q.question)}</div>
          ${q.qtype === "NAT"
            ? `<input type="text" class="nat-input" data-mnat="${q.id}" placeholder="Numeric answer">`
            : `<div class="opt-list">${q.options.map(o => `<label style="display:flex;gap:7px;align-items:flex-start;padding:6px 8px;border:1px solid var(--border);border-radius:6px;cursor:pointer;font-size:0.86rem;"><input type="${q.qtype==='MSQ'?'checkbox':'radio'}" name="m-${q.id}" value="${o.charAt(1)}"> ${fmtMath(o)}</label>`).join("")}</div>`}
        </div>`).join("");
    document.getElementById("mockGradeBtn").addEventListener("click", gradeMock);
  }
  function gradeMock() {
    if (mockTimer) clearInterval(mockTimer);
    let score = 0, maxScore = 0, right = 0, wrong = 0, skip = 0;
    const rows = mockItems.map((q, i) => {
      maxScore += q.marks;
      let ok = false, attempted = false, picked = "";
      if (q.qtype === "NAT") {
        picked = (document.querySelector(`[data-mnat="${q.id}"]`).value || "").trim();
        attempted = picked.length > 0;
        if (attempted) ok = checkNatValue(picked, q.answer);
      } else {
        const vals = Array.from(document.querySelectorAll(`input[name="m-${q.id}"]:checked`)).map(x => x.value).sort();
        attempted = vals.length > 0;
        picked = vals.join(",");
        const target = q.answer.split(",").map(x => x.trim()).sort().join(",");
        if (attempted) ok = picked === target;
      }
      let delta = 0;
      if (!attempted) skip++;
      else if (ok) { right++; delta = q.marks; }
      else { wrong++; if (q.qtype === "MCQ") delta = -(q.marks / 3); addToBlackbook(q, "Mock Error"); }
      score += delta;
      return `<tr><td>Q${i+1} (${q.id})</td><td>${q.qtype}</td><td>${esc(picked || "—")}</td><td>${esc(q.answer)}</td><td style="font-weight:700;color:${delta>0?'#059669':delta<0?'#dc2626':'#64748b'}">${delta>0?'+'+delta.toFixed(2):delta.toFixed(2)}</td></tr>`;
    }).join("");
    document.getElementById("mockScore").innerHTML = `
      <div class="card" style="border-color:var(--accent);background:#eff6ff;">
        <h3>Mock Scorecard: ${score.toFixed(2)} / ${maxScore} marks (${((score/maxScore)*100).toFixed(1)}%)</h3>
        <p style="margin:4px 0 8px;font-size:0.86rem;">✓ Correct: <strong>${right}</strong> &nbsp;|&nbsp; ✗ Wrong: <strong>${wrong}</strong> (auto-logged to Blackbook) &nbsp;|&nbsp; ○ Skipped: <strong>${skip}</strong></p>
        <div class="table-wrap"><table><thead><tr><th>Q</th><th>Type</th><th>Yours</th><th>Key</th><th>Marks</th></tr></thead><tbody>${rows}</tbody></table></div>
      </div>`;
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  // ── AIR Rank Score Estimator ───────────────────────────────────────────────
  function bandFor(score, cutoffs) {
    if (score >= cutoffs[0]) return "AIR 1–15 (IISc / IITB)";
    if (score >= cutoffs[1]) return "AIR 16–50 (Top 3 IITs)";
    if (score >= cutoffs[2]) return "AIR 51–150 (Old IITs)";
    if (score >= cutoffs[3]) return "AIR 151–400 (IITs)";
    if (score >= cutoffs[4]) return "AIR 401–1000 (NIT / New IIT)";
    return "Below NIT / Borderline";
  }
  function updateEstimator() {
    const get = id => { const el = document.getElementById(id); return el ? Number(el.value) : 0; };
    const m1a=get("e_m1a"), m1p=get("e_m1p"), m2a=get("e_m2a"), m2p=get("e_m2p");
    const msa=get("e_msa"), msp=get("e_msp"), n1a=get("e_n1a"), n1p=get("e_n1p"), n2a=get("e_n2a"), n2p=get("e_n2p");
    const set = (id, v) => { const el = document.getElementById(id); if (el) el.textContent = v; };
    set("v_m1a", m1a); set("v_m1p", m1p+"%"); set("v_m2a", m2a); set("v_m2p", m2p+"%");
    set("v_msa", msa); set("v_msp", msp+"%"); set("v_n1a", n1a); set("v_n1p", n1p+"%"); set("v_n2a", n2a); set("v_n2p", n2p+"%");
    const scoreOf = (n, acc, m, neg) => {
      const ok = n * (acc/100);
      return ok * m - (n - ok) * neg;
    };
    const net = scoreOf(m1a,m1p,1,1/3) + scoreOf(m2a,m2p,2,2/3) + scoreOf(msa,msp,2,0) + scoreOf(n1a,n1p,1,0) + scoreOf(n2a,n2p,2,0);
    const totalAtt = m1a + m2a + msa + n1a + n2a;
    const negLoss = (m1a*(1-m1p/100)*(1/3)) + (m2a*(1-m2p/100)*(2/3));
    const el = document.getElementById("estResult");
    if (!el) return;
    el.innerHTML = `
      <div><div style="font-size:0.74rem;text-transform:uppercase;color:var(--ink-muted)">Projected Net Score</div><div class="est-big">${net.toFixed(1)} / 100</div><div style="font-size:0.76rem;color:var(--ink-muted)">${totalAtt}/60 attempted · −${negLoss.toFixed(1)} neg penalty</div></div>
      <div><div style="font-size:0.74rem;text-transform:uppercase;color:var(--ink-muted)">If Easy Paper (like 2022)</div><div style="font-weight:700;font-size:1.05rem;margin-top:4px;color:var(--accent)">${bandFor(net,[74,64,56,46,36])}</div></div>
      <div><div style="font-size:0.74rem;text-transform:uppercase;color:var(--ink-muted)">If Moderate Paper (like 2024)</div><div style="font-weight:700;font-size:1.05rem;margin-top:4px;color:var(--ok)">${bandFor(net,[66,57,49,39,30])}</div></div>
      <div><div style="font-size:0.74rem;text-transform:uppercase;color:var(--ink-muted)">If Hard Paper (like 2025/26)</div><div style="font-weight:700;font-size:1.05rem;margin-top:4px;color:var(--warn)">${bandFor(net,[56,47,39,30,22])}</div></div>`;
  }

  // ── Mistake Blackbook ──────────────────────────────────────────────────────
  const BB_TAGS = ["Formula Recall", "Algebra / Unit Error", "Sign / Unit Error", "Conceptual Gap", "Misread / Trap", "Mock Error"];
  function renderBlackbook() {
    const el = document.getElementById("bbList");
    const cnt = document.getElementById("bbCount");
    const filterEl = document.getElementById("bbTagFilter");
    if (!el) return;
    const tagFilter = filterEl ? filterEl.value : "all";
    const entries = Object.entries(state.blackbook).filter(([, v]) => tagFilter === "all" || v.tag === tagFilter);
    if (cnt) cnt.textContent = `${entries.length} mistake${entries.length === 1 ? "" : "s"} logged (stored locally in your browser)`;
    if (!entries.length) {
      el.innerHTML = `<div class="card">Your Mistake Blackbook is clean for this filter! Any wrong attempt in QBank or Mock Test is auto-logged here so you never repeat the same mistake twice.</div>`;
      return;
    }
    el.innerHTML = entries.map(([qid, info]) => {
      const q = D.questions.find(x => x.id === qid) || {};
      const m = MOD_MAP[info.module_id] || { short: info.module_id || "" };
      return `<div class="q-card">
        <div class="q-meta">
          <div><span class="q-id">${esc(qid)}</span> <span class="badge badge-t1">${esc(info.tag)}</span> <span class="badge">${esc(m.short)}</span> <span class="badge">${esc(info.ts || "")}</span></div>
          <button type="button" class="btn btn-sm btn-danger" data-bb-del="${esc(qid)}">Remove</button>
        </div>
        <div style="font-size:0.84rem;font-weight:600;margin-bottom:4px;">${fmtMath(info.subtopic || q.subtopic || "")} — ${esc(info.source || q.source || "")}</div>
        <div style="font-size:0.88rem;margin-bottom:6px;color:var(--ink-2);font-family:Georgia,serif;">${fmtMath(q.question || "")}</div>
        <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;font-size:0.8rem;">
          <label>Root Cause: <select data-bb-tag="${esc(qid)}">${BB_TAGS.map(t => `<option ${t===info.tag?'selected':''}>${esc(t)}</option>`).join("")}</select></label>
          <span style="color:var(--ok);font-weight:600;">Key: ${fmtMath(q.answer || "")}</span>
        </div>
        <textarea class="bb-note" rows="2" placeholder="Write your personal takeaway / rule so you never fall for this trap again..." data-bb-note="${esc(qid)}">${esc(info.note || "")}</textarea>
      </div>`;
    }).join("");
    el.querySelectorAll("[data-bb-del]").forEach(btn => btn.addEventListener("click", () => {
      delete state.blackbook[btn.dataset.bbDel]; saveState(); renderBlackbook();
    }));
    el.querySelectorAll("[data-bb-tag]").forEach(sel => sel.addEventListener("change", () => {
      if (state.blackbook[sel.dataset.bbTag]) { state.blackbook[sel.dataset.bbTag].tag = sel.value; saveState(); renderBlackbook(); }
    }));
    el.querySelectorAll("[data-bb-note]").forEach(ta => ta.addEventListener("input", () => {
      if (state.blackbook[ta.dataset.bbNote]) { state.blackbook[ta.dataset.bbNote].note = ta.value; saveState(); }
    }));
  }

  // ── Formula Vault ──────────────────────────────────────────────────────────
  function renderVault() {
    const el = document.getElementById("vaultGrid");
    el.innerHTML = D.notes.map(n => {
      const m = MOD_MAP[n.module_id];
      return `<div class="card">
        <h3>#${m.num} ${esc(m.title)} <span class="badge badge-pyq">${m.share_pct}%</span></h3>
        <ul class="formula-list">${n.formula_card.map(f => `<li>${fmtMath(f)}</li>`).join("")}</ul>
      </div>`;
    }).join("");
  }

  // Wire up controls
  populateModSelect("fMod", true);
  populateModSelect("dMod", false);
  populateModSelect("mockMod", true);
  ["fMod","fDiff","fType","fSrc","fStatus"].forEach(id => document.getElementById(id).addEventListener("change", renderQBank));
  document.getElementById("fSearch").addEventListener("input", renderQBank);
  const nmSel = document.getElementById("notesMode");
  if (nmSel) nmSel.addEventListener("change", () => { window.__notesMode = nmSel.value; renderNotesContent(); });
  document.querySelectorAll("[data-notes-mode]").forEach(btn => {
    btn.addEventListener("click", () => {
      window.__notesMode = btn.dataset.notesMode;
      document.querySelectorAll("[data-notes-mode]").forEach(b => b.classList.toggle("active", b === btn));
      renderNotesContent();
    });
  });
  document.getElementById("dMod").addEventListener("change", () => { drillPage = 1; renderDrills(); });
  document.getElementById("dSearch").addEventListener("input", () => { drillPage = 1; renderDrills(); });
  document.getElementById("dPrev").addEventListener("click", () => { if (drillPage > 1) { drillPage--; renderDrills(); window.scrollTo({top:0,behavior:'smooth'}); } });
  document.getElementById("dNext").addEventListener("click", () => { drillPage++; renderDrills(); window.scrollTo({top:0,behavior:'smooth'}); });
  document.getElementById("startMockBtn").addEventListener("click", startMock);
  ["e_m1a","e_m1p","e_m2a","e_m2p","e_msa","e_msp","e_n1a","e_n1p","e_n2a","e_n2p"].forEach(id => {
    const el = document.getElementById(id); if (el) el.addEventListener("input", updateEstimator);
  });
  const bbf = document.getElementById("bbTagFilter"); if (bbf) bbf.addEventListener("change", renderBlackbook);
  const bbe = document.getElementById("bbExportBtn");
  if (bbe) bbe.addEventListener("click", () => {
    const blob = new Blob([JSON.stringify(state.blackbook, null, 2)], { type: "application/json" });
    const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = "jam2027_mistake_blackbook.json"; a.click();
  });
  const bbc = document.getElementById("bbClearBtn");
  if (bbc) bbc.addEventListener("click", () => {
    if (confirm("Clear all logged mistakes from your Blackbook?")) { state.blackbook = {}; saveState(); renderBlackbook(); }
  });

  updateCountdown();
  updateProgressChip();
  renderOverview();
  renderQBank();
  renderNotesSidebar();
  renderNotesContent();
  renderDrills();
  renderVault();
  updateEstimator();
  renderBlackbook();

  // ── Multi-User 16-Digit Account, PFP & Cloud Progress Sync ────────────────
  const AUTH_HINT_KEY = "jam2027_auth_hint_v1";
  const authModal = document.getElementById("authModal");
  const syncChip = document.getElementById("syncChip");

  let authUser = null;
  let apiAvailable = location.protocol === "http:" || location.protocol === "https:";
  let authTab = "login";          // "login" | "signup"
  let pendingNewId = null;        // { raw, formatted, saved: false }
  let pendingSignupAvatar = null; // resized data_url before signup
  let pendingGuestMerge = null;   // guest progress captured prior to login
  let authMsg = null;             // { type: "err"|"ok"|"info", text }
  let syncTimer = null;
  let syncBusy = false;
  let suppressSync = false;

  function saveAuthHint(u) {
    try {
      if (u) {
        localStorage.setItem(AUTH_HINT_KEY, JSON.stringify({
          display_name: u.display_name || "",
          avatar_url: u.avatar_url || null,
          id_last4: u.id_last4 || ""
        }));
      } else {
        localStorage.removeItem(AUTH_HINT_KEY);
      }
    } catch (e) {}
  }

  function loadAuthHint() {
    try {
      const raw = localStorage.getItem(AUTH_HINT_KEY);
      if (!raw) return null;
      const p = JSON.parse(raw);
      return p && typeof p === "object" ? p : null;
    } catch (e) { return null; }
  }

  function initialsOf(name, last4) {
    const clean = String(name || "").trim();
    if (!clean) return last4 ? "#" : "U";
    const parts = clean.split(/\s+/).filter(Boolean);
    if (parts.length >= 2) return (parts[0][0] + parts[1][0]).toUpperCase();
    return clean.slice(0, 2).toUpperCase();
  }

  function formatIdInput(val) {
    const d = String(val || "").replace(/\D+/g, "").slice(0, 16);
    return d.replace(/(\d{4})(?=\d)/g, "$1 ").trim();
  }

  function setSyncStatus(mode, label) {
    if (!syncChip) return;
    if (!authUser) { syncChip.hidden = true; return; }
    syncChip.hidden = false;
    syncChip.className = "sync-chip" + (mode === "saving" ? " saving" : mode === "err" ? " err" : "");
    syncChip.textContent = label;
  }

  function updateAuthTriggers(userOverride) {
    if (userOverride === undefined) saveAuthHint(authUser);
    const u = userOverride !== undefined ? userOverride : authUser;
    document.querySelectorAll("[data-auth-trigger]").forEach(btn => {
      if (u) {
        btn.classList.add("is-user");
        const label = u.display_name || ("ID •••• " + u.id_last4);
        btn.setAttribute("title", label);
        btn.setAttribute("aria-label", "Account: " + label);
        const inner = u.avatar_url
          ? `<img src="${esc(u.avatar_url)}" alt="${esc(label)}">`
          : esc(initialsOf(u.display_name, u.id_last4));
        btn.innerHTML = `<span class="avatar-inner">${inner}</span>`;
      } else {
        btn.classList.remove("is-user");
        btn.setAttribute("title", "Sign in");
        btn.setAttribute("aria-label", "Sign in");
        btn.textContent = "Sign in";
      }
    });
    if (!authUser) setSyncStatus("", "");
  }

  async function apiFetch(path, opts) {
    const o = Object.assign({ credentials: "same-origin" }, opts || {});
    const headers = Object.assign({}, o.headers || {});
    const method = (o.method || "GET").toUpperCase();
    if (method !== "GET" && method !== "HEAD") {
      headers["X-Requested-With"] = "jam2027";
    }
    if (o.json !== undefined) {
      headers["Content-Type"] = "application/json";
      o.body = JSON.stringify(o.json);
      delete o.json;
    }
    o.headers = headers;
    const res = await fetch(path, o);
    let data = {};
    const ct = res.headers.get("Content-Type") || "";
    if (ct.includes("application/json")) {
      try { data = await res.json(); } catch (e) {}
    }
    return { ok: res.ok, status: res.status, data };
  }

  function applyCloudProgress(prog) {
    if (!prog || typeof prog !== "object") return;
    suppressSync = true;
    state = {
      solved: prog.solved && typeof prog.solved === "object" ? prog.solved : {},
      bookmarked: prog.bookmarked && typeof prog.bookmarked === "object" ? prog.bookmarked : {},
      blackbook: prog.blackbook && typeof prog.blackbook === "object" ? prog.blackbook : {},
    };
    try { localStorage.setItem(LS_KEY, JSON.stringify(state)); } catch (e) {}
    if (prog.theme === "light" || prog.theme === "dark") {
      applyTheme(prog.theme);
    }
    updateProgressChip();
    renderMasteryBars();
    renderQBank();
    renderBlackbook();
    suppressSync = false;
  }

  function countItems(p) {
    if (!p) return 0;
    return Object.keys(p.solved || {}).length + Object.keys(p.bookmarked || {}).length + Object.keys(p.blackbook || {}).length;
  }

  async function pushProgressNow() {
    if (!authUser || !apiAvailable || suppressSync) return;
    syncBusy = true;
    setSyncStatus("saving", "Saving...");
    try {
      const payload = {
        solved: state.solved || {},
        bookmarked: state.bookmarked || {},
        blackbook: state.blackbook || {},
        theme: document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light",
      };
      const r = await apiFetch("/api/progress", { method: "PUT", json: payload });
      if (r.status === 401) {
        authUser = null;
        updateAuthTriggers();
        return;
      }
      if (!r.ok) throw new Error("Sync failed");
      setSyncStatus("ok", "Synced");
    } catch (e) {
      setSyncStatus("err", "Offline");
    } finally {
      syncBusy = false;
    }
  }

  scheduleCloudSync = function() {
    if (!authUser || !apiAvailable || suppressSync) return;
    if (syncTimer) clearTimeout(syncTimer);
    setSyncStatus("saving", "Saving...");
    syncTimer = setTimeout(() => { syncTimer = null; pushProgressNow(); }, 450);
  };

  function resizeImageToDataUrl(file) {
    return new Promise((resolve, reject) => {
      if (!file || !/^image\/(png|jpeg|jpg|webp)$/i.test(file.type)) {
        return reject(new Error("Please choose a PNG, JPEG, or WebP image."));
      }
      if (file.size > 10 * 1024 * 1024) {
        return reject(new Error("Image file is too large (max 10 MB before resize)."));
      }
      const reader = new FileReader();
      reader.onerror = () => reject(new Error("Could not read image file."));
      reader.onload = () => {
        const img = new Image();
        img.onerror = () => reject(new Error("Could not decode image."));
        img.onload = () => {
          const size = 256;
          const canvas = document.createElement("canvas");
          canvas.width = size;
          canvas.height = size;
          const ctx = canvas.getContext("2d");
          const s = Math.min(img.width, img.height);
          const sx = (img.width - s) / 2;
          const sy = (img.height - s) / 2;
          ctx.fillStyle = "#ffffff";
          ctx.fillRect(0, 0, size, size);
          ctx.drawImage(img, sx, sy, s, s, 0, 0, size, size);
          resolve(canvas.toDataURL("image/jpeg", 0.86));
        };
        img.src = reader.result;
      };
      reader.readAsDataURL(file);
    });
  }

  function exportFullBackup() {
    const payload = {
      app: "jam2027-physics",
      version: 1,
      exported_at: new Date().toISOString(),
      theme: document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light",
      solved: state.solved || {},
      bookmarked: state.bookmarked || {},
      blackbook: state.blackbook || {},
    };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "jam2027_full_backup.json";
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  }

  function importFullBackup(file) {
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const parsed = JSON.parse(String(reader.result || "{}"));
        if (!parsed || typeof parsed !== "object") throw new Error("Invalid backup file.");
        const mergedSolved = Object.assign({}, state.solved, parsed.solved && typeof parsed.solved === "object" ? parsed.solved : {});
        const mergedBook = Object.assign({}, state.bookmarked, parsed.bookmarked && typeof parsed.bookmarked === "object" ? parsed.bookmarked : {});
        const mergedBB = Object.assign({}, state.blackbook, parsed.blackbook && typeof parsed.blackbook === "object" ? parsed.blackbook : {});
        state = { solved: mergedSolved, bookmarked: mergedBook, blackbook: mergedBB };
        if (parsed.theme === "light" || parsed.theme === "dark") applyTheme(parsed.theme);
        saveState();
        renderQBank();
        renderBlackbook();
        authMsg = { type: "ok", text: "Backup imported and merged." };
        renderAuthModal();
      } catch (e) {
        authMsg = { type: "err", text: "Invalid JSON backup file." };
        renderAuthModal();
      }
    };
    reader.readAsText(file);
  }

  function openAuthModal() {
    if (!authModal) return;
    authMsg = null;
    authModal.hidden = false;
    renderAuthModal();
  }

  function closeAuthModal(force) {
    if (!authModal) return;
    if (!force && pendingNewId && !pendingNewId.saved) {
      authMsg = { type: "err", text: "Save your 16-digit ID and check the confirmation box first." };
      renderAuthModal();
      return;
    }
    pendingNewId = null;
    pendingSignupAvatar = null;
    authMsg = null;
    authModal.hidden = true;
  }
  window.__closeAuthModal = () => closeAuthModal(false);

  function renderAuthModal() {
    if (!authModal || authModal.hidden) return;
    const msgHtml = authMsg ? `<div class="auth-msg ${esc(authMsg.type)}">${esc(authMsg.text)}</div>` : "";
    let bodyHtml = "";
    let titleText = "Account";

    if (pendingNewId) {
      titleText = "Save Your Login ID";
      bodyHtml = `
        ${msgHtml}
        <p class="auth-hint" style="margin-top:0;">This random 16-digit number is your only login credential. There is no password or email recovery, so copy it somewhere safe.</p>
        <div class="id-reveal">
          <div class="id-reveal-code" id="newIdCode">${esc(pendingNewId.formatted)}</div>
          <button type="button" class="btn btn-sm" id="copyNewIdBtn">Copy 16-digit ID</button>
        </div>
        <label class="auth-check">
          <input type="checkbox" id="confirmIdSaved" ${pendingNewId.saved ? "checked" : ""}>
          <span>I have saved my 16-digit ID and understand it cannot be recovered if lost.</span>
        </label>
        <button type="button" class="btn btn-primary auth-btn-full" id="finishSignupBtn" ${pendingNewId.saved ? "" : "disabled"}>Continue to Portal</button>
      `;
    } else if (authUser) {
      titleText = "Profile & Sync";
      const avInner = authUser.avatar_url
        ? `<img src="${esc(authUser.avatar_url)}" alt="Profile photo">`
        : esc(initialsOf(authUser.display_name, authUser.id_last4));
      const mergeCount = pendingGuestMerge ? countItems(pendingGuestMerge) : 0;
      const mergeHtml = mergeCount > 0 ? `
        <div class="auth-msg info" style="display:flex;align-items:center;justify-content:space-between;gap:8px;">
          <span>${mergeCount} local item(s) found on this device.</span>
          <button type="button" class="btn btn-sm btn-primary" id="mergeGuestBtn">Merge</button>
        </div>` : "";
      bodyHtml = `
        ${msgHtml}
        ${mergeHtml}
        <div class="auth-pfp-row">
          <div class="auth-pfp-preview"><span class="avatar-inner">${avInner}</span></div>
          <div class="auth-pfp-actions">
            <label class="btn btn-sm" style="cursor:pointer;">
              Upload photo
              <input type="file" id="profileAvatarFile" accept="image/png,image/jpeg,image/webp" hidden>
            </label>
            ${authUser.avatar_url ? '<button type="button" class="btn btn-sm" id="removeAvatarBtn">Remove</button>' : ""}
            <span class="auth-hint" style="width:100%;margin-top:2px;">PNG, JPEG, or WebP · cropped square</span>
          </div>
        </div>
        <form id="profileNameForm">
          <div class="auth-field">
            <label class="auth-label" for="profileNameInput">Display name</label>
            <div style="display:flex;gap:8px;">
              <input class="auth-input" id="profileNameInput" type="text" maxlength="40" placeholder="Your name" value="${esc(authUser.display_name || "")}">
              <button type="submit" class="btn btn-primary" style="flex-shrink:0;">Save</button>
            </div>
          </div>
        </form>
        <div class="auth-row-between" style="margin-top:8px;">
          <span>Login ID</span>
          <span class="auth-meta-id">•••• •••• •••• ${esc(authUser.id_last4)}</span>
        </div>
        <div class="auth-row-between" style="margin-top:6px;">
          <span>Mastered Qs</span>
          <strong style="color:var(--ink);">${Object.keys(state.solved).length}/${D.questions.length}</strong>
        </div>
        <hr class="auth-divider">
        <div class="auth-backup-row">
          <button type="button" class="btn btn-sm" id="fullExportBtn" style="justify-content:center;">Export backup</button>
          <label class="btn btn-sm" style="justify-content:center;cursor:pointer;">
            Import backup
            <input type="file" id="fullImportFile" accept="application/json" hidden>
          </label>
        </div>
        <hr class="auth-divider">
        <button type="button" class="btn btn-danger auth-btn-full" id="logoutBtn">Sign out</button>
      `;
    } else if (!apiAvailable) {
      titleText = "Account Sync";
      bodyHtml = `
        <div class="auth-msg info">Account sign-in requires the live VPS backend (<code>/api/auth/*</code>). In offline / static mode, progress saves locally in this browser.</div>
        <div class="auth-backup-row" style="margin-top:12px;">
          <button type="button" class="btn btn-sm" id="fullExportBtn" style="justify-content:center;">Export backup</button>
          <label class="btn btn-sm" style="justify-content:center;cursor:pointer;">
            Import backup
            <input type="file" id="fullImportFile" accept="application/json" hidden>
          </label>
        </div>
      `;
    } else {
      titleText = authTab === "signup" ? "Create Account" : "Sign In";
      const tabsHtml = `
        <div class="auth-tabs">
          <button type="button" class="auth-tab ${authTab === "login" ? "active" : ""}" data-auth-tab="login">Sign in</button>
          <button type="button" class="auth-tab ${authTab === "signup" ? "active" : ""}" data-auth-tab="signup">Create account</button>
        </div>`;
      if (authTab === "login") {
        bodyHtml = `
          ${tabsHtml}
          ${msgHtml}
          <form id="loginForm">
            <div class="auth-field">
              <label class="auth-label" for="loginIdInput">16-digit account ID</label>
              <input class="auth-input id-input" id="loginIdInput" type="text" inputmode="numeric" autocomplete="username" placeholder="1234 5678 9012 3456" maxlength="19" required>
            </div>
            <button type="submit" class="btn btn-primary auth-btn-full">Sign in</button>
          </form>
          <p class="auth-hint">Don't have an ID yet? Switch to <strong>Create account</strong> to generate one instantly.</p>
          <hr class="auth-divider">
          <div class="auth-backup-row">
            <button type="button" class="btn btn-sm" id="fullExportBtn" style="justify-content:center;">Export local</button>
            <label class="btn btn-sm" style="justify-content:center;cursor:pointer;">
              Import backup
              <input type="file" id="fullImportFile" accept="application/json" hidden>
            </label>
          </div>
        `;
      } else {
        const avPrev = pendingSignupAvatar
          ? `<img src="${esc(pendingSignupAvatar)}" alt="Preview">`
          : "U";
        bodyHtml = `
          ${tabsHtml}
          ${msgHtml}
          <form id="signupForm">
            <div class="auth-pfp-row">
              <div class="auth-pfp-preview" id="signupPfpPreview"><span class="avatar-inner">${avPrev}</span></div>
              <div class="auth-pfp-actions">
                <label class="btn btn-sm" style="cursor:pointer;">
                  Add photo
                  <input type="file" id="signupAvatarFile" accept="image/png,image/jpeg,image/webp" hidden>
                </label>
                ${pendingSignupAvatar ? '<button type="button" class="btn btn-sm" id="clearSignupAvatarBtn">Clear</button>' : ""}
                <span class="auth-hint" style="width:100%;margin-top:2px;">Optional · shown top right</span>
              </div>
            </div>
            <div class="auth-field">
              <label class="auth-label" for="signupNameInput">Display name (optional)</label>
              <input class="auth-input" id="signupNameInput" type="text" maxlength="40" placeholder="e.g. Aarav Sharma">
            </div>
            <button type="submit" class="btn btn-primary auth-btn-full">Generate 16-digit ID &amp; Create</button>
          </form>
          <p class="auth-hint">No email or password needed. Any progress currently saved in this browser will copy into your new account automatically.</p>
        `;
      }
    }

    authModal.innerHTML = `
      <div class="auth-modal">
        <div class="auth-head">
          <h2 id="authModalTitle">${esc(titleText)}</h2>
          <button type="button" class="auth-close" id="authCloseBtn" aria-label="Close">×</button>
        </div>
        ${bodyHtml}
      </div>
    `;
    wireAuthModalEvents();
  }

  function wireAuthModalEvents() {
    const closeBtn = document.getElementById("authCloseBtn");
    if (closeBtn) closeBtn.addEventListener("click", () => closeAuthModal(false));

    authModal.querySelectorAll("[data-auth-tab]").forEach(btn => {
      btn.addEventListener("click", () => {
        authTab = btn.dataset.authTab;
        authMsg = null;
        renderAuthModal();
      });
    });

    const fullExp = document.getElementById("fullExportBtn");
    if (fullExp) fullExp.addEventListener("click", exportFullBackup);
    const fullImp = document.getElementById("fullImportFile");
    if (fullImp) fullImp.addEventListener("change", () => importFullBackup(fullImp.files[0]));

    const loginInput = document.getElementById("loginIdInput");
    if (loginInput) {
      loginInput.addEventListener("input", () => { loginInput.value = formatIdInput(loginInput.value); });
    }

    const loginForm = document.getElementById("loginForm");
    if (loginForm) {
      loginForm.addEventListener("submit", async e => {
        e.preventDefault();
        const raw = loginInput.value.replace(/\D+/g, "");
        if (raw.length !== 16) {
          authMsg = { type: "err", text: "Please enter all 16 digits." };
          renderAuthModal();
          return;
        }
        const guestSnapshot = countItems(state) > 0 ? JSON.parse(JSON.stringify(state)) : null;
        const btn = loginForm.querySelector("button[type=submit]");
        if (btn) { btn.disabled = true; btn.textContent = "Signing in..."; }
        try {
          const r = await apiFetch("/api/auth/login", { method: "POST", json: { account_id: raw } });
          if (!r.ok) {
            authMsg = { type: "err", text: r.data.error || "Sign in failed." };
            renderAuthModal();
            return;
          }
          authUser = r.data.user;
          pendingGuestMerge = guestSnapshot;
          applyCloudProgress(r.data.progress);
          updateAuthTriggers();
          setSyncStatus("ok", "Synced");
          authMsg = null;
          renderAuthModal();
        } catch (err) {
          authMsg = { type: "err", text: "Could not reach server." };
          renderAuthModal();
        }
      });
    }

    const signupAvFile = document.getElementById("signupAvatarFile");
    if (signupAvFile) {
      signupAvFile.addEventListener("change", async () => {
        try {
          pendingSignupAvatar = await resizeImageToDataUrl(signupAvFile.files[0]);
          authMsg = null;
        } catch (err) {
          authMsg = { type: "err", text: err.message || "Invalid image." };
        }
        renderAuthModal();
      });
    }
    const clearSignupAv = document.getElementById("clearSignupAvatarBtn");
    if (clearSignupAv) {
      clearSignupAv.addEventListener("click", () => { pendingSignupAvatar = null; renderAuthModal(); });
    }

    const signupForm = document.getElementById("signupForm");
    if (signupForm) {
      signupForm.addEventListener("submit", async e => {
        e.preventDefault();
        const name = (document.getElementById("signupNameInput").value || "").trim();
        const btn = signupForm.querySelector("button[type=submit]");
        if (btn) { btn.disabled = true; btn.textContent = "Creating..."; }
        try {
          const r = await apiFetch("/api/auth/signup", {
            method: "POST",
            json: {
              display_name: name,
              avatar_data_url: pendingSignupAvatar || undefined,
              solved: state.solved || {},
              bookmarked: state.bookmarked || {},
              blackbook: state.blackbook || {},
              theme: document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light",
            }
          });
          if (!r.ok) {
            authMsg = { type: "err", text: r.data.error || "Could not create account." };
            renderAuthModal();
            return;
          }
          authUser = r.data.user;
          pendingSignupAvatar = null;
          pendingNewId = { raw: r.data.account_id, formatted: r.data.account_id_formatted, saved: false };
          updateAuthTriggers();
          setSyncStatus("ok", "Synced");
          authMsg = null;
          renderAuthModal();
        } catch (err) {
          authMsg = { type: "err", text: "Could not reach server." };
          renderAuthModal();
        }
      });
    }

    const copyBtn = document.getElementById("copyNewIdBtn");
    if (copyBtn && pendingNewId) {
      copyBtn.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(pendingNewId.formatted);
        } catch (e) {
          const ta = document.createElement("textarea");
          ta.value = pendingNewId.formatted;
          document.body.appendChild(ta);
          ta.select();
          try { document.execCommand("copy"); } catch (e2) {}
          document.body.removeChild(ta);
        }
        copyBtn.textContent = "Copied!";
        setTimeout(() => { if (copyBtn) copyBtn.textContent = "Copy 16-digit ID"; }, 1800);
      });
    }
    const confirmChk = document.getElementById("confirmIdSaved");
    const finishBtn = document.getElementById("finishSignupBtn");
    if (confirmChk && finishBtn && pendingNewId) {
      confirmChk.addEventListener("change", () => {
        pendingNewId.saved = confirmChk.checked;
        finishBtn.disabled = !pendingNewId.saved;
      });
      finishBtn.addEventListener("click", () => closeAuthModal(true));
    }

    const profileAvFile = document.getElementById("profileAvatarFile");
    if (profileAvFile) {
      profileAvFile.addEventListener("change", async () => {
        try {
          const dataUrl = await resizeImageToDataUrl(profileAvFile.files[0]);
          const r = await apiFetch("/api/profile/avatar", { method: "POST", json: { data_url: dataUrl } });
          if (!r.ok) {
            authMsg = { type: "err", text: r.data.error || "Upload failed." };
          } else {
            authUser = r.data.user;
            updateAuthTriggers();
            authMsg = { type: "ok", text: "Profile photo updated." };
          }
        } catch (err) {
          authMsg = { type: "err", text: err.message || "Upload failed." };
        }
        renderAuthModal();
      });
    }
    const removeAvBtn = document.getElementById("removeAvatarBtn");
    if (removeAvBtn) {
      removeAvBtn.addEventListener("click", async () => {
        const r = await apiFetch("/api/profile/avatar", { method: "DELETE" });
        if (r.ok) {
          authUser = r.data.user;
          updateAuthTriggers();
          authMsg = { type: "ok", text: "Profile photo removed." };
        } else {
          authMsg = { type: "err", text: r.data.error || "Could not remove photo." };
        }
        renderAuthModal();
      });
    }

    const profileNameForm = document.getElementById("profileNameForm");
    if (profileNameForm) {
      profileNameForm.addEventListener("submit", async e => {
        e.preventDefault();
        const name = (document.getElementById("profileNameInput").value || "").trim();
        const r = await apiFetch("/api/profile", { method: "PATCH", json: { display_name: name } });
        if (r.ok) {
          authUser = r.data.user;
          updateAuthTriggers();
          authMsg = { type: "ok", text: "Display name saved." };
        } else {
          authMsg = { type: "err", text: r.data.error || "Could not save name." };
        }
        renderAuthModal();
      });
    }

    const mergeBtn = document.getElementById("mergeGuestBtn");
    if (mergeBtn && pendingGuestMerge) {
      mergeBtn.addEventListener("click", async () => {
        state = {
          solved: Object.assign({}, pendingGuestMerge.solved || {}, state.solved),
          bookmarked: Object.assign({}, pendingGuestMerge.bookmarked || {}, state.bookmarked),
          blackbook: Object.assign({}, pendingGuestMerge.blackbook || {}, state.blackbook),
        };
        pendingGuestMerge = null;
        try { localStorage.setItem(LS_KEY, JSON.stringify(state)); } catch (e) {}
        updateProgressChip();
        renderMasteryBars();
        renderQBank();
        renderBlackbook();
        await pushProgressNow();
        authMsg = { type: "ok", text: "Local progress merged and synced." };
        renderAuthModal();
      });
    }

    const logoutBtn = document.getElementById("logoutBtn");
    if (logoutBtn) {
      logoutBtn.addEventListener("click", async () => {
        if (syncTimer) { clearTimeout(syncTimer); syncTimer = null; await pushProgressNow(); }
        try { await apiFetch("/api/auth/logout", { method: "POST" }); } catch (e) {}
        authUser = null;
        pendingGuestMerge = null;
        suppressSync = true;
        state = { solved: {}, bookmarked: {}, blackbook: {} };
        try { localStorage.removeItem(LS_KEY); } catch (e) {}
        updateProgressChip();
        renderMasteryBars();
        renderQBank();
        renderBlackbook();
        suppressSync = false;
        updateAuthTriggers();
        closeAuthModal(true);
      });
    }
  }

  document.querySelectorAll("[data-auth-trigger]").forEach(btn => {
    btn.addEventListener("click", openAuthModal);
  });
  if (authModal) {
    authModal.addEventListener("click", e => {
      if (e.target === authModal) closeAuthModal(false);
    });
  }

  async function initAuthSession() {
    const hint = apiAvailable ? loadAuthHint() : null;
    updateAuthTriggers(hint || null);
    if (!apiAvailable) return;
    try {
      const r = await apiFetch("/api/auth/me");
      if (!r.ok || !r.data || typeof r.data.authenticated !== "boolean") {
        apiAvailable = false;
        authUser = null;
        updateAuthTriggers();
        return;
      }
      if (r.data.authenticated && r.data.user) {
        authUser = r.data.user;
        applyCloudProgress(r.data.progress);
        updateAuthTriggers();
        setSyncStatus("ok", "Synced");
      } else {
        authUser = null;
        updateAuthTriggers();
      }
    } catch (e) {
      apiAvailable = false;
      authUser = null;
      updateAuthTriggers();
    }
  }
  initAuthSession();
})();
"""
