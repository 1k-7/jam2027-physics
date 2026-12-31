# Priority #5: Kinetic Theory, Thermodynamics & Stat Mech

> **Weightage:** 13.3% (72 Q across 2018–2026, ~8.0 Q/paper) &nbsp;|&nbsp; **Difficulty:** Easy–Med &nbsp;|&nbsp; **Trend:** Stable &nbsp;|&nbsp; **Best Textbook:** Garg, Bansal & Ghosh; Zemansky & Dittman

**Official Syllabus (Section 5):** Elements of Kinetic theory of gases; Velocity distribution and equipartition of energy; Specific heat of mono-, di- and tri-atomic gases; Ideal gas, van der Waals gas and equation of state; Mean free path; Laws of thermodynamics, zeroth law & thermal equilibrium, first law and consequences, isothermal and adiabatic processes, reversible/irreversible/quasi-static processes, second law and entropy, Carnot cycle; Maxwell's thermodynamic relations and simple applications; Thermodynamic potentials and applications; Phase transitions and Clausius-Clapeyron equation; Ideas of ensembles, Maxwell-Boltzmann, Fermi-Dirac and Bose-Einstein distributions.

Thermodynamics is the #1 MOST-ASKED CHAPTER in ALL of JAM Physics (40 Q, 7.4%, in every paper!). Combine with KTG & Stat Mech = 13.3% (~8 Q/paper) of super clean, formula-driven marks.

![carnot](../assets/svg/carnot.svg)

![phase1](../assets/svg/phase1.svg)

![mb_dist](../assets/svg/mb_dist.svg)

![vdw_isotherm](../assets/svg/vdw_isotherm.svg)

## 1. Kinetic Theory of Gases, Equipartition & Mean Free Path

- **🟢 Ultra-Simple Intuition:** Temperature is just average kinetic energy per wobble mode (½k_B T per degree of freedom). Lighter or hotter gas atoms zip faster (v ∝ √(T/M)). Mean free path is the average straight sprint between crashes — squeeze more gas in or make bigger atoms, and λ shrinks!
- **🔵 Standard Exam Explanation:** Equipartition: ⟨E⟩ = (f/2)k_B T ⇒ C_V = (f/2)R, C_P = C_V + R, γ = 1 + 2/f (mono: f=3, γ=5/3; di rigid: f=5, γ=7/5; non-linear poly: f=6, γ=4/3). MB speeds: v_p = √(2k_BT/m), v_avg = √(8k_BT/πm), v_rms = √(3k_BT/m). Mean free path: λ = 1/(√2 π d² n) = k_B T / (√2 π d² P). Dilute gas viscosity η = ⅓ρv_avg λ ∝ √T (INDEPENDENT of pressure P at fixed T!). van der Waals: (P + a/v²)(v − b) = RT, T_c = 8a/(27Rb), P_c = a/(27b²), v_c = 3b, Z_c = P_c v_c/(RT_c) = 3/8.
- **⚠️ JAM Trap / Edge Case:** Viscosity of a dilute ideal gas is INDEPENDENT of pressure (JAM 2023 Q3) because ρ ∝ P while λ ∝ 1/P so they cancel! For gas mixtures: C_V,mix = (n₁C_V1 + n₂C_V2)/(n₁+n₂), NOT γ_avg!

## 2. Laws of Thermodynamics, Entropy & Carnot Cycle

- **🟢 Ultra-Simple Intuition:** 1st law: you can't get energy for free (dQ = dU + PdV). 2nd law: entropy (disorder) of the whole universe never decreases (ΔS_univ ≥ 0), and no engine beats Carnot's efficiency η = 1 − T_cold/T_hot. Free expansion into vacuum does ZERO work and stays at constant T for an ideal gas!
- **🔵 Standard Exam Explanation:** Ideal gas ΔS = nC_V ln(T₂/T₁) + nR ln(V₂/V₁) = nC_P ln(T₂/T₁) − nR ln(P₂/P₁). Constant-C body contacting reservoir T_R: ΔS_body = C ln(T_R/T_i), ΔS_res = −C(T_R − T_i)/T_R, ΔS_univ > 0. Reversible isothermal: W = nRT ln(V_f/V_i), ΔU = 0, ΔF = −W. Reversible adiabatic: TV^{γ-1} = const, PV^γ = const, W = (P₁V₁ − P₂V₂)/(γ − 1). Free expansion: Q = 0, W = 0, ΔU = 0, ΔT = 0, ΔS = nR ln(V₂/V₁) > 0. Carnot: η = 1 − T_L/T_H, COP_ref = T_L/(T_H − T_L).
- **⚠️ JAM Trap / Edge Case:** Free expansion is adiabatic (Q = 0) and gives P₁V₁ = P₂V₂ (since T = const) — NOT P₁V₁^γ = P₂V₂^γ! (Classic JAM 2021 Q32 MSQ trap!)

## 3. Thermodynamic Potentials, Maxwell Relations & Exactness

- **🟢 Ultra-Simple Intuition:** Four magic energy baskets (U, H, F, G) — each is convenient for a different lab setup. Use the famous mnemonic 'Good Physicists Have Studied Under Very Fine Teachers' to write ALL 4 Maxwell relations in 5 seconds flat!
- **🔵 Standard Exam Explanation:** Differentials: dU = TdS − PdV, dH = TdS + VdP, dF = −SdT − PdV, dG = −SdT + VdP. Maxwell relations (from equality of mixed partials): (∂T/∂V)_S = −(∂P/∂S)_V; (∂T/∂P)_S = (∂V/∂S)_P; (∂S/∂V)_T = (∂P/∂T)_V; (∂S/∂P)_T = −(∂V/∂T)_P. Energy equation: (∂U/∂V)_T = T(∂P/∂T)_V − P. Heat capacity difference: C_P − C_V = TVβ²/κ_T. Cyclic rule: (∂P/∂T)_V = β/κ_T where β = (1/V)(∂V/∂T)_P and κ_T = −(1/V)(∂V/∂P)_T.
- **⚠️ JAM Trap / Edge Case:** For an ideal gas (∂U/∂V)_T = 0; for a photon gas P = u(T)/3 ⇒ (∂U/∂V)_T = u(T)! Also check d(ln V) = βdT − κ_T dP exactness: (∂β/∂P)_T = −(∂κ_T/∂T)_P (JAM 2023 Q17).

## 4. Phase Transitions & Clausius–Clapeyron Equation

- **🟢 Ultra-Simple Intuition:** In a 1st-order transition (ice melting, water boiling), temperature stays stuck while latent heat pours in — so entropy S and volume V JUMP suddenly while Gibbs energy G has a sharp corner (continuous, but kinked!).
- **🔵 Standard Exam Explanation:** Ehrenfest classification: 1st order ⇒ G continuous, 1st derivatives S = −(∂G/∂T)_P and V = (∂G/∂P)_T discontinuous, latent heat L = T_c ΔS ≠ 0, C_p shows δ-function divergence (C_p → ∞ at T_c). Clausius-Clapeyron: dP/dT = L/[T(V₂ − V₁)] = ΔS/ΔV. Along coexistence curve, μ₁(P,T) = μ₂(P,T). At the critical point C, v₁ = v₂ and distinction vanishes.
- **⚠️ JAM Trap / Edge Case:** Remember for water/ice (V_liquid < V_solid), dP/dT < 0 — squeezing ice melts it! Also check both JAM 2023 Q35 & 2026 Q40 on 1st-order transition properties (G continuous with kink, S & V discontinuous, C_p → ∞ at T_c).

## 5. Ensembles, Boltzmann Factor & Quantum Statistics (MB/FD/BE)

- **🟢 Ultra-Simple Intuition:** Higher energy states are exponentially less popular by e^{−E/k_BT}. Fermions (electrons) hate sharing a seat so they push outward hardest (highest pressure!). Bosons (photons) love crowding together (lowest pressure!). Classical MB sits right in the middle.
- **🔵 Standard Exam Explanation:** Canonical partition function Z = ∑ g_i e^{−βE_i} (β = 1/k_BT). Mean energy ⟨E⟩ = −∂(ln Z)/∂β, F = −k_BT ln Z, S = k_B ln Ω (disordered vs ordered). Two-level system (±ε): Z = 2 cosh(βε), ⟨E⟩ = −Nε tanh(βε). Distributions: n(ε) = 1/[e^{β(ε−μ)} + a] with a = 0 (MB), +1 (FD), −1 (BE). Classical limit: e^{β(ε−μ)} ≫ 1 (i.e., ε − μ ≫ k_BT). Pressure at fixed N, V, T: P_FD > P_MB > P_BE! Blackbody: Wien λ_max T = b, Stefan-Boltzmann u = aT⁴ (P = σT⁴), energy density u(λ) = u(ν)·|dν/dλ| = u(ν)·c/λ².
- **⚠️ JAM Trap / Edge Case:** When converting Planck's u(ν) to u(λ) (JAM 2025 Q48), multiply by c/λ² — do NOT just substitute ν = c/λ! And for 2-level systems check whether energies are (0, ε) or (−ε, +ε)!

## 6. Polytropic Processes, Adiabatic Work & Gas Mixtures

- **🟢 Ultra-Simple Intuition:** Mix two ideal gases and their heat capacities C_V add by mole fraction — NEVER average their γ values directly! In any cyclic process, the area inside the loop on BOTH P–V and T–S diagrams equals net work done.
- **🔵 Standard Exam Explanation:** Gas mixture: C_V,mix = (n₁C_V1 + n₂C_V2)/(n₁+n₂), C_P,mix = C_V,mix + R, γ_mix = C_P,mix / C_V,mix. For a gas with γ: C_V = R/(γ − 1), C_P = γR/(γ − 1). Polytropic PVⁿ = const: molar heat capacity C = C_V − R/(n − 1). Notice n = 1 (isothermal, C = ∞), n = γ (adiabatic, C = 0), n = 0 (isobaric, C = C_P), n = ∞ (isochoric, C = C_V).
- **⚠️ JAM Trap / Edge Case:** When mixing 1 mol (γ = 1.6) + 1 mol (γ = 1.4), C_V1 = R/0.6 = 1.67R and C_V2 = R/0.4 = 2.50R ⇒ C_V,mix = 2.08R, C_P,mix = 3.08R, γ_mix = 1.48 (NOT 1.50! — JAM 2020 Q38!).

### Maxwell Relations & Thermodynamic Potentials Master Table

| Potential | Natural Vars | Differential | Maxwell Relation |
|---|---|---|---|
| Internal Energy U | (S, V) | dU = TdS − PdV | (∂T/∂V)_S = −(∂P/∂S)_V |
| Enthalpy H = U+PV | (S, P) | dH = TdS + VdP | (∂T/∂P)_S = +(∂V/∂S)_P |
| Helmholtz F = U−TS | (T, V) | dF = −SdT − PdV | (∂S/∂V)_T = +(∂P/∂T)_V |
| Gibbs G = H−TS | (T, P) | dG = −SdT + VdP | (∂S/∂P)_T = −(∂V/∂T)_P |

### Classical vs Quantum Statistics Comparison

| Property | Maxwell–Boltzmann (MB) | Fermi–Dirac (FD) | Bose–Einstein (BE) |
|---|---|---|---|
| Particles | Distinguishable (classical) | Indistinguishable, half-int spin | Indistinguishable, int spin |
| Occupation n(ε) | e^{−β(ε−μ)} | 1 / (e^{β(ε−μ)} + 1) | 1 / (e^{β(ε−μ)} − 1) |
| Max per state | Unlimited | 1 (Pauli exclusion) | Unlimited |
| Pressure ranking | Middle (P_MB) | HIGHEST (P_FD) | LOWEST (P_BE) |

## ⚡ Formula Lock Card

- `v_p : v_avg : v_rms = √2 : √(8/π) : √3  |  λ = k_BT/(√2 π d² P)`
- `η_gas = ⅓ρv_avg λ ∝ √T (indep of P)  |  vdW: Z_c = 3/8, T_c = 8a/(27Rb)`
- `ΔS = nC_V ln(T₂/T₁) + nR ln(V₂/V₁)  |  Carnot η = 1 − T_L/T_H`
- `dP/dT = L/[T(V₂−V₁)]  |  C_P − C_V = TVβ²/κ_T  |  (∂β/∂P)_T = −(∂κ_T/∂T)_P`
- `⟨E⟩ = −∂ln Z/∂β  |  u(λ) = (c/λ²)u(ν)  |  P_FD > P_MB > P_BE`

---
→ Practice solved questions for this module: [Thermo & Stat Mech Question Bank](../question-bank/05_kinetic_theory_thermodynamics.md) | [1,250 Verified Drills](../drills-md/05_kinetic_theory_thermodynamics_drills.md)