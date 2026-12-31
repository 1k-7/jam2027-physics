# 1,250 Verified Mastery Drills — Semiconductor Devices & Electronics

> **Count:** 1,250 unique Python-verified parametric problems with worked derivations.
> Generated reproducibly by `scripts/generate_drills.py` and clearly labeled separate from Official PYQs.

**DRILL-ELEC-0001** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 5 V, R_S = 470 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.35</strong> — V_i,min = V_Z(1 + R_S/R_L) = 5(1 + 470/1000) = 7.35 V.</details>

**DRILL-ELEC-0002** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 100 Ω, R_L = 1000 Ω, I_ZM = 34 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.30</strong> — V_i,min = 20.90 V; V_i,max = V_i,min + I_ZM R_S = 20.90 + 3.40 = 24.30 V.</details>

**DRILL-ELEC-0003** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 50, V₁ = 199 μV, V₂ = 187 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>79.30</strong> — V_d = 12 μV, V_cm = 193.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 79.30 mV.</details>

**DRILL-ELEC-0004** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 3080 Ω, V_in = 0.92 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-12.88</strong> — V_out = −(R_f/R₁)V_in = −(3080/220)×0.92 = -12.88 V.</details>

**DRILL-ELEC-0005** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 86.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.60</strong> — r_ac = ηV_T / I = (2×26 mV)/(86.7 mA) = 0.60 Ω.</details>

**DRILL-ELEC-0006** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=80kΩ, R₂=50kΩ, R_C=3.1kΩ, R_E=2.7kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.44</strong> — V_TH=7.69V, R_TH=30.77kΩ ⇒ I_B=12.19μA, I_C=2.439mA ⇒ V_C = V_CC − I_C R_C = 12.44 V.</details>

**DRILL-ELEC-0007** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111011₂ − 101000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>19</strong> — 111011₂ = 59, 101000₂ = 40 ⇒ 59 − 40 = 19.</details>

**DRILL-ELEC-0008** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 10 kΩ and C = 10 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.59</strong> — f₀ = 1/(2πRC) = 1591.5 Hz = 1.59 kHz.</details>

**DRILL-ELEC-0009** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 4.0 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>71.6</strong> — I_C,sat = (15−0.2)/4.0 = 3.700 mA ⇒ I_B,min = 0.0740 mA ⇒ R_B,max = (6−0.7)/0.0740 = 71.6 kΩ.</details>

**DRILL-ELEC-0010** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 330 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.92</strong> — V_i,min = V_Z(1 + R_S/R_L) = 7(1 + 330/1200) = 8.92 V.</details>

**DRILL-ELEC-0011** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 470 Ω, R_L = 680 Ω, I_ZM = 21 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>38.62</strong> — V_i,min = 28.75 V; V_i,max = V_i,min + I_ZM R_S = 28.75 + 9.87 = 38.62 V.</details>

**DRILL-ELEC-0012** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 200, V₁ = 240 μV, V₂ = 188 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>265.35</strong> — V_d = 52 μV, V_cm = 214.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 265.35 mV.</details>

**DRILL-ELEC-0013** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 2420 Ω, V_in = 0.65 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-7.15</strong> — V_out = −(R_f/R₁)V_in = −(2420/220)×0.65 = -7.15 V.</details>

**DRILL-ELEC-0014** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 35.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.47</strong> — r_ac = ηV_T / I = (2×26 mV)/(35.4 mA) = 1.47 Ω.</details>

**DRILL-ELEC-0015** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=20kΩ, R_C=3.0kΩ, R_E=1.4kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.80</strong> — V_TH=3.33V, R_TH=16.67kΩ ⇒ I_B=11.55μA, I_C=1.732mA ⇒ V_C = V_CC − I_C R_C = 14.80 V.</details>

**DRILL-ELEC-0016** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010000₂ − 11110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>50</strong> — 1010000₂ = 80, 11110₂ = 30 ⇒ 80 − 30 = 50.</details>

**DRILL-ELEC-0017** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 22 kΩ and C = 2.2 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.29</strong> — f₀ = 1/(2πRC) = 3288.3 Hz = 3.29 kHz.</details>

**DRILL-ELEC-0018** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 3.2 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>139.5</strong> — I_C,sat = (15−0.2)/3.2 = 4.625 mA ⇒ I_B,min = 0.0308 mA ⇒ R_B,max = (5−0.7)/0.0308 = 139.5 kΩ.</details>

**DRILL-ELEC-0019** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 470 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 8(1 + 470/470) = 16.00 V.</details>

**DRILL-ELEC-0020** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 330 Ω, R_L = 1000 Ω, I_ZM = 24 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.90</strong> — V_i,min = 7.98 V; V_i,max = V_i,min + I_ZM R_S = 7.98 + 7.92 = 15.90 V.</details>

**DRILL-ELEC-0021** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 50, V₁ = 138 μV, V₂ = 86 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>542.40</strong> — V_d = 52 μV, V_cm = 112.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 542.40 mV.</details>

**DRILL-ELEC-0022** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 2420 Ω, V_in = 0.28 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.08</strong> — V_out = −(R_f/R₁)V_in = −(2420/220)×0.28 = -3.08 V.</details>

**DRILL-ELEC-0023** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 32.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.80</strong> — r_ac = ηV_T / I = (1×26 mV)/(32.4 mA) = 0.80 Ω.</details>

**DRILL-ELEC-0024** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=60kΩ, R₂=40kΩ, R_C=2.8kΩ, R_E=2.8kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.80</strong> — V_TH=7.20V, R_TH=24.00kΩ ⇒ I_B=11.08μA, I_C=2.215mA ⇒ V_C = V_CC − I_C R_C = 11.80 V.</details>

**DRILL-ELEC-0025** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100110₂ − 11110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>8</strong> — 100110₂ = 38, 11110₂ = 30 ⇒ 38 − 30 = 8.</details>

**DRILL-ELEC-0026** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 1 kΩ and C = 4.7 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>33.86</strong> — f₀ = 1/(2πRC) = 33862.8 Hz = 33.86 kHz.</details>

**DRILL-ELEC-0027** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 0.8 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>35.9</strong> — I_C,sat = (12−0.2)/0.8 = 14.750 mA ⇒ I_B,min = 0.1475 mA ⇒ R_B,max = (6−0.7)/0.1475 = 35.9 kΩ.</details>

**DRILL-ELEC-0028** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 100 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.49</strong> — V_i,min = V_Z(1 + R_S/R_L) = 7(1 + 100/470) = 8.49 V.</details>

**DRILL-ELEC-0029** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 100 Ω, R_L = 470 Ω, I_ZM = 77 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.19</strong> — V_i,min = 8.49 V; V_i,max = V_i,min + I_ZM R_S = 8.49 + 7.70 = 16.19 V.</details>

**DRILL-ELEC-0030** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 500, V₁ = 117 μV, V₂ = 98 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>19.21</strong> — V_d = 19 μV, V_cm = 107.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 19.21 mV.</details>

**DRILL-ELEC-0031** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1200 Ω, V_in = 1.14 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-13.68</strong> — V_out = −(R_f/R₁)V_in = −(1200/100)×1.14 = -13.68 V.</details>

**DRILL-ELEC-0032** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 78.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.67</strong> — r_ac = ηV_T / I = (2×26 mV)/(78.1 mA) = 0.67 Ω.</details>

**DRILL-ELEC-0033** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=40kΩ, R_C=1.8kΩ, R_E=3.2kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.72</strong> — V_TH=9.00V, R_TH=20.00kΩ ⇒ I_B=29.73μA, I_C=2.378mA ⇒ V_C = V_CC − I_C R_C = 13.72 V.</details>

**DRILL-ELEC-0034** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010101₂ − 101001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>44</strong> — 1010101₂ = 85, 101001₂ = 41 ⇒ 85 − 41 = 44.</details>

**DRILL-ELEC-0035** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 4.7 kΩ and C = 2.2 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.39</strong> — f₀ = 1/(2πRC) = 15392.2 Hz = 15.39 kHz.</details>

**DRILL-ELEC-0036** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 3.9 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>381.1</strong> — I_C,sat = (9−0.2)/3.9 = 2.256 mA ⇒ I_B,min = 0.0113 mA ⇒ R_B,max = (5−0.7)/0.0113 = 381.1 kΩ.</details>

**DRILL-ELEC-0037** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 24 V, R_S = 220 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>26.40</strong> — V_i,min = V_Z(1 + R_S/R_L) = 24(1 + 220/2200) = 26.40 V.</details>

**DRILL-ELEC-0038** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 220 Ω, R_L = 470 Ω, I_ZM = 73 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>36.61</strong> — V_i,min = 20.55 V; V_i,max = V_i,min + I_ZM R_S = 20.55 + 16.06 = 36.61 V.</details>

**DRILL-ELEC-0039** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 100, V₁ = 156 μV, V₂ = 112 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>90.68</strong> — V_d = 44 μV, V_cm = 134.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 90.68 mV.</details>

**DRILL-ELEC-0040** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 1540 Ω, V_in = 0.85 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-5.95</strong> — V_out = −(R_f/R₁)V_in = −(1540/220)×0.85 = -5.95 V.</details>

**DRILL-ELEC-0041** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 77.9 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.33</strong> — r_ac = ηV_T / I = (1×26 mV)/(77.9 mA) = 0.33 Ω.</details>

**DRILL-ELEC-0042** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=60kΩ, R₂=40kΩ, R_C=3.0kΩ, R_E=1.6kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.59</strong> — V_TH=4.80V, R_TH=24.00kΩ ⇒ I_B=26.69μA, I_C=2.135mA ⇒ V_C = V_CC − I_C R_C = 5.59 V.</details>

**DRILL-ELEC-0043** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110010₂ − 101001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>73</strong> — 1110010₂ = 114, 101001₂ = 41 ⇒ 114 − 41 = 73.</details>

**DRILL-ELEC-0044** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 47 kΩ and C = 100 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.03</strong> — f₀ = 1/(2πRC) = 33.9 Hz = 0.03 kHz.</details>

**DRILL-ELEC-0045** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 2.5 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>244.3</strong> — I_C,sat = (9−0.2)/2.5 = 3.520 mA ⇒ I_B,min = 0.0176 mA ⇒ R_B,max = (5−0.7)/0.0176 = 244.3 kΩ.</details>

**DRILL-ELEC-0046** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 150 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.75</strong> — V_i,min = V_Z(1 + R_S/R_L) = 14(1 + 150/1200) = 15.75 V.</details>

**DRILL-ELEC-0047** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 96 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>67.39</strong> — V_i,min = 22.27 V; V_i,max = V_i,min + I_ZM R_S = 22.27 + 45.12 = 67.39 V.</details>

**DRILL-ELEC-0048** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 100, V₁ = 143 μV, V₂ = 129 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>61.44</strong> — V_d = 14 μV, V_cm = 136.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 61.44 mV.</details>

**DRILL-ELEC-0049** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 10000 Ω, V_in = 0.8 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.00</strong> — V_out = −(R_f/R₁)V_in = −(10000/1000)×0.8 = -8.00 V.</details>

**DRILL-ELEC-0050** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 58.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.44</strong> — r_ac = ηV_T / I = (1×26 mV)/(58.6 mA) = 0.44 Ω.</details>

**DRILL-ELEC-0051** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=40kΩ, R_C=4.3kΩ, R_E=1.2kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.08</strong> — V_TH=9.00V, R_TH=20.00kΩ ⇒ I_B=31.78μA, I_C=3.236mA ⇒ V_C = V_CC − I_C R_C = 4.08 V.</details>

**DRILL-ELEC-0052** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 101101₂ − 10111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>22</strong> — 101101₂ = 45, 10111₂ = 23 ⇒ 45 − 23 = 22.</details>

**DRILL-ELEC-0053** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 2 kΩ and C = 47 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.69</strong> — f₀ = 1/(2πRC) = 1693.1 Hz = 1.69 kHz.</details>

**DRILL-ELEC-0054** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 2.8 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>50.1</strong> — I_C,sat = (15−0.2)/2.8 = 5.286 mA ⇒ I_B,min = 0.1057 mA ⇒ R_B,max = (6−0.7)/0.1057 = 50.1 kΩ.</details>

**DRILL-ELEC-0055** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 470 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>40.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 20(1 + 470/470) = 40.00 V.</details>

**DRILL-ELEC-0056** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 74 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>52.64</strong> — V_i,min = 28.22 V; V_i,max = V_i,min + I_ZM R_S = 28.22 + 24.42 = 52.64 V.</details>

**DRILL-ELEC-0057** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 50, V₁ = 107 μV, V₂ = 57 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>258.20</strong> — V_d = 50 μV, V_cm = 82.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 258.20 mV.</details>

**DRILL-ELEC-0058** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 940 Ω, V_in = 0.46 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.92</strong> — V_out = −(R_f/R₁)V_in = −(940/470)×0.46 = -0.92 V.</details>

**DRILL-ELEC-0059** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 16.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.13</strong> — r_ac = ηV_T / I = (2×26 mV)/(16.6 mA) = 3.13 Ω.</details>

**DRILL-ELEC-0060** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=80kΩ, R₂=40kΩ, R_C=1.6kΩ, R_E=2.4kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.25</strong> — V_TH=6.67V, R_TH=26.67kΩ ⇒ I_B=11.72μA, I_C=2.344mA ⇒ V_C = V_CC − I_C R_C = 16.25 V.</details>

**DRILL-ELEC-0061** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110000₂ − 1001111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>33</strong> — 1110000₂ = 112, 1001111₂ = 79 ⇒ 112 − 79 = 33.</details>

**DRILL-ELEC-0062** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 1 kΩ and C = 10 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.92</strong> — f₀ = 1/(2πRC) = 15915.5 Hz = 15.92 kHz.</details>

**DRILL-ELEC-0063** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 2.9 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>65.1</strong> — I_C,sat = (12−0.2)/2.9 = 4.069 mA ⇒ I_B,min = 0.0814 mA ⇒ R_B,max = (6−0.7)/0.0814 = 65.1 kΩ.</details>

**DRILL-ELEC-0064** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 330 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>22.28</strong> — V_i,min = V_Z(1 + R_S/R_L) = 15(1 + 330/680) = 22.28 V.</details>

**DRILL-ELEC-0065** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 5 V, R_S = 330 Ω, R_L = 1000 Ω, I_ZM = 44 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.17</strong> — V_i,min = 6.65 V; V_i,max = V_i,min + I_ZM R_S = 6.65 + 14.52 = 21.17 V.</details>

**DRILL-ELEC-0066** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 1000, V₁ = 192 μV, V₂ = 179 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>52.74</strong> — V_d = 13 μV, V_cm = 185.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 52.74 mV.</details>

**DRILL-ELEC-0067** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 1410 Ω, V_in = 0.16 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.48</strong> — V_out = −(R_f/R₁)V_in = −(1410/470)×0.16 = -0.48 V.</details>

**DRILL-ELEC-0068** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 49.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.06</strong> — r_ac = ηV_T / I = (2×26 mV)/(49.1 mA) = 1.06 Ω.</details>

**DRILL-ELEC-0069** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=80kΩ, R₂=20kΩ, R_C=1.7kΩ, R_E=2.8kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.69</strong> — V_TH=3.00V, R_TH=16.00kΩ ⇒ I_B=7.70μA, I_C=0.770mA ⇒ V_C = V_CC − I_C R_C = 13.69 V.</details>

**DRILL-ELEC-0070** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1000100₂ − 1001001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-5</strong> — 1000100₂ = 68, 1001001₂ = 73 ⇒ 68 − 73 = -5.</details>

**DRILL-ELEC-0071** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 3.1 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>180.1</strong> — I_C,sat = (15−0.2)/3.1 = 4.774 mA ⇒ I_B,min = 0.0239 mA ⇒ R_B,max = (5−0.7)/0.0239 = 180.1 kΩ.</details>

**DRILL-ELEC-0072** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 23 V, R_S = 680 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>46.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 23(1 + 680/680) = 46.00 V.</details>

**DRILL-ELEC-0073** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 330 Ω, R_L = 1200 Ω, I_ZM = 77 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.34</strong> — V_i,min = 8.92 V; V_i,max = V_i,min + I_ZM R_S = 8.92 + 25.41 = 34.34 V.</details>

**DRILL-ELEC-0074** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 200, V₁ = 220 μV, V₂ = 150 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>354.62</strong> — V_d = 70 μV, V_cm = 185.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 354.62 mV.</details>

**DRILL-ELEC-0075** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 7000 Ω, V_in = 1.18 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.26</strong> — V_out = −(R_f/R₁)V_in = −(7000/1000)×1.18 = -8.26 V.</details>

**DRILL-ELEC-0076** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 41.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.62</strong> — r_ac = ηV_T / I = (1×26 mV)/(41.7 mA) = 0.62 Ω.</details>

**DRILL-ELEC-0077** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=100kΩ, R₂=40kΩ, R_C=4.3kΩ, R_E=4.0kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.34</strong> — V_TH=4.29V, R_TH=28.57kΩ ⇒ I_B=5.67μA, I_C=0.850mA ⇒ V_C = V_CC − I_C R_C = 11.34 V.</details>

**DRILL-ELEC-0078** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101111₂ − 100010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>77</strong> — 1101111₂ = 111, 100010₂ = 34 ⇒ 111 − 34 = 77.</details>

**DRILL-ELEC-0079** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 1 kΩ and C = 2.2 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>72.34</strong> — f₀ = 1/(2πRC) = 72343.2 Hz = 72.34 kHz.</details>

**DRILL-ELEC-0080** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 3.7 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>222.8</strong> — I_C,sat = (9−0.2)/3.7 = 2.378 mA ⇒ I_B,min = 0.0238 mA ⇒ R_B,max = (6−0.7)/0.0238 = 222.8 kΩ.</details>

**DRILL-ELEC-0081** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 330 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.21</strong> — V_i,min = V_Z(1 + R_S/R_L) = 6(1 + 330/470) = 10.21 V.</details>

**DRILL-ELEC-0082** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 58 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>46.74</strong> — V_i,min = 19.48 V; V_i,max = V_i,min + I_ZM R_S = 19.48 + 27.26 = 46.74 V.</details>

**DRILL-ELEC-0083** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 1000, V₁ = 188 μV, V₂ = 134 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>216.64</strong> — V_d = 54 μV, V_cm = 161.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 216.64 mV.</details>

**DRILL-ELEC-0084** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 5640 Ω, V_in = 1.63 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-19.56</strong> — V_out = −(R_f/R₁)V_in = −(5640/470)×1.63 = -19.56 V.</details>

**DRILL-ELEC-0085** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 95.8 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.54</strong> — r_ac = ηV_T / I = (2×26 mV)/(95.8 mA) = 0.54 Ω.</details>

**DRILL-ELEC-0086** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=60kΩ, R₂=50kΩ, R_C=2.7kΩ, R_E=1.7kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.85</strong> — V_TH=9.09V, R_TH=27.27kΩ ⇒ I_B=22.74μA, I_C=4.500mA ⇒ V_C = V_CC − I_C R_C = 7.85 V.</details>

**DRILL-ELEC-0087** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100010₂ − 100010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>0</strong> — 100010₂ = 34, 100010₂ = 34 ⇒ 34 − 34 = 0.</details>

**DRILL-ELEC-0088** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 2 kΩ and C = 100 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.80</strong> — f₀ = 1/(2πRC) = 795.8 Hz = 0.80 kHz.</details>

**DRILL-ELEC-0089** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 0.9 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>73.0</strong> — I_C,sat = (10−0.2)/0.9 = 10.889 mA ⇒ I_B,min = 0.0726 mA ⇒ R_B,max = (6−0.7)/0.0726 = 73.0 kΩ.</details>

**DRILL-ELEC-0090** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 680 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.16</strong> — V_i,min = V_Z(1 + R_S/R_L) = 7(1 + 680/2200) = 9.16 V.</details>

**DRILL-ELEC-0091** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 100 Ω, R_L = 680 Ω, I_ZM = 55 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>18.12</strong> — V_i,min = 12.62 V; V_i,max = V_i,min + I_ZM R_S = 12.62 + 5.50 = 18.12 V.</details>

**DRILL-ELEC-0092** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 50, V₁ = 210 μV, V₂ = 144 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>69.54</strong> — V_d = 66 μV, V_cm = 177.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 69.54 mV.</details>

**DRILL-ELEC-0093** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 10000 Ω, V_in = 1.81 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-18.10</strong> — V_out = −(R_f/R₁)V_in = −(10000/1000)×1.81 = -18.10 V.</details>

**DRILL-ELEC-0094** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 55.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.94</strong> — r_ac = ηV_T / I = (2×26 mV)/(55.5 mA) = 0.94 Ω.</details>

**DRILL-ELEC-0095** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=80kΩ, R₂=50kΩ, R_C=3.0kΩ, R_E=2.8kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.15</strong> — V_TH=5.77V, R_TH=30.77kΩ ⇒ I_B=16.17μA, I_C=1.617mA ⇒ V_C = V_CC − I_C R_C = 10.15 V.</details>

**DRILL-ELEC-0096** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010100₂ − 110100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>32</strong> — 1010100₂ = 84, 110100₂ = 52 ⇒ 84 − 52 = 32.</details>

**DRILL-ELEC-0097** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 47 kΩ and C = 47 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.07</strong> — f₀ = 1/(2πRC) = 72.0 Hz = 0.07 kHz.</details>

**DRILL-ELEC-0098** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.6 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>83.6</strong> — I_C,sat = (9−0.2)/1.6 = 5.500 mA ⇒ I_B,min = 0.0275 mA ⇒ R_B,max = (3−0.7)/0.0275 = 83.6 kΩ.</details>

**DRILL-ELEC-0099** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 470 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>26.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 13(1 + 470/470) = 26.00 V.</details>

**DRILL-ELEC-0100** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 330 Ω, R_L = 470 Ω, I_ZM = 71 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>52.37</strong> — V_i,min = 28.94 V; V_i,max = V_i,min + I_ZM R_S = 28.94 + 23.43 = 52.37 V.</details>

**DRILL-ELEC-0101** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 1000, V₁ = 185 μV, V₂ = 145 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>200.83</strong> — V_d = 40 μV, V_cm = 165.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 200.83 mV.</details>

**DRILL-ELEC-0102** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 15000 Ω, V_in = 1.04 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-15.60</strong> — V_out = −(R_f/R₁)V_in = −(15000/1000)×1.04 = -15.60 V.</details>

**DRILL-ELEC-0103** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 45.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.14</strong> — r_ac = ηV_T / I = (2×26 mV)/(45.5 mA) = 1.14 Ω.</details>

**DRILL-ELEC-0104** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=80kΩ, R₂=20kΩ, R_C=2.1kΩ, R_E=2.0kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.78</strong> — V_TH=3.00V, R_TH=16.00kΩ ⇒ I_B=10.55μA, I_C=1.055mA ⇒ V_C = V_CC − I_C R_C = 12.78 V.</details>

**DRILL-ELEC-0105** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 101010₂ − 111001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-15</strong> — 101010₂ = 42, 111001₂ = 57 ⇒ 42 − 57 = -15.</details>

**DRILL-ELEC-0106** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 10 kΩ and C = 47 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.34</strong> — f₀ = 1/(2πRC) = 338.6 Hz = 0.34 kHz.</details>

**DRILL-ELEC-0107** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 1.1 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.6</strong> — I_C,sat = (15−0.2)/1.1 = 13.455 mA ⇒ I_B,min = 0.1682 mA ⇒ R_B,max = (5−0.7)/0.1682 = 25.6 kΩ.</details>

**DRILL-ELEC-0108** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 470 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>18.09</strong> — V_i,min = V_Z(1 + R_S/R_L) = 13(1 + 470/1200) = 18.09 V.</details>

**DRILL-ELEC-0109** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 100 Ω, R_L = 1200 Ω, I_ZM = 57 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.95</strong> — V_i,min = 16.25 V; V_i,max = V_i,min + I_ZM R_S = 16.25 + 5.70 = 21.95 V.</details>

**DRILL-ELEC-0110** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 500, V₁ = 246 μV, V₂ = 187 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>59.43</strong> — V_d = 59 μV, V_cm = 216.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 59.43 mV.</details>

**DRILL-ELEC-0111** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1100 Ω, V_in = 1.47 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-16.17</strong> — V_out = −(R_f/R₁)V_in = −(1100/100)×1.47 = -16.17 V.</details>

**DRILL-ELEC-0112** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 36.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.72</strong> — r_ac = ηV_T / I = (1×26 mV)/(36.2 mA) = 0.72 Ω.</details>

**DRILL-ELEC-0113** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=40kΩ, R₂=50kΩ, R_C=2.8kΩ, R_E=2.8kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.10</strong> — V_TH=11.11V, R_TH=22.22kΩ ⇒ I_B=23.39μA, I_C=3.536mA ⇒ V_C = V_CC − I_C R_C = 10.10 V.</details>

**DRILL-ELEC-0114** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101110₂ − 110001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>61</strong> — 1101110₂ = 110, 110001₂ = 49 ⇒ 110 − 49 = 61.</details>

**DRILL-ELEC-0115** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 1 kΩ and C = 1 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>159.15</strong> — f₀ = 1/(2πRC) = 159154.9 Hz = 159.15 kHz.</details>

**DRILL-ELEC-0116** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 1.1 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>32.1</strong> — I_C,sat = (12−0.2)/1.1 = 10.727 mA ⇒ I_B,min = 0.1341 mA ⇒ R_B,max = (5−0.7)/0.1341 = 32.1 kΩ.</details>

**DRILL-ELEC-0117** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 150 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.68</strong> — V_i,min = V_Z(1 + R_S/R_L) = 10(1 + 150/2200) = 10.68 V.</details>

**DRILL-ELEC-0118** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 470 Ω, R_L = 470 Ω, I_ZM = 98 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>70.06</strong> — V_i,min = 24.00 V; V_i,max = V_i,min + I_ZM R_S = 24.00 + 46.06 = 70.06 V.</details>

**DRILL-ELEC-0119** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 50, V₁ = 189 μV, V₂ = 137 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>221.04</strong> — V_d = 52 μV, V_cm = 163.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 221.04 mV.</details>

**DRILL-ELEC-0120** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 14000 Ω, V_in = 1.78 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-24.92</strong> — V_out = −(R_f/R₁)V_in = −(14000/1000)×1.78 = -24.92 V.</details>

**DRILL-ELEC-0121** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 45.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.57</strong> — r_ac = ηV_T / I = (1×26 mV)/(45.3 mA) = 0.57 Ω.</details>

**DRILL-ELEC-0122** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=50kΩ, R_C=2.3kΩ, R_E=3.9kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.69</strong> — V_TH=6.67V, R_TH=33.33kΩ ⇒ I_B=9.59μA, I_C=1.438mA ⇒ V_C = V_CC − I_C R_C = 16.69 V.</details>

**DRILL-ELEC-0123** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010111₂ − 100100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>51</strong> — 1010111₂ = 87, 100100₂ = 36 ⇒ 87 − 36 = 51.</details>

**DRILL-ELEC-0124** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 22 kΩ and C = 100 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.07</strong> — f₀ = 1/(2πRC) = 72.3 Hz = 0.07 kHz.</details>

**DRILL-ELEC-0125** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 3.3 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>76.9</strong> — I_C,sat = (15−0.2)/3.3 = 4.485 mA ⇒ I_B,min = 0.0299 mA ⇒ R_B,max = (3−0.7)/0.0299 = 76.9 kΩ.</details>

**DRILL-ELEC-0126** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 680 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>28.56</strong> — V_i,min = V_Z(1 + R_S/R_L) = 17(1 + 680/1000) = 28.56 V.</details>

**DRILL-ELEC-0127** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 100 Ω, R_L = 470 Ω, I_ZM = 93 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.79</strong> — V_i,min = 8.49 V; V_i,max = V_i,min + I_ZM R_S = 8.49 + 9.30 = 17.79 V.</details>

**DRILL-ELEC-0128** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 100, V₁ = 169 μV, V₂ = 114 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>564.15</strong> — V_d = 55 μV, V_cm = 141.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 564.15 mV.</details>

**DRILL-ELEC-0129** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1300 Ω, V_in = 1.15 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-14.95</strong> — V_out = −(R_f/R₁)V_in = −(1300/100)×1.15 = -14.95 V.</details>

**DRILL-ELEC-0130** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 36.8 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.41</strong> — r_ac = ηV_T / I = (2×26 mV)/(36.8 mA) = 1.41 Ω.</details>

**DRILL-ELEC-0131** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=40kΩ, R₂=50kΩ, R_C=5.0kΩ, R_E=3.7kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.62</strong> — V_TH=11.11V, R_TH=22.22kΩ ⇒ I_B=17.92μA, I_C=2.276mA ⇒ V_C = V_CC − I_C R_C = 8.62 V.</details>

**DRILL-ELEC-0132** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100₂ − 100100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-24</strong> — 1100₂ = 12, 100100₂ = 36 ⇒ 12 − 36 = -24.</details>

**DRILL-ELEC-0133** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.7 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>81.9</strong> — I_C,sat = (9−0.2)/1.7 = 5.176 mA ⇒ I_B,min = 0.0647 mA ⇒ R_B,max = (6−0.7)/0.0647 = 81.9 kΩ.</details>

**DRILL-ELEC-0134** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 100 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.68</strong> — V_i,min = V_Z(1 + R_S/R_L) = 15(1 + 100/2200) = 15.68 V.</details>

**DRILL-ELEC-0135** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 470 Ω, R_L = 1000 Ω, I_ZM = 22 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>22.10</strong> — V_i,min = 11.76 V; V_i,max = V_i,min + I_ZM R_S = 11.76 + 10.34 = 22.10 V.</details>

**DRILL-ELEC-0136** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 1000, V₁ = 177 μV, V₂ = 138 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>195.79</strong> — V_d = 39 μV, V_cm = 157.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 195.79 mV.</details>

**DRILL-ELEC-0137** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 3760 Ω, V_in = 1.74 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-13.92</strong> — V_out = −(R_f/R₁)V_in = −(3760/470)×1.74 = -13.92 V.</details>

**DRILL-ELEC-0138** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 21.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.22</strong> — r_ac = ηV_T / I = (1×26 mV)/(21.3 mA) = 1.22 Ω.</details>

**DRILL-ELEC-0139** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=30kΩ, R_C=1.6kΩ, R_E=2.4kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.56</strong> — V_TH=4.62V, R_TH=23.08kΩ ⇒ I_B=10.16μA, I_C=1.524mA ⇒ V_C = V_CC − I_C R_C = 17.56 V.</details>

**DRILL-ELEC-0140** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111001₂ − 100000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>25</strong> — 111001₂ = 57, 100000₂ = 32 ⇒ 57 − 32 = 25.</details>

**DRILL-ELEC-0141** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 2.6 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>54.4</strong> — I_C,sat = (9−0.2)/2.6 = 3.385 mA ⇒ I_B,min = 0.0423 mA ⇒ R_B,max = (3−0.7)/0.0423 = 54.4 kΩ.</details>

**DRILL-ELEC-0142** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 330 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.53</strong> — V_i,min = V_Z(1 + R_S/R_L) = 15(1 + 330/470) = 25.53 V.</details>

**DRILL-ELEC-0143** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 100 Ω, R_L = 1200 Ω, I_ZM = 39 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>22.32</strong> — V_i,min = 18.42 V; V_i,max = V_i,min + I_ZM R_S = 18.42 + 3.90 = 22.32 V.</details>

**DRILL-ELEC-0144** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 200, V₁ = 127 μV, V₂ = 103 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>122.88</strong> — V_d = 24 μV, V_cm = 115.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 122.88 mV.</details>

**DRILL-ELEC-0145** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 3290 Ω, V_in = 0.94 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-6.58</strong> — V_out = −(R_f/R₁)V_in = −(3290/470)×0.94 = -6.58 V.</details>

**DRILL-ELEC-0146** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 58.9 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.44</strong> — r_ac = ηV_T / I = (1×26 mV)/(58.9 mA) = 0.44 Ω.</details>

**DRILL-ELEC-0147** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=50kΩ, R_C=4.5kΩ, R_E=1.1kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.52</strong> — V_TH=4.00V, R_TH=33.33kΩ ⇒ I_B=12.97μA, I_C=2.107mA ⇒ V_C = V_CC − I_C R_C = 2.52 V.</details>

**DRILL-ELEC-0148** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100001₂ − 110100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>45</strong> — 1100001₂ = 97, 110100₂ = 52 ⇒ 97 − 52 = 45.</details>

**DRILL-ELEC-0149** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 4.7 kΩ and C = 47 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.72</strong> — f₀ = 1/(2πRC) = 720.5 Hz = 0.72 kHz.</details>

**DRILL-ELEC-0150** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 0.8 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.6</strong> — I_C,sat = (10−0.2)/0.8 = 12.250 mA ⇒ I_B,min = 0.2450 mA ⇒ R_B,max = (6−0.7)/0.2450 = 21.6 kΩ.</details>

**DRILL-ELEC-0151** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 24 V, R_S = 330 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>35.65</strong> — V_i,min = V_Z(1 + R_S/R_L) = 24(1 + 330/680) = 35.65 V.</details>

**DRILL-ELEC-0152** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 470 Ω, R_L = 1000 Ω, I_ZM = 45 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>32.91</strong> — V_i,min = 11.76 V; V_i,max = V_i,min + I_ZM R_S = 11.76 + 21.15 = 32.91 V.</details>

**DRILL-ELEC-0153** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 100, V₁ = 148 μV, V₂ = 132 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.80</strong> — V_d = 16 μV, V_cm = 140.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 34.80 mV.</details>

**DRILL-ELEC-0154** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 3760 Ω, V_in = 1.45 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-11.60</strong> — V_out = −(R_f/R₁)V_in = −(3760/470)×1.45 = -11.60 V.</details>

**DRILL-ELEC-0155** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 11.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.60</strong> — r_ac = ηV_T / I = (2×26 mV)/(11.3 mA) = 4.60 Ω.</details>

**DRILL-ELEC-0156** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=100kΩ, R₂=30kΩ, R_C=1.8kΩ, R_E=1.5kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.44</strong> — V_TH=4.15V, R_TH=23.08kΩ ⇒ I_B=19.78μA, I_C=1.978mA ⇒ V_C = V_CC − I_C R_C = 14.44 V.</details>

**DRILL-ELEC-0157** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1000100₂ − 10000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>52</strong> — 1000100₂ = 68, 10000₂ = 16 ⇒ 68 − 16 = 52.</details>

**DRILL-ELEC-0158** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 3.2 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>112.7</strong> — I_C,sat = (10−0.2)/3.2 = 3.062 mA ⇒ I_B,min = 0.0204 mA ⇒ R_B,max = (3−0.7)/0.0204 = 112.7 kΩ.</details>

**DRILL-ELEC-0159** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 24 V, R_S = 470 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>33.40</strong> — V_i,min = V_Z(1 + R_S/R_L) = 24(1 + 470/1200) = 33.40 V.</details>

**DRILL-ELEC-0160** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 53 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>36.80</strong> — V_i,min = 19.31 V; V_i,max = V_i,min + I_ZM R_S = 19.31 + 17.49 = 36.80 V.</details>

**DRILL-ELEC-0161** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 1000, V₁ = 174 μV, V₂ = 123 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>511.49</strong> — V_d = 51 μV, V_cm = 148.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 511.49 mV.</details>

**DRILL-ELEC-0162** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 1320 Ω, V_in = 1.86 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-20.46</strong> — V_out = −(R_f/R₁)V_in = −(1320/120)×1.86 = -20.46 V.</details>

**DRILL-ELEC-0163** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 22.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.35</strong> — r_ac = ηV_T / I = (2×26 mV)/(22.1 mA) = 2.35 Ω.</details>

**DRILL-ELEC-0164** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=40kΩ, R_C=1.6kΩ, R_E=2.2kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.80</strong> — V_TH=5.71V, R_TH=28.57kΩ ⇒ I_B=20.00μA, I_C=2.000mA ⇒ V_C = V_CC − I_C R_C = 16.80 V.</details>

**DRILL-ELEC-0165** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 11001₂ − 10000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>9</strong> — 11001₂ = 25, 10000₂ = 16 ⇒ 25 − 16 = 9.</details>

**DRILL-ELEC-0166** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 4.7 kΩ and C = 10 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.39</strong> — f₀ = 1/(2πRC) = 3386.3 Hz = 3.39 kHz.</details>

**DRILL-ELEC-0167** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 4.0 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>75.1</strong> — I_C,sat = (10−0.2)/4.0 = 2.450 mA ⇒ I_B,min = 0.0306 mA ⇒ R_B,max = (3−0.7)/0.0306 = 75.1 kΩ.</details>

**DRILL-ELEC-0168** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 330 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>23.83</strong> — V_i,min = V_Z(1 + R_S/R_L) = 14(1 + 330/470) = 23.83 V.</details>

**DRILL-ELEC-0169** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 330 Ω, R_L = 470 Ω, I_ZM = 39 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>31.59</strong> — V_i,min = 18.72 V; V_i,max = V_i,min + I_ZM R_S = 18.72 + 12.87 = 31.59 V.</details>

**DRILL-ELEC-0170** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 500, V₁ = 223 μV, V₂ = 157 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>331.90</strong> — V_d = 66 μV, V_cm = 190.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 331.90 mV.</details>

**DRILL-ELEC-0171** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 6580 Ω, V_in = 0.65 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-9.10</strong> — V_out = −(R_f/R₁)V_in = −(6580/470)×0.65 = -9.10 V.</details>

**DRILL-ELEC-0172** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 2.9 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.97</strong> — r_ac = ηV_T / I = (1×26 mV)/(2.9 mA) = 8.97 Ω.</details>

**DRILL-ELEC-0173** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=20kΩ, R_C=2.3kΩ, R_E=3.1kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.11</strong> — V_TH=2.00V, R_TH=16.67kΩ ⇒ I_B=4.85μA, I_C=0.388mA ⇒ V_C = V_CC − I_C R_C = 11.11 V.</details>

**DRILL-ELEC-0174** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 10010₂ − 101001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-23</strong> — 10010₂ = 18, 101001₂ = 41 ⇒ 18 − 41 = -23.</details>

**DRILL-ELEC-0175** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.8 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>94.8</strong> — I_C,sat = (10−0.2)/1.8 = 5.444 mA ⇒ I_B,min = 0.0454 mA ⇒ R_B,max = (5−0.7)/0.0454 = 94.8 kΩ.</details>

**DRILL-ELEC-0176** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 470 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.22</strong> — V_i,min = V_Z(1 + R_S/R_L) = 9(1 + 470/680) = 15.22 V.</details>

**DRILL-ELEC-0177** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 125 Ω, R_L = 1000 Ω, I_ZM = 59 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.12</strong> — V_i,min = 6.75 V; V_i,max = V_i,min + I_ZM R_S = 6.75 + 7.38 = 14.12 V.</details>

**DRILL-ELEC-0178** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 1000, V₁ = 128 μV, V₂ = 82 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>46.11</strong> — V_d = 46 μV, V_cm = 105.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 46.11 mV.</details>

**DRILL-ELEC-0179** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1100 Ω, V_in = 1.15 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-12.65</strong> — V_out = −(R_f/R₁)V_in = −(1100/100)×1.15 = -12.65 V.</details>

**DRILL-ELEC-0180** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 56.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.46</strong> — r_ac = ηV_T / I = (1×26 mV)/(56.4 mA) = 0.46 Ω.</details>

**DRILL-ELEC-0181** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=40kΩ, R_C=3.9kΩ, R_E=3.1kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.08</strong> — V_TH=9.00V, R_TH=20.00kΩ ⇒ I_B=17.00μA, I_C=2.543mA ⇒ V_C = V_CC − I_C R_C = 8.08 V.</details>

**DRILL-ELEC-0182** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100011₂ − 111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>28</strong> — 100011₂ = 35, 111₂ = 7 ⇒ 35 − 7 = 28.</details>

**DRILL-ELEC-0183** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.2 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>88.0</strong> — I_C,sat = (9−0.2)/1.2 = 7.333 mA ⇒ I_B,min = 0.0489 mA ⇒ R_B,max = (5−0.7)/0.0489 = 88.0 kΩ.</details>

**DRILL-ELEC-0184** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 330 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.67</strong> — V_i,min = V_Z(1 + R_S/R_L) = 17(1 + 330/1200) = 21.67 V.</details>

**DRILL-ELEC-0185** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 125 Ω, R_L = 1000 Ω, I_ZM = 56 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>26.12</strong> — V_i,min = 19.12 V; V_i,max = V_i,min + I_ZM R_S = 19.12 + 7.00 = 26.12 V.</details>

**DRILL-ELEC-0186** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 1000, V₁ = 295 μV, V₂ = 283 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>49.16</strong> — V_d = 12 μV, V_cm = 289.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 49.16 mV.</details>

**DRILL-ELEC-0187** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 660 Ω, V_in = 0.56 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.68</strong> — V_out = −(R_f/R₁)V_in = −(660/220)×0.56 = -1.68 V.</details>

**DRILL-ELEC-0188** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 89.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.29</strong> — r_ac = ηV_T / I = (1×26 mV)/(89.1 mA) = 0.29 Ω.</details>

**DRILL-ELEC-0189** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=60kΩ, R₂=20kΩ, R_C=2.7kΩ, R_E=3.3kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.19</strong> — V_TH=3.00V, R_TH=15.00kΩ ⇒ I_B=4.48μA, I_C=0.672mA ⇒ V_C = V_CC − I_C R_C = 10.19 V.</details>

**DRILL-ELEC-0190** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010101₂ − 1001111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>6</strong> — 1010101₂ = 85, 1001111₂ = 79 ⇒ 85 − 79 = 6.</details>

**DRILL-ELEC-0191** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 3.7 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>144.6</strong> — I_C,sat = (9−0.2)/3.7 = 2.378 mA ⇒ I_B,min = 0.0297 mA ⇒ R_B,max = (5−0.7)/0.0297 = 144.6 kΩ.</details>

**DRILL-ELEC-0192** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 23 V, R_S = 680 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>30.11</strong> — V_i,min = V_Z(1 + R_S/R_L) = 23(1 + 680/2200) = 30.11 V.</details>

**DRILL-ELEC-0193** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 470 Ω, R_L = 1000 Ω, I_ZM = 80 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>53.77</strong> — V_i,min = 16.17 V; V_i,max = V_i,min + I_ZM R_S = 16.17 + 37.60 = 53.77 V.</details>

**DRILL-ELEC-0194** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 200, V₁ = 172 μV, V₂ = 106 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>266.78</strong> — V_d = 66 μV, V_cm = 139.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 266.78 mV.</details>

**DRILL-ELEC-0195** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 900 Ω, V_in = 1.03 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-9.27</strong> — V_out = −(R_f/R₁)V_in = −(900/100)×1.03 = -9.27 V.</details>

**DRILL-ELEC-0196** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 58.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.44</strong> — r_ac = ηV_T / I = (1×26 mV)/(58.7 mA) = 0.44 Ω.</details>

**DRILL-ELEC-0197** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=80kΩ, R₂=20kΩ, R_C=4.4kΩ, R_E=4.0kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.62</strong> — V_TH=3.00V, R_TH=16.00kΩ ⇒ I_B=6.76μA, I_C=0.541mA ⇒ V_C = V_CC − I_C R_C = 12.62 V.</details>

**DRILL-ELEC-0198** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111001₂ − 1111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>42</strong> — 111001₂ = 57, 1111₂ = 15 ⇒ 57 − 15 = 42.</details>

**DRILL-ELEC-0199** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 2.5 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>58.5</strong> — I_C,sat = (12−0.2)/2.5 = 4.720 mA ⇒ I_B,min = 0.0393 mA ⇒ R_B,max = (3−0.7)/0.0393 = 58.5 kΩ.</details>

**DRILL-ELEC-0200** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 220 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>20.55</strong> — V_i,min = V_Z(1 + R_S/R_L) = 14(1 + 220/470) = 20.55 V.</details>

**DRILL-ELEC-0201** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 67 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>49.58</strong> — V_i,min = 18.09 V; V_i,max = V_i,min + I_ZM R_S = 18.09 + 31.49 = 49.58 V.</details>

**DRILL-ELEC-0202** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 500, V₁ = 248 μV, V₂ = 211 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>187.30</strong> — V_d = 37 μV, V_cm = 229.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 187.30 mV.</details>

**DRILL-ELEC-0203** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 500 Ω, V_in = 0.33 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.65</strong> — V_out = −(R_f/R₁)V_in = −(500/100)×0.33 = -1.65 V.</details>

**DRILL-ELEC-0204** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 74.0 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.70</strong> — r_ac = ηV_T / I = (2×26 mV)/(74.0 mA) = 0.70 Ω.</details>

**DRILL-ELEC-0205** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=40kΩ, R_C=4.5kΩ, R_E=2.1kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.86</strong> — V_TH=9.00V, R_TH=20.00kΩ ⇒ I_B=35.76μA, I_C=2.697mA ⇒ V_C = V_CC − I_C R_C = 5.86 V.</details>

**DRILL-ELEC-0206** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 101111₂ − 100011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>12</strong> — 101111₂ = 47, 100011₂ = 35 ⇒ 47 − 35 = 12.</details>

**DRILL-ELEC-0207** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 4.7 kΩ and C = 4.7 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.20</strong> — f₀ = 1/(2πRC) = 7204.8 Hz = 7.20 kHz.</details>

**DRILL-ELEC-0208** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 2.8 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>120.3</strong> — I_C,sat = (15−0.2)/2.8 = 5.286 mA ⇒ I_B,min = 0.0440 mA ⇒ R_B,max = (6−0.7)/0.0440 = 120.3 kΩ.</details>

**DRILL-ELEC-0209** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 23 V, R_S = 330 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>39.15</strong> — V_i,min = V_Z(1 + R_S/R_L) = 23(1 + 330/470) = 39.15 V.</details>

**DRILL-ELEC-0210** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 330 Ω, R_L = 470 Ω, I_ZM = 57 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>49.45</strong> — V_i,min = 30.64 V; V_i,max = V_i,min + I_ZM R_S = 30.64 + 18.81 = 49.45 V.</details>

**DRILL-ELEC-0211** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 200, V₁ = 241 μV, V₂ = 209 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>66.25</strong> — V_d = 32 μV, V_cm = 225.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 66.25 mV.</details>

**DRILL-ELEC-0212** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 9000 Ω, V_in = 1.1 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-9.90</strong> — V_out = −(R_f/R₁)V_in = −(9000/1000)×1.1 = -9.90 V.</details>

**DRILL-ELEC-0213** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 92.0 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.28</strong> — r_ac = ηV_T / I = (1×26 mV)/(92.0 mA) = 0.28 Ω.</details>

**DRILL-ELEC-0214** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=30kΩ, R_C=4.1kΩ, R_E=2.9kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.92</strong> — V_TH=4.62V, R_TH=23.08kΩ ⇒ I_B=12.39μA, I_C=1.239mA ⇒ V_C = V_CC − I_C R_C = 14.92 V.</details>

**DRILL-ELEC-0215** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1011000₂ − 1000011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>21</strong> — 1011000₂ = 88, 1000011₂ = 67 ⇒ 88 − 67 = 21.</details>

**DRILL-ELEC-0216** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 3.5 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>378.6</strong> — I_C,sat = (10−0.2)/3.5 = 2.800 mA ⇒ I_B,min = 0.0140 mA ⇒ R_B,max = (6−0.7)/0.0140 = 378.6 kΩ.</details>

**DRILL-ELEC-0217** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 21 V, R_S = 150 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>23.62</strong> — V_i,min = V_Z(1 + R_S/R_L) = 21(1 + 150/1200) = 23.62 V.</details>

**DRILL-ELEC-0218** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 125 Ω, R_L = 470 Ω, I_ZM = 39 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>20.07</strong> — V_i,min = 15.19 V; V_i,max = V_i,min + I_ZM R_S = 15.19 + 4.88 = 20.07 V.</details>

**DRILL-ELEC-0219** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 500, V₁ = 84 μV, V₂ = 41 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>43.12</strong> — V_d = 43 μV, V_cm = 62.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 43.12 mV.</details>

**DRILL-ELEC-0220** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 1760 Ω, V_in = 1.95 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-15.60</strong> — V_out = −(R_f/R₁)V_in = −(1760/220)×1.95 = -15.60 V.</details>

**DRILL-ELEC-0221** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 37.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.39</strong> — r_ac = ηV_T / I = (2×26 mV)/(37.3 mA) = 1.39 Ω.</details>

**DRILL-ELEC-0222** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=50kΩ, R_C=2.2kΩ, R_E=1.3kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.81</strong> — V_TH=10.00V, R_TH=22.22kΩ ⇒ I_B=72.93μA, I_C=5.086mA ⇒ V_C = V_CC − I_C R_C = 6.81 V.</details>

**DRILL-ELEC-0223** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111000₂ − 111011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-3</strong> — 111000₂ = 56, 111011₂ = 59 ⇒ 56 − 59 = -3.</details>

**DRILL-ELEC-0224** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 4.7 kΩ and C = 22 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.54</strong> — f₀ = 1/(2πRC) = 1539.2 Hz = 1.54 kHz.</details>

**DRILL-ELEC-0225** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.3 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>40.8</strong> — I_C,sat = (9−0.2)/1.3 = 6.769 mA ⇒ I_B,min = 0.0564 mA ⇒ R_B,max = (3−0.7)/0.0564 = 40.8 kΩ.</details>

**DRILL-ELEC-0226** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 220 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.20</strong> — V_i,min = V_Z(1 + R_S/R_L) = 10(1 + 220/1000) = 12.20 V.</details>

**DRILL-ELEC-0227** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 125 Ω, R_L = 470 Ω, I_ZM = 98 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.91</strong> — V_i,min = 12.66 V; V_i,max = V_i,min + I_ZM R_S = 12.66 + 12.25 = 24.91 V.</details>

**DRILL-ELEC-0228** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 100, V₁ = 169 μV, V₂ = 117 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>53.43</strong> — V_d = 52 μV, V_cm = 143.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 53.43 mV.</details>

**DRILL-ELEC-0229** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 4230 Ω, V_in = 0.24 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-2.16</strong> — V_out = −(R_f/R₁)V_in = −(4230/470)×0.24 = -2.16 V.</details>

**DRILL-ELEC-0230** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 68.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.38</strong> — r_ac = ηV_T / I = (1×26 mV)/(68.3 mA) = 0.38 Ω.</details>

**DRILL-ELEC-0231** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=80kΩ, R₂=30kΩ, R_C=3.7kΩ, R_E=1.1kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.31</strong> — V_TH=5.45V, R_TH=21.82kΩ ⇒ I_B=42.87μA, I_C=3.429mA ⇒ V_C = V_CC − I_C R_C = 7.31 V.</details>

**DRILL-ELEC-0232** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1000011₂ − 110001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>18</strong> — 1000011₂ = 67, 110001₂ = 49 ⇒ 67 − 49 = 18.</details>

**DRILL-ELEC-0233** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 10 kΩ and C = 4.7 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.39</strong> — f₀ = 1/(2πRC) = 3386.3 Hz = 3.39 kHz.</details>

**DRILL-ELEC-0234** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 3.3 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.6</strong> — I_C,sat = (15−0.2)/3.3 = 4.485 mA ⇒ I_B,min = 0.0897 mA ⇒ R_B,max = (3−0.7)/0.0897 = 25.6 kΩ.</details>

**DRILL-ELEC-0235** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 150 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.21</strong> — V_i,min = V_Z(1 + R_S/R_L) = 10(1 + 150/680) = 12.21 V.</details>

**DRILL-ELEC-0236** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 125 Ω, R_L = 1200 Ω, I_ZM = 77 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>22.88</strong> — V_i,min = 13.25 V; V_i,max = V_i,min + I_ZM R_S = 13.25 + 9.62 = 22.88 V.</details>

**DRILL-ELEC-0237** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 1000, V₁ = 223 μV, V₂ = 208 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>152.16</strong> — V_d = 15 μV, V_cm = 215.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 152.16 mV.</details>

**DRILL-ELEC-0238** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 5000 Ω, V_in = 1.57 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-7.85</strong> — V_out = −(R_f/R₁)V_in = −(5000/1000)×1.57 = -7.85 V.</details>

**DRILL-ELEC-0239** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 50.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.03</strong> — r_ac = ηV_T / I = (2×26 mV)/(50.4 mA) = 1.03 Ω.</details>

**DRILL-ELEC-0240** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=60kΩ, R₂=50kΩ, R_C=2.1kΩ, R_E=3.7kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.86</strong> — V_TH=6.82V, R_TH=27.27kΩ ⇒ I_B=18.71μA, I_C=1.497mA ⇒ V_C = V_CC − I_C R_C = 11.86 V.</details>

**DRILL-ELEC-0241** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100011₂ − 1000001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-30</strong> — 100011₂ = 35, 1000001₂ = 65 ⇒ 35 − 65 = -30.</details>

**DRILL-ELEC-0242** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 47 kΩ and C = 2.2 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.54</strong> — f₀ = 1/(2πRC) = 1539.2 Hz = 1.54 kHz.</details>

**DRILL-ELEC-0243** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 4.5 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>101.1</strong> — I_C,sat = (12−0.2)/4.5 = 2.622 mA ⇒ I_B,min = 0.0524 mA ⇒ R_B,max = (6−0.7)/0.0524 = 101.1 kΩ.</details>

**DRILL-ELEC-0244** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 220 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>18.30</strong> — V_i,min = V_Z(1 + R_S/R_L) = 15(1 + 220/1000) = 18.30 V.</details>

**DRILL-ELEC-0245** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 81 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>56.16</strong> — V_i,min = 18.09 V; V_i,max = V_i,min + I_ZM R_S = 18.09 + 38.07 = 56.16 V.</details>

**DRILL-ELEC-0246** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 1000, V₁ = 269 μV, V₂ = 232 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>372.50</strong> — V_d = 37 μV, V_cm = 250.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 372.50 mV.</details>

**DRILL-ELEC-0247** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 1680 Ω, V_in = 1.26 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-17.64</strong> — V_out = −(R_f/R₁)V_in = −(1680/120)×1.26 = -17.64 V.</details>

**DRILL-ELEC-0248** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 21.8 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.19</strong> — r_ac = ηV_T / I = (1×26 mV)/(21.8 mA) = 1.19 Ω.</details>

**DRILL-ELEC-0249** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=20kΩ, R_C=2.2kΩ, R_E=3.4kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.73</strong> — V_TH=6.00V, R_TH=13.33kΩ ⇒ I_B=14.86μA, I_C=1.486mA ⇒ V_C = V_CC − I_C R_C = 14.73 V.</details>

**DRILL-ELEC-0250** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1111₂ − 1010000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-65</strong> — 1111₂ = 15, 1010000₂ = 80 ⇒ 15 − 80 = -65.</details>

**DRILL-ELEC-0251** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 10 kΩ and C = 100 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.16</strong> — f₀ = 1/(2πRC) = 159.2 Hz = 0.16 kHz.</details>

**DRILL-ELEC-0252** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 4.5 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>80.6</strong> — I_C,sat = (15−0.2)/4.5 = 3.289 mA ⇒ I_B,min = 0.0658 mA ⇒ R_B,max = (6−0.7)/0.0658 = 80.6 kΩ.</details>

**DRILL-ELEC-0253** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 23 V, R_S = 150 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.57</strong> — V_i,min = V_Z(1 + R_S/R_L) = 23(1 + 150/2200) = 24.57 V.</details>

**DRILL-ELEC-0254** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 330 Ω, R_L = 470 Ω, I_ZM = 43 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.62</strong> — V_i,min = 20.43 V; V_i,max = V_i,min + I_ZM R_S = 20.43 + 14.19 = 34.62 V.</details>

**DRILL-ELEC-0255** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 500, V₁ = 286 μV, V₂ = 235 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>206.08</strong> — V_d = 51 μV, V_cm = 260.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 206.08 mV.</details>

**DRILL-ELEC-0256** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1000 Ω, V_in = 0.33 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.30</strong> — V_out = −(R_f/R₁)V_in = −(1000/100)×0.33 = -3.30 V.</details>

**DRILL-ELEC-0257** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 69.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.38</strong> — r_ac = ηV_T / I = (1×26 mV)/(69.1 mA) = 0.38 Ω.</details>

**DRILL-ELEC-0258** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=50kΩ, R_C=3.7kΩ, R_E=1.0kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.71</strong> — V_TH=4.00V, R_TH=33.33kΩ ⇒ I_B=14.08μA, I_C=2.511mA ⇒ V_C = V_CC − I_C R_C = 2.71 V.</details>

**DRILL-ELEC-0259** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1011001₂ − 100010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>55</strong> — 1011001₂ = 89, 100010₂ = 34 ⇒ 89 − 34 = 55.</details>

**DRILL-ELEC-0260** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 47 kΩ and C = 4.7 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.72</strong> — f₀ = 1/(2πRC) = 720.5 Hz = 0.72 kHz.</details>

**DRILL-ELEC-0261** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 2.1 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>48.8</strong> — I_C,sat = (15−0.2)/2.1 = 7.048 mA ⇒ I_B,min = 0.0881 mA ⇒ R_B,max = (5−0.7)/0.0881 = 48.8 kΩ.</details>

**DRILL-ELEC-0262** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 24 V, R_S = 100 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>27.53</strong> — V_i,min = V_Z(1 + R_S/R_L) = 24(1 + 100/680) = 27.53 V.</details>

**DRILL-ELEC-0263** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 220 Ω, R_L = 680 Ω, I_ZM = 86 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>40.10</strong> — V_i,min = 21.18 V; V_i,max = V_i,min + I_ZM R_S = 21.18 + 18.92 = 40.10 V.</details>

**DRILL-ELEC-0264** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 500, V₁ = 167 μV, V₂ = 136 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>156.52</strong> — V_d = 31 μV, V_cm = 151.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 156.52 mV.</details>

**DRILL-ELEC-0265** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 200 Ω, V_in = 0.38 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.76</strong> — V_out = −(R_f/R₁)V_in = −(200/100)×0.38 = -0.76 V.</details>

**DRILL-ELEC-0266** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 41.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.25</strong> — r_ac = ηV_T / I = (2×26 mV)/(41.7 mA) = 1.25 Ω.</details>

**DRILL-ELEC-0267** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=80kΩ, R₂=50kΩ, R_C=4.8kΩ, R_E=1.8kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.42</strong> — V_TH=4.62V, R_TH=30.77kΩ ⇒ I_B=9.97μA, I_C=1.788mA ⇒ V_C = V_CC − I_C R_C = 3.42 V.</details>

**DRILL-ELEC-0268** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110010₂ − 11000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>90</strong> — 1110010₂ = 114, 11000₂ = 24 ⇒ 114 − 24 = 90.</details>

**DRILL-ELEC-0269** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 2 kΩ and C = 4.7 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.93</strong> — f₀ = 1/(2πRC) = 16931.4 Hz = 16.93 kHz.</details>

**DRILL-ELEC-0270** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.7 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>31.9</strong> — I_C,sat = (10−0.2)/1.7 = 5.765 mA ⇒ I_B,min = 0.0721 mA ⇒ R_B,max = (3−0.7)/0.0721 = 31.9 kΩ.</details>

**DRILL-ELEC-0271** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 150 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.75</strong> — V_i,min = V_Z(1 + R_S/R_L) = 6(1 + 150/1200) = 6.75 V.</details>

**DRILL-ELEC-0272** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 83 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>51.15</strong> — V_i,min = 23.76 V; V_i,max = V_i,min + I_ZM R_S = 23.76 + 27.39 = 51.15 V.</details>

**DRILL-ELEC-0273** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 50, V₁ = 235 μV, V₂ = 206 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>66.82</strong> — V_d = 29 μV, V_cm = 220.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 66.82 mV.</details>

**DRILL-ELEC-0274** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 300 Ω, V_in = 0.87 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-2.61</strong> — V_out = −(R_f/R₁)V_in = −(300/100)×0.87 = -2.61 V.</details>

**DRILL-ELEC-0275** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 26.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.00</strong> — r_ac = ηV_T / I = (1×26 mV)/(26.1 mA) = 1.00 Ω.</details>

**DRILL-ELEC-0276** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=40kΩ, R₂=30kΩ, R_C=2.7kΩ, R_E=2.1kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.06</strong> — V_TH=6.43V, R_TH=17.14kΩ ⇒ I_B=17.14μA, I_C=2.571mA ⇒ V_C = V_CC − I_C R_C = 8.06 V.</details>

**DRILL-ELEC-0277** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101101₂ − 101110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>63</strong> — 1101101₂ = 109, 101110₂ = 46 ⇒ 109 − 46 = 63.</details>

**DRILL-ELEC-0278** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 4.7 kΩ and C = 100 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.34</strong> — f₀ = 1/(2πRC) = 338.6 Hz = 0.34 kHz.</details>

**DRILL-ELEC-0279** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 2.6 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>46.6</strong> — I_C,sat = (15−0.2)/2.6 = 5.692 mA ⇒ I_B,min = 0.1138 mA ⇒ R_B,max = (6−0.7)/0.1138 = 46.6 kΩ.</details>

**DRILL-ELEC-0280** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 220 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>22.02</strong> — V_i,min = V_Z(1 + R_S/R_L) = 15(1 + 220/470) = 22.02 V.</details>

**DRILL-ELEC-0281** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 330 Ω, R_L = 470 Ω, I_ZM = 56 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>32.10</strong> — V_i,min = 13.62 V; V_i,max = V_i,min + I_ZM R_S = 13.62 + 18.48 = 32.10 V.</details>

**DRILL-ELEC-0282** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 500, V₁ = 269 μV, V₂ = 242 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>275.11</strong> — V_d = 27 μV, V_cm = 255.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 275.11 mV.</details>

**DRILL-ELEC-0283** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 4000 Ω, V_in = 0.63 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-2.52</strong> — V_out = −(R_f/R₁)V_in = −(4000/1000)×0.63 = -2.52 V.</details>

**DRILL-ELEC-0284** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 12.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.09</strong> — r_ac = ηV_T / I = (2×26 mV)/(12.7 mA) = 4.09 Ω.</details>

**DRILL-ELEC-0285** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=50kΩ, R_C=4.8kΩ, R_E=1.2kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.56</strong> — V_TH=4.00V, R_TH=33.33kΩ ⇒ I_B=12.02μA, I_C=1.967mA ⇒ V_C = V_CC − I_C R_C = 2.56 V.</details>

**DRILL-ELEC-0286** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110111₂ − 111111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>56</strong> — 1110111₂ = 119, 111111₂ = 63 ⇒ 119 − 63 = 56.</details>

**DRILL-ELEC-0287** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 4.1 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>298.8</strong> — I_C,sat = (12−0.2)/4.1 = 2.878 mA ⇒ I_B,min = 0.0144 mA ⇒ R_B,max = (5−0.7)/0.0144 = 298.8 kΩ.</details>

**DRILL-ELEC-0288** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 21 V, R_S = 330 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.15</strong> — V_i,min = V_Z(1 + R_S/R_L) = 21(1 + 330/2200) = 24.15 V.</details>

**DRILL-ELEC-0289** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 220 Ω, R_L = 680 Ω, I_ZM = 36 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>27.77</strong> — V_i,min = 19.85 V; V_i,max = V_i,min + I_ZM R_S = 19.85 + 7.92 = 27.77 V.</details>

**DRILL-ELEC-0290** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 500, V₁ = 259 μV, V₂ = 220 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>394.79</strong> — V_d = 39 μV, V_cm = 239.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 394.79 mV.</details>

**DRILL-ELEC-0291** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 12000 Ω, V_in = 0.32 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.84</strong> — V_out = −(R_f/R₁)V_in = −(12000/1000)×0.32 = -3.84 V.</details>

**DRILL-ELEC-0292** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 90.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.58</strong> — r_ac = ηV_T / I = (2×26 mV)/(90.4 mA) = 0.58 Ω.</details>

**DRILL-ELEC-0293** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=50kΩ, R_C=3.1kΩ, R_E=2.4kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.97</strong> — V_TH=10.00V, R_TH=22.22kΩ ⇒ I_B=24.18μA, I_C=3.236mA ⇒ V_C = V_CC − I_C R_C = 7.97 V.</details>

**DRILL-ELEC-0294** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 101010₂ − 10011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>23</strong> — 101010₂ = 42, 10011₂ = 19 ⇒ 42 − 19 = 23.</details>

**DRILL-ELEC-0295** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.2 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>37.6</strong> — I_C,sat = (9−0.2)/1.2 = 7.333 mA ⇒ I_B,min = 0.0611 mA ⇒ R_B,max = (3−0.7)/0.0611 = 37.6 kΩ.</details>

**DRILL-ELEC-0296** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 60 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>40.59</strong> — V_i,min = 20.79 V; V_i,max = V_i,min + I_ZM R_S = 20.79 + 19.80 = 40.59 V.</details>

**DRILL-ELEC-0297** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 50, V₁ = 227 μV, V₂ = 203 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>56.60</strong> — V_d = 24 μV, V_cm = 215.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 56.60 mV.</details>

**DRILL-ELEC-0298** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 940 Ω, V_in = 0.59 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.18</strong> — V_out = −(R_f/R₁)V_in = −(940/470)×0.59 = -1.18 V.</details>

**DRILL-ELEC-0299** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 40.0 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.65</strong> — r_ac = ηV_T / I = (1×26 mV)/(40.0 mA) = 0.65 Ω.</details>

**DRILL-ELEC-0300** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=80kΩ, R₂=30kΩ, R_C=5.0kΩ, R_E=1.7kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.92</strong> — V_TH=5.45V, R_TH=21.82kΩ ⇒ I_B=13.08μA, I_C=2.616mA ⇒ V_C = V_CC − I_C R_C = 6.92 V.</details>

**DRILL-ELEC-0301** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 11000₂ − 100000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-8</strong> — 11000₂ = 24, 100000₂ = 32 ⇒ 24 − 32 = -8.</details>

**DRILL-ELEC-0302** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 47 kΩ and C = 22 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.15</strong> — f₀ = 1/(2πRC) = 153.9 Hz = 0.15 kHz.</details>

**DRILL-ELEC-0303** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 3.7 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>107.9</strong> — I_C,sat = (12−0.2)/3.7 = 3.189 mA ⇒ I_B,min = 0.0399 mA ⇒ R_B,max = (5−0.7)/0.0399 = 107.9 kΩ.</details>

**DRILL-ELEC-0304** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 330 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.50</strong> — V_i,min = V_Z(1 + R_S/R_L) = 20(1 + 330/1200) = 25.50 V.</details>

**DRILL-ELEC-0305** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 220 Ω, R_L = 470 Ω, I_ZM = 43 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>38.82</strong> — V_i,min = 29.36 V; V_i,max = V_i,min + I_ZM R_S = 29.36 + 9.46 = 38.82 V.</details>

**DRILL-ELEC-0306** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 200, V₁ = 208 μV, V₂ = 157 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>207.65</strong> — V_d = 51 μV, V_cm = 182.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 207.65 mV.</details>

**DRILL-ELEC-0307** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 440 Ω, V_in = 0.89 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.78</strong> — V_out = −(R_f/R₁)V_in = −(440/220)×0.89 = -1.78 V.</details>

**DRILL-ELEC-0308** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 74.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.35</strong> — r_ac = ηV_T / I = (1×26 mV)/(74.1 mA) = 0.35 Ω.</details>

**DRILL-ELEC-0309** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=60kΩ, R₂=30kΩ, R_C=3.9kΩ, R_E=2.2kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.23</strong> — V_TH=5.00V, R_TH=20.00kΩ ⇒ I_B=21.70μA, I_C=1.736mA ⇒ V_C = V_CC − I_C R_C = 8.23 V.</details>

**DRILL-ELEC-0310** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 10010₂ − 11011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-9</strong> — 10010₂ = 18, 11011₂ = 27 ⇒ 18 − 27 = -9.</details>

**DRILL-ELEC-0311** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.1 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.1</strong> — I_C,sat = (10−0.2)/1.1 = 8.909 mA ⇒ I_B,min = 0.1782 mA ⇒ R_B,max = (5−0.7)/0.1782 = 24.1 kΩ.</details>

**DRILL-ELEC-0312** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 100 Ω, R_L = 680 Ω, I_ZM = 99 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>27.11</strong> — V_i,min = 17.21 V; V_i,max = V_i,min + I_ZM R_S = 17.21 + 9.90 = 27.11 V.</details>

**DRILL-ELEC-0313** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 50, V₁ = 206 μV, V₂ = 150 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>59.56</strong> — V_d = 56 μV, V_cm = 178.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 59.56 mV.</details>

**DRILL-ELEC-0314** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 1540 Ω, V_in = 1.9 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-13.30</strong> — V_out = −(R_f/R₁)V_in = −(1540/220)×1.9 = -13.30 V.</details>

**DRILL-ELEC-0315** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 27.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.92</strong> — r_ac = ηV_T / I = (2×26 mV)/(27.1 mA) = 1.92 Ω.</details>

**DRILL-ELEC-0316** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=60kΩ, R₂=50kΩ, R_C=2.8kΩ, R_E=2.7kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.65</strong> — V_TH=8.18V, R_TH=27.27kΩ ⇒ I_B=13.13μA, I_C=2.625mA ⇒ V_C = V_CC − I_C R_C = 10.65 V.</details>

**DRILL-ELEC-0317** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 10100₂ − 110111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-35</strong> — 10100₂ = 20, 110111₂ = 55 ⇒ 20 − 55 = -35.</details>

**DRILL-ELEC-0318** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 4.0 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>114.6</strong> — I_C,sat = (15−0.2)/4.0 = 3.700 mA ⇒ I_B,min = 0.0462 mA ⇒ R_B,max = (6−0.7)/0.0462 = 114.6 kΩ.</details>

**DRILL-ELEC-0319** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 470 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>23.52</strong> — V_i,min = V_Z(1 + R_S/R_L) = 16(1 + 470/1000) = 23.52 V.</details>

**DRILL-ELEC-0320** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 5 V, R_S = 100 Ω, R_L = 470 Ω, I_ZM = 42 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.26</strong> — V_i,min = 6.06 V; V_i,max = V_i,min + I_ZM R_S = 6.06 + 4.20 = 10.26 V.</details>

**DRILL-ELEC-0321** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 500, V₁ = 223 μV, V₂ = 183 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>404.06</strong> — V_d = 40 μV, V_cm = 203.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 404.06 mV.</details>

**DRILL-ELEC-0322** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 6110 Ω, V_in = 0.95 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-12.35</strong> — V_out = −(R_f/R₁)V_in = −(6110/470)×0.95 = -12.35 V.</details>

**DRILL-ELEC-0323** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 82.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.63</strong> — r_ac = ηV_T / I = (2×26 mV)/(82.5 mA) = 0.63 Ω.</details>

**DRILL-ELEC-0324** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=80kΩ, R₂=40kΩ, R_C=3.0kΩ, R_E=2.3kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.02</strong> — V_TH=5.00V, R_TH=26.67kΩ ⇒ I_B=16.60μA, I_C=1.660mA ⇒ V_C = V_CC − I_C R_C = 10.02 V.</details>

**DRILL-ELEC-0325** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100100₂ − 111001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-21</strong> — 100100₂ = 36, 111001₂ = 57 ⇒ 36 − 57 = -21.</details>

**DRILL-ELEC-0326** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 10 kΩ and C = 1 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.92</strong> — f₀ = 1/(2πRC) = 15915.5 Hz = 15.92 kHz.</details>

**DRILL-ELEC-0327** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 0.6 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.2</strong> — I_C,sat = (15−0.2)/0.6 = 24.667 mA ⇒ I_B,min = 0.3083 mA ⇒ R_B,max = (6−0.7)/0.3083 = 17.2 kΩ.</details>

**DRILL-ELEC-0328** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 21 V, R_S = 150 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.15</strong> — V_i,min = V_Z(1 + R_S/R_L) = 21(1 + 150/1000) = 24.15 V.</details>

**DRILL-ELEC-0329** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 125 Ω, R_L = 680 Ω, I_ZM = 80 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>27.76</strong> — V_i,min = 17.76 V; V_i,max = V_i,min + I_ZM R_S = 17.76 + 10.00 = 27.76 V.</details>

**DRILL-ELEC-0330** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 500, V₁ = 147 μV, V₂ = 78 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>69.23</strong> — V_d = 69 μV, V_cm = 112.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 69.23 mV.</details>

**DRILL-ELEC-0331** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 14000 Ω, V_in = 1.77 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-24.78</strong> — V_out = −(R_f/R₁)V_in = −(14000/1000)×1.77 = -24.78 V.</details>

**DRILL-ELEC-0332** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 45.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.15</strong> — r_ac = ηV_T / I = (2×26 mV)/(45.1 mA) = 1.15 Ω.</details>

**DRILL-ELEC-0333** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=100kΩ, R₂=50kΩ, R_C=3.3kΩ, R_E=2.0kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.97</strong> — V_TH=5.00V, R_TH=33.33kΩ ⇒ I_B=18.27μA, I_C=1.827mA ⇒ V_C = V_CC − I_C R_C = 8.97 V.</details>

**DRILL-ELEC-0334** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 11000₂ − 1001001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-49</strong> — 11000₂ = 24, 1001001₂ = 73 ⇒ 24 − 73 = -49.</details>

**DRILL-ELEC-0335** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 47 kΩ and C = 1 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.39</strong> — f₀ = 1/(2πRC) = 3386.3 Hz = 3.39 kHz.</details>

**DRILL-ELEC-0336** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 4.1 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>192.4</strong> — I_C,sat = (10−0.2)/4.1 = 2.390 mA ⇒ I_B,min = 0.0120 mA ⇒ R_B,max = (3−0.7)/0.0120 = 192.4 kΩ.</details>

**DRILL-ELEC-0337** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 100 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.06</strong> — V_i,min = V_Z(1 + R_S/R_L) = 14(1 + 100/680) = 16.06 V.</details>

**DRILL-ELEC-0338** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 330 Ω, R_L = 1000 Ω, I_ZM = 87 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>46.00</strong> — V_i,min = 17.29 V; V_i,max = V_i,min + I_ZM R_S = 17.29 + 28.71 = 46.00 V.</details>

**DRILL-ELEC-0339** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 500, V₁ = 260 μV, V₂ = 222 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>153.93</strong> — V_d = 38 μV, V_cm = 241.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 153.93 mV.</details>

**DRILL-ELEC-0340** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 5170 Ω, V_in = 1.56 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-17.16</strong> — V_out = −(R_f/R₁)V_in = −(5170/470)×1.56 = -17.16 V.</details>

**DRILL-ELEC-0341** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 12.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.30</strong> — r_ac = ηV_T / I = (2×26 mV)/(12.1 mA) = 4.30 Ω.</details>

**DRILL-ELEC-0342** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=40kΩ, R₂=20kΩ, R_C=4.1kΩ, R_E=1.5kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.50</strong> — V_TH=6.67V, R_TH=13.33kΩ ⇒ I_B=18.95μA, I_C=3.536mA ⇒ V_C = V_CC − I_C R_C = 5.50 V.</details>

**DRILL-ELEC-0343** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111111₂ − 10110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>41</strong> — 111111₂ = 63, 10110₂ = 22 ⇒ 63 − 22 = 41.</details>

**DRILL-ELEC-0344** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 2.0 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>60.2</strong> — I_C,sat = (9−0.2)/2.0 = 4.400 mA ⇒ I_B,min = 0.0880 mA ⇒ R_B,max = (6−0.7)/0.0880 = 60.2 kΩ.</details>

**DRILL-ELEC-0345** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 330 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.27</strong> — V_i,min = V_Z(1 + R_S/R_L) = 19(1 + 330/1000) = 25.27 V.</details>

**DRILL-ELEC-0346** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 94 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>41.42</strong> — V_i,min = 10.40 V; V_i,max = V_i,min + I_ZM R_S = 10.40 + 31.02 = 41.42 V.</details>

**DRILL-ELEC-0347** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 50, V₁ = 209 μV, V₂ = 187 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>259.60</strong> — V_d = 22 μV, V_cm = 198.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 259.60 mV.</details>

**DRILL-ELEC-0348** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 3300 Ω, V_in = 1.21 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-18.15</strong> — V_out = −(R_f/R₁)V_in = −(3300/220)×1.21 = -18.15 V.</details>

**DRILL-ELEC-0349** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 33.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.78</strong> — r_ac = ηV_T / I = (1×26 mV)/(33.3 mA) = 0.78 Ω.</details>

**DRILL-ELEC-0350** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=30kΩ, R_C=4.2kΩ, R_E=3.0kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.96</strong> — V_TH=4.62V, R_TH=23.08kΩ ⇒ I_B=12.01μA, I_C=1.201mA ⇒ V_C = V_CC − I_C R_C = 14.96 V.</details>

**DRILL-ELEC-0351** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 11010₂ − 111011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-33</strong> — 11010₂ = 26, 111011₂ = 59 ⇒ 26 − 59 = -33.</details>

**DRILL-ELEC-0352** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 1.6 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>37.2</strong> — I_C,sat = (15−0.2)/1.6 = 9.250 mA ⇒ I_B,min = 0.1156 mA ⇒ R_B,max = (5−0.7)/0.1156 = 37.2 kΩ.</details>

**DRILL-ELEC-0353** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 150 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>20.30</strong> — V_i,min = V_Z(1 + R_S/R_L) = 19(1 + 150/2200) = 20.30 V.</details>

**DRILL-ELEC-0354** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 330 Ω, R_L = 470 Ω, I_ZM = 50 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>43.73</strong> — V_i,min = 27.23 V; V_i,max = V_i,min + I_ZM R_S = 27.23 + 16.50 = 43.73 V.</details>

**DRILL-ELEC-0355** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 1000, V₁ = 211 μV, V₂ = 144 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>335.89</strong> — V_d = 67 μV, V_cm = 177.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 335.89 mV.</details>

**DRILL-ELEC-0356** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 500 Ω, V_in = 1.77 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.85</strong> — V_out = −(R_f/R₁)V_in = −(500/100)×1.77 = -8.85 V.</details>

**DRILL-ELEC-0357** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 10.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.48</strong> — r_ac = ηV_T / I = (1×26 mV)/(10.5 mA) = 2.48 Ω.</details>

**DRILL-ELEC-0358** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=30kΩ, R_C=4.2kΩ, R_E=2.5kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.84</strong> — V_TH=7.71V, R_TH=17.14kΩ ⇒ I_B=17.77μA, I_C=2.657mA ⇒ V_C = V_CC − I_C R_C = 6.84 V.</details>

**DRILL-ELEC-0359** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010101₂ − 111000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>29</strong> — 1010101₂ = 85, 111000₂ = 56 ⇒ 85 − 56 = 29.</details>

**DRILL-ELEC-0360** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 2.9 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>104.2</strong> — I_C,sat = (12−0.2)/2.9 = 4.069 mA ⇒ I_B,min = 0.0509 mA ⇒ R_B,max = (6−0.7)/0.0509 = 104.2 kΩ.</details>

**DRILL-ELEC-0361** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 680 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>26.18</strong> — V_i,min = V_Z(1 + R_S/R_L) = 20(1 + 680/2200) = 26.18 V.</details>

**DRILL-ELEC-0362** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 330 Ω, R_L = 470 Ω, I_ZM = 56 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>44.01</strong> — V_i,min = 25.53 V; V_i,max = V_i,min + I_ZM R_S = 25.53 + 18.48 = 44.01 V.</details>

**DRILL-ELEC-0363** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 1000, V₁ = 291 μV, V₂ = 276 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.28</strong> — V_d = 15 μV, V_cm = 283.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 15.28 mV.</details>

**DRILL-ELEC-0364** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 840 Ω, V_in = 1.64 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-11.48</strong> — V_out = −(R_f/R₁)V_in = −(840/120)×1.64 = -11.48 V.</details>

**DRILL-ELEC-0365** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 90.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.29</strong> — r_ac = ηV_T / I = (1×26 mV)/(90.7 mA) = 0.29 Ω.</details>

**DRILL-ELEC-0366** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=60kΩ, R₂=20kΩ, R_C=3.0kΩ, R_E=1.6kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.97</strong> — V_TH=3.00V, R_TH=15.00kΩ ⇒ I_B=8.96μA, I_C=1.345mA ⇒ V_C = V_CC − I_C R_C = 7.97 V.</details>

**DRILL-ELEC-0367** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 11000₂ − 10010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>6</strong> — 11000₂ = 24, 10010₂ = 18 ⇒ 24 − 18 = 6.</details>

**DRILL-ELEC-0368** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 47 kΩ and C = 10 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.34</strong> — f₀ = 1/(2πRC) = 338.6 Hz = 0.34 kHz.</details>

**DRILL-ELEC-0369** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.2 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>108.4</strong> — I_C,sat = (9−0.2)/1.2 = 7.333 mA ⇒ I_B,min = 0.0489 mA ⇒ R_B,max = (6−0.7)/0.0489 = 108.4 kΩ.</details>

**DRILL-ELEC-0370** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 21 V, R_S = 680 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>32.90</strong> — V_i,min = V_Z(1 + R_S/R_L) = 21(1 + 680/1200) = 32.90 V.</details>

**DRILL-ELEC-0371** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 125 Ω, R_L = 680 Ω, I_ZM = 48 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>20.21</strong> — V_i,min = 14.21 V; V_i,max = V_i,min + I_ZM R_S = 14.21 + 6.00 = 20.21 V.</details>

**DRILL-ELEC-0372** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 500, V₁ = 277 μV, V₂ = 219 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>58.50</strong> — V_d = 58 μV, V_cm = 248.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 58.50 mV.</details>

**DRILL-ELEC-0373** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 200 Ω, V_in = 0.65 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.30</strong> — V_out = −(R_f/R₁)V_in = −(200/100)×0.65 = -1.30 V.</details>

**DRILL-ELEC-0374** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 59.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.87</strong> — r_ac = ηV_T / I = (2×26 mV)/(59.7 mA) = 0.87 Ω.</details>

**DRILL-ELEC-0375** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=50kΩ, R_C=4.6kΩ, R_E=2.1kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.82</strong> — V_TH=4.00V, R_TH=33.33kΩ ⇒ I_B=13.45μA, I_C=1.345mA ⇒ V_C = V_CC − I_C R_C = 5.82 V.</details>

**DRILL-ELEC-0376** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101010₂ − 1110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>92</strong> — 1101010₂ = 106, 1110₂ = 14 ⇒ 106 − 14 = 92.</details>

**DRILL-ELEC-0377** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.9 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>44.6</strong> — I_C,sat = (10−0.2)/1.9 = 5.158 mA ⇒ I_B,min = 0.0516 mA ⇒ R_B,max = (3−0.7)/0.0516 = 44.6 kΩ.</details>

**DRILL-ELEC-0378** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 5 V, R_S = 220 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.10</strong> — V_i,min = V_Z(1 + R_S/R_L) = 5(1 + 220/1000) = 6.10 V.</details>

**DRILL-ELEC-0379** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 100 Ω, R_L = 470 Ω, I_ZM = 65 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>30.76</strong> — V_i,min = 24.26 V; V_i,max = V_i,min + I_ZM R_S = 24.26 + 6.50 = 30.76 V.</details>

**DRILL-ELEC-0380** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 500, V₁ = 168 μV, V₂ = 128 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>80.59</strong> — V_d = 40 μV, V_cm = 148.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 80.59 mV.</details>

**DRILL-ELEC-0381** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 480 Ω, V_in = 0.44 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.76</strong> — V_out = −(R_f/R₁)V_in = −(480/120)×0.44 = -1.76 V.</details>

**DRILL-ELEC-0382** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 67.9 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.38</strong> — r_ac = ηV_T / I = (1×26 mV)/(67.9 mA) = 0.38 Ω.</details>

**DRILL-ELEC-0383** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=80kΩ, R₂=30kΩ, R_C=4.2kΩ, R_E=2.3kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.21</strong> — V_TH=4.09V, R_TH=21.82kΩ ⇒ I_B=9.19μA, I_C=1.378mA ⇒ V_C = V_CC − I_C R_C = 9.21 V.</details>

**DRILL-ELEC-0384** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110010₂ − 111010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>56</strong> — 1110010₂ = 114, 111010₂ = 58 ⇒ 114 − 58 = 56.</details>

**DRILL-ELEC-0385** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 22 kΩ and C = 22 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.33</strong> — f₀ = 1/(2πRC) = 328.8 Hz = 0.33 kHz.</details>

**DRILL-ELEC-0386** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 3.9 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>350.3</strong> — I_C,sat = (12−0.2)/3.9 = 3.026 mA ⇒ I_B,min = 0.0151 mA ⇒ R_B,max = (6−0.7)/0.0151 = 350.3 kΩ.</details>

**DRILL-ELEC-0387** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 220 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.57</strong> — V_i,min = V_Z(1 + R_S/R_L) = 14(1 + 220/1200) = 16.57 V.</details>

**DRILL-ELEC-0388** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 99 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>41.58</strong> — V_i,min = 8.91 V; V_i,max = V_i,min + I_ZM R_S = 8.91 + 32.67 = 41.58 V.</details>

**DRILL-ELEC-0389** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 100, V₁ = 230 μV, V₂ = 201 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>311.55</strong> — V_d = 29 μV, V_cm = 215.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 311.55 mV.</details>

**DRILL-ELEC-0390** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 960 Ω, V_in = 0.59 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-4.72</strong> — V_out = −(R_f/R₁)V_in = −(960/120)×0.59 = -4.72 V.</details>

**DRILL-ELEC-0391** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 73.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.71</strong> — r_ac = ηV_T / I = (2×26 mV)/(73.2 mA) = 0.71 Ω.</details>

**DRILL-ELEC-0392** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=60kΩ, R₂=50kΩ, R_C=1.7kΩ, R_E=1.6kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.70</strong> — V_TH=6.82V, R_TH=27.27kΩ ⇒ I_B=39.00μA, I_C=3.120mA ⇒ V_C = V_CC − I_C R_C = 9.70 V.</details>

**DRILL-ELEC-0393** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101011₂ − 1000011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>40</strong> — 1101011₂ = 107, 1000011₂ = 67 ⇒ 107 − 67 = 40.</details>

**DRILL-ELEC-0394** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 2.2 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>59.5</strong> — I_C,sat = (10−0.2)/2.2 = 4.455 mA ⇒ I_B,min = 0.0891 mA ⇒ R_B,max = (6−0.7)/0.0891 = 59.5 kΩ.</details>

**DRILL-ELEC-0395** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 150 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.55</strong> — V_i,min = V_Z(1 + R_S/R_L) = 8(1 + 150/470) = 10.55 V.</details>

**DRILL-ELEC-0396** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 100 Ω, R_L = 1000 Ω, I_ZM = 78 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.30</strong> — V_i,min = 16.50 V; V_i,max = V_i,min + I_ZM R_S = 16.50 + 7.80 = 24.30 V.</details>

**DRILL-ELEC-0397** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 500, V₁ = 252 μV, V₂ = 185 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>337.19</strong> — V_d = 67 μV, V_cm = 218.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 337.19 mV.</details>

**DRILL-ELEC-0398** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 1320 Ω, V_in = 0.84 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-9.24</strong> — V_out = −(R_f/R₁)V_in = −(1320/120)×0.84 = -9.24 V.</details>

**DRILL-ELEC-0399** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 85.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.61</strong> — r_ac = ηV_T / I = (2×26 mV)/(85.4 mA) = 0.61 Ω.</details>

**DRILL-ELEC-0400** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=40kΩ, R₂=40kΩ, R_C=2.9kΩ, R_E=1.8kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.78</strong> — V_TH=10.00V, R_TH=20.00kΩ ⇒ I_B=46.09μA, I_C=4.213mA ⇒ V_C = V_CC − I_C R_C = 7.78 V.</details>

**DRILL-ELEC-0401** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110001₂ − 110101₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>60</strong> — 1110001₂ = 113, 110101₂ = 53 ⇒ 113 − 53 = 60.</details>

**DRILL-ELEC-0402** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 4.7 kΩ and C = 1 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>33.86</strong> — f₀ = 1/(2πRC) = 33862.8 Hz = 33.86 kHz.</details>

**DRILL-ELEC-0403** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 3.7 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>36.1</strong> — I_C,sat = (12−0.2)/3.7 = 3.189 mA ⇒ I_B,min = 0.0638 mA ⇒ R_B,max = (3−0.7)/0.0638 = 36.1 kΩ.</details>

**DRILL-ELEC-0404** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 56 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>41.63</strong> — V_i,min = 15.31 V; V_i,max = V_i,min + I_ZM R_S = 15.31 + 26.32 = 41.63 V.</details>

**DRILL-ELEC-0405** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 50, V₁ = 256 μV, V₂ = 233 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>139.45</strong> — V_d = 23 μV, V_cm = 244.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 139.45 mV.</details>

**DRILL-ELEC-0406** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 360 Ω, V_in = 1.14 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.42</strong> — V_out = −(R_f/R₁)V_in = −(360/120)×1.14 = -3.42 V.</details>

**DRILL-ELEC-0407** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 27.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.89</strong> — r_ac = ηV_T / I = (2×26 mV)/(27.5 mA) = 1.89 Ω.</details>

**DRILL-ELEC-0408** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=50kΩ, R_C=1.8kΩ, R_E=3.4kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.05</strong> — V_TH=6.67V, R_TH=33.33kΩ ⇒ I_B=10.91μA, I_C=1.637mA ⇒ V_C = V_CC − I_C R_C = 17.05 V.</details>

**DRILL-ELEC-0409** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 101100₂ − 1010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>34</strong> — 101100₂ = 44, 1010₂ = 10 ⇒ 44 − 10 = 34.</details>

**DRILL-ELEC-0410** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 4.2 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>97.9</strong> — I_C,sat = (15−0.2)/4.2 = 3.524 mA ⇒ I_B,min = 0.0235 mA ⇒ R_B,max = (3−0.7)/0.0235 = 97.9 kΩ.</details>

**DRILL-ELEC-0411** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 330 Ω, R_L = 1000 Ω, I_ZM = 38 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>29.83</strong> — V_i,min = 17.29 V; V_i,max = V_i,min + I_ZM R_S = 17.29 + 12.54 = 29.83 V.</details>

**DRILL-ELEC-0412** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 1000, V₁ = 203 μV, V₂ = 134 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>138.34</strong> — V_d = 69 μV, V_cm = 168.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 138.34 mV.</details>

**DRILL-ELEC-0413** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 3080 Ω, V_in = 1.8 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-25.20</strong> — V_out = −(R_f/R₁)V_in = −(3080/220)×1.8 = -25.20 V.</details>

**DRILL-ELEC-0414** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 17.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.04</strong> — r_ac = ηV_T / I = (2×26 mV)/(17.1 mA) = 3.04 Ω.</details>

**DRILL-ELEC-0415** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=60kΩ, R₂=20kΩ, R_C=4.7kΩ, R_E=2.3kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.99</strong> — V_TH=3.75V, R_TH=15.00kΩ ⇒ I_B=6.39μA, I_C=1.278mA ⇒ V_C = V_CC − I_C R_C = 8.99 V.</details>

**DRILL-ELEC-0416** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010000₂ − 1000100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>12</strong> — 1010000₂ = 80, 1000100₂ = 68 ⇒ 80 − 68 = 12.</details>

**DRILL-ELEC-0417** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 1.4 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>61.2</strong> — I_C,sat = (12−0.2)/1.4 = 8.429 mA ⇒ I_B,min = 0.0702 mA ⇒ R_B,max = (5−0.7)/0.0702 = 61.2 kΩ.</details>

**DRILL-ELEC-0418** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 220 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.30</strong> — V_i,min = V_Z(1 + R_S/R_L) = 18(1 + 220/1200) = 21.30 V.</details>

**DRILL-ELEC-0419** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 330 Ω, R_L = 1000 Ω, I_ZM = 60 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>30.44</strong> — V_i,min = 10.64 V; V_i,max = V_i,min + I_ZM R_S = 10.64 + 19.80 = 30.44 V.</details>

**DRILL-ELEC-0420** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 1000, V₁ = 256 μV, V₂ = 189 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>672.23</strong> — V_d = 67 μV, V_cm = 222.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 672.23 mV.</details>

**DRILL-ELEC-0421** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 14000 Ω, V_in = 1.72 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-24.08</strong> — V_out = −(R_f/R₁)V_in = −(14000/1000)×1.72 = -24.08 V.</details>

**DRILL-ELEC-0422** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 60.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.86</strong> — r_ac = ηV_T / I = (2×26 mV)/(60.5 mA) = 0.86 Ω.</details>

**DRILL-ELEC-0423** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=50kΩ, R_C=1.8kΩ, R_E=2.0kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.34</strong> — V_TH=4.00V, R_TH=33.33kΩ ⇒ I_B=9.84μA, I_C=1.476mA ⇒ V_C = V_CC − I_C R_C = 9.34 V.</details>

**DRILL-ELEC-0424** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101011₂ − 1110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>93</strong> — 1101011₂ = 107, 1110₂ = 14 ⇒ 107 − 14 = 93.</details>

**DRILL-ELEC-0425** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 1.3 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>116.8</strong> — I_C,sat = (12−0.2)/1.3 = 9.077 mA ⇒ I_B,min = 0.0454 mA ⇒ R_B,max = (6−0.7)/0.0454 = 116.8 kΩ.</details>

**DRILL-ELEC-0426** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 330 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.37</strong> — V_i,min = V_Z(1 + R_S/R_L) = 9(1 + 330/680) = 13.37 V.</details>

**DRILL-ELEC-0427** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 100 Ω, R_L = 1200 Ω, I_ZM = 47 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>19.87</strong> — V_i,min = 15.17 V; V_i,max = V_i,min + I_ZM R_S = 15.17 + 4.70 = 19.87 V.</details>

**DRILL-ELEC-0428** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 500, V₁ = 223 μV, V₂ = 205 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>18.43</strong> — V_d = 18 μV, V_cm = 214.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 18.43 mV.</details>

**DRILL-ELEC-0429** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 300 Ω, V_in = 0.96 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-2.88</strong> — V_out = −(R_f/R₁)V_in = −(300/100)×0.96 = -2.88 V.</details>

**DRILL-ELEC-0430** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 43.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.20</strong> — r_ac = ηV_T / I = (2×26 mV)/(43.5 mA) = 1.20 Ω.</details>

**DRILL-ELEC-0431** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=40kΩ, R₂=30kΩ, R_C=4.7kΩ, R_E=1.3kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.49</strong> — V_TH=8.57V, R_TH=17.14kΩ ⇒ I_B=36.88μA, I_C=3.300mA ⇒ V_C = V_CC − I_C R_C = 4.49 V.</details>

**DRILL-ELEC-0432** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100001₂ − 111010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-25</strong> — 100001₂ = 33, 111010₂ = 58 ⇒ 33 − 58 = -25.</details>

**DRILL-ELEC-0433** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 4.1 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>117.5</strong> — I_C,sat = (15−0.2)/4.1 = 3.610 mA ⇒ I_B,min = 0.0451 mA ⇒ R_B,max = (6−0.7)/0.0451 = 117.5 kΩ.</details>

**DRILL-ELEC-0434** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 220 Ω, R_L = 1000 Ω, I_ZM = 21 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.60</strong> — V_i,min = 10.98 V; V_i,max = V_i,min + I_ZM R_S = 10.98 + 4.62 = 15.60 V.</details>

**DRILL-ELEC-0435** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 1000, V₁ = 273 μV, V₂ = 230 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>173.01</strong> — V_d = 43 μV, V_cm = 251.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 173.01 mV.</details>

**DRILL-ELEC-0436** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 300 Ω, V_in = 0.5 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.50</strong> — V_out = −(R_f/R₁)V_in = −(300/100)×0.5 = -1.50 V.</details>

**DRILL-ELEC-0437** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 31.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.65</strong> — r_ac = ηV_T / I = (2×26 mV)/(31.5 mA) = 1.65 Ω.</details>

**DRILL-ELEC-0438** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=80kΩ, R₂=30kΩ, R_C=2.7kΩ, R_E=2.9kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.84</strong> — V_TH=3.27V, R_TH=21.82kΩ ⇒ I_B=10.02μA, I_C=0.802mA ⇒ V_C = V_CC − I_C R_C = 9.84 V.</details>

**DRILL-ELEC-0439** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010101₂ − 1000111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>14</strong> — 1010101₂ = 85, 1000111₂ = 71 ⇒ 85 − 71 = 14.</details>

**DRILL-ELEC-0440** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 4.3 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>420.2</strong> — I_C,sat = (9−0.2)/4.3 = 2.047 mA ⇒ I_B,min = 0.0102 mA ⇒ R_B,max = (5−0.7)/0.0102 = 420.2 kΩ.</details>

**DRILL-ELEC-0441** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 220 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.76</strong> — V_i,min = V_Z(1 + R_S/R_L) = 8(1 + 220/1000) = 9.76 V.</details>

**DRILL-ELEC-0442** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 470 Ω, R_L = 1000 Ω, I_ZM = 44 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>38.32</strong> — V_i,min = 17.64 V; V_i,max = V_i,min + I_ZM R_S = 17.64 + 20.68 = 38.32 V.</details>

**DRILL-ELEC-0443** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 500, V₁ = 288 μV, V₂ = 257 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>157.72</strong> — V_d = 31 μV, V_cm = 272.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 157.72 mV.</details>

**DRILL-ELEC-0444** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 940 Ω, V_in = 0.22 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.44</strong> — V_out = −(R_f/R₁)V_in = −(940/470)×0.22 = -0.44 V.</details>

**DRILL-ELEC-0445** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 25.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.02</strong> — r_ac = ηV_T / I = (1×26 mV)/(25.5 mA) = 1.02 Ω.</details>

**DRILL-ELEC-0446** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=20kΩ, R_C=3.1kΩ, R_E=3.4kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.90</strong> — V_TH=2.00V, R_TH=16.67kΩ ⇒ I_B=4.45μA, I_C=0.356mA ⇒ V_C = V_CC − I_C R_C = 10.90 V.</details>

**DRILL-ELEC-0447** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101001₂ − 1010000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>25</strong> — 1101001₂ = 105, 1010000₂ = 80 ⇒ 105 − 80 = 25.</details>

**DRILL-ELEC-0448** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 3.3 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>173.8</strong> — I_C,sat = (10−0.2)/3.3 = 2.970 mA ⇒ I_B,min = 0.0247 mA ⇒ R_B,max = (5−0.7)/0.0247 = 173.8 kΩ.</details>

**DRILL-ELEC-0449** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 23 V, R_S = 100 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.92</strong> — V_i,min = V_Z(1 + R_S/R_L) = 23(1 + 100/1200) = 24.92 V.</details>

**DRILL-ELEC-0450** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 84 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>61.75</strong> — V_i,min = 22.27 V; V_i,max = V_i,min + I_ZM R_S = 22.27 + 39.48 = 61.75 V.</details>

**DRILL-ELEC-0451** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 100, V₁ = 173 μV, V₂ = 128 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>465.05</strong> — V_d = 45 μV, V_cm = 150.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 465.05 mV.</details>

**DRILL-ELEC-0452** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 240 Ω, V_in = 1.88 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.76</strong> — V_out = −(R_f/R₁)V_in = −(240/120)×1.88 = -3.76 V.</details>

**DRILL-ELEC-0453** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 49.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.53</strong> — r_ac = ηV_T / I = (1×26 mV)/(49.3 mA) = 0.53 Ω.</details>

**DRILL-ELEC-0454** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=60kΩ, R₂=30kΩ, R_C=3.7kΩ, R_E=2.1kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.18</strong> — V_TH=6.67V, R_TH=20.00kΩ ⇒ I_B=17.70μA, I_C=2.655mA ⇒ V_C = V_CC − I_C R_C = 10.18 V.</details>

**DRILL-ELEC-0455** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010101₂ − 1011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>74</strong> — 1010101₂ = 85, 1011₂ = 11 ⇒ 85 − 11 = 74.</details>

**DRILL-ELEC-0456** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 0.7 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.2</strong> — I_C,sat = (15−0.2)/0.7 = 21.143 mA ⇒ I_B,min = 0.4229 mA ⇒ R_B,max = (5−0.7)/0.4229 = 10.2 kΩ.</details>

**DRILL-ELEC-0457** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 680 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.93</strong> — V_i,min = V_Z(1 + R_S/R_L) = 14(1 + 680/1200) = 21.93 V.</details>

**DRILL-ELEC-0458** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 100 Ω, R_L = 470 Ω, I_ZM = 37 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.04</strong> — V_i,min = 13.34 V; V_i,max = V_i,min + I_ZM R_S = 13.34 + 3.70 = 17.04 V.</details>

**DRILL-ELEC-0459** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 1000, V₁ = 148 μV, V₂ = 99 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>196.49</strong> — V_d = 49 μV, V_cm = 123.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 196.49 mV.</details>

**DRILL-ELEC-0460** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 3080 Ω, V_in = 1.76 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-24.64</strong> — V_out = −(R_f/R₁)V_in = −(3080/220)×1.76 = -24.64 V.</details>

**DRILL-ELEC-0461** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 81.9 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.32</strong> — r_ac = ηV_T / I = (1×26 mV)/(81.9 mA) = 0.32 Ω.</details>

**DRILL-ELEC-0462** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=80kΩ, R₂=30kΩ, R_C=2.9kΩ, R_E=3.5kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.24</strong> — V_TH=5.45V, R_TH=21.82kΩ ⇒ I_B=8.64μA, I_C=1.296mA ⇒ V_C = V_CC − I_C R_C = 16.24 V.</details>

**DRILL-ELEC-0463** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111011₂ − 1000111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-12</strong> — 111011₂ = 59, 1000111₂ = 71 ⇒ 59 − 71 = -12.</details>

**DRILL-ELEC-0464** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 3.3 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>128.6</strong> — I_C,sat = (12−0.2)/3.3 = 3.576 mA ⇒ I_B,min = 0.0179 mA ⇒ R_B,max = (3−0.7)/0.0179 = 128.6 kΩ.</details>

**DRILL-ELEC-0465** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 24 V, R_S = 100 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>29.11</strong> — V_i,min = V_Z(1 + R_S/R_L) = 24(1 + 100/470) = 29.11 V.</details>

**DRILL-ELEC-0466** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 220 Ω, R_L = 1200 Ω, I_ZM = 69 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.11</strong> — V_i,min = 18.93 V; V_i,max = V_i,min + I_ZM R_S = 18.93 + 15.18 = 34.11 V.</details>

**DRILL-ELEC-0467** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 50, V₁ = 206 μV, V₂ = 194 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>32.00</strong> — V_d = 12 μV, V_cm = 200.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 32.00 mV.</details>

**DRILL-ELEC-0468** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 5170 Ω, V_in = 0.71 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-7.81</strong> — V_out = −(R_f/R₁)V_in = −(5170/470)×0.71 = -7.81 V.</details>

**DRILL-ELEC-0469** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 96.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.54</strong> — r_ac = ηV_T / I = (2×26 mV)/(96.5 mA) = 0.54 Ω.</details>

**DRILL-ELEC-0470** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=20kΩ, R_C=1.5kΩ, R_E=3.6kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.91</strong> — V_TH=6.00V, R_TH=13.33kΩ ⇒ I_B=17.38μA, I_C=1.390mA ⇒ V_C = V_CC − I_C R_C = 15.91 V.</details>

**DRILL-ELEC-0471** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100010₂ − 1001010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-40</strong> — 100010₂ = 34, 1001010₂ = 74 ⇒ 34 − 74 = -40.</details>

**DRILL-ELEC-0472** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 2.5 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>54.8</strong> — I_C,sat = (10−0.2)/2.5 = 3.920 mA ⇒ I_B,min = 0.0784 mA ⇒ R_B,max = (5−0.7)/0.0784 = 54.8 kΩ.</details>

**DRILL-ELEC-0473** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 100 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.34</strong> — V_i,min = V_Z(1 + R_S/R_L) = 11(1 + 100/470) = 13.34 V.</details>

**DRILL-ELEC-0474** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 125 Ω, R_L = 680 Ω, I_ZM = 68 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.07</strong> — V_i,min = 16.57 V; V_i,max = V_i,min + I_ZM R_S = 16.57 + 8.50 = 25.07 V.</details>

**DRILL-ELEC-0475** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 50, V₁ = 300 μV, V₂ = 290 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>31.80</strong> — V_d = 10 μV, V_cm = 295.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 31.80 mV.</details>

**DRILL-ELEC-0476** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 480 Ω, V_in = 1.35 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-5.40</strong> — V_out = −(R_f/R₁)V_in = −(480/120)×1.35 = -5.40 V.</details>

**DRILL-ELEC-0477** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 90.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.57</strong> — r_ac = ηV_T / I = (2×26 mV)/(90.7 mA) = 0.57 Ω.</details>

**DRILL-ELEC-0478** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=30kΩ, R_C=4.8kΩ, R_E=1.7kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.86</strong> — V_TH=7.71V, R_TH=17.14kΩ ⇒ I_B=19.55μA, I_C=2.738mA ⇒ V_C = V_CC − I_C R_C = 4.86 V.</details>

**DRILL-ELEC-0479** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100011₂ − 1001001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-38</strong> — 100011₂ = 35, 1001001₂ = 73 ⇒ 35 − 73 = -38.</details>

**DRILL-ELEC-0480** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 22 kΩ and C = 47 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.15</strong> — f₀ = 1/(2πRC) = 153.9 Hz = 0.15 kHz.</details>

**DRILL-ELEC-0481** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.0 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.1</strong> — I_C,sat = (9−0.2)/1.0 = 8.800 mA ⇒ I_B,min = 0.1760 mA ⇒ R_B,max = (3−0.7)/0.1760 = 13.1 kΩ.</details>

**DRILL-ELEC-0482** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 680 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>31.33</strong> — V_i,min = V_Z(1 + R_S/R_L) = 20(1 + 680/1200) = 31.33 V.</details>

**DRILL-ELEC-0483** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 125 Ω, R_L = 470 Ω, I_ZM = 98 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>32.51</strong> — V_i,min = 20.26 V; V_i,max = V_i,min + I_ZM R_S = 20.26 + 12.25 = 32.51 V.</details>

**DRILL-ELEC-0484** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 200, V₁ = 141 μV, V₂ = 88 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>267.86</strong> — V_d = 53 μV, V_cm = 114.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 267.86 mV.</details>

**DRILL-ELEC-0485** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1500 Ω, V_in = 1.76 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-26.40</strong> — V_out = −(R_f/R₁)V_in = −(1500/100)×1.76 = -26.40 V.</details>

**DRILL-ELEC-0486** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 76.8 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.68</strong> — r_ac = ηV_T / I = (2×26 mV)/(76.8 mA) = 0.68 Ω.</details>

**DRILL-ELEC-0487** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=60kΩ, R₂=20kΩ, R_C=4.0kΩ, R_E=3.6kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.46</strong> — V_TH=5.00V, R_TH=15.00kΩ ⇒ I_B=11.36μA, I_C=1.136mA ⇒ V_C = V_CC − I_C R_C = 15.46 V.</details>

**DRILL-ELEC-0488** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1011111₂ − 110001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>46</strong> — 1011111₂ = 95, 110001₂ = 49 ⇒ 95 − 49 = 46.</details>

**DRILL-ELEC-0489** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 1 kΩ and C = 100 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.59</strong> — f₀ = 1/(2πRC) = 1591.5 Hz = 1.59 kHz.</details>

**DRILL-ELEC-0490** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 0.9 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.3</strong> — I_C,sat = (10−0.2)/0.9 = 10.889 mA ⇒ I_B,min = 0.2178 mA ⇒ R_B,max = (6−0.7)/0.2178 = 24.3 kΩ.</details>

**DRILL-ELEC-0491** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 330 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>19.55</strong> — V_i,min = V_Z(1 + R_S/R_L) = 17(1 + 330/2200) = 19.55 V.</details>

**DRILL-ELEC-0492** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 470 Ω, R_L = 1000 Ω, I_ZM = 29 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>37.15</strong> — V_i,min = 23.52 V; V_i,max = V_i,min + I_ZM R_S = 23.52 + 13.63 = 37.15 V.</details>

**DRILL-ELEC-0493** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 500, V₁ = 210 μV, V₂ = 186 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>97.58</strong> — V_d = 24 μV, V_cm = 198.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 97.58 mV.</details>

**DRILL-ELEC-0494** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 2640 Ω, V_in = 0.28 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.36</strong> — V_out = −(R_f/R₁)V_in = −(2640/220)×0.28 = -3.36 V.</details>

**DRILL-ELEC-0495** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 62.8 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.41</strong> — r_ac = ηV_T / I = (1×26 mV)/(62.8 mA) = 0.41 Ω.</details>

**DRILL-ELEC-0496** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=50kΩ, R_C=1.5kΩ, R_E=1.3kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.64</strong> — V_TH=4.00V, R_TH=33.33kΩ ⇒ I_B=11.20μA, I_C=2.240mA ⇒ V_C = V_CC − I_C R_C = 8.64 V.</details>

**DRILL-ELEC-0497** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100010₂ − 100000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>2</strong> — 100010₂ = 34, 100000₂ = 32 ⇒ 34 − 32 = 2.</details>

**DRILL-ELEC-0498** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 3.9 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>342.2</strong> — I_C,sat = (10−0.2)/3.9 = 2.513 mA ⇒ I_B,min = 0.0126 mA ⇒ R_B,max = (5−0.7)/0.0126 = 342.2 kΩ.</details>

**DRILL-ELEC-0499** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 21 V, R_S = 100 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.47</strong> — V_i,min = V_Z(1 + R_S/R_L) = 21(1 + 100/470) = 25.47 V.</details>

**DRILL-ELEC-0500** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 5 V, R_S = 125 Ω, R_L = 470 Ω, I_ZM = 37 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.95</strong> — V_i,min = 6.33 V; V_i,max = V_i,min + I_ZM R_S = 6.33 + 4.62 = 10.95 V.</details>

**DRILL-ELEC-0501** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 50, V₁ = 267 μV, V₂ = 238 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>340.50</strong> — V_d = 29 μV, V_cm = 252.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 340.50 mV.</details>

**DRILL-ELEC-0502** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 200 Ω, V_in = 0.14 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.28</strong> — V_out = −(R_f/R₁)V_in = −(200/100)×0.14 = -0.28 V.</details>

**DRILL-ELEC-0503** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=60kΩ, R₂=50kΩ, R_C=2.5kΩ, R_E=3.0kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.29</strong> — V_TH=5.45V, R_TH=27.27kΩ ⇒ I_B=9.90μA, I_C=1.485mA ⇒ V_C = V_CC − I_C R_C = 8.29 V.</details>

**DRILL-ELEC-0504** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1001110₂ − 1001011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>3</strong> — 1001110₂ = 78, 1001011₂ = 75 ⇒ 78 − 75 = 3.</details>

**DRILL-ELEC-0505** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 1 kΩ and C = 22 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.23</strong> — f₀ = 1/(2πRC) = 7234.3 Hz = 7.23 kHz.</details>

**DRILL-ELEC-0506** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.9 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>74.3</strong> — I_C,sat = (9−0.2)/1.9 = 4.632 mA ⇒ I_B,min = 0.0579 mA ⇒ R_B,max = (5−0.7)/0.0579 = 74.3 kΩ.</details>

**DRILL-ELEC-0507** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 100 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.18</strong> — V_i,min = V_Z(1 + R_S/R_L) = 8(1 + 100/680) = 9.18 V.</details>

**DRILL-ELEC-0508** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 220 Ω, R_L = 1000 Ω, I_ZM = 48 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>30.08</strong> — V_i,min = 19.52 V; V_i,max = V_i,min + I_ZM R_S = 19.52 + 10.56 = 30.08 V.</details>

**DRILL-ELEC-0509** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 1000, V₁ = 142 μV, V₂ = 76 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>132.22</strong> — V_d = 66 μV, V_cm = 109.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 132.22 mV.</details>

**DRILL-ELEC-0510** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1400 Ω, V_in = 0.11 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.54</strong> — V_out = −(R_f/R₁)V_in = −(1400/100)×0.11 = -1.54 V.</details>

**DRILL-ELEC-0511** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 84.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.31</strong> — r_ac = ηV_T / I = (1×26 mV)/(84.2 mA) = 0.31 Ω.</details>

**DRILL-ELEC-0512** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=30kΩ, R_C=4.5kΩ, R_E=1.2kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.55</strong> — V_TH=2.77V, R_TH=23.08kΩ ⇒ I_B=14.34μA, I_C=1.434mA ⇒ V_C = V_CC − I_C R_C = 5.55 V.</details>

**DRILL-ELEC-0513** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110101₂ − 101100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>73</strong> — 1110101₂ = 117, 101100₂ = 44 ⇒ 117 − 44 = 73.</details>

**DRILL-ELEC-0514** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 3.1 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>222.0</strong> — I_C,sat = (15−0.2)/3.1 = 4.774 mA ⇒ I_B,min = 0.0239 mA ⇒ R_B,max = (6−0.7)/0.0239 = 222.0 kΩ.</details>

**DRILL-ELEC-0515** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 100 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.67</strong> — V_i,min = V_Z(1 + R_S/R_L) = 20(1 + 100/1200) = 21.67 V.</details>

**DRILL-ELEC-0516** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 100 Ω, R_L = 1200 Ω, I_ZM = 32 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>22.70</strong> — V_i,min = 19.50 V; V_i,max = V_i,min + I_ZM R_S = 19.50 + 3.20 = 22.70 V.</details>

**DRILL-ELEC-0517** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 100, V₁ = 147 μV, V₂ = 95 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>106.42</strong> — V_d = 52 μV, V_cm = 121.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 106.42 mV.</details>

**DRILL-ELEC-0518** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 1100 Ω, V_in = 1.44 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-7.20</strong> — V_out = −(R_f/R₁)V_in = −(1100/220)×1.44 = -7.20 V.</details>

**DRILL-ELEC-0519** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 98.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.26</strong> — r_ac = ηV_T / I = (1×26 mV)/(98.2 mA) = 0.26 Ω.</details>

**DRILL-ELEC-0520** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=80kΩ, R₂=30kΩ, R_C=3.8kΩ, R_E=3.7kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.53</strong> — V_TH=3.27V, R_TH=21.82kΩ ⇒ I_B=6.50μA, I_C=0.650mA ⇒ V_C = V_CC − I_C R_C = 9.53 V.</details>

**DRILL-ELEC-0521** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 101111₂ − 1010000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-33</strong> — 101111₂ = 47, 1010000₂ = 80 ⇒ 47 − 80 = -33.</details>

**DRILL-ELEC-0522** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 330 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>20.70</strong> — V_i,min = V_Z(1 + R_S/R_L) = 18(1 + 330/2200) = 20.70 V.</details>

**DRILL-ELEC-0523** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 330 Ω, R_L = 1000 Ω, I_ZM = 41 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>36.14</strong> — V_i,min = 22.61 V; V_i,max = V_i,min + I_ZM R_S = 22.61 + 13.53 = 36.14 V.</details>

**DRILL-ELEC-0524** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 500, V₁ = 274 μV, V₂ = 217 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>229.96</strong> — V_d = 57 μV, V_cm = 245.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 229.96 mV.</details>

**DRILL-ELEC-0525** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 3290 Ω, V_in = 1.83 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-12.81</strong> — V_out = −(R_f/R₁)V_in = −(3290/470)×1.83 = -12.81 V.</details>

**DRILL-ELEC-0526** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 59.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.88</strong> — r_ac = ηV_T / I = (2×26 mV)/(59.3 mA) = 0.88 Ω.</details>

**DRILL-ELEC-0527** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=80kΩ, R₂=40kΩ, R_C=1.8kΩ, R_E=3.1kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.29</strong> — V_TH=4.00V, R_TH=26.67kΩ ⇒ I_B=11.88μA, I_C=0.950mA ⇒ V_C = V_CC − I_C R_C = 10.29 V.</details>

**DRILL-ELEC-0528** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1111000₂ − 10100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>100</strong> — 1111000₂ = 120, 10100₂ = 20 ⇒ 120 − 20 = 100.</details>

**DRILL-ELEC-0529** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 4.3 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>232.6</strong> — I_C,sat = (10−0.2)/4.3 = 2.279 mA ⇒ I_B,min = 0.0228 mA ⇒ R_B,max = (6−0.7)/0.0228 = 232.6 kΩ.</details>

**DRILL-ELEC-0530** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 100 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.91</strong> — V_i,min = V_Z(1 + R_S/R_L) = 13(1 + 100/680) = 14.91 V.</details>

**DRILL-ELEC-0531** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 330 Ω, R_L = 1200 Ω, I_ZM = 35 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.50</strong> — V_i,min = 22.95 V; V_i,max = V_i,min + I_ZM R_S = 22.95 + 11.55 = 34.50 V.</details>

**DRILL-ELEC-0532** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 50, V₁ = 245 μV, V₂ = 201 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>484.60</strong> — V_d = 44 μV, V_cm = 223.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 484.60 mV.</details>

**DRILL-ELEC-0533** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1400 Ω, V_in = 1.46 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-20.44</strong> — V_out = −(R_f/R₁)V_in = −(1400/100)×1.46 = -20.44 V.</details>

**DRILL-ELEC-0534** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 17.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.48</strong> — r_ac = ηV_T / I = (1×26 mV)/(17.6 mA) = 1.48 Ω.</details>

**DRILL-ELEC-0535** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=80kΩ, R₂=40kΩ, R_C=2.6kΩ, R_E=1.3kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.73</strong> — V_TH=6.00V, R_TH=26.67kΩ ⇒ I_B=23.77μA, I_C=3.566mA ⇒ V_C = V_CC − I_C R_C = 8.73 V.</details>

**DRILL-ELEC-0536** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1000010₂ − 1100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>54</strong> — 1000010₂ = 66, 1100₂ = 12 ⇒ 66 − 12 = 54.</details>

**DRILL-ELEC-0537** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 3.0 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>54.7</strong> — I_C,sat = (12−0.2)/3.0 = 3.933 mA ⇒ I_B,min = 0.0787 mA ⇒ R_B,max = (5−0.7)/0.0787 = 54.7 kΩ.</details>

**DRILL-ELEC-0538** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 150 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>19.55</strong> — V_i,min = V_Z(1 + R_S/R_L) = 17(1 + 150/1000) = 19.55 V.</details>

**DRILL-ELEC-0539** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 220 Ω, R_L = 470 Ω, I_ZM = 69 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>38.67</strong> — V_i,min = 23.49 V; V_i,max = V_i,min + I_ZM R_S = 23.49 + 15.18 = 38.67 V.</details>

**DRILL-ELEC-0540** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 500, V₁ = 223 μV, V₂ = 174 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>197.59</strong> — V_d = 49 μV, V_cm = 198.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 197.59 mV.</details>

**DRILL-ELEC-0541** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 8000 Ω, V_in = 1.91 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-15.28</strong> — V_out = −(R_f/R₁)V_in = −(8000/1000)×1.91 = -15.28 V.</details>

**DRILL-ELEC-0542** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 33.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.55</strong> — r_ac = ηV_T / I = (2×26 mV)/(33.5 mA) = 1.55 Ω.</details>

**DRILL-ELEC-0543** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=60kΩ, R₂=50kΩ, R_C=4.5kΩ, R_E=2.3kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.19</strong> — V_TH=5.45V, R_TH=27.27kΩ ⇒ I_B=12.69μA, I_C=1.735mA ⇒ V_C = V_CC − I_C R_C = 4.19 V.</details>

**DRILL-ELEC-0544** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 110111₂ − 11101₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>26</strong> — 110111₂ = 55, 11101₂ = 29 ⇒ 55 − 29 = 26.</details>

**DRILL-ELEC-0545** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 2 kΩ and C = 2.2 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>36.17</strong> — f₀ = 1/(2πRC) = 36171.6 Hz = 36.17 kHz.</details>

**DRILL-ELEC-0546** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 4.1 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>63.7</strong> — I_C,sat = (15−0.2)/4.1 = 3.610 mA ⇒ I_B,min = 0.0361 mA ⇒ R_B,max = (3−0.7)/0.0361 = 63.7 kΩ.</details>

**DRILL-ELEC-0547** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 100 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.32</strong> — V_i,min = V_Z(1 + R_S/R_L) = 9(1 + 100/680) = 10.32 V.</details>

**DRILL-ELEC-0548** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 125 Ω, R_L = 1200 Ω, I_ZM = 42 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.81</strong> — V_i,min = 16.56 V; V_i,max = V_i,min + I_ZM R_S = 16.56 + 5.25 = 21.81 V.</details>

**DRILL-ELEC-0549** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 200, V₁ = 236 μV, V₂ = 222 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>151.45</strong> — V_d = 14 μV, V_cm = 229.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 151.45 mV.</details>

**DRILL-ELEC-0550** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 1800 Ω, V_in = 0.58 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.70</strong> — V_out = −(R_f/R₁)V_in = −(1800/120)×0.58 = -8.70 V.</details>

**DRILL-ELEC-0551** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 87.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.60</strong> — r_ac = ηV_T / I = (2×26 mV)/(87.3 mA) = 0.60 Ω.</details>

**DRILL-ELEC-0552** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=60kΩ, R₂=20kΩ, R_C=3.3kΩ, R_E=1.1kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.10</strong> — V_TH=5.00V, R_TH=15.00kΩ ⇒ I_B=41.31μA, I_C=3.305mA ⇒ V_C = V_CC − I_C R_C = 9.10 V.</details>

**DRILL-ELEC-0553** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010001₂ − 10010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>63</strong> — 1010001₂ = 81, 10010₂ = 18 ⇒ 81 − 18 = 63.</details>

**DRILL-ELEC-0554** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 3.7 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>72.1</strong> — I_C,sat = (12−0.2)/3.7 = 3.189 mA ⇒ I_B,min = 0.0319 mA ⇒ R_B,max = (3−0.7)/0.0319 = 72.1 kΩ.</details>

**DRILL-ELEC-0555** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 680 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 7(1 + 680/680) = 14.00 V.</details>

**DRILL-ELEC-0556** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 220 Ω, R_L = 1200 Ω, I_ZM = 28 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.09</strong> — V_i,min = 18.93 V; V_i,max = V_i,min + I_ZM R_S = 18.93 + 6.16 = 25.09 V.</details>

**DRILL-ELEC-0557** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 200, V₁ = 285 μV, V₂ = 227 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>118.56</strong> — V_d = 58 μV, V_cm = 256.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 118.56 mV.</details>

**DRILL-ELEC-0558** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 1560 Ω, V_in = 0.29 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.77</strong> — V_out = −(R_f/R₁)V_in = −(1560/120)×0.29 = -3.77 V.</details>

**DRILL-ELEC-0559** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 3.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.39</strong> — r_ac = ηV_T / I = (1×26 mV)/(3.1 mA) = 8.39 Ω.</details>

**DRILL-ELEC-0560** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=40kΩ, R₂=20kΩ, R_C=3.8kΩ, R_E=1.9kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.89</strong> — V_TH=4.00V, R_TH=13.33kΩ ⇒ I_B=16.08μA, I_C=1.608mA ⇒ V_C = V_CC − I_C R_C = 5.89 V.</details>

**DRILL-ELEC-0561** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110011₂ − 100011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>80</strong> — 1110011₂ = 115, 100011₂ = 35 ⇒ 115 − 35 = 80.</details>

**DRILL-ELEC-0562** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 1.0 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>35.9</strong> — I_C,sat = (12−0.2)/1.0 = 11.800 mA ⇒ I_B,min = 0.1475 mA ⇒ R_B,max = (6−0.7)/0.1475 = 35.9 kΩ.</details>

**DRILL-ELEC-0563** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 100 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 12(1 + 100/1200) = 13.00 V.</details>

**DRILL-ELEC-0564** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 125 Ω, R_L = 1200 Ω, I_ZM = 77 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.08</strong> — V_i,min = 15.46 V; V_i,max = V_i,min + I_ZM R_S = 15.46 + 9.62 = 25.08 V.</details>

**DRILL-ELEC-0565** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 500, V₁ = 261 μV, V₂ = 197 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>322.29</strong> — V_d = 64 μV, V_cm = 229.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 322.29 mV.</details>

**DRILL-ELEC-0566** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 400 Ω, V_in = 1.86 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-7.44</strong> — V_out = −(R_f/R₁)V_in = −(400/100)×1.86 = -7.44 V.</details>

**DRILL-ELEC-0567** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 67.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.77</strong> — r_ac = ηV_T / I = (2×26 mV)/(67.1 mA) = 0.77 Ω.</details>

**DRILL-ELEC-0568** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=50kΩ, R_C=4.6kΩ, R_E=1.7kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.61</strong> — V_TH=6.67V, R_TH=33.33kΩ ⇒ I_B=29.10μA, I_C=2.910mA ⇒ V_C = V_CC − I_C R_C = 6.61 V.</details>

**DRILL-ELEC-0569** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100110₂ − 1001100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>26</strong> — 1100110₂ = 102, 1001100₂ = 76 ⇒ 102 − 76 = 26.</details>

**DRILL-ELEC-0570** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 2.6 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>228.2</strong> — I_C,sat = (10−0.2)/2.6 = 3.769 mA ⇒ I_B,min = 0.0188 mA ⇒ R_B,max = (5−0.7)/0.0188 = 228.2 kΩ.</details>

**DRILL-ELEC-0571** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 22 V, R_S = 220 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>26.03</strong> — V_i,min = V_Z(1 + R_S/R_L) = 22(1 + 220/1200) = 26.03 V.</details>

**DRILL-ELEC-0572** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 220 Ω, R_L = 1200 Ω, I_ZM = 77 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>39.42</strong> — V_i,min = 22.48 V; V_i,max = V_i,min + I_ZM R_S = 22.48 + 16.94 = 39.42 V.</details>

**DRILL-ELEC-0573** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 200, V₁ = 255 μV, V₂ = 203 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>531.45</strong> — V_d = 52 μV, V_cm = 229.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 531.45 mV.</details>

**DRILL-ELEC-0574** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 2000 Ω, V_in = 0.66 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.32</strong> — V_out = −(R_f/R₁)V_in = −(2000/1000)×0.66 = -1.32 V.</details>

**DRILL-ELEC-0575** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 11.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.26</strong> — r_ac = ηV_T / I = (1×26 mV)/(11.5 mA) = 2.26 Ω.</details>

**DRILL-ELEC-0576** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=100kΩ, R₂=50kΩ, R_C=2.1kΩ, R_E=1.0kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.21</strong> — V_TH=6.00V, R_TH=33.33kΩ ⇒ I_B=46.36μA, I_C=3.708mA ⇒ V_C = V_CC − I_C R_C = 10.21 V.</details>

**DRILL-ELEC-0577** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110001₂ − 10001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>96</strong> — 1110001₂ = 113, 10001₂ = 17 ⇒ 113 − 17 = 96.</details>

**DRILL-ELEC-0578** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 100 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.30</strong> — V_i,min = V_Z(1 + R_S/R_L) = 13(1 + 100/1000) = 14.30 V.</details>

**DRILL-ELEC-0579** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 91 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>53.90</strong> — V_i,min = 11.13 V; V_i,max = V_i,min + I_ZM R_S = 11.13 + 42.77 = 53.90 V.</details>

**DRILL-ELEC-0580** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 500, V₁ = 252 μV, V₂ = 222 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>304.74</strong> — V_d = 30 μV, V_cm = 237.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 304.74 mV.</details>

**DRILL-ELEC-0581** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 4700 Ω, V_in = 1.73 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-17.30</strong> — V_out = −(R_f/R₁)V_in = −(4700/470)×1.73 = -17.30 V.</details>

**DRILL-ELEC-0582** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 27.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.88</strong> — r_ac = ηV_T / I = (2×26 mV)/(27.6 mA) = 1.88 Ω.</details>

**DRILL-ELEC-0583** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=80kΩ, R₂=40kΩ, R_C=5.0kΩ, R_E=1.7kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.54</strong> — V_TH=5.00V, R_TH=26.67kΩ ⇒ I_B=26.16μA, I_C=2.093mA ⇒ V_C = V_CC − I_C R_C = 4.54 V.</details>

**DRILL-ELEC-0584** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1001111₂ − 101110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>33</strong> — 1001111₂ = 79, 101110₂ = 46 ⇒ 79 − 46 = 33.</details>

**DRILL-ELEC-0585** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 2 kΩ and C = 1 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>79.58</strong> — f₀ = 1/(2πRC) = 79577.5 Hz = 79.58 kHz.</details>

**DRILL-ELEC-0586** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.3 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>70.3</strong> — I_C,sat = (10−0.2)/1.3 = 7.538 mA ⇒ I_B,min = 0.0754 mA ⇒ R_B,max = (6−0.7)/0.0754 = 70.3 kΩ.</details>

**DRILL-ELEC-0587** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 470 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.84</strong> — V_i,min = V_Z(1 + R_S/R_L) = 7(1 + 470/680) = 11.84 V.</details>

**DRILL-ELEC-0588** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 220 Ω, R_L = 680 Ω, I_ZM = 100 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>41.85</strong> — V_i,min = 19.85 V; V_i,max = V_i,min + I_ZM R_S = 19.85 + 22.00 = 41.85 V.</details>

**DRILL-ELEC-0589** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 200, V₁ = 255 μV, V₂ = 196 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>60.13</strong> — V_d = 59 μV, V_cm = 225.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 60.13 mV.</details>

**DRILL-ELEC-0590** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 940 Ω, V_in = 1.81 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.62</strong> — V_out = −(R_f/R₁)V_in = −(940/470)×1.81 = -3.62 V.</details>

**DRILL-ELEC-0591** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 30.9 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.68</strong> — r_ac = ηV_T / I = (2×26 mV)/(30.9 mA) = 1.68 Ω.</details>

**DRILL-ELEC-0592** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=60kΩ, R₂=50kΩ, R_C=4.1kΩ, R_E=3.6kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.96</strong> — V_TH=9.09V, R_TH=27.27kΩ ⇒ I_B=14.70μA, I_C=2.205mA ⇒ V_C = V_CC − I_C R_C = 10.96 V.</details>

**DRILL-ELEC-0593** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 10011₂ − 1000111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-52</strong> — 10011₂ = 19, 1000111₂ = 71 ⇒ 19 − 71 = -52.</details>

**DRILL-ELEC-0594** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 10 kΩ and C = 2.2 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.23</strong> — f₀ = 1/(2πRC) = 7234.3 Hz = 7.23 kHz.</details>

**DRILL-ELEC-0595** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 1.1 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.1</strong> — I_C,sat = (15−0.2)/1.1 = 13.455 mA ⇒ I_B,min = 0.1345 mA ⇒ R_B,max = (3−0.7)/0.1345 = 17.1 kΩ.</details>

**DRILL-ELEC-0596** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 21 V, R_S = 330 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>26.77</strong> — V_i,min = V_Z(1 + R_S/R_L) = 21(1 + 330/1200) = 26.77 V.</details>

**DRILL-ELEC-0597** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 92 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>57.10</strong> — V_i,min = 26.74 V; V_i,max = V_i,min + I_ZM R_S = 26.74 + 30.36 = 57.10 V.</details>

**DRILL-ELEC-0598** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 200, V₁ = 242 μV, V₂ = 229 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>141.78</strong> — V_d = 13 μV, V_cm = 235.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 141.78 mV.</details>

**DRILL-ELEC-0599** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 400 Ω, V_in = 0.25 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.00</strong> — V_out = −(R_f/R₁)V_in = −(400/100)×0.25 = -1.00 V.</details>

**DRILL-ELEC-0600** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 31.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.83</strong> — r_ac = ηV_T / I = (1×26 mV)/(31.2 mA) = 0.83 Ω.</details>

**DRILL-ELEC-0601** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=30kΩ, R_C=4.9kΩ, R_E=2.1kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.80</strong> — V_TH=2.77V, R_TH=23.08kΩ ⇒ I_B=10.71μA, I_C=0.857mA ⇒ V_C = V_CC − I_C R_C = 7.80 V.</details>

**DRILL-ELEC-0602** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1011001₂ − 111000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>33</strong> — 1011001₂ = 89, 111000₂ = 56 ⇒ 89 − 56 = 33.</details>

**DRILL-ELEC-0603** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 2 kΩ and C = 22 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.62</strong> — f₀ = 1/(2πRC) = 3617.2 Hz = 3.62 kHz.</details>

**DRILL-ELEC-0604** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 1.4 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>75.5</strong> — I_C,sat = (12−0.2)/1.4 = 8.429 mA ⇒ I_B,min = 0.0702 mA ⇒ R_B,max = (6−0.7)/0.0702 = 75.5 kΩ.</details>

**DRILL-ELEC-0605** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 680 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.53</strong> — V_i,min = V_Z(1 + R_S/R_L) = 8(1 + 680/1200) = 12.53 V.</details>

**DRILL-ELEC-0606** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 125 Ω, R_L = 1000 Ω, I_ZM = 94 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>20.75</strong> — V_i,min = 9.00 V; V_i,max = V_i,min + I_ZM R_S = 9.00 + 11.75 = 20.75 V.</details>

**DRILL-ELEC-0607** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 500, V₁ = 288 μV, V₂ = 222 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>133.02</strong> — V_d = 66 μV, V_cm = 255.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 133.02 mV.</details>

**DRILL-ELEC-0608** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 7000 Ω, V_in = 1.83 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-12.81</strong> — V_out = −(R_f/R₁)V_in = −(7000/1000)×1.83 = -12.81 V.</details>

**DRILL-ELEC-0609** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 25.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.03</strong> — r_ac = ηV_T / I = (2×26 mV)/(25.6 mA) = 2.03 Ω.</details>

**DRILL-ELEC-0610** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=80kΩ, R₂=30kΩ, R_C=4.3kΩ, R_E=1.6kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.20</strong> — V_TH=5.45V, R_TH=21.82kΩ ⇒ I_B=31.40μA, I_C=2.512mA ⇒ V_C = V_CC − I_C R_C = 9.20 V.</details>

**DRILL-ELEC-0611** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1011100₂ − 1001001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>19</strong> — 1011100₂ = 92, 1001001₂ = 73 ⇒ 92 − 73 = 19.</details>

**DRILL-ELEC-0612** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.3 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>61.0</strong> — I_C,sat = (10−0.2)/1.3 = 7.538 mA ⇒ I_B,min = 0.0377 mA ⇒ R_B,max = (3−0.7)/0.0377 = 61.0 kΩ.</details>

**DRILL-ELEC-0613** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 470 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.99</strong> — V_i,min = V_Z(1 + R_S/R_L) = 17(1 + 470/1000) = 24.99 V.</details>

**DRILL-ELEC-0614** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 330 Ω, R_L = 1000 Ω, I_ZM = 51 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>28.80</strong> — V_i,min = 11.97 V; V_i,max = V_i,min + I_ZM R_S = 11.97 + 16.83 = 28.80 V.</details>

**DRILL-ELEC-0615** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 100, V₁ = 175 μV, V₂ = 124 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>52.50</strong> — V_d = 51 μV, V_cm = 149.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 52.50 mV.</details>

**DRILL-ELEC-0616** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 5170 Ω, V_in = 1.39 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-15.29</strong> — V_out = −(R_f/R₁)V_in = −(5170/470)×1.39 = -15.29 V.</details>

**DRILL-ELEC-0617** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 37.8 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.38</strong> — r_ac = ηV_T / I = (2×26 mV)/(37.8 mA) = 1.38 Ω.</details>

**DRILL-ELEC-0618** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=60kΩ, R₂=20kΩ, R_C=3.3kΩ, R_E=3.1kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.69</strong> — V_TH=3.00V, R_TH=15.00kΩ ⇒ I_B=7.01μA, I_C=0.701mA ⇒ V_C = V_CC − I_C R_C = 9.69 V.</details>

**DRILL-ELEC-0619** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 11111₂ − 1000011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-36</strong> — 11111₂ = 31, 1000011₂ = 67 ⇒ 31 − 67 = -36.</details>

**DRILL-ELEC-0620** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.2 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>42.1</strong> — I_C,sat = (10−0.2)/1.2 = 8.167 mA ⇒ I_B,min = 0.1021 mA ⇒ R_B,max = (5−0.7)/0.1021 = 42.1 kΩ.</details>

**DRILL-ELEC-0621** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 23 V, R_S = 330 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>26.45</strong> — V_i,min = V_Z(1 + R_S/R_L) = 23(1 + 330/2200) = 26.45 V.</details>

**DRILL-ELEC-0622** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 220 Ω, R_L = 1000 Ω, I_ZM = 90 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>39.32</strong> — V_i,min = 19.52 V; V_i,max = V_i,min + I_ZM R_S = 19.52 + 19.80 = 39.32 V.</details>

**DRILL-ELEC-0623** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 50, V₁ = 82 μV, V₂ = 36 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>188.72</strong> — V_d = 46 μV, V_cm = 59.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 188.72 mV.</details>

**DRILL-ELEC-0624** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 1100 Ω, V_in = 1.07 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-5.35</strong> — V_out = −(R_f/R₁)V_in = −(1100/220)×1.07 = -5.35 V.</details>

**DRILL-ELEC-0625** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 88.0 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.30</strong> — r_ac = ηV_T / I = (1×26 mV)/(88.0 mA) = 0.30 Ω.</details>

**DRILL-ELEC-0626** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=60kΩ, R₂=40kΩ, R_C=4.8kΩ, R_E=3.6kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.95</strong> — V_TH=7.20V, R_TH=24.00kΩ ⇒ I_B=16.77μA, I_C=1.677mA ⇒ V_C = V_CC − I_C R_C = 9.95 V.</details>

**DRILL-ELEC-0627** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 101100₂ − 101000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>4</strong> — 101100₂ = 44, 101000₂ = 40 ⇒ 44 − 40 = 4.</details>

**DRILL-ELEC-0628** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 22 kΩ and C = 1 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.23</strong> — f₀ = 1/(2πRC) = 7234.3 Hz = 7.23 kHz.</details>

**DRILL-ELEC-0629** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 1.3 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>56.8</strong> — I_C,sat = (12−0.2)/1.3 = 9.077 mA ⇒ I_B,min = 0.0756 mA ⇒ R_B,max = (5−0.7)/0.0756 = 56.8 kΩ.</details>

**DRILL-ELEC-0630** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 220 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.60</strong> — V_i,min = V_Z(1 + R_S/R_L) = 6(1 + 220/2200) = 6.60 V.</details>

**DRILL-ELEC-0631** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 100 Ω, R_L = 470 Ω, I_ZM = 51 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.80</strong> — V_i,min = 9.70 V; V_i,max = V_i,min + I_ZM R_S = 9.70 + 5.10 = 14.80 V.</details>

**DRILL-ELEC-0632** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 1000, V₁ = 299 μV, V₂ = 246 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>532.73</strong> — V_d = 53 μV, V_cm = 272.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 532.73 mV.</details>

**DRILL-ELEC-0633** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 4700 Ω, V_in = 1.26 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-12.60</strong> — V_out = −(R_f/R₁)V_in = −(4700/470)×1.26 = -12.60 V.</details>

**DRILL-ELEC-0634** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 1.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>37.14</strong> — r_ac = ηV_T / I = (2×26 mV)/(1.4 mA) = 37.14 Ω.</details>

**DRILL-ELEC-0635** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=60kΩ, R₂=50kΩ, R_C=1.8kΩ, R_E=1.6kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.00</strong> — V_TH=9.09V, R_TH=27.27kΩ ⇒ I_B=44.43μA, I_C=4.443mA ⇒ V_C = V_CC − I_C R_C = 12.00 V.</details>

**DRILL-ELEC-0636** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 110110₂ − 1000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>46</strong> — 110110₂ = 54, 1000₂ = 8 ⇒ 54 − 8 = 46.</details>

**DRILL-ELEC-0637** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 4.2 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>75.2</strong> — I_C,sat = (15−0.2)/4.2 = 3.524 mA ⇒ I_B,min = 0.0705 mA ⇒ R_B,max = (6−0.7)/0.0705 = 75.2 kΩ.</details>

**DRILL-ELEC-0638** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 470 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.13</strong> — V_i,min = V_Z(1 + R_S/R_L) = 8(1 + 470/1200) = 11.13 V.</details>

**DRILL-ELEC-0639** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 125 Ω, R_L = 470 Ω, I_ZM = 36 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.36</strong> — V_i,min = 8.86 V; V_i,max = V_i,min + I_ZM R_S = 8.86 + 4.50 = 13.36 V.</details>

**DRILL-ELEC-0640** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 1000, V₁ = 274 μV, V₂ = 240 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>171.28</strong> — V_d = 34 μV, V_cm = 257.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 171.28 mV.</details>

**DRILL-ELEC-0641** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 1980 Ω, V_in = 0.74 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-6.66</strong> — V_out = −(R_f/R₁)V_in = −(1980/220)×0.74 = -6.66 V.</details>

**DRILL-ELEC-0642** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 67.8 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.38</strong> — r_ac = ηV_T / I = (1×26 mV)/(67.8 mA) = 0.38 Ω.</details>

**DRILL-ELEC-0643** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=20kΩ, R_C=4.6kΩ, R_E=2.7kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.72</strong> — V_TH=3.33V, R_TH=16.67kΩ ⇒ I_B=6.21μA, I_C=0.931mA ⇒ V_C = V_CC − I_C R_C = 15.72 V.</details>

**DRILL-ELEC-0644** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 11110₂ − 1000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>22</strong> — 11110₂ = 30, 1000₂ = 8 ⇒ 30 − 8 = 22.</details>

**DRILL-ELEC-0645** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.0 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>39.1</strong> — I_C,sat = (9−0.2)/1.0 = 8.800 mA ⇒ I_B,min = 0.1100 mA ⇒ R_B,max = (5−0.7)/0.1100 = 39.1 kΩ.</details>

**DRILL-ELEC-0646** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 470 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>32.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 16(1 + 470/470) = 32.00 V.</details>

**DRILL-ELEC-0647** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 470 Ω, R_L = 1000 Ω, I_ZM = 67 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>55.01</strong> — V_i,min = 23.52 V; V_i,max = V_i,min + I_ZM R_S = 23.52 + 31.49 = 55.01 V.</details>

**DRILL-ELEC-0648** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 100, V₁ = 214 μV, V₂ = 175 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>204.72</strong> — V_d = 39 μV, V_cm = 194.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 204.72 mV.</details>

**DRILL-ELEC-0649** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 2820 Ω, V_in = 1.11 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-6.66</strong> — V_out = −(R_f/R₁)V_in = −(2820/470)×1.11 = -6.66 V.</details>

**DRILL-ELEC-0650** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 56.9 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.46</strong> — r_ac = ηV_T / I = (1×26 mV)/(56.9 mA) = 0.46 Ω.</details>

**DRILL-ELEC-0651** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=80kΩ, R₂=30kΩ, R_C=2.8kΩ, R_E=3.3kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.68</strong> — V_TH=4.91V, R_TH=21.82kΩ ⇒ I_B=11.85μA, I_C=1.185mA ⇒ V_C = V_CC − I_C R_C = 14.68 V.</details>

**DRILL-ELEC-0652** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1001001₂ − 101001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>32</strong> — 1001001₂ = 73, 101001₂ = 41 ⇒ 73 − 41 = 32.</details>

**DRILL-ELEC-0653** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 2.1 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>40.9</strong> — I_C,sat = (12−0.2)/2.1 = 5.619 mA ⇒ I_B,min = 0.0562 mA ⇒ R_B,max = (3−0.7)/0.0562 = 40.9 kΩ.</details>

**DRILL-ELEC-0654** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 330 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.22</strong> — V_i,min = V_Z(1 + R_S/R_L) = 19(1 + 330/1200) = 24.22 V.</details>

**DRILL-ELEC-0655** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 470 Ω, R_L = 680 Ω, I_ZM = 90 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>60.90</strong> — V_i,min = 18.60 V; V_i,max = V_i,min + I_ZM R_S = 18.60 + 42.30 = 60.90 V.</details>

**DRILL-ELEC-0656** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 500, V₁ = 265 μV, V₂ = 232 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>133.99</strong> — V_d = 33 μV, V_cm = 248.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 133.99 mV.</details>

**DRILL-ELEC-0657** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1100 Ω, V_in = 1.33 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-14.63</strong> — V_out = −(R_f/R₁)V_in = −(1100/100)×1.33 = -14.63 V.</details>

**DRILL-ELEC-0658** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 49.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.53</strong> — r_ac = ηV_T / I = (1×26 mV)/(49.2 mA) = 0.53 Ω.</details>

**DRILL-ELEC-0659** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=80kΩ, R₂=30kΩ, R_C=2.4kΩ, R_E=2.4kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.55</strong> — V_TH=3.27V, R_TH=21.82kΩ ⇒ I_B=5.10μA, I_C=1.020mA ⇒ V_C = V_CC − I_C R_C = 9.55 V.</details>

**DRILL-ELEC-0660** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 10000₂ − 11111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-15</strong> — 10000₂ = 16, 11111₂ = 31 ⇒ 16 − 31 = -15.</details>

**DRILL-ELEC-0661** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.0 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>73.3</strong> — I_C,sat = (9−0.2)/1.0 = 8.800 mA ⇒ I_B,min = 0.0587 mA ⇒ R_B,max = (5−0.7)/0.0587 = 73.3 kΩ.</details>

**DRILL-ELEC-0662** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 470 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>20.63</strong> — V_i,min = V_Z(1 + R_S/R_L) = 17(1 + 470/2200) = 20.63 V.</details>

**DRILL-ELEC-0663** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 125 Ω, R_L = 680 Ω, I_ZM = 43 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.48</strong> — V_i,min = 7.10 V; V_i,max = V_i,min + I_ZM R_S = 7.10 + 5.38 = 12.48 V.</details>

**DRILL-ELEC-0664** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 50, V₁ = 300 μV, V₂ = 232 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>366.60</strong> — V_d = 68 μV, V_cm = 266.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 366.60 mV.</details>

**DRILL-ELEC-0665** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1300 Ω, V_in = 1.16 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-15.08</strong> — V_out = −(R_f/R₁)V_in = −(1300/100)×1.16 = -15.08 V.</details>

**DRILL-ELEC-0666** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 94.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.27</strong> — r_ac = ηV_T / I = (1×26 mV)/(94.7 mA) = 0.27 Ω.</details>

**DRILL-ELEC-0667** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=60kΩ, R₂=50kΩ, R_C=4.0kΩ, R_E=2.9kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.65</strong> — V_TH=8.18V, R_TH=27.27kΩ ⇒ I_B=23.37μA, I_C=2.337mA ⇒ V_C = V_CC − I_C R_C = 8.65 V.</details>

**DRILL-ELEC-0668** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 110010₂ − 1000010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-16</strong> — 110010₂ = 50, 1000010₂ = 66 ⇒ 50 − 66 = -16.</details>

**DRILL-ELEC-0669** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 0.8 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.1</strong> — I_C,sat = (9−0.2)/0.8 = 11.000 mA ⇒ I_B,min = 0.0917 mA ⇒ R_B,max = (3−0.7)/0.0917 = 25.1 kΩ.</details>

**DRILL-ELEC-0670** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 150 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.15</strong> — V_i,min = V_Z(1 + R_S/R_L) = 13(1 + 150/470) = 17.15 V.</details>

**DRILL-ELEC-0671** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 220 Ω, R_L = 470 Ω, I_ZM = 71 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>31.77</strong> — V_i,min = 16.15 V; V_i,max = V_i,min + I_ZM R_S = 16.15 + 15.62 = 31.77 V.</details>

**DRILL-ELEC-0672** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 1000, V₁ = 170 μV, V₂ = 119 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>102.29</strong> — V_d = 51 μV, V_cm = 144.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 102.29 mV.</details>

**DRILL-ELEC-0673** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 200 Ω, V_in = 1.34 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-2.68</strong> — V_out = −(R_f/R₁)V_in = −(200/100)×1.34 = -2.68 V.</details>

**DRILL-ELEC-0674** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 1.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.25</strong> — r_ac = ηV_T / I = (1×26 mV)/(1.6 mA) = 16.25 Ω.</details>

**DRILL-ELEC-0675** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=100kΩ, R₂=30kΩ, R_C=4.6kΩ, R_E=2.8kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.66</strong> — V_TH=3.46V, R_TH=23.08kΩ ⇒ I_B=4.71μA, I_C=0.943mA ⇒ V_C = V_CC − I_C R_C = 10.66 V.</details>

**DRILL-ELEC-0676** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111010₂ − 111001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1</strong> — 111010₂ = 58, 111001₂ = 57 ⇒ 58 − 57 = 1.</details>

**DRILL-ELEC-0677** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.5 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>70.4</strong> — I_C,sat = (10−0.2)/1.5 = 6.533 mA ⇒ I_B,min = 0.0327 mA ⇒ R_B,max = (3−0.7)/0.0327 = 70.4 kΩ.</details>

**DRILL-ELEC-0678** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 470 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>22.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 11(1 + 470/470) = 22.00 V.</details>

**DRILL-ELEC-0679** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 100 Ω, R_L = 470 Ω, I_ZM = 39 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.60</strong> — V_i,min = 9.70 V; V_i,max = V_i,min + I_ZM R_S = 9.70 + 3.90 = 13.60 V.</details>

**DRILL-ELEC-0680** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 500, V₁ = 231 μV, V₂ = 169 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>62.40</strong> — V_d = 62 μV, V_cm = 200.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 62.40 mV.</details>

**DRILL-ELEC-0681** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 7050 Ω, V_in = 1.66 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-24.90</strong> — V_out = −(R_f/R₁)V_in = −(7050/470)×1.66 = -24.90 V.</details>

**DRILL-ELEC-0682** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 77.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.34</strong> — r_ac = ηV_T / I = (1×26 mV)/(77.5 mA) = 0.34 Ω.</details>

**DRILL-ELEC-0683** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=100kΩ, R₂=20kΩ, R_C=4.1kΩ, R_E=1.2kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.69</strong> — V_TH=3.00V, R_TH=16.67kΩ ⇒ I_B=8.92μA, I_C=1.784mA ⇒ V_C = V_CC − I_C R_C = 10.69 V.</details>

**DRILL-ELEC-0684** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1000101₂ − 101010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>27</strong> — 1000101₂ = 69, 101010₂ = 42 ⇒ 69 − 42 = 27.</details>

**DRILL-ELEC-0685** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 4.5 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>175.9</strong> — I_C,sat = (9−0.2)/4.5 = 1.956 mA ⇒ I_B,min = 0.0244 mA ⇒ R_B,max = (5−0.7)/0.0244 = 175.9 kΩ.</details>

**DRILL-ELEC-0686** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 100 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.80</strong> — V_i,min = V_Z(1 + R_S/R_L) = 8(1 + 100/1000) = 8.80 V.</details>

**DRILL-ELEC-0687** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 100 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>52.31</strong> — V_i,min = 19.31 V; V_i,max = V_i,min + I_ZM R_S = 19.31 + 33.00 = 52.31 V.</details>

**DRILL-ELEC-0688** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 200, V₁ = 81 μV, V₂ = 71 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>41.52</strong> — V_d = 10 μV, V_cm = 76.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 41.52 mV.</details>

**DRILL-ELEC-0689** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 4000 Ω, V_in = 0.45 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.80</strong> — V_out = −(R_f/R₁)V_in = −(4000/1000)×0.45 = -1.80 V.</details>

**DRILL-ELEC-0690** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 9.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.53</strong> — r_ac = ηV_T / I = (2×26 mV)/(9.4 mA) = 5.53 Ω.</details>

**DRILL-ELEC-0691** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=60kΩ, R₂=30kΩ, R_C=5.0kΩ, R_E=1.9kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.28</strong> — V_TH=5.00V, R_TH=20.00kΩ ⇒ I_B=10.70μA, I_C=2.145mA ⇒ V_C = V_CC − I_C R_C = 4.28 V.</details>

**DRILL-ELEC-0692** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1001011₂ − 110101₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>22</strong> — 1001011₂ = 75, 110101₂ = 53 ⇒ 75 − 53 = 22.</details>

**DRILL-ELEC-0693** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 3.4 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>132.9</strong> — I_C,sat = (9−0.2)/3.4 = 2.588 mA ⇒ I_B,min = 0.0324 mA ⇒ R_B,max = (5−0.7)/0.0324 = 132.9 kΩ.</details>

**DRILL-ELEC-0694** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 22 V, R_S = 100 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>23.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 22(1 + 100/2200) = 23.00 V.</details>

**DRILL-ELEC-0695** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 5 V, R_S = 125 Ω, R_L = 680 Ω, I_ZM = 78 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.67</strong> — V_i,min = 5.92 V; V_i,max = V_i,min + I_ZM R_S = 5.92 + 9.75 = 15.67 V.</details>

**DRILL-ELEC-0696** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 100, V₁ = 169 μV, V₂ = 138 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>162.68</strong> — V_d = 31 μV, V_cm = 153.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 162.68 mV.</details>

**DRILL-ELEC-0697** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 10000 Ω, V_in = 1.65 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-16.50</strong> — V_out = −(R_f/R₁)V_in = −(10000/1000)×1.65 = -16.50 V.</details>

**DRILL-ELEC-0698** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 5.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.64</strong> — r_ac = ηV_T / I = (1×26 mV)/(5.6 mA) = 4.64 Ω.</details>

**DRILL-ELEC-0699** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=80kΩ, R₂=30kΩ, R_C=2.0kΩ, R_E=1.2kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.60</strong> — V_TH=4.91V, R_TH=21.82kΩ ⇒ I_B=16.00μA, I_C=3.201mA ⇒ V_C = V_CC − I_C R_C = 11.60 V.</details>

**DRILL-ELEC-0700** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100₂ − 101001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-29</strong> — 1100₂ = 12, 101001₂ = 41 ⇒ 12 − 41 = -29.</details>

**DRILL-ELEC-0701** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 2.3 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>167.6</strong> — I_C,sat = (12−0.2)/2.3 = 5.130 mA ⇒ I_B,min = 0.0257 mA ⇒ R_B,max = (5−0.7)/0.0257 = 167.6 kΩ.</details>

**DRILL-ELEC-0702** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 125 Ω, R_L = 1200 Ω, I_ZM = 32 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.98</strong> — V_i,min = 20.98 V; V_i,max = V_i,min + I_ZM R_S = 20.98 + 4.00 = 24.98 V.</details>

**DRILL-ELEC-0703** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 200, V₁ = 130 μV, V₂ = 75 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>555.12</strong> — V_d = 55 μV, V_cm = 102.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 555.12 mV.</details>

**DRILL-ELEC-0704** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 5000 Ω, V_in = 0.18 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.90</strong> — V_out = −(R_f/R₁)V_in = −(5000/1000)×0.18 = -0.90 V.</details>

**DRILL-ELEC-0705** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 47.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.10</strong> — r_ac = ηV_T / I = (2×26 mV)/(47.2 mA) = 1.10 Ω.</details>

**DRILL-ELEC-0706** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=100kΩ, R₂=40kΩ, R_C=2.7kΩ, R_E=3.0kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.26</strong> — V_TH=5.14V, R_TH=28.57kΩ ⇒ I_B=9.23μA, I_C=1.384mA ⇒ V_C = V_CC − I_C R_C = 14.26 V.</details>

**DRILL-ELEC-0707** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111011₂ − 110101₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>6</strong> — 111011₂ = 59, 110101₂ = 53 ⇒ 59 − 53 = 6.</details>

**DRILL-ELEC-0708** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 10 kΩ and C = 22 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.72</strong> — f₀ = 1/(2πRC) = 723.4 Hz = 0.72 kHz.</details>

**DRILL-ELEC-0709** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 0.7 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.7</strong> — I_C,sat = (12−0.2)/0.7 = 16.857 mA ⇒ I_B,min = 0.3371 mA ⇒ R_B,max = (6−0.7)/0.3371 = 15.7 kΩ.</details>

**DRILL-ELEC-0710** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 100 Ω, R_L = 680 Ω, I_ZM = 31 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.42</strong> — V_i,min = 10.32 V; V_i,max = V_i,min + I_ZM R_S = 10.32 + 3.10 = 13.42 V.</details>

**DRILL-ELEC-0711** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 1000, V₁ = 266 μV, V₂ = 224 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>84.49</strong> — V_d = 42 μV, V_cm = 245.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 84.49 mV.</details>

**DRILL-ELEC-0712** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 3000 Ω, V_in = 1.26 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.78</strong> — V_out = −(R_f/R₁)V_in = −(3000/1000)×1.26 = -3.78 V.</details>

**DRILL-ELEC-0713** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 98.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.27</strong> — r_ac = ηV_T / I = (1×26 mV)/(98.1 mA) = 0.27 Ω.</details>

**DRILL-ELEC-0714** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=30kΩ, R_C=3.9kΩ, R_E=2.6kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.65</strong> — V_TH=4.62V, R_TH=23.08kΩ ⇒ I_B=13.71μA, I_C=1.371mA ⇒ V_C = V_CC − I_C R_C = 14.65 V.</details>

**DRILL-ELEC-0715** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1011000₂ − 110001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>39</strong> — 1011000₂ = 88, 110001₂ = 49 ⇒ 88 − 49 = 39.</details>

**DRILL-ELEC-0716** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.3 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>94.0</strong> — I_C,sat = (9−0.2)/1.3 = 6.769 mA ⇒ I_B,min = 0.0564 mA ⇒ R_B,max = (6−0.7)/0.0564 = 94.0 kΩ.</details>

**DRILL-ELEC-0717** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 220 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.68</strong> — V_i,min = V_Z(1 + R_S/R_L) = 10(1 + 220/470) = 14.68 V.</details>

**DRILL-ELEC-0718** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 100 Ω, R_L = 1000 Ω, I_ZM = 93 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>28.00</strong> — V_i,min = 18.70 V; V_i,max = V_i,min + I_ZM R_S = 18.70 + 9.30 = 28.00 V.</details>

**DRILL-ELEC-0719** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 200, V₁ = 280 μV, V₂ = 248 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>66.64</strong> — V_d = 32 μV, V_cm = 264.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 66.64 mV.</details>

**DRILL-ELEC-0720** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 1410 Ω, V_in = 1.29 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.87</strong> — V_out = −(R_f/R₁)V_in = −(1410/470)×1.29 = -3.87 V.</details>

**DRILL-ELEC-0721** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 13.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.95</strong> — r_ac = ηV_T / I = (1×26 mV)/(13.3 mA) = 1.95 Ω.</details>

**DRILL-ELEC-0722** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=40kΩ, R_C=4.9kΩ, R_E=1.3kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.08</strong> — V_TH=3.43V, R_TH=28.57kΩ ⇒ I_B=12.13μA, I_C=1.820mA ⇒ V_C = V_CC − I_C R_C = 3.08 V.</details>

**DRILL-ELEC-0723** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1000010₂ − 110100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>14</strong> — 1000010₂ = 66, 110100₂ = 52 ⇒ 66 − 52 = 14.</details>

**DRILL-ELEC-0724** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 1.5 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>80.6</strong> — I_C,sat = (15−0.2)/1.5 = 9.867 mA ⇒ I_B,min = 0.0658 mA ⇒ R_B,max = (6−0.7)/0.0658 = 80.6 kΩ.</details>

**DRILL-ELEC-0725** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 220 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.40</strong> — V_i,min = V_Z(1 + R_S/R_L) = 20(1 + 220/1000) = 24.40 V.</details>

**DRILL-ELEC-0726** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 100 Ω, R_L = 470 Ω, I_ZM = 32 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.69</strong> — V_i,min = 8.49 V; V_i,max = V_i,min + I_ZM R_S = 8.49 + 3.20 = 11.69 V.</details>

**DRILL-ELEC-0727** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 500, V₁ = 280 μV, V₂ = 263 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>70.17</strong> — V_d = 17 μV, V_cm = 271.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 70.17 mV.</details>

**DRILL-ELEC-0728** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 3760 Ω, V_in = 0.99 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-7.92</strong> — V_out = −(R_f/R₁)V_in = −(3760/470)×0.99 = -7.92 V.</details>

**DRILL-ELEC-0729** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 22.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.18</strong> — r_ac = ηV_T / I = (1×26 mV)/(22.1 mA) = 1.18 Ω.</details>

**DRILL-ELEC-0730** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=80kΩ, R₂=40kΩ, R_C=4.8kΩ, R_E=2.6kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.21</strong> — V_TH=6.00V, R_TH=26.67kΩ ⇒ I_B=18.32μA, I_C=1.832mA ⇒ V_C = V_CC − I_C R_C = 9.21 V.</details>

**DRILL-ELEC-0731** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111010₂ − 111100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-2</strong> — 111010₂ = 58, 111100₂ = 60 ⇒ 58 − 60 = -2.</details>

**DRILL-ELEC-0732** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 2.6 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>171.1</strong> — I_C,sat = (10−0.2)/2.6 = 3.769 mA ⇒ I_B,min = 0.0251 mA ⇒ R_B,max = (5−0.7)/0.0251 = 171.1 kΩ.</details>

**DRILL-ELEC-0733** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 330 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>18.40</strong> — V_i,min = V_Z(1 + R_S/R_L) = 16(1 + 330/2200) = 18.40 V.</details>

**DRILL-ELEC-0734** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 125 Ω, R_L = 1000 Ω, I_ZM = 25 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.25</strong> — V_i,min = 10.12 V; V_i,max = V_i,min + I_ZM R_S = 10.12 + 3.12 = 13.25 V.</details>

**DRILL-ELEC-0735** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 50, V₁ = 175 μV, V₂ = 115 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>251.60</strong> — V_d = 60 μV, V_cm = 145.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 251.60 mV.</details>

**DRILL-ELEC-0736** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 12000 Ω, V_in = 1.14 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-13.68</strong> — V_out = −(R_f/R₁)V_in = −(12000/1000)×1.14 = -13.68 V.</details>

**DRILL-ELEC-0737** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 51.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.02</strong> — r_ac = ηV_T / I = (2×26 mV)/(51.1 mA) = 1.02 Ω.</details>

**DRILL-ELEC-0738** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=80kΩ, R₂=40kΩ, R_C=3.4kΩ, R_E=2.6kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.95</strong> — V_TH=5.00V, R_TH=26.67kΩ ⇒ I_B=14.87μA, I_C=1.487mA ⇒ V_C = V_CC − I_C R_C = 9.95 V.</details>

**DRILL-ELEC-0739** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1001001₂ − 111111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>10</strong> — 1001001₂ = 73, 111111₂ = 63 ⇒ 73 − 63 = 10.</details>

**DRILL-ELEC-0740** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 4.4 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>157.6</strong> — I_C,sat = (15−0.2)/4.4 = 3.364 mA ⇒ I_B,min = 0.0336 mA ⇒ R_B,max = (6−0.7)/0.0336 = 157.6 kΩ.</details>

**DRILL-ELEC-0741** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 470 Ω, R_L = 470 Ω, I_ZM = 96 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>77.12</strong> — V_i,min = 32.00 V; V_i,max = V_i,min + I_ZM R_S = 32.00 + 45.12 = 77.12 V.</details>

**DRILL-ELEC-0742** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 50, V₁ = 257 μV, V₂ = 190 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>71.47</strong> — V_d = 67 μV, V_cm = 223.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 71.47 mV.</details>

**DRILL-ELEC-0743** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1200 Ω, V_in = 0.36 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-4.32</strong> — V_out = −(R_f/R₁)V_in = −(1200/100)×0.36 = -4.32 V.</details>

**DRILL-ELEC-0744** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 22.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.16</strong> — r_ac = ηV_T / I = (1×26 mV)/(22.4 mA) = 1.16 Ω.</details>

**DRILL-ELEC-0745** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=80kΩ, R₂=30kΩ, R_C=3.6kΩ, R_E=2.6kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.74</strong> — V_TH=3.27V, R_TH=21.82kΩ ⇒ I_B=9.05μA, I_C=0.905mA ⇒ V_C = V_CC − I_C R_C = 8.74 V.</details>

**DRILL-ELEC-0746** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100110₂ − 1001100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-38</strong> — 100110₂ = 38, 1001100₂ = 76 ⇒ 38 − 76 = -38.</details>

**DRILL-ELEC-0747** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.0 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>108.2</strong> — I_C,sat = (10−0.2)/1.0 = 9.800 mA ⇒ I_B,min = 0.0490 mA ⇒ R_B,max = (6−0.7)/0.0490 = 108.2 kΩ.</details>

**DRILL-ELEC-0748** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 470 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.64</strong> — V_i,min = V_Z(1 + R_S/R_L) = 12(1 + 470/1000) = 17.64 V.</details>

**DRILL-ELEC-0749** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 100 Ω, R_L = 1200 Ω, I_ZM = 23 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.80</strong> — V_i,min = 6.50 V; V_i,max = V_i,min + I_ZM R_S = 6.50 + 2.30 = 8.80 V.</details>

**DRILL-ELEC-0750** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 50, V₁ = 178 μV, V₂ = 108 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>291.44</strong> — V_d = 70 μV, V_cm = 143.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 291.44 mV.</details>

**DRILL-ELEC-0751** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 84.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.31</strong> — r_ac = ηV_T / I = (1×26 mV)/(84.3 mA) = 0.31 Ω.</details>

**DRILL-ELEC-0752** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=30kΩ, R_C=2.2kΩ, R_E=1.4kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.01</strong> — V_TH=2.77V, R_TH=23.08kΩ ⇒ I_B=6.80μA, I_C=1.359mA ⇒ V_C = V_CC − I_C R_C = 9.01 V.</details>

**DRILL-ELEC-0753** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010001₂ − 1000111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>10</strong> — 1010001₂ = 81, 1000111₂ = 71 ⇒ 81 − 71 = 10.</details>

**DRILL-ELEC-0754** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 1.9 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>18.5</strong> — I_C,sat = (12−0.2)/1.9 = 6.211 mA ⇒ I_B,min = 0.1242 mA ⇒ R_B,max = (3−0.7)/0.1242 = 18.5 kΩ.</details>

**DRILL-ELEC-0755** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 150 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.95</strong> — V_i,min = V_Z(1 + R_S/R_L) = 14(1 + 150/2200) = 14.95 V.</details>

**DRILL-ELEC-0756** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 63 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>37.13</strong> — V_i,min = 16.34 V; V_i,max = V_i,min + I_ZM R_S = 16.34 + 20.79 = 37.13 V.</details>

**DRILL-ELEC-0757** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 500, V₁ = 217 μV, V₂ = 186 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>314.03</strong> — V_d = 31 μV, V_cm = 201.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 314.03 mV.</details>

**DRILL-ELEC-0758** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 3000 Ω, V_in = 0.34 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.02</strong> — V_out = −(R_f/R₁)V_in = −(3000/1000)×0.34 = -1.02 V.</details>

**DRILL-ELEC-0759** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 32.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.80</strong> — r_ac = ηV_T / I = (1×26 mV)/(32.5 mA) = 0.80 Ω.</details>

**DRILL-ELEC-0760** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=80kΩ, R₂=40kΩ, R_C=2.4kΩ, R_E=2.8kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.89</strong> — V_TH=6.00V, R_TH=26.67kΩ ⇒ I_B=17.13μA, I_C=1.713mA ⇒ V_C = V_CC − I_C R_C = 13.89 V.</details>

**DRILL-ELEC-0761** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1011110₂ − 11110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>64</strong> — 1011110₂ = 94, 11110₂ = 30 ⇒ 94 − 30 = 64.</details>

**DRILL-ELEC-0762** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 0.7 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>27.4</strong> — I_C,sat = (9−0.2)/0.7 = 12.571 mA ⇒ I_B,min = 0.0838 mA ⇒ R_B,max = (3−0.7)/0.0838 = 27.4 kΩ.</details>

**DRILL-ELEC-0763** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 330 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>22.95</strong> — V_i,min = V_Z(1 + R_S/R_L) = 18(1 + 330/1200) = 22.95 V.</details>

**DRILL-ELEC-0764** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 330 Ω, R_L = 470 Ω, I_ZM = 21 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>23.95</strong> — V_i,min = 17.02 V; V_i,max = V_i,min + I_ZM R_S = 17.02 + 6.93 = 23.95 V.</details>

**DRILL-ELEC-0765** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 200, V₁ = 240 μV, V₂ = 185 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>280.31</strong> — V_d = 55 μV, V_cm = 212.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 280.31 mV.</details>

**DRILL-ELEC-0766** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 2860 Ω, V_in = 1.63 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-21.19</strong> — V_out = −(R_f/R₁)V_in = −(2860/220)×1.63 = -21.19 V.</details>

**DRILL-ELEC-0767** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 2.8 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>18.57</strong> — r_ac = ηV_T / I = (2×26 mV)/(2.8 mA) = 18.57 Ω.</details>

**DRILL-ELEC-0768** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=80kΩ, R₂=40kΩ, R_C=4.4kΩ, R_E=2.4kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.60</strong> — V_TH=4.00V, R_TH=26.67kΩ ⇒ I_B=12.26μA, I_C=1.226mA ⇒ V_C = V_CC − I_C R_C = 6.60 V.</details>

**DRILL-ELEC-0769** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1011000₂ − 1001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>79</strong> — 1011000₂ = 88, 1001₂ = 9 ⇒ 88 − 9 = 79.</details>

**DRILL-ELEC-0770** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 2.0 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>48.9</strong> — I_C,sat = (9−0.2)/2.0 = 4.400 mA ⇒ I_B,min = 0.0880 mA ⇒ R_B,max = (5−0.7)/0.0880 = 48.9 kΩ.</details>

**DRILL-ELEC-0771** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 330 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.35</strong> — V_i,min = V_Z(1 + R_S/R_L) = 9(1 + 330/2200) = 10.35 V.</details>

**DRILL-ELEC-0772** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 100 Ω, R_L = 470 Ω, I_ZM = 74 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.95</strong> — V_i,min = 14.55 V; V_i,max = V_i,min + I_ZM R_S = 14.55 + 7.40 = 21.95 V.</details>

**DRILL-ELEC-0773** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 50, V₁ = 211 μV, V₂ = 164 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>101.50</strong> — V_d = 47 μV, V_cm = 187.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 101.50 mV.</details>

**DRILL-ELEC-0774** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 200 Ω, V_in = 0.12 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.24</strong> — V_out = −(R_f/R₁)V_in = −(200/100)×0.12 = -0.24 V.</details>

**DRILL-ELEC-0775** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 39.0 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.67</strong> — r_ac = ηV_T / I = (1×26 mV)/(39.0 mA) = 0.67 Ω.</details>

**DRILL-ELEC-0776** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=60kΩ, R₂=40kΩ, R_C=4.3kΩ, R_E=3.9kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.31</strong> — V_TH=7.20V, R_TH=24.00kΩ ⇒ I_B=15.55μA, I_C=1.555mA ⇒ V_C = V_CC − I_C R_C = 11.31 V.</details>

**DRILL-ELEC-0777** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100100₂ − 100101₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>63</strong> — 1100100₂ = 100, 100101₂ = 37 ⇒ 100 − 37 = 63.</details>

**DRILL-ELEC-0778** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 2.9 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>195.4</strong> — I_C,sat = (12−0.2)/2.9 = 4.069 mA ⇒ I_B,min = 0.0271 mA ⇒ R_B,max = (6−0.7)/0.0271 = 195.4 kΩ.</details>

**DRILL-ELEC-0779** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 220 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.40</strong> — V_i,min = V_Z(1 + R_S/R_L) = 14(1 + 220/2200) = 15.40 V.</details>

**DRILL-ELEC-0780** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 470 Ω, R_L = 1000 Ω, I_ZM = 36 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>40.44</strong> — V_i,min = 23.52 V; V_i,max = V_i,min + I_ZM R_S = 23.52 + 16.92 = 40.44 V.</details>

**DRILL-ELEC-0781** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 200, V₁ = 234 μV, V₂ = 202 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>165.45</strong> — V_d = 32 μV, V_cm = 218.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 165.45 mV.</details>

**DRILL-ELEC-0782** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 7050 Ω, V_in = 1.34 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-20.10</strong> — V_out = −(R_f/R₁)V_in = −(7050/470)×1.34 = -20.10 V.</details>

**DRILL-ELEC-0783** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 99.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.26</strong> — r_ac = ηV_T / I = (1×26 mV)/(99.4 mA) = 0.26 Ω.</details>

**DRILL-ELEC-0784** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=20kΩ, R_C=3.9kΩ, R_E=3.1kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.93</strong> — V_TH=3.33V, R_TH=16.67kΩ ⇒ I_B=9.83μA, I_C=0.787mA ⇒ V_C = V_CC − I_C R_C = 16.93 V.</details>

**DRILL-ELEC-0785** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100111₂ − 1001100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>27</strong> — 1100111₂ = 103, 1001100₂ = 76 ⇒ 103 − 76 = 27.</details>

**DRILL-ELEC-0786** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 4.2 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>113.6</strong> — I_C,sat = (10−0.2)/4.2 = 2.333 mA ⇒ I_B,min = 0.0467 mA ⇒ R_B,max = (6−0.7)/0.0467 = 113.6 kΩ.</details>

**DRILL-ELEC-0787** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 21 V, R_S = 470 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>29.22</strong> — V_i,min = V_Z(1 + R_S/R_L) = 21(1 + 470/1200) = 29.22 V.</details>

**DRILL-ELEC-0788** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 220 Ω, R_L = 470 Ω, I_ZM = 33 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>32.22</strong> — V_i,min = 24.96 V; V_i,max = V_i,min + I_ZM R_S = 24.96 + 7.26 = 32.22 V.</details>

**DRILL-ELEC-0789** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 100, V₁ = 265 μV, V₂ = 197 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>140.62</strong> — V_d = 68 μV, V_cm = 231.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 140.62 mV.</details>

**DRILL-ELEC-0790** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 6580 Ω, V_in = 1.19 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-16.66</strong> — V_out = −(R_f/R₁)V_in = −(6580/470)×1.19 = -16.66 V.</details>

**DRILL-ELEC-0791** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 60.9 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.43</strong> — r_ac = ηV_T / I = (1×26 mV)/(60.9 mA) = 0.43 Ω.</details>

**DRILL-ELEC-0792** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=60kΩ, R₂=40kΩ, R_C=3.1kΩ, R_E=1.8kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.67</strong> — V_TH=6.00V, R_TH=24.00kΩ ⇒ I_B=17.92μA, I_C=2.688mA ⇒ V_C = V_CC − I_C R_C = 6.67 V.</details>

**DRILL-ELEC-0793** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100011₂ − 1001110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-43</strong> — 100011₂ = 35, 1001110₂ = 78 ⇒ 35 − 78 = -43.</details>

**DRILL-ELEC-0794** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 2.6 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>151.1</strong> — I_C,sat = (15−0.2)/2.6 = 5.692 mA ⇒ I_B,min = 0.0285 mA ⇒ R_B,max = (5−0.7)/0.0285 = 151.1 kΩ.</details>

**DRILL-ELEC-0795** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 220 Ω, R_L = 1000 Ω, I_ZM = 85 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>32.12</strong> — V_i,min = 13.42 V; V_i,max = V_i,min + I_ZM R_S = 13.42 + 18.70 = 32.12 V.</details>

**DRILL-ELEC-0796** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 1000, V₁ = 193 μV, V₂ = 175 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>90.92</strong> — V_d = 18 μV, V_cm = 184.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 90.92 mV.</details>

**DRILL-ELEC-0797** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1200 Ω, V_in = 0.41 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-4.92</strong> — V_out = −(R_f/R₁)V_in = −(1200/100)×0.41 = -4.92 V.</details>

**DRILL-ELEC-0798** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 93.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.28</strong> — r_ac = ηV_T / I = (1×26 mV)/(93.7 mA) = 0.28 Ω.</details>

**DRILL-ELEC-0799** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=40kΩ, R₂=20kΩ, R_C=4.9kΩ, R_E=1.9kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.82</strong> — V_TH=4.00V, R_TH=13.33kΩ ⇒ I_B=8.35μA, I_C=1.670mA ⇒ V_C = V_CC − I_C R_C = 3.82 V.</details>

**DRILL-ELEC-0800** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100101₂ − 1111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>86</strong> — 1100101₂ = 101, 1111₂ = 15 ⇒ 101 − 15 = 86.</details>

**DRILL-ELEC-0801** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.8 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>63.4</strong> — I_C,sat = (10−0.2)/1.8 = 5.444 mA ⇒ I_B,min = 0.0363 mA ⇒ R_B,max = (3−0.7)/0.0363 = 63.4 kΩ.</details>

**DRILL-ELEC-0802** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 100 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.50</strong> — V_i,min = V_Z(1 + R_S/R_L) = 6(1 + 100/1200) = 6.50 V.</details>

**DRILL-ELEC-0803** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 100 Ω, R_L = 1200 Ω, I_ZM = 27 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.78</strong> — V_i,min = 14.08 V; V_i,max = V_i,min + I_ZM R_S = 14.08 + 2.70 = 16.78 V.</details>

**DRILL-ELEC-0804** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 100, V₁ = 89 μV, V₂ = 35 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>218.48</strong> — V_d = 54 μV, V_cm = 62.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 218.48 mV.</details>

**DRILL-ELEC-0805** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 4700 Ω, V_in = 1.32 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-13.20</strong> — V_out = −(R_f/R₁)V_in = −(4700/470)×1.32 = -13.20 V.</details>

**DRILL-ELEC-0806** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 49.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.05</strong> — r_ac = ηV_T / I = (2×26 mV)/(49.7 mA) = 1.05 Ω.</details>

**DRILL-ELEC-0807** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=40kΩ, R_C=4.3kΩ, R_E=1.3kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.33</strong> — V_TH=9.00V, R_TH=20.00kΩ ⇒ I_B=54.86μA, I_C=3.179mA ⇒ V_C = V_CC − I_C R_C = 4.33 V.</details>

**DRILL-ELEC-0808** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110110₂ − 1001111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>39</strong> — 1110110₂ = 118, 1001111₂ = 79 ⇒ 118 − 79 = 39.</details>

**DRILL-ELEC-0809** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 2.0 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>36.4</strong> — I_C,sat = (12−0.2)/2.0 = 5.900 mA ⇒ I_B,min = 0.1180 mA ⇒ R_B,max = (5−0.7)/0.1180 = 36.4 kΩ.</details>

**DRILL-ELEC-0810** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 470 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 6(1 + 470/470) = 12.00 V.</details>

**DRILL-ELEC-0811** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 88 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>55.28</strong> — V_i,min = 13.92 V; V_i,max = V_i,min + I_ZM R_S = 13.92 + 41.36 = 55.28 V.</details>

**DRILL-ELEC-0812** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 100, V₁ = 208 μV, V₂ = 154 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>55.81</strong> — V_d = 54 μV, V_cm = 181.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 55.81 mV.</details>

**DRILL-ELEC-0813** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 480 Ω, V_in = 1.89 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-7.56</strong> — V_out = −(R_f/R₁)V_in = −(480/120)×1.89 = -7.56 V.</details>

**DRILL-ELEC-0814** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 52.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.50</strong> — r_ac = ηV_T / I = (1×26 mV)/(52.1 mA) = 0.50 Ω.</details>

**DRILL-ELEC-0815** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=40kΩ, R_C=3.3kΩ, R_E=1.3kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.62</strong> — V_TH=3.43V, R_TH=28.57kΩ ⇒ I_B=20.38μA, I_C=1.631mA ⇒ V_C = V_CC − I_C R_C = 6.62 V.</details>

**DRILL-ELEC-0816** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1111₂ − 1000000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-49</strong> — 1111₂ = 15, 1000000₂ = 64 ⇒ 15 − 64 = -49.</details>

**DRILL-ELEC-0817** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.5 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>58.6</strong> — I_C,sat = (9−0.2)/1.5 = 5.867 mA ⇒ I_B,min = 0.0733 mA ⇒ R_B,max = (5−0.7)/0.0733 = 58.6 kΩ.</details>

**DRILL-ELEC-0818** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 150 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.25</strong> — V_i,min = V_Z(1 + R_S/R_L) = 10(1 + 150/1200) = 11.25 V.</details>

**DRILL-ELEC-0819** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 330 Ω, R_L = 1200 Ω, I_ZM = 72 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>46.71</strong> — V_i,min = 22.95 V; V_i,max = V_i,min + I_ZM R_S = 22.95 + 23.76 = 46.71 V.</details>

**DRILL-ELEC-0820** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 500, V₁ = 225 μV, V₂ = 165 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>301.95</strong> — V_d = 60 μV, V_cm = 195.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 301.95 mV.</details>

**DRILL-ELEC-0821** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 600 Ω, V_in = 1.64 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.20</strong> — V_out = −(R_f/R₁)V_in = −(600/120)×1.64 = -8.20 V.</details>

**DRILL-ELEC-0822** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 44.0 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.59</strong> — r_ac = ηV_T / I = (1×26 mV)/(44.0 mA) = 0.59 Ω.</details>

**DRILL-ELEC-0823** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=40kΩ, R₂=50kΩ, R_C=2.4kΩ, R_E=2.0kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.93</strong> — V_TH=8.33V, R_TH=22.22kΩ ⇒ I_B=41.44μA, I_C=3.364mA ⇒ V_C = V_CC − I_C R_C = 6.93 V.</details>

**DRILL-ELEC-0824** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100011₂ − 1101₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>86</strong> — 1100011₂ = 99, 1101₂ = 13 ⇒ 99 − 13 = 86.</details>

**DRILL-ELEC-0825** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 2.4 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>44.8</strong> — I_C,sat = (15−0.2)/2.4 = 6.167 mA ⇒ I_B,min = 0.0514 mA ⇒ R_B,max = (3−0.7)/0.0514 = 44.8 kΩ.</details>

**DRILL-ELEC-0826** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 125 Ω, R_L = 1000 Ω, I_ZM = 21 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.00</strong> — V_i,min = 12.38 V; V_i,max = V_i,min + I_ZM R_S = 12.38 + 2.62 = 15.00 V.</details>

**DRILL-ELEC-0827** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 50, V₁ = 174 μV, V₂ = 138 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>39.12</strong> — V_d = 36 μV, V_cm = 156.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 39.12 mV.</details>

**DRILL-ELEC-0828** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 2640 Ω, V_in = 0.67 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.04</strong> — V_out = −(R_f/R₁)V_in = −(2640/220)×0.67 = -8.04 V.</details>

**DRILL-ELEC-0829** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 12.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.19</strong> — r_ac = ηV_T / I = (2×26 mV)/(12.4 mA) = 4.19 Ω.</details>

**DRILL-ELEC-0830** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=100kΩ, R₂=50kΩ, R_C=4.5kΩ, R_E=3.2kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.07</strong> — V_TH=6.00V, R_TH=33.33kΩ ⇒ I_B=10.26μA, I_C=1.539mA ⇒ V_C = V_CC − I_C R_C = 11.07 V.</details>

**DRILL-ELEC-0831** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1000111₂ − 101101₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>26</strong> — 1000111₂ = 71, 101101₂ = 45 ⇒ 71 − 45 = 26.</details>

**DRILL-ELEC-0832** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 4.5 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>176.4</strong> — I_C,sat = (9−0.2)/4.5 = 1.956 mA ⇒ I_B,min = 0.0130 mA ⇒ R_B,max = (3−0.7)/0.0130 = 176.4 kΩ.</details>

**DRILL-ELEC-0833** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 680 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.47</strong> — V_i,min = V_Z(1 + R_S/R_L) = 8(1 + 680/2200) = 10.47 V.</details>

**DRILL-ELEC-0834** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 95 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>41.75</strong> — V_i,min = 10.40 V; V_i,max = V_i,min + I_ZM R_S = 10.40 + 31.35 = 41.75 V.</details>

**DRILL-ELEC-0835** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 200, V₁ = 217 μV, V₂ = 189 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>290.15</strong> — V_d = 28 μV, V_cm = 203.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 290.15 mV.</details>

**DRILL-ELEC-0836** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 2350 Ω, V_in = 1.39 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-6.95</strong> — V_out = −(R_f/R₁)V_in = −(2350/470)×1.39 = -6.95 V.</details>

**DRILL-ELEC-0837** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 84.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.31</strong> — r_ac = ηV_T / I = (1×26 mV)/(84.6 mA) = 0.31 Ω.</details>

**DRILL-ELEC-0838** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=60kΩ, R₂=40kΩ, R_C=2.0kΩ, R_E=2.9kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.51</strong> — V_TH=6.00V, R_TH=24.00kΩ ⇒ I_B=8.73μA, I_C=1.747mA ⇒ V_C = V_CC − I_C R_C = 11.51 V.</details>

**DRILL-ELEC-0839** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101110₂ − 1110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>96</strong> — 1101110₂ = 110, 1110₂ = 14 ⇒ 110 − 14 = 96.</details>

**DRILL-ELEC-0840** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 22 kΩ and C = 4.7 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.54</strong> — f₀ = 1/(2πRC) = 1539.2 Hz = 1.54 kHz.</details>

**DRILL-ELEC-0841** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.8 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>131.9</strong> — I_C,sat = (9−0.2)/1.8 = 4.889 mA ⇒ I_B,min = 0.0326 mA ⇒ R_B,max = (5−0.7)/0.0326 = 131.9 kΩ.</details>

**DRILL-ELEC-0842** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 23 V, R_S = 330 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.16</strong> — V_i,min = V_Z(1 + R_S/R_L) = 23(1 + 330/680) = 34.16 V.</details>

**DRILL-ELEC-0843** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 67 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>45.87</strong> — V_i,min = 23.76 V; V_i,max = V_i,min + I_ZM R_S = 23.76 + 22.11 = 45.87 V.</details>

**DRILL-ELEC-0844** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 1000, V₁ = 188 μV, V₂ = 144 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>176.66</strong> — V_d = 44 μV, V_cm = 166.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 176.66 mV.</details>

**DRILL-ELEC-0845** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 1560 Ω, V_in = 0.59 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-7.67</strong> — V_out = −(R_f/R₁)V_in = −(1560/120)×0.59 = -7.67 V.</details>

**DRILL-ELEC-0846** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 20.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.27</strong> — r_ac = ηV_T / I = (1×26 mV)/(20.4 mA) = 1.27 Ω.</details>

**DRILL-ELEC-0847** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=30kΩ, R_C=1.8kΩ, R_E=3.4kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.96</strong> — V_TH=2.77V, R_TH=23.08kΩ ⇒ I_B=3.86μA, I_C=0.579mA ⇒ V_C = V_CC − I_C R_C = 10.96 V.</details>

**DRILL-ELEC-0848** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1001000₂ − 110101₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>19</strong> — 1001000₂ = 72, 110101₂ = 53 ⇒ 72 − 53 = 19.</details>

**DRILL-ELEC-0849** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 3.7 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>215.0</strong> — I_C,sat = (15−0.2)/3.7 = 4.000 mA ⇒ I_B,min = 0.0200 mA ⇒ R_B,max = (5−0.7)/0.0200 = 215.0 kΩ.</details>

**DRILL-ELEC-0850** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 220 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.21</strong> — V_i,min = V_Z(1 + R_S/R_L) = 13(1 + 220/680) = 17.21 V.</details>

**DRILL-ELEC-0851** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 220 Ω, R_L = 680 Ω, I_ZM = 60 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>31.73</strong> — V_i,min = 18.53 V; V_i,max = V_i,min + I_ZM R_S = 18.53 + 13.20 = 31.73 V.</details>

**DRILL-ELEC-0852** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 200, V₁ = 245 μV, V₂ = 210 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>72.28</strong> — V_d = 35 μV, V_cm = 227.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 72.28 mV.</details>

**DRILL-ELEC-0853** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 440 Ω, V_in = 0.77 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.54</strong> — V_out = −(R_f/R₁)V_in = −(440/220)×0.77 = -1.54 V.</details>

**DRILL-ELEC-0854** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 44.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.17</strong> — r_ac = ηV_T / I = (2×26 mV)/(44.4 mA) = 1.17 Ω.</details>

**DRILL-ELEC-0855** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=60kΩ, R₂=50kΩ, R_C=4.0kΩ, R_E=1.3kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.83</strong> — V_TH=6.82V, R_TH=27.27kΩ ⇒ I_B=21.20μA, I_C=2.792mA ⇒ V_C = V_CC − I_C R_C = 3.83 V.</details>

**DRILL-ELEC-0856** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101010₂ − 111110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>44</strong> — 1101010₂ = 106, 111110₂ = 62 ⇒ 106 − 62 = 44.</details>

**DRILL-ELEC-0857** `[Oscillators · Easy]` — A Wien-bridge oscillator uses R = 22 kΩ and C = 10 nF. Oscillation frequency f₀ is ____ kHz. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.72</strong> — f₀ = 1/(2πRC) = 723.4 Hz = 0.72 kHz.</details>

**DRILL-ELEC-0858** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 1.6 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.9</strong> — I_C,sat = (12−0.2)/1.6 = 7.375 mA ⇒ I_B,min = 0.0922 mA ⇒ R_B,max = (3−0.7)/0.0922 = 24.9 kΩ.</details>

**DRILL-ELEC-0859** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 220 Ω, R_L = 1200 Ω, I_ZM = 44 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>27.43</strong> — V_i,min = 17.75 V; V_i,max = V_i,min + I_ZM R_S = 17.75 + 9.68 = 27.43 V.</details>

**DRILL-ELEC-0860** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 1000, V₁ = 90 μV, V₂ = 41 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>196.26</strong> — V_d = 49 μV, V_cm = 65.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 196.26 mV.</details>

**DRILL-ELEC-0861** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 3080 Ω, V_in = 1.81 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-25.34</strong> — V_out = −(R_f/R₁)V_in = −(3080/220)×1.81 = -25.34 V.</details>

**DRILL-ELEC-0862** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 17.9 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.91</strong> — r_ac = ηV_T / I = (2×26 mV)/(17.9 mA) = 2.91 Ω.</details>

**DRILL-ELEC-0863** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=20kΩ, R_C=4.9kΩ, R_E=3.3kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.51</strong> — V_TH=6.00V, R_TH=13.33kΩ ⇒ I_B=15.29μA, I_C=1.529mA ⇒ V_C = V_CC − I_C R_C = 10.51 V.</details>

**DRILL-ELEC-0864** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100111₂ − 10110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>81</strong> — 1100111₂ = 103, 10110₂ = 22 ⇒ 103 − 22 = 81.</details>

**DRILL-ELEC-0865** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 1.9 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>37.0</strong> — I_C,sat = (12−0.2)/1.9 = 6.211 mA ⇒ I_B,min = 0.0621 mA ⇒ R_B,max = (3−0.7)/0.0621 = 37.0 kΩ.</details>

**DRILL-ELEC-0866** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 100 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>19.40</strong> — V_i,min = V_Z(1 + R_S/R_L) = 16(1 + 100/470) = 19.40 V.</details>

**DRILL-ELEC-0867** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 220 Ω, R_L = 1200 Ω, I_ZM = 98 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>44.04</strong> — V_i,min = 22.48 V; V_i,max = V_i,min + I_ZM R_S = 22.48 + 21.56 = 44.04 V.</details>

**DRILL-ELEC-0868** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 200, V₁ = 119 μV, V₂ = 56 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>634.38</strong> — V_d = 63 μV, V_cm = 87.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 634.38 mV.</details>

**DRILL-ELEC-0869** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 7000 Ω, V_in = 0.97 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-6.79</strong> — V_out = −(R_f/R₁)V_in = −(7000/1000)×0.97 = -6.79 V.</details>

**DRILL-ELEC-0870** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 22.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.30</strong> — r_ac = ηV_T / I = (2×26 mV)/(22.6 mA) = 2.30 Ω.</details>

**DRILL-ELEC-0871** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=60kΩ, R₂=50kΩ, R_C=2.7kΩ, R_E=1.8kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.12</strong> — V_TH=9.09V, R_TH=27.27kΩ ⇒ I_B=21.57μA, I_C=4.400mA ⇒ V_C = V_CC − I_C R_C = 8.12 V.</details>

**DRILL-ELEC-0872** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110110₂ − 110010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>68</strong> — 1110110₂ = 118, 110010₂ = 50 ⇒ 118 − 50 = 68.</details>

**DRILL-ELEC-0873** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 3.5 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>76.8</strong> — I_C,sat = (10−0.2)/3.5 = 2.800 mA ⇒ I_B,min = 0.0560 mA ⇒ R_B,max = (5−0.7)/0.0560 = 76.8 kΩ.</details>

**DRILL-ELEC-0874** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 150 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.43</strong> — V_i,min = V_Z(1 + R_S/R_L) = 11(1 + 150/680) = 13.43 V.</details>

**DRILL-ELEC-0875** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 100 Ω, R_L = 680 Ω, I_ZM = 65 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>28.29</strong> — V_i,min = 21.79 V; V_i,max = V_i,min + I_ZM R_S = 21.79 + 6.50 = 28.29 V.</details>

**DRILL-ELEC-0876** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 1000, V₁ = 287 μV, V₂ = 256 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>312.72</strong> — V_d = 31 μV, V_cm = 271.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 312.72 mV.</details>

**DRILL-ELEC-0877** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 8000 Ω, V_in = 1.22 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-9.76</strong> — V_out = −(R_f/R₁)V_in = −(8000/1000)×1.22 = -9.76 V.</details>

**DRILL-ELEC-0878** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 68.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.76</strong> — r_ac = ηV_T / I = (2×26 mV)/(68.2 mA) = 0.76 Ω.</details>

**DRILL-ELEC-0879** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=40kΩ, R₂=40kΩ, R_C=2.3kΩ, R_E=3.8kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.89</strong> — V_TH=6.00V, R_TH=20.00kΩ ⇒ I_B=6.76μA, I_C=1.352mA ⇒ V_C = V_CC − I_C R_C = 8.89 V.</details>

**DRILL-ELEC-0880** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1011100₂ − 1000111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>21</strong> — 1011100₂ = 92, 1000111₂ = 71 ⇒ 92 − 71 = 21.</details>

**DRILL-ELEC-0881** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 2.4 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>23.4</strong> — I_C,sat = (12−0.2)/2.4 = 4.917 mA ⇒ I_B,min = 0.0983 mA ⇒ R_B,max = (3−0.7)/0.0983 = 23.4 kΩ.</details>

**DRILL-ELEC-0882** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 220 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>19.09</strong> — V_i,min = V_Z(1 + R_S/R_L) = 13(1 + 220/470) = 19.09 V.</details>

**DRILL-ELEC-0883** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 330 Ω, R_L = 1000 Ω, I_ZM = 27 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.18</strong> — V_i,min = 25.27 V; V_i,max = V_i,min + I_ZM R_S = 25.27 + 8.91 = 34.18 V.</details>

**DRILL-ELEC-0884** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 500, V₁ = 112 μV, V₂ = 97 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>152.09</strong> — V_d = 15 μV, V_cm = 104.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 152.09 mV.</details>

**DRILL-ELEC-0885** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 6580 Ω, V_in = 0.82 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-11.48</strong> — V_out = −(R_f/R₁)V_in = −(6580/470)×0.82 = -11.48 V.</details>

**DRILL-ELEC-0886** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 45.9 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.57</strong> — r_ac = ηV_T / I = (1×26 mV)/(45.9 mA) = 0.57 Ω.</details>

**DRILL-ELEC-0887** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=60kΩ, R₂=20kΩ, R_C=3.0kΩ, R_E=1.7kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.19</strong> — V_TH=3.00V, R_TH=15.00kΩ ⇒ I_B=8.47μA, I_C=1.270mA ⇒ V_C = V_CC − I_C R_C = 8.19 V.</details>

**DRILL-ELEC-0888** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 11101₂ − 111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>22</strong> — 11101₂ = 29, 111₂ = 7 ⇒ 29 − 7 = 22.</details>

**DRILL-ELEC-0889** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 2.2 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.2</strong> — I_C,sat = (15−0.2)/2.2 = 6.727 mA ⇒ I_B,min = 0.0673 mA ⇒ R_B,max = (3−0.7)/0.0673 = 34.2 kΩ.</details>

**DRILL-ELEC-0890** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 680 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>26.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 13(1 + 680/680) = 26.00 V.</details>

**DRILL-ELEC-0891** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 470 Ω, R_L = 1000 Ω, I_ZM = 24 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>23.04</strong> — V_i,min = 11.76 V; V_i,max = V_i,min + I_ZM R_S = 11.76 + 11.28 = 23.04 V.</details>

**DRILL-ELEC-0892** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 100, V₁ = 102 μV, V₂ = 73 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>29.88</strong> — V_d = 29 μV, V_cm = 87.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 29.88 mV.</details>

**DRILL-ELEC-0893** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 1680 Ω, V_in = 0.11 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.54</strong> — V_out = −(R_f/R₁)V_in = −(1680/120)×0.11 = -1.54 V.</details>

**DRILL-ELEC-0894** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 5.0 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.40</strong> — r_ac = ηV_T / I = (2×26 mV)/(5.0 mA) = 10.40 Ω.</details>

**DRILL-ELEC-0895** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=100kΩ, R₂=50kΩ, R_C=1.8kΩ, R_E=1.7kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.54</strong> — V_TH=6.00V, R_TH=33.33kΩ ⇒ I_B=30.99μA, I_C=2.479mA ⇒ V_C = V_CC − I_C R_C = 13.54 V.</details>

**DRILL-ELEC-0896** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100000₂ − 100000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>64</strong> — 1100000₂ = 96, 100000₂ = 32 ⇒ 96 − 32 = 64.</details>

**DRILL-ELEC-0897** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 0.9 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.8</strong> — I_C,sat = (15−0.2)/0.9 = 16.444 mA ⇒ I_B,min = 0.2056 mA ⇒ R_B,max = (6−0.7)/0.2056 = 25.8 kΩ.</details>

**DRILL-ELEC-0898** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 24 V, R_S = 150 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.64</strong> — V_i,min = V_Z(1 + R_S/R_L) = 24(1 + 150/2200) = 25.64 V.</details>

**DRILL-ELEC-0899** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 470 Ω, R_L = 1000 Ω, I_ZM = 66 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>60.42</strong> — V_i,min = 29.40 V; V_i,max = V_i,min + I_ZM R_S = 29.40 + 31.02 = 60.42 V.</details>

**DRILL-ELEC-0900** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 200, V₁ = 221 μV, V₂ = 193 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>145.18</strong> — V_d = 28 μV, V_cm = 207.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 145.18 mV.</details>

**DRILL-ELEC-0901** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 1760 Ω, V_in = 0.98 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-7.84</strong> — V_out = −(R_f/R₁)V_in = −(1760/220)×0.98 = -7.84 V.</details>

**DRILL-ELEC-0902** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 79.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.33</strong> — r_ac = ηV_T / I = (1×26 mV)/(79.2 mA) = 0.33 Ω.</details>

**DRILL-ELEC-0903** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=40kΩ, R₂=40kΩ, R_C=4.1kΩ, R_E=2.3kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.52</strong> — V_TH=7.50V, R_TH=20.00kΩ ⇒ I_B=32.96μA, I_C=2.313mA ⇒ V_C = V_CC − I_C R_C = 5.52 V.</details>

**DRILL-ELEC-0904** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1001011₂ − 1001110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-3</strong> — 1001011₂ = 75, 1001110₂ = 78 ⇒ 75 − 78 = -3.</details>

**DRILL-ELEC-0905** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 2.3 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>60.1</strong> — I_C,sat = (9−0.2)/2.3 = 3.826 mA ⇒ I_B,min = 0.0383 mA ⇒ R_B,max = (3−0.7)/0.0383 = 60.1 kΩ.</details>

**DRILL-ELEC-0906** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 470 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.28</strong> — V_i,min = V_Z(1 + R_S/R_L) = 6(1 + 470/2200) = 7.28 V.</details>

**DRILL-ELEC-0907** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 470 Ω, R_L = 470 Ω, I_ZM = 43 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>56.21</strong> — V_i,min = 36.00 V; V_i,max = V_i,min + I_ZM R_S = 36.00 + 20.21 = 56.21 V.</details>

**DRILL-ELEC-0908** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 200, V₁ = 282 μV, V₂ = 218 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>130.50</strong> — V_d = 64 μV, V_cm = 250.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 130.50 mV.</details>

**DRILL-ELEC-0909** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 5170 Ω, V_in = 1.62 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-17.82</strong> — V_out = −(R_f/R₁)V_in = −(5170/470)×1.62 = -17.82 V.</details>

**DRILL-ELEC-0910** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 11.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.28</strong> — r_ac = ηV_T / I = (1×26 mV)/(11.4 mA) = 2.28 Ω.</details>

**DRILL-ELEC-0911** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=80kΩ, R₂=50kΩ, R_C=2.1kΩ, R_E=1.4kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.85</strong> — V_TH=7.69V, R_TH=30.77kΩ ⇒ I_B=48.50μA, I_C=3.880mA ⇒ V_C = V_CC − I_C R_C = 11.85 V.</details>

**DRILL-ELEC-0912** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111001₂ − 111000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>1</strong> — 111001₂ = 57, 111000₂ = 56 ⇒ 57 − 56 = 1.</details>

**DRILL-ELEC-0913** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.0 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>97.7</strong> — I_C,sat = (9−0.2)/1.0 = 8.800 mA ⇒ I_B,min = 0.0440 mA ⇒ R_B,max = (5−0.7)/0.0440 = 97.7 kΩ.</details>

**DRILL-ELEC-0914** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 220 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.62</strong> — V_i,min = V_Z(1 + R_S/R_L) = 12(1 + 220/470) = 17.62 V.</details>

**DRILL-ELEC-0915** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 125 Ω, R_L = 680 Ω, I_ZM = 44 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.60</strong> — V_i,min = 7.10 V; V_i,max = V_i,min + I_ZM R_S = 7.10 + 5.50 = 12.60 V.</details>

**DRILL-ELEC-0916** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 200, V₁ = 199 μV, V₂ = 189 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.94</strong> — V_d = 10 μV, V_cm = 194.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 21.94 mV.</details>

**DRILL-ELEC-0917** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1500 Ω, V_in = 0.52 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-7.80</strong> — V_out = −(R_f/R₁)V_in = −(1500/100)×0.52 = -7.80 V.</details>

**DRILL-ELEC-0918** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 65.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.40</strong> — r_ac = ηV_T / I = (1×26 mV)/(65.3 mA) = 0.40 Ω.</details>

**DRILL-ELEC-0919** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=80kΩ, R₂=50kΩ, R_C=1.6kΩ, R_E=3.7kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.48</strong> — V_TH=4.62V, R_TH=30.77kΩ ⇒ I_B=11.85μA, I_C=0.948mA ⇒ V_C = V_CC − I_C R_C = 10.48 V.</details>

**DRILL-ELEC-0920** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 10010₂ − 110111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-37</strong> — 10010₂ = 18, 110111₂ = 55 ⇒ 18 − 55 = -37.</details>

**DRILL-ELEC-0921** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.3 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>127.0</strong> — I_C,sat = (9−0.2)/1.3 = 6.769 mA ⇒ I_B,min = 0.0338 mA ⇒ R_B,max = (5−0.7)/0.0338 = 127.0 kΩ.</details>

**DRILL-ELEC-0922** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 220 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.38</strong> — V_i,min = V_Z(1 + R_S/R_L) = 13(1 + 220/1200) = 15.38 V.</details>

**DRILL-ELEC-0923** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 100 Ω, R_L = 1200 Ω, I_ZM = 70 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>22.17</strong> — V_i,min = 15.17 V; V_i,max = V_i,min + I_ZM R_S = 15.17 + 7.00 = 22.17 V.</details>

**DRILL-ELEC-0924** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 100, V₁ = 239 μV, V₂ = 212 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>146.28</strong> — V_d = 27 μV, V_cm = 225.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 146.28 mV.</details>

**DRILL-ELEC-0925** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 440 Ω, V_in = 1.61 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.22</strong> — V_out = −(R_f/R₁)V_in = −(440/220)×1.61 = -3.22 V.</details>

**DRILL-ELEC-0926** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 34.0 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.76</strong> — r_ac = ηV_T / I = (1×26 mV)/(34.0 mA) = 0.76 Ω.</details>

**DRILL-ELEC-0927** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=80kΩ, R₂=40kΩ, R_C=4.7kΩ, R_E=3.7kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.75</strong> — V_TH=5.00V, R_TH=26.67kΩ ⇒ I_B=5.58μA, I_C=1.116mA ⇒ V_C = V_CC − I_C R_C = 9.75 V.</details>

**DRILL-ELEC-0928** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010000₂ − 11000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>56</strong> — 1010000₂ = 80, 11000₂ = 24 ⇒ 80 − 24 = 56.</details>

**DRILL-ELEC-0929** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 1.8 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.0</strong> — I_C,sat = (15−0.2)/1.8 = 8.222 mA ⇒ I_B,min = 0.1644 mA ⇒ R_B,max = (3−0.7)/0.1644 = 14.0 kΩ.</details>

**DRILL-ELEC-0930** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 75 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>63.08</strong> — V_i,min = 27.83 V; V_i,max = V_i,min + I_ZM R_S = 27.83 + 35.25 = 63.08 V.</details>

**DRILL-ELEC-0931** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 500, V₁ = 295 μV, V₂ = 250 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>227.72</strong> — V_d = 45 μV, V_cm = 272.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 227.72 mV.</details>

**DRILL-ELEC-0932** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 480 Ω, V_in = 0.26 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.04</strong> — V_out = −(R_f/R₁)V_in = −(480/120)×0.26 = -1.04 V.</details>

**DRILL-ELEC-0933** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 58.8 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.88</strong> — r_ac = ηV_T / I = (2×26 mV)/(58.8 mA) = 0.88 Ω.</details>

**DRILL-ELEC-0934** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=80kΩ, R₂=20kΩ, R_C=3.9kΩ, R_E=3.2kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.99</strong> — V_TH=2.40V, R_TH=16.00kΩ ⇒ I_B=2.58μA, I_C=0.516mA ⇒ V_C = V_CC − I_C R_C = 9.99 V.</details>

**DRILL-ELEC-0935** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1001100₂ − 11010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>50</strong> — 1001100₂ = 76, 11010₂ = 26 ⇒ 76 − 26 = 50.</details>

**DRILL-ELEC-0936** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.2 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>22.5</strong> — I_C,sat = (10−0.2)/1.2 = 8.167 mA ⇒ I_B,min = 0.1021 mA ⇒ R_B,max = (3−0.7)/0.1021 = 22.5 kΩ.</details>

**DRILL-ELEC-0937** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 680 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>30.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 15(1 + 680/680) = 30.00 V.</details>

**DRILL-ELEC-0938** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 330 Ω, R_L = 1200 Ω, I_ZM = 35 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>29.40</strong> — V_i,min = 17.85 V; V_i,max = V_i,min + I_ZM R_S = 17.85 + 11.55 = 29.40 V.</details>

**DRILL-ELEC-0939** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 500, V₁ = 111 μV, V₂ = 52 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>295.81</strong> — V_d = 59 μV, V_cm = 81.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 295.81 mV.</details>

**DRILL-ELEC-0940** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 2200 Ω, V_in = 0.99 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-9.90</strong> — V_out = −(R_f/R₁)V_in = −(2200/220)×0.99 = -9.90 V.</details>

**DRILL-ELEC-0941** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 67.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.39</strong> — r_ac = ηV_T / I = (1×26 mV)/(67.1 mA) = 0.39 Ω.</details>

**DRILL-ELEC-0942** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=40kΩ, R₂=40kΩ, R_C=1.6kΩ, R_E=3.7kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.63</strong> — V_TH=9.00V, R_TH=20.00kΩ ⇒ I_B=21.08μA, I_C=2.108mA ⇒ V_C = V_CC − I_C R_C = 14.63 V.</details>

**DRILL-ELEC-0943** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1001101₂ − 110011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>26</strong> — 1001101₂ = 77, 110011₂ = 51 ⇒ 77 − 51 = 26.</details>

**DRILL-ELEC-0944** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 3.5 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>136.4</strong> — I_C,sat = (12−0.2)/3.5 = 3.371 mA ⇒ I_B,min = 0.0169 mA ⇒ R_B,max = (3−0.7)/0.0169 = 136.4 kΩ.</details>

**DRILL-ELEC-0945** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 680 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.10</strong> — V_i,min = V_Z(1 + R_S/R_L) = 9(1 + 680/1200) = 14.10 V.</details>

**DRILL-ELEC-0946** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 220 Ω, R_L = 1000 Ω, I_ZM = 61 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>26.84</strong> — V_i,min = 13.42 V; V_i,max = V_i,min + I_ZM R_S = 13.42 + 13.42 = 26.84 V.</details>

**DRILL-ELEC-0947** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 100, V₁ = 255 μV, V₂ = 245 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.50</strong> — V_d = 10 μV, V_cm = 250.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 12.50 mV.</details>

**DRILL-ELEC-0948** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 1080 Ω, V_in = 0.22 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.98</strong> — V_out = −(R_f/R₁)V_in = −(1080/120)×0.22 = -1.98 V.</details>

**DRILL-ELEC-0949** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 46.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.13</strong> — r_ac = ηV_T / I = (2×26 mV)/(46.2 mA) = 1.13 Ω.</details>

**DRILL-ELEC-0950** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=40kΩ, R₂=20kΩ, R_C=4.4kΩ, R_E=1.2kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.73</strong> — V_TH=4.00V, R_TH=13.33kΩ ⇒ I_B=12.96μA, I_C=2.107mA ⇒ V_C = V_CC − I_C R_C = 2.73 V.</details>

**DRILL-ELEC-0951** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010001₂ − 1001000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>9</strong> — 1010001₂ = 81, 1001000₂ = 72 ⇒ 81 − 72 = 9.</details>

**DRILL-ELEC-0952** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 3.0 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>146.6</strong> — I_C,sat = (9−0.2)/3.0 = 2.933 mA ⇒ I_B,min = 0.0293 mA ⇒ R_B,max = (5−0.7)/0.0293 = 146.6 kΩ.</details>

**DRILL-ELEC-0953** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 84 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>47.83</strong> — V_i,min = 8.35 V; V_i,max = V_i,min + I_ZM R_S = 8.35 + 39.48 = 47.83 V.</details>

**DRILL-ELEC-0954** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 500, V₁ = 89 μV, V₂ = 29 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>300.59</strong> — V_d = 60 μV, V_cm = 59.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 300.59 mV.</details>

**DRILL-ELEC-0955** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 880 Ω, V_in = 1.79 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-7.16</strong> — V_out = −(R_f/R₁)V_in = −(880/220)×1.79 = -7.16 V.</details>

**DRILL-ELEC-0956** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=100kΩ, R₂=20kΩ, R_C=1.7kΩ, R_E=3.1kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.05</strong> — V_TH=2.50V, R_TH=16.67kΩ ⇒ I_B=3.71μA, I_C=0.557mA ⇒ V_C = V_CC − I_C R_C = 14.05 V.</details>

**DRILL-ELEC-0957** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 10101₂ − 1000000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-43</strong> — 10101₂ = 21, 1000000₂ = 64 ⇒ 21 − 64 = -43.</details>

**DRILL-ELEC-0958** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 2.8 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.8</strong> — I_C,sat = (15−0.2)/2.8 = 5.286 mA ⇒ I_B,min = 0.1057 mA ⇒ R_B,max = (3−0.7)/0.1057 = 21.8 kΩ.</details>

**DRILL-ELEC-0959** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 470 Ω, R_L = 470 Ω, I_ZM = 80 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>73.60</strong> — V_i,min = 36.00 V; V_i,max = V_i,min + I_ZM R_S = 36.00 + 37.60 = 73.60 V.</details>

**DRILL-ELEC-0960** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 500, V₁ = 242 μV, V₂ = 181 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>61.42</strong> — V_d = 61 μV, V_cm = 211.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 61.42 mV.</details>

**DRILL-ELEC-0961** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1200 Ω, V_in = 1.77 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-21.24</strong> — V_out = −(R_f/R₁)V_in = −(1200/100)×1.77 = -21.24 V.</details>

**DRILL-ELEC-0962** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 32.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.81</strong> — r_ac = ηV_T / I = (1×26 mV)/(32.1 mA) = 0.81 Ω.</details>

**DRILL-ELEC-0963** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=60kΩ, R₂=20kΩ, R_C=4.3kΩ, R_E=2.7kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.57</strong> — V_TH=5.00V, R_TH=15.00kΩ ⇒ I_B=14.95μA, I_C=1.495mA ⇒ V_C = V_CC − I_C R_C = 13.57 V.</details>

**DRILL-ELEC-0964** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 101100₂ − 11000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>20</strong> — 101100₂ = 44, 11000₂ = 24 ⇒ 44 − 24 = 20.</details>

**DRILL-ELEC-0965** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 3.1 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>48.2</strong> — I_C,sat = (15−0.2)/3.1 = 4.774 mA ⇒ I_B,min = 0.0477 mA ⇒ R_B,max = (3−0.7)/0.0477 = 48.2 kΩ.</details>

**DRILL-ELEC-0966** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 100 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>18.42</strong> — V_i,min = V_Z(1 + R_S/R_L) = 17(1 + 100/1200) = 18.42 V.</details>

**DRILL-ELEC-0967** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 330 Ω, R_L = 1200 Ω, I_ZM = 40 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>32.33</strong> — V_i,min = 19.12 V; V_i,max = V_i,min + I_ZM R_S = 19.12 + 13.20 = 32.33 V.</details>

**DRILL-ELEC-0968** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 100, V₁ = 275 μV, V₂ = 239 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>77.14</strong> — V_d = 36 μV, V_cm = 257.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 77.14 mV.</details>

**DRILL-ELEC-0969** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 3300 Ω, V_in = 0.25 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.75</strong> — V_out = −(R_f/R₁)V_in = −(3300/220)×0.25 = -3.75 V.</details>

**DRILL-ELEC-0970** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 28.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.81</strong> — r_ac = ηV_T / I = (2×26 mV)/(28.7 mA) = 1.81 Ω.</details>

**DRILL-ELEC-0971** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=100kΩ, R₂=40kΩ, R_C=4.2kΩ, R_E=2.0kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.68</strong> — V_TH=3.43V, R_TH=28.57kΩ ⇒ I_B=6.34μA, I_C=1.267mA ⇒ V_C = V_CC − I_C R_C = 6.68 V.</details>

**DRILL-ELEC-0972** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100111₂ − 100001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>6</strong> — 100111₂ = 39, 100001₂ = 33 ⇒ 39 − 33 = 6.</details>

**DRILL-ELEC-0973** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 2.4 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>55.8</strong> — I_C,sat = (15−0.2)/2.4 = 6.167 mA ⇒ I_B,min = 0.0771 mA ⇒ R_B,max = (5−0.7)/0.0771 = 55.8 kΩ.</details>

**DRILL-ELEC-0974** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 17 V, R_S = 100 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>18.70</strong> — V_i,min = V_Z(1 + R_S/R_L) = 17(1 + 100/1000) = 18.70 V.</details>

**DRILL-ELEC-0975** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 46 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.14</strong> — V_i,min = 12.52 V; V_i,max = V_i,min + I_ZM R_S = 12.52 + 21.62 = 34.14 V.</details>

**DRILL-ELEC-0976** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 50, V₁ = 267 μV, V₂ = 205 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>667.20</strong> — V_d = 62 μV, V_cm = 236.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 667.20 mV.</details>

**DRILL-ELEC-0977** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 1410 Ω, V_in = 1.71 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-5.13</strong> — V_out = −(R_f/R₁)V_in = −(1410/470)×1.71 = -5.13 V.</details>

**DRILL-ELEC-0978** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 85.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.61</strong> — r_ac = ηV_T / I = (2×26 mV)/(85.6 mA) = 0.61 Ω.</details>

**DRILL-ELEC-0979** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=80kΩ, R₂=50kΩ, R_C=2.9kΩ, R_E=1.8kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.51</strong> — V_TH=6.92V, R_TH=30.77kΩ ⇒ I_B=29.28μA, I_C=2.928mA ⇒ V_C = V_CC − I_C R_C = 9.51 V.</details>

**DRILL-ELEC-0980** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111011₂ − 101001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>18</strong> — 111011₂ = 59, 101001₂ = 41 ⇒ 59 − 41 = 18.</details>

**DRILL-ELEC-0981** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 2.8 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>51.0</strong> — I_C,sat = (12−0.2)/2.8 = 4.214 mA ⇒ I_B,min = 0.0843 mA ⇒ R_B,max = (5−0.7)/0.0843 = 51.0 kΩ.</details>

**DRILL-ELEC-0982** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 100 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.47</strong> — V_i,min = V_Z(1 + R_S/R_L) = 10(1 + 100/680) = 11.47 V.</details>

**DRILL-ELEC-0983** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 68 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>34.32</strong> — V_i,min = 11.88 V; V_i,max = V_i,min + I_ZM R_S = 11.88 + 22.44 = 34.32 V.</details>

**DRILL-ELEC-0984** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 1000, V₁ = 156 μV, V₂ = 142 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>70.75</strong> — V_d = 14 μV, V_cm = 149.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 70.75 mV.</details>

**DRILL-ELEC-0985** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 15000 Ω, V_in = 1.08 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-16.20</strong> — V_out = −(R_f/R₁)V_in = −(15000/1000)×1.08 = -16.20 V.</details>

**DRILL-ELEC-0986** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 7.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.61</strong> — r_ac = ηV_T / I = (1×26 mV)/(7.2 mA) = 3.61 Ω.</details>

**DRILL-ELEC-0987** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=40kΩ, R₂=40kΩ, R_C=4.6kΩ, R_E=2.2kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.99</strong> — V_TH=7.50V, R_TH=20.00kΩ ⇒ I_B=14.71μA, I_C=2.176mA ⇒ V_C = V_CC − I_C R_C = 4.99 V.</details>

**DRILL-ELEC-0988** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 11100₂ − 1101₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>15</strong> — 11100₂ = 28, 1101₂ = 13 ⇒ 28 − 13 = 15.</details>

**DRILL-ELEC-0989** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 680 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>46.49</strong> — V_i,min = V_Z(1 + R_S/R_L) = 19(1 + 680/470) = 46.49 V.</details>

**DRILL-ELEC-0990** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 100 Ω, R_L = 470 Ω, I_ZM = 43 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>20.07</strong> — V_i,min = 15.77 V; V_i,max = V_i,min + I_ZM R_S = 15.77 + 4.30 = 20.07 V.</details>

**DRILL-ELEC-0991** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 50, V₁ = 146 μV, V₂ = 122 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>133.40</strong> — V_d = 24 μV, V_cm = 134.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 133.40 mV.</details>

**DRILL-ELEC-0992** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 6110 Ω, V_in = 1.63 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-21.19</strong> — V_out = −(R_f/R₁)V_in = −(6110/470)×1.63 = -21.19 V.</details>

**DRILL-ELEC-0993** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 74.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.35</strong> — r_ac = ηV_T / I = (1×26 mV)/(74.4 mA) = 0.35 Ω.</details>

**DRILL-ELEC-0994** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=80kΩ, R₂=50kΩ, R_C=2.1kΩ, R_E=1.3kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.43</strong> — V_TH=5.77V, R_TH=30.77kΩ ⇒ I_B=31.28μA, I_C=3.128mA ⇒ V_C = V_CC − I_C R_C = 8.43 V.</details>

**DRILL-ELEC-0995** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110110₂ − 100011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>83</strong> — 1110110₂ = 118, 100011₂ = 35 ⇒ 118 − 35 = 83.</details>

**DRILL-ELEC-0996** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 0.6 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>29.3</strong> — I_C,sat = (9−0.2)/0.6 = 14.667 mA ⇒ I_B,min = 0.1467 mA ⇒ R_B,max = (5−0.7)/0.1467 = 29.3 kΩ.</details>

**DRILL-ELEC-0997** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 21 V, R_S = 100 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>24.09</strong> — V_i,min = V_Z(1 + R_S/R_L) = 21(1 + 100/680) = 24.09 V.</details>

**DRILL-ELEC-0998** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 220 Ω, R_L = 470 Ω, I_ZM = 49 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>26.93</strong> — V_i,min = 16.15 V; V_i,max = V_i,min + I_ZM R_S = 16.15 + 10.78 = 26.93 V.</details>

**DRILL-ELEC-0999** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 500, V₁ = 274 μV, V₂ = 254 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>20.53</strong> — V_d = 20 μV, V_cm = 264.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 20.53 mV.</details>

**DRILL-ELEC-1000** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 4230 Ω, V_in = 0.16 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.44</strong> — V_out = −(R_f/R₁)V_in = −(4230/470)×0.16 = -1.44 V.</details>

**DRILL-ELEC-1001** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 52.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.49</strong> — r_ac = ηV_T / I = (1×26 mV)/(52.7 mA) = 0.49 Ω.</details>

**DRILL-ELEC-1002** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=60kΩ, R₂=30kΩ, R_C=4.3kΩ, R_E=1.4kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.06</strong> — V_TH=6.67V, R_TH=20.00kΩ ⇒ I_B=25.79μA, I_C=3.474mA ⇒ V_C = V_CC − I_C R_C = 5.06 V.</details>

**DRILL-ELEC-1003** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010011₂ − 101100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>39</strong> — 1010011₂ = 83, 101100₂ = 44 ⇒ 83 − 44 = 39.</details>

**DRILL-ELEC-1004** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 4.3 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>168.6</strong> — I_C,sat = (9−0.2)/4.3 = 2.047 mA ⇒ I_B,min = 0.0136 mA ⇒ R_B,max = (3−0.7)/0.0136 = 168.6 kΩ.</details>

**DRILL-ELEC-1005** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 330 Ω, R_L = 470 Ω, I_ZM = 88 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>49.47</strong> — V_i,min = 20.43 V; V_i,max = V_i,min + I_ZM R_S = 20.43 + 29.04 = 49.47 V.</details>

**DRILL-ELEC-1006** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 50, V₁ = 254 μV, V₂ = 194 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>257.92</strong> — V_d = 60 μV, V_cm = 224.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 257.92 mV.</details>

**DRILL-ELEC-1007** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 1080 Ω, V_in = 1.09 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-9.81</strong> — V_out = −(R_f/R₁)V_in = −(1080/120)×1.09 = -9.81 V.</details>

**DRILL-ELEC-1008** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 29.9 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.74</strong> — r_ac = ηV_T / I = (2×26 mV)/(29.9 mA) = 1.74 Ω.</details>

**DRILL-ELEC-1009** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=100kΩ, R₂=20kΩ, R_C=4.3kΩ, R_E=2.6kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.23</strong> — V_TH=2.50V, R_TH=16.67kΩ ⇒ I_B=6.45μA, I_C=0.645mA ⇒ V_C = V_CC − I_C R_C = 12.23 V.</details>

**DRILL-ELEC-1010** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101₂ − 101001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-28</strong> — 1101₂ = 13, 101001₂ = 41 ⇒ 13 − 41 = -28.</details>

**DRILL-ELEC-1011** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 4.4 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>154.9</strong> — I_C,sat = (10−0.2)/4.4 = 2.227 mA ⇒ I_B,min = 0.0148 mA ⇒ R_B,max = (3−0.7)/0.0148 = 154.9 kΩ.</details>

**DRILL-ELEC-1012** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 5 V, R_S = 680 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.55</strong> — V_i,min = V_Z(1 + R_S/R_L) = 5(1 + 680/2200) = 6.55 V.</details>

**DRILL-ELEC-1013** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 330 Ω, R_L = 1000 Ω, I_ZM = 83 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>43.35</strong> — V_i,min = 15.96 V; V_i,max = V_i,min + I_ZM R_S = 15.96 + 27.39 = 43.35 V.</details>

**DRILL-ELEC-1014** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 500, V₁ = 206 μV, V₂ = 179 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>109.54</strong> — V_d = 27 μV, V_cm = 192.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 109.54 mV.</details>

**DRILL-ELEC-1015** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 15000 Ω, V_in = 0.23 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.45</strong> — V_out = −(R_f/R₁)V_in = −(15000/1000)×0.23 = -3.45 V.</details>

**DRILL-ELEC-1016** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 97.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.53</strong> — r_ac = ηV_T / I = (2×26 mV)/(97.7 mA) = 0.53 Ω.</details>

**DRILL-ELEC-1017** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=100kΩ, R₂=20kΩ, R_C=3.2kΩ, R_E=1.3kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.17</strong> — V_TH=3.00V, R_TH=16.67kΩ ⇒ I_B=18.86μA, I_C=1.509mA ⇒ V_C = V_CC − I_C R_C = 13.17 V.</details>

**DRILL-ELEC-1018** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100₂ − 1001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>3</strong> — 1100₂ = 12, 1001₂ = 9 ⇒ 12 − 9 = 3.</details>

**DRILL-ELEC-1019** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 2.6 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>156.6</strong> — I_C,sat = (9−0.2)/2.6 = 3.385 mA ⇒ I_B,min = 0.0338 mA ⇒ R_B,max = (6−0.7)/0.0338 = 156.6 kΩ.</details>

**DRILL-ELEC-1020** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 21 V, R_S = 220 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>27.79</strong> — V_i,min = V_Z(1 + R_S/R_L) = 21(1 + 220/680) = 27.79 V.</details>

**DRILL-ELEC-1021** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 330 Ω, R_L = 680 Ω, I_ZM = 50 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.41</strong> — V_i,min = 8.91 V; V_i,max = V_i,min + I_ZM R_S = 8.91 + 16.50 = 25.41 V.</details>

**DRILL-ELEC-1022** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 1000, V₁ = 149 μV, V₂ = 109 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>80.26</strong> — V_d = 40 μV, V_cm = 129.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 80.26 mV.</details>

**DRILL-ELEC-1023** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 1800 Ω, V_in = 1.22 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-18.30</strong> — V_out = −(R_f/R₁)V_in = −(1800/120)×1.22 = -18.30 V.</details>

**DRILL-ELEC-1024** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 87.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.30</strong> — r_ac = ηV_T / I = (1×26 mV)/(87.4 mA) = 0.30 Ω.</details>

**DRILL-ELEC-1025** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=80kΩ, R₂=50kΩ, R_C=4.9kΩ, R_E=2.5kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.41</strong> — V_TH=7.69V, R_TH=30.77kΩ ⇒ I_B=17.13μA, I_C=2.569mA ⇒ V_C = V_CC − I_C R_C = 7.41 V.</details>

**DRILL-ELEC-1026** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010011₂ − 111111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>20</strong> — 1010011₂ = 83, 111111₂ = 63 ⇒ 83 − 63 = 20.</details>

**DRILL-ELEC-1027** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 3.4 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>118.5</strong> — I_C,sat = (15−0.2)/3.4 = 4.353 mA ⇒ I_B,min = 0.0363 mA ⇒ R_B,max = (5−0.7)/0.0363 = 118.5 kΩ.</details>

**DRILL-ELEC-1028** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 220 Ω, R_L = 680 Ω, I_ZM = 62 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>28.20</strong> — V_i,min = 14.56 V; V_i,max = V_i,min + I_ZM R_S = 14.56 + 13.64 = 28.20 V.</details>

**DRILL-ELEC-1029** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 100, V₁ = 151 μV, V₂ = 119 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>333.50</strong> — V_d = 32 μV, V_cm = 135.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 333.50 mV.</details>

**DRILL-ELEC-1030** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 240 Ω, V_in = 1.39 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-2.78</strong> — V_out = −(R_f/R₁)V_in = −(240/120)×1.39 = -2.78 V.</details>

**DRILL-ELEC-1031** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=40kΩ, R₂=50kΩ, R_C=3.2kΩ, R_E=3.3kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.25</strong> — V_TH=11.11V, R_TH=22.22kΩ ⇒ I_B=15.19μA, I_C=3.046mA ⇒ V_C = V_CC − I_C R_C = 10.25 V.</details>

**DRILL-ELEC-1032** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1000010₂ − 100111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>27</strong> — 1000010₂ = 66, 100111₂ = 39 ⇒ 66 − 39 = 27.</details>

**DRILL-ELEC-1033** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 2.2 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>107.5</strong> — I_C,sat = (9−0.2)/2.2 = 4.000 mA ⇒ I_B,min = 0.0400 mA ⇒ R_B,max = (5−0.7)/0.0400 = 107.5 kΩ.</details>

**DRILL-ELEC-1034** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 100 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.33</strong> — V_i,min = V_Z(1 + R_S/R_L) = 16(1 + 100/1200) = 17.33 V.</details>

**DRILL-ELEC-1035** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 125 Ω, R_L = 680 Ω, I_ZM = 23 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.08</strong> — V_i,min = 14.21 V; V_i,max = V_i,min + I_ZM R_S = 14.21 + 2.88 = 17.08 V.</details>

**DRILL-ELEC-1036** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 100, V₁ = 187 μV, V₂ = 123 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>327.75</strong> — V_d = 64 μV, V_cm = 155.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 327.75 mV.</details>

**DRILL-ELEC-1037** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 4000 Ω, V_in = 1.49 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-5.96</strong> — V_out = −(R_f/R₁)V_in = −(4000/1000)×1.49 = -5.96 V.</details>

**DRILL-ELEC-1038** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 33.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.77</strong> — r_ac = ηV_T / I = (1×26 mV)/(33.6 mA) = 0.77 Ω.</details>

**DRILL-ELEC-1039** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=100kΩ, R₂=20kΩ, R_C=4.5kΩ, R_E=3.8kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.98</strong> — V_TH=2.50V, R_TH=16.67kΩ ⇒ I_B=4.49μA, I_C=0.449mA ⇒ V_C = V_CC − I_C R_C = 12.98 V.</details>

**DRILL-ELEC-1040** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110011₂ − 110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>109</strong> — 1110011₂ = 115, 110₂ = 6 ⇒ 115 − 6 = 109.</details>

**DRILL-ELEC-1041** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.0 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>43.9</strong> — I_C,sat = (10−0.2)/1.0 = 9.800 mA ⇒ I_B,min = 0.0980 mA ⇒ R_B,max = (5−0.7)/0.0980 = 43.9 kΩ.</details>

**DRILL-ELEC-1042** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 220 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>19.52</strong> — V_i,min = V_Z(1 + R_S/R_L) = 16(1 + 220/1000) = 19.52 V.</details>

**DRILL-ELEC-1043** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 49 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>50.86</strong> — V_i,min = 27.83 V; V_i,max = V_i,min + I_ZM R_S = 27.83 + 23.03 = 50.86 V.</details>

**DRILL-ELEC-1044** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 50, V₁ = 149 μV, V₂ = 137 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>74.30</strong> — V_d = 12 μV, V_cm = 143.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 74.30 mV.</details>

**DRILL-ELEC-1045** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 2640 Ω, V_in = 1.64 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-19.68</strong> — V_out = −(R_f/R₁)V_in = −(2640/220)×1.64 = -19.68 V.</details>

**DRILL-ELEC-1046** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 28.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.85</strong> — r_ac = ηV_T / I = (2×26 mV)/(28.1 mA) = 1.85 Ω.</details>

**DRILL-ELEC-1047** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=60kΩ, R₂=30kΩ, R_C=3.4kΩ, R_E=2.2kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.36</strong> — V_TH=6.67V, R_TH=20.00kΩ ⇒ I_B=16.94μA, I_C=2.541mA ⇒ V_C = V_CC − I_C R_C = 11.36 V.</details>

**DRILL-ELEC-1048** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101111₂ − 11010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>85</strong> — 1101111₂ = 111, 11010₂ = 26 ⇒ 111 − 26 = 85.</details>

**DRILL-ELEC-1049** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 2.5 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>179.1</strong> — I_C,sat = (15−0.2)/2.5 = 5.920 mA ⇒ I_B,min = 0.0296 mA ⇒ R_B,max = (6−0.7)/0.0296 = 179.1 kΩ.</details>

**DRILL-ELEC-1050** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 470 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.23</strong> — V_i,min = V_Z(1 + R_S/R_L) = 9(1 + 470/1000) = 13.23 V.</details>

**DRILL-ELEC-1051** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 330 Ω, R_L = 1200 Ω, I_ZM = 62 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>29.38</strong> — V_i,min = 8.92 V; V_i,max = V_i,min + I_ZM R_S = 8.92 + 20.46 = 29.38 V.</details>

**DRILL-ELEC-1052** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 1000, V₁ = 233 μV, V₂ = 167 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>264.80</strong> — V_d = 66 μV, V_cm = 200.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 264.80 mV.</details>

**DRILL-ELEC-1053** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 940 Ω, V_in = 0.36 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.72</strong> — V_out = −(R_f/R₁)V_in = −(940/470)×0.36 = -0.72 V.</details>

**DRILL-ELEC-1054** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 28.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.92</strong> — r_ac = ηV_T / I = (1×26 mV)/(28.2 mA) = 0.92 Ω.</details>

**DRILL-ELEC-1055** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=60kΩ, R₂=20kΩ, R_C=2.0kΩ, R_E=3.1kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.68</strong> — V_TH=4.50V, R_TH=15.00kΩ ⇒ I_B=11.58μA, I_C=1.158mA ⇒ V_C = V_CC − I_C R_C = 15.68 V.</details>

**DRILL-ELEC-1056** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111000₂ − 11110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>26</strong> — 111000₂ = 56, 11110₂ = 30 ⇒ 56 − 30 = 26.</details>

**DRILL-ELEC-1057** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 4.6 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>251.4</strong> — I_C,sat = (12−0.2)/4.6 = 2.565 mA ⇒ I_B,min = 0.0171 mA ⇒ R_B,max = (5−0.7)/0.0171 = 251.4 kΩ.</details>

**DRILL-ELEC-1058** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 150 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.89</strong> — V_i,min = V_Z(1 + R_S/R_L) = 13(1 + 150/2200) = 13.89 V.</details>

**DRILL-ELEC-1059** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 37 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>39.66</strong> — V_i,min = 22.27 V; V_i,max = V_i,min + I_ZM R_S = 22.27 + 17.39 = 39.66 V.</details>

**DRILL-ELEC-1060** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 50, V₁ = 129 μV, V₂ = 98 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>133.08</strong> — V_d = 31 μV, V_cm = 113.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 133.08 mV.</details>

**DRILL-ELEC-1061** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 6580 Ω, V_in = 1.56 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-21.84</strong> — V_out = −(R_f/R₁)V_in = −(6580/470)×1.56 = -21.84 V.</details>

**DRILL-ELEC-1062** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 5.8 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.48</strong> — r_ac = ηV_T / I = (1×26 mV)/(5.8 mA) = 4.48 Ω.</details>

**DRILL-ELEC-1063** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=60kΩ, R₂=50kΩ, R_C=3.8kΩ, R_E=3.6kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.00</strong> — V_TH=9.09V, R_TH=27.27kΩ ⇒ I_B=26.31μA, I_C=2.105mA ⇒ V_C = V_CC − I_C R_C = 12.00 V.</details>

**DRILL-ELEC-1064** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110100₂ − 1100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>104</strong> — 1110100₂ = 116, 1100₂ = 12 ⇒ 116 − 12 = 104.</details>

**DRILL-ELEC-1065** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 2.2 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>215.0</strong> — I_C,sat = (9−0.2)/2.2 = 4.000 mA ⇒ I_B,min = 0.0200 mA ⇒ R_B,max = (5−0.7)/0.0200 = 215.0 kΩ.</details>

**DRILL-ELEC-1066** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 150 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.75</strong> — V_i,min = V_Z(1 + R_S/R_L) = 11(1 + 150/2200) = 11.75 V.</details>

**DRILL-ELEC-1067** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 470 Ω, R_L = 1000 Ω, I_ZM = 70 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>50.54</strong> — V_i,min = 17.64 V; V_i,max = V_i,min + I_ZM R_S = 17.64 + 32.90 = 50.54 V.</details>

**DRILL-ELEC-1068** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 100, V₁ = 238 μV, V₂ = 179 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>122.17</strong> — V_d = 59 μV, V_cm = 208.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 122.17 mV.</details>

**DRILL-ELEC-1069** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 500 Ω, V_in = 1.22 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-6.10</strong> — V_out = −(R_f/R₁)V_in = −(500/100)×1.22 = -6.10 V.</details>

**DRILL-ELEC-1070** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 74.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.35</strong> — r_ac = ηV_T / I = (1×26 mV)/(74.3 mA) = 0.35 Ω.</details>

**DRILL-ELEC-1071** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=60kΩ, R₂=30kΩ, R_C=4.2kΩ, R_E=1.8kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.56</strong> — V_TH=6.00V, R_TH=20.00kΩ ⇒ I_B=18.16μA, I_C=2.724mA ⇒ V_C = V_CC − I_C R_C = 6.56 V.</details>

**DRILL-ELEC-1072** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 110100₂ − 111111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-11</strong> — 110100₂ = 52, 111111₂ = 63 ⇒ 52 − 63 = -11.</details>

**DRILL-ELEC-1073** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 1.5 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>131.6</strong> — I_C,sat = (10−0.2)/1.5 = 6.533 mA ⇒ I_B,min = 0.0327 mA ⇒ R_B,max = (5−0.7)/0.0327 = 131.6 kΩ.</details>

**DRILL-ELEC-1074** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 5 V, R_S = 220 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.62</strong> — V_i,min = V_Z(1 + R_S/R_L) = 5(1 + 220/680) = 6.62 V.</details>

**DRILL-ELEC-1075** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 470 Ω, R_L = 1000 Ω, I_ZM = 96 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>53.94</strong> — V_i,min = 8.82 V; V_i,max = V_i,min + I_ZM R_S = 8.82 + 45.12 = 53.94 V.</details>

**DRILL-ELEC-1076** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 100, V₁ = 178 μV, V₂ = 132 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>475.50</strong> — V_d = 46 μV, V_cm = 155.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 475.50 mV.</details>

**DRILL-ELEC-1077** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 3760 Ω, V_in = 1.04 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.32</strong> — V_out = −(R_f/R₁)V_in = −(3760/470)×1.04 = -8.32 V.</details>

**DRILL-ELEC-1078** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 13.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.90</strong> — r_ac = ηV_T / I = (1×26 mV)/(13.7 mA) = 1.90 Ω.</details>

**DRILL-ELEC-1079** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=100kΩ, R₂=50kΩ, R_C=3.0kΩ, R_E=2.6kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>12.79</strong> — V_TH=6.00V, R_TH=33.33kΩ ⇒ I_B=21.73μA, I_C=1.738mA ⇒ V_C = V_CC − I_C R_C = 12.79 V.</details>

**DRILL-ELEC-1080** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100000₂ − 1010000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-48</strong> — 100000₂ = 32, 1010000₂ = 80 ⇒ 32 − 80 = -48.</details>

**DRILL-ELEC-1081** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 3.3 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>76.7</strong> — I_C,sat = (15−0.2)/3.3 = 4.485 mA ⇒ I_B,min = 0.0561 mA ⇒ R_B,max = (5−0.7)/0.0561 = 76.7 kΩ.</details>

**DRILL-ELEC-1082** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 680 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>28.20</strong> — V_i,min = V_Z(1 + R_S/R_L) = 18(1 + 680/1200) = 28.20 V.</details>

**DRILL-ELEC-1083** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 125 Ω, R_L = 1000 Ω, I_ZM = 63 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.88</strong> — V_i,min = 18.00 V; V_i,max = V_i,min + I_ZM R_S = 18.00 + 7.88 = 25.88 V.</details>

**DRILL-ELEC-1084** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 200, V₁ = 149 μV, V₂ = 102 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>476.28</strong> — V_d = 47 μV, V_cm = 125.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 476.28 mV.</details>

**DRILL-ELEC-1085** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 200 Ω, V_in = 1.23 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-2.46</strong> — V_out = −(R_f/R₁)V_in = −(200/100)×1.23 = -2.46 V.</details>

**DRILL-ELEC-1086** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 19.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>2.71</strong> — r_ac = ηV_T / I = (2×26 mV)/(19.2 mA) = 2.71 Ω.</details>

**DRILL-ELEC-1087** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=80kΩ, R₂=50kΩ, R_C=1.6kΩ, R_E=1.4kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.79</strong> — V_TH=7.69V, R_TH=30.77kΩ ⇒ I_B=48.50μA, I_C=3.880mA ⇒ V_C = V_CC − I_C R_C = 13.79 V.</details>

**DRILL-ELEC-1088** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 10110₂ − 11101₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-7</strong> — 10110₂ = 22, 11101₂ = 29 ⇒ 22 − 29 = -7.</details>

**DRILL-ELEC-1089** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 4.3 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>259.0</strong> — I_C,sat = (9−0.2)/4.3 = 2.047 mA ⇒ I_B,min = 0.0205 mA ⇒ R_B,max = (6−0.7)/0.0205 = 259.0 kΩ.</details>

**DRILL-ELEC-1090** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 470 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.70</strong> — V_i,min = V_Z(1 + R_S/R_L) = 10(1 + 470/1000) = 14.70 V.</details>

**DRILL-ELEC-1091** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 220 Ω, R_L = 470 Ω, I_ZM = 88 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>47.25</strong> — V_i,min = 27.89 V; V_i,max = V_i,min + I_ZM R_S = 27.89 + 19.36 = 47.25 V.</details>

**DRILL-ELEC-1092** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 200, V₁ = 196 μV, V₂ = 147 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>199.43</strong> — V_d = 49 μV, V_cm = 171.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 199.43 mV.</details>

**DRILL-ELEC-1093** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 2200 Ω, V_in = 0.83 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.30</strong> — V_out = −(R_f/R₁)V_in = −(2200/220)×0.83 = -8.30 V.</details>

**DRILL-ELEC-1094** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 53.8 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.48</strong> — r_ac = ηV_T / I = (1×26 mV)/(53.8 mA) = 0.48 Ω.</details>

**DRILL-ELEC-1095** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=60kΩ, R₂=20kΩ, R_C=4.0kΩ, R_E=3.2kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.39</strong> — V_TH=3.75V, R_TH=15.00kΩ ⇒ I_B=9.02μA, I_C=0.902mA ⇒ V_C = V_CC − I_C R_C = 11.39 V.</details>

**DRILL-ELEC-1096** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 2.1 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>112.8</strong> — I_C,sat = (15−0.2)/2.1 = 7.048 mA ⇒ I_B,min = 0.0470 mA ⇒ R_B,max = (6−0.7)/0.0470 = 112.8 kΩ.</details>

**DRILL-ELEC-1097** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 680 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.67</strong> — V_i,min = V_Z(1 + R_S/R_L) = 10(1 + 680/1200) = 15.67 V.</details>

**DRILL-ELEC-1098** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 5 V, R_S = 220 Ω, R_L = 470 Ω, I_ZM = 39 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.92</strong> — V_i,min = 7.34 V; V_i,max = V_i,min + I_ZM R_S = 7.34 + 8.58 = 15.92 V.</details>

**DRILL-ELEC-1099** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 1000, V₁ = 298 μV, V₂ = 246 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>52.27</strong> — V_d = 52 μV, V_cm = 272.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 52.27 mV.</details>

**DRILL-ELEC-1100** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 1080 Ω, V_in = 1.08 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-9.72</strong> — V_out = −(R_f/R₁)V_in = −(1080/120)×1.08 = -9.72 V.</details>

**DRILL-ELEC-1101** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 47.0 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.55</strong> — r_ac = ηV_T / I = (1×26 mV)/(47.0 mA) = 0.55 Ω.</details>

**DRILL-ELEC-1102** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=40kΩ, R₂=40kΩ, R_C=4.8kΩ, R_E=1.9kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.40</strong> — V_TH=7.50V, R_TH=20.00kΩ ⇒ I_B=22.16μA, I_C=2.209mA ⇒ V_C = V_CC − I_C R_C = 4.40 V.</details>

**DRILL-ELEC-1103** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 110111₂ − 10100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>35</strong> — 110111₂ = 55, 10100₂ = 20 ⇒ 55 − 20 = 35.</details>

**DRILL-ELEC-1104** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 0.8 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>70.2</strong> — I_C,sat = (10−0.2)/0.8 = 12.250 mA ⇒ I_B,min = 0.0612 mA ⇒ R_B,max = (5−0.7)/0.0612 = 70.2 kΩ.</details>

**DRILL-ELEC-1105** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 14 V, R_S = 470 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.99</strong> — V_i,min = V_Z(1 + R_S/R_L) = 14(1 + 470/2200) = 16.99 V.</details>

**DRILL-ELEC-1106** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 100 Ω, R_L = 680 Ω, I_ZM = 65 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.68</strong> — V_i,min = 9.18 V; V_i,max = V_i,min + I_ZM R_S = 9.18 + 6.50 = 15.68 V.</details>

**DRILL-ELEC-1107** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 100, V₁ = 86 μV, V₂ = 51 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>356.85</strong> — V_d = 35 μV, V_cm = 68.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 356.85 mV.</details>

**DRILL-ELEC-1108** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 720 Ω, V_in = 0.53 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.18</strong> — V_out = −(R_f/R₁)V_in = −(720/120)×0.53 = -3.18 V.</details>

**DRILL-ELEC-1109** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 40.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.28</strong> — r_ac = ηV_T / I = (2×26 mV)/(40.7 mA) = 1.28 Ω.</details>

**DRILL-ELEC-1110** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=40kΩ, R_C=3.6kΩ, R_E=3.3kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.78</strong> — V_TH=5.71V, R_TH=28.57kΩ ⇒ I_B=7.25μA, I_C=1.449mA ⇒ V_C = V_CC − I_C R_C = 14.78 V.</details>

**DRILL-ELEC-1111** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1011100₂ − 11000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>68</strong> — 1011100₂ = 92, 11000₂ = 24 ⇒ 92 − 24 = 68.</details>

**DRILL-ELEC-1112** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 0.8 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>86.5</strong> — I_C,sat = (10−0.2)/0.8 = 12.250 mA ⇒ I_B,min = 0.0612 mA ⇒ R_B,max = (6−0.7)/0.0612 = 86.5 kΩ.</details>

**DRILL-ELEC-1113** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 680 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>31.92</strong> — V_i,min = V_Z(1 + R_S/R_L) = 19(1 + 680/1000) = 31.92 V.</details>

**DRILL-ELEC-1114** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 220 Ω, R_L = 680 Ω, I_ZM = 92 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>33.48</strong> — V_i,min = 13.24 V; V_i,max = V_i,min + I_ZM R_S = 13.24 + 20.24 = 33.48 V.</details>

**DRILL-ELEC-1115** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 200, V₁ = 233 μV, V₂ = 170 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>64.01</strong> — V_d = 63 μV, V_cm = 201.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 64.01 mV.</details>

**DRILL-ELEC-1116** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 1560 Ω, V_in = 0.21 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-2.73</strong> — V_out = −(R_f/R₁)V_in = −(1560/120)×0.21 = -2.73 V.</details>

**DRILL-ELEC-1117** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 30.0 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.87</strong> — r_ac = ηV_T / I = (1×26 mV)/(30.0 mA) = 0.87 Ω.</details>

**DRILL-ELEC-1118** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=80kΩ, R₂=40kΩ, R_C=1.5kΩ, R_E=1.6kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>15.25</strong> — V_TH=6.67V, R_TH=26.67kΩ ⇒ I_B=31.69μA, I_C=3.169mA ⇒ V_C = V_CC − I_C R_C = 15.25 V.</details>

**DRILL-ELEC-1119** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1000000₂ − 1001100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-12</strong> — 1000000₂ = 64, 1001100₂ = 76 ⇒ 64 − 76 = -12.</details>

**DRILL-ELEC-1120** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 7 V, R_S = 150 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.48</strong> — V_i,min = V_Z(1 + R_S/R_L) = 7(1 + 150/2200) = 7.48 V.</details>

**DRILL-ELEC-1121** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 100 Ω, R_L = 470 Ω, I_ZM = 87 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>30.53</strong> — V_i,min = 21.83 V; V_i,max = V_i,min + I_ZM R_S = 21.83 + 8.70 = 30.53 V.</details>

**DRILL-ELEC-1122** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 50, V₁ = 260 μV, V₂ = 209 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>55.69</strong> — V_d = 51 μV, V_cm = 234.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 55.69 mV.</details>

**DRILL-ELEC-1123** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 12000 Ω, V_in = 0.57 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-6.84</strong> — V_out = −(R_f/R₁)V_in = −(12000/1000)×0.57 = -6.84 V.</details>

**DRILL-ELEC-1124** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=100kΩ, R₂=20kΩ, R_C=3.2kΩ, R_E=1.7kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>13.96</strong> — V_TH=3.00V, R_TH=16.67kΩ ⇒ I_B=8.41μA, I_C=1.262mA ⇒ V_C = V_CC − I_C R_C = 13.96 V.</details>

**DRILL-ELEC-1125** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110010₂ − 100001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>81</strong> — 1110010₂ = 114, 100001₂ = 33 ⇒ 114 − 33 = 81.</details>

**DRILL-ELEC-1126** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 4.2 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>197.1</strong> — I_C,sat = (10−0.2)/4.2 = 2.333 mA ⇒ I_B,min = 0.0117 mA ⇒ R_B,max = (3−0.7)/0.0117 = 197.1 kΩ.</details>

**DRILL-ELEC-1127** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 10 V, R_S = 220 Ω, R_L = 2200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 10(1 + 220/2200) = 11.00 V.</details>

**DRILL-ELEC-1128** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 12 V, R_S = 125 Ω, R_L = 1200 Ω, I_ZM = 51 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>19.62</strong> — V_i,min = 13.25 V; V_i,max = V_i,min + I_ZM R_S = 13.25 + 6.38 = 19.62 V.</details>

**DRILL-ELEC-1129** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 100, V₁ = 137 μV, V₂ = 86 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>52.12</strong> — V_d = 51 μV, V_cm = 111.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 52.12 mV.</details>

**DRILL-ELEC-1130** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 3300 Ω, V_in = 0.12 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.80</strong> — V_out = −(R_f/R₁)V_in = −(3300/220)×0.12 = -1.80 V.</details>

**DRILL-ELEC-1131** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 37.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.38</strong> — r_ac = ηV_T / I = (2×26 mV)/(37.7 mA) = 1.38 Ω.</details>

**DRILL-ELEC-1132** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=100kΩ, R₂=40kΩ, R_C=1.9kΩ, R_E=2.3kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.20</strong> — V_TH=5.71V, R_TH=28.57kΩ ⇒ I_B=13.34μA, I_C=2.001mA ⇒ V_C = V_CC − I_C R_C = 16.20 V.</details>

**DRILL-ELEC-1133** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1110001₂ − 1001100₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>37</strong> — 1110001₂ = 113, 1001100₂ = 76 ⇒ 113 − 76 = 37.</details>

**DRILL-ELEC-1134** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 2.9 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>168.5</strong> — I_C,sat = (15−0.2)/2.9 = 5.103 mA ⇒ I_B,min = 0.0255 mA ⇒ R_B,max = (5−0.7)/0.0255 = 168.5 kΩ.</details>

**DRILL-ELEC-1135** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 470 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>29.40</strong> — V_i,min = V_Z(1 + R_S/R_L) = 20(1 + 470/1000) = 29.40 V.</details>

**DRILL-ELEC-1136** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 125 Ω, R_L = 470 Ω, I_ZM = 70 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>22.68</strong> — V_i,min = 13.93 V; V_i,max = V_i,min + I_ZM R_S = 13.93 + 8.75 = 22.68 V.</details>

**DRILL-ELEC-1137** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 500, V₁ = 291 μV, V₂ = 269 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>112.80</strong> — V_d = 22 μV, V_cm = 280.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 112.80 mV.</details>

**DRILL-ELEC-1138** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 5000 Ω, V_in = 1.82 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-9.10</strong> — V_out = −(R_f/R₁)V_in = −(5000/1000)×1.82 = -9.10 V.</details>

**DRILL-ELEC-1139** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 70.7 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.74</strong> — r_ac = ηV_T / I = (2×26 mV)/(70.7 mA) = 0.74 Ω.</details>

**DRILL-ELEC-1140** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=60kΩ, R₂=30kΩ, R_C=3.0kΩ, R_E=1.5kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.32</strong> — V_TH=6.00V, R_TH=20.00kΩ ⇒ I_B=21.50μA, I_C=3.225mA ⇒ V_C = V_CC − I_C R_C = 8.32 V.</details>

**DRILL-ELEC-1141** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100011₂ − 10111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>76</strong> — 1100011₂ = 99, 10111₂ = 23 ⇒ 99 − 23 = 76.</details>

**DRILL-ELEC-1142** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 0.6 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>7.5</strong> — I_C,sat = (15−0.2)/0.6 = 24.667 mA ⇒ I_B,min = 0.3083 mA ⇒ R_B,max = (3−0.7)/0.3083 = 7.5 kΩ.</details>

**DRILL-ELEC-1143** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 470 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>27.93</strong> — V_i,min = V_Z(1 + R_S/R_L) = 19(1 + 470/1000) = 27.93 V.</details>

**DRILL-ELEC-1144** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 330 Ω, R_L = 1200 Ω, I_ZM = 78 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>37.21</strong> — V_i,min = 11.47 V; V_i,max = V_i,min + I_ZM R_S = 11.47 + 25.74 = 37.21 V.</details>

**DRILL-ELEC-1145** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 500, V₁ = 175 μV, V₂ = 114 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>612.89</strong> — V_d = 61 μV, V_cm = 144.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 612.89 mV.</details>

**DRILL-ELEC-1146** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 220 Ω, R_f = 1980 Ω, V_in = 0.76 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-6.84</strong> — V_out = −(R_f/R₁)V_in = −(1980/220)×0.76 = -6.84 V.</details>

**DRILL-ELEC-1147** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 18.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.40</strong> — r_ac = ηV_T / I = (1×26 mV)/(18.6 mA) = 1.40 Ω.</details>

**DRILL-ELEC-1148** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=40kΩ, R₂=40kΩ, R_C=2.4kΩ, R_E=2.0kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.97</strong> — V_TH=6.00V, R_TH=20.00kΩ ⇒ I_B=12.56μA, I_C=2.512mA ⇒ V_C = V_CC − I_C R_C = 5.97 V.</details>

**DRILL-ELEC-1149** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010101₂ − 101010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>43</strong> — 1010101₂ = 85, 101010₂ = 42 ⇒ 85 − 42 = 43.</details>

**DRILL-ELEC-1150** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 1.6 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>31.2</strong> — I_C,sat = (12−0.2)/1.6 = 7.375 mA ⇒ I_B,min = 0.0737 mA ⇒ R_B,max = (3−0.7)/0.0737 = 31.2 kΩ.</details>

**DRILL-ELEC-1151** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 150 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>17.25</strong> — V_i,min = V_Z(1 + R_S/R_L) = 15(1 + 150/1000) = 17.25 V.</details>

**DRILL-ELEC-1152** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 470 Ω, R_L = 1200 Ω, I_ZM = 67 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>56.54</strong> — V_i,min = 25.05 V; V_i,max = V_i,min + I_ZM R_S = 25.05 + 31.49 = 56.54 V.</details>

**DRILL-ELEC-1153** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 200, V₁ = 132 μV, V₂ = 77 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>222.09</strong> — V_d = 55 μV, V_cm = 104.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 222.09 mV.</details>

**DRILL-ELEC-1154** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 600 Ω, V_in = 1.53 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-9.18</strong> — V_out = −(R_f/R₁)V_in = −(600/100)×1.53 = -9.18 V.</details>

**DRILL-ELEC-1155** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 93.4 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.56</strong> — r_ac = ηV_T / I = (2×26 mV)/(93.4 mA) = 0.56 Ω.</details>

**DRILL-ELEC-1156** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=40kΩ, R₂=20kΩ, R_C=3.3kΩ, R_E=1.3kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>4.21</strong> — V_TH=4.00V, R_TH=13.33kΩ ⇒ I_B=15.74μA, I_C=2.361mA ⇒ V_C = V_CC − I_C R_C = 4.21 V.</details>

**DRILL-ELEC-1157** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 101111₂ − 101111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>0</strong> — 101111₂ = 47, 101111₂ = 47 ⇒ 47 − 47 = 0.</details>

**DRILL-ELEC-1158** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 3.5 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>188.6</strong> — I_C,sat = (12−0.2)/3.5 = 3.371 mA ⇒ I_B,min = 0.0281 mA ⇒ R_B,max = (6−0.7)/0.0281 = 188.6 kΩ.</details>

**DRILL-ELEC-1159** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 5 V, R_S = 470 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.96</strong> — V_i,min = V_Z(1 + R_S/R_L) = 5(1 + 470/1200) = 6.96 V.</details>

**DRILL-ELEC-1160** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 220 Ω, R_L = 680 Ω, I_ZM = 52 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>26.00</strong> — V_i,min = 14.56 V; V_i,max = V_i,min + I_ZM R_S = 14.56 + 11.44 = 26.00 V.</details>

**DRILL-ELEC-1161** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 100, V₁ = 197 μV, V₂ = 156 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>213.83</strong> — V_d = 41 μV, V_cm = 176.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 213.83 mV.</details>

**DRILL-ELEC-1162** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 480 Ω, V_in = 0.85 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.40</strong> — V_out = −(R_f/R₁)V_in = −(480/120)×0.85 = -3.40 V.</details>

**DRILL-ELEC-1163** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 7.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.84</strong> — r_ac = ηV_T / I = (2×26 mV)/(7.6 mA) = 6.84 Ω.</details>

**DRILL-ELEC-1164** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=80kΩ, R₂=50kΩ, R_C=4.2kΩ, R_E=2.2kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.95</strong> — V_TH=6.92V, R_TH=30.77kΩ ⇒ I_B=13.16μA, I_C=2.631mA ⇒ V_C = V_CC − I_C R_C = 6.95 V.</details>

**DRILL-ELEC-1165** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1100011₂ − 111110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>37</strong> — 1100011₂ = 99, 111110₂ = 62 ⇒ 99 − 62 = 37.</details>

**DRILL-ELEC-1166** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 200, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 1.9 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>138.5</strong> — I_C,sat = (12−0.2)/1.9 = 6.211 mA ⇒ I_B,min = 0.0311 mA ⇒ R_B,max = (5−0.7)/0.0311 = 138.5 kΩ.</details>

**DRILL-ELEC-1167** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 220 Ω, R_L = 470 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.74</strong> — V_i,min = V_Z(1 + R_S/R_L) = 8(1 + 220/470) = 11.74 V.</details>

**DRILL-ELEC-1168** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 8 V, R_S = 470 Ω, R_L = 470 Ω, I_ZM = 75 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>51.25</strong> — V_i,min = 16.00 V; V_i,max = V_i,min + I_ZM R_S = 16.00 + 35.25 = 51.25 V.</details>

**DRILL-ELEC-1169** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 5000, CMRR = 50, V₁ = 150 μV, V₂ = 121 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>158.55</strong> — V_d = 29 μV, V_cm = 135.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 158.55 mV.</details>

**DRILL-ELEC-1170** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 4700 Ω, V_in = 1.01 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-10.10</strong> — V_out = −(R_f/R₁)V_in = −(4700/470)×1.01 = -10.10 V.</details>

**DRILL-ELEC-1171** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 71.9 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.72</strong> — r_ac = ηV_T / I = (2×26 mV)/(71.9 mA) = 0.72 Ω.</details>

**DRILL-ELEC-1172** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=100kΩ, R₂=30kΩ, R_C=1.8kΩ, R_E=1.8kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.77</strong> — V_TH=4.15V, R_TH=23.08kΩ ⇒ I_B=8.97μA, I_C=1.795mA ⇒ V_C = V_CC − I_C R_C = 14.77 V.</details>

**DRILL-ELEC-1173** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101₂ − 1001011₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>-62</strong> — 1101₂ = 13, 1001011₂ = 75 ⇒ 13 − 75 = -62.</details>

**DRILL-ELEC-1174** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 0.6 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>9.3</strong> — I_C,sat = (15−0.2)/0.6 = 24.667 mA ⇒ I_B,min = 0.2467 mA ⇒ R_B,max = (3−0.7)/0.2467 = 9.3 kΩ.</details>

**DRILL-ELEC-1175** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 22 V, R_S = 100 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>23.83</strong> — V_i,min = V_Z(1 + R_S/R_L) = 22(1 + 100/1200) = 23.83 V.</details>

**DRILL-ELEC-1176** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 13 V, R_S = 220 Ω, R_L = 680 Ω, I_ZM = 96 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>38.33</strong> — V_i,min = 17.21 V; V_i,max = V_i,min + I_ZM R_S = 17.21 + 21.12 = 38.33 V.</details>

**DRILL-ELEC-1177** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 500, V₁ = 266 μV, V₂ = 196 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>704.62</strong> — V_d = 70 μV, V_cm = 231.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 704.62 mV.</details>

**DRILL-ELEC-1178** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 7000 Ω, V_in = 0.26 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-1.82</strong> — V_out = −(R_f/R₁)V_in = −(7000/1000)×0.26 = -1.82 V.</details>

**DRILL-ELEC-1179** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=60kΩ, R₂=20kΩ, R_C=2.3kΩ, R_E=2.7kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.49</strong> — V_TH=5.00V, R_TH=15.00kΩ ⇒ I_B=10.17μA, I_C=1.526mA ⇒ V_C = V_CC − I_C R_C = 16.49 V.</details>

**DRILL-ELEC-1180** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1011001₂ − 111₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>82</strong> — 1011001₂ = 89, 111₂ = 7 ⇒ 89 − 7 = 82.</details>

**DRILL-ELEC-1181** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 12 V, R_C = 1.5 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>65.6</strong> — I_C,sat = (12−0.2)/1.5 = 7.867 mA ⇒ I_B,min = 0.0656 mA ⇒ R_B,max = (5−0.7)/0.0656 = 65.6 kΩ.</details>

**DRILL-ELEC-1182** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 24 V, R_S = 220 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>31.76</strong> — V_i,min = V_Z(1 + R_S/R_L) = 24(1 + 220/680) = 31.76 V.</details>

**DRILL-ELEC-1183** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 9 V, R_S = 470 Ω, R_L = 680 Ω, I_ZM = 76 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>50.94</strong> — V_i,min = 15.22 V; V_i,max = V_i,min + I_ZM R_S = 15.22 + 35.72 = 50.94 V.</details>

**DRILL-ELEC-1184** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 1000, V₁ = 214 μV, V₂ = 180 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>68.39</strong> — V_d = 34 μV, V_cm = 197.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 68.39 mV.</details>

**DRILL-ELEC-1185** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 500 Ω, V_in = 0.63 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.15</strong> — V_out = −(R_f/R₁)V_in = −(500/100)×0.63 = -3.15 V.</details>

**DRILL-ELEC-1186** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 54.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.48</strong> — r_ac = ηV_T / I = (1×26 mV)/(54.1 mA) = 0.48 Ω.</details>

**DRILL-ELEC-1187** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=80kΩ, R₂=50kΩ, R_C=3.7kΩ, R_E=1.3kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.27</strong> — V_TH=4.62V, R_TH=30.77kΩ ⇒ I_B=17.24μA, I_C=2.360mA ⇒ V_C = V_CC − I_C R_C = 3.27 V.</details>

**DRILL-ELEC-1188** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010111₂ − 1010000₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>7</strong> — 1010111₂ = 87, 1010000₂ = 80 ⇒ 87 − 80 = 7.</details>

**DRILL-ELEC-1189** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 3.0 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>216.8</strong> — I_C,sat = (9−0.2)/3.0 = 2.933 mA ⇒ I_B,min = 0.0244 mA ⇒ R_B,max = (6−0.7)/0.0244 = 216.8 kΩ.</details>

**DRILL-ELEC-1190** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 100 Ω, R_L = 1000 Ω, I_ZM = 42 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.80</strong> — V_i,min = 6.60 V; V_i,max = V_i,min + I_ZM R_S = 6.60 + 4.20 = 10.80 V.</details>

**DRILL-ELEC-1191** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 1000, V₁ = 299 μV, V₂ = 243 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>225.08</strong> — V_d = 56 μV, V_cm = 271.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 225.08 mV.</details>

**DRILL-ELEC-1192** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 1410 Ω, V_in = 1.28 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.84</strong> — V_out = −(R_f/R₁)V_in = −(1410/470)×1.28 = -3.84 V.</details>

**DRILL-ELEC-1193** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 66.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.39</strong> — r_ac = ηV_T / I = (1×26 mV)/(66.1 mA) = 0.39 Ω.</details>

**DRILL-ELEC-1194** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=60kΩ, R₂=50kΩ, R_C=2.8kΩ, R_E=2.2kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.66</strong> — V_TH=5.45V, R_TH=27.27kΩ ⇒ I_B=19.06μA, I_C=1.906mA ⇒ V_C = V_CC − I_C R_C = 6.66 V.</details>

**DRILL-ELEC-1195** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1111000₂ − 1000110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>50</strong> — 1111000₂ = 120, 1000110₂ = 70 ⇒ 120 − 70 = 50.</details>

**DRILL-ELEC-1196** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 150, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 0.7 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>46.1</strong> — I_C,sat = (10−0.2)/0.7 = 14.000 mA ⇒ I_B,min = 0.0933 mA ⇒ R_B,max = (5−0.7)/0.0933 = 46.1 kΩ.</details>

**DRILL-ELEC-1197** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 5 V, R_S = 100 Ω, R_L = 470 Ω, I_ZM = 29 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>8.96</strong> — V_i,min = 6.06 V; V_i,max = V_i,min + I_ZM R_S = 6.06 + 2.90 = 8.96 V.</details>

**DRILL-ELEC-1198** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 50, V₁ = 232 μV, V₂ = 222 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>58.16</strong> — V_d = 10 μV, V_cm = 227.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 58.16 mV.</details>

**DRILL-ELEC-1199** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 3000 Ω, V_in = 1.23 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.69</strong> — V_out = −(R_f/R₁)V_in = −(3000/1000)×1.23 = -3.69 V.</details>

**DRILL-ELEC-1200** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 93.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.56</strong> — r_ac = ηV_T / I = (2×26 mV)/(93.6 mA) = 0.56 Ω.</details>

**DRILL-ELEC-1201** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=12V, R₁=80kΩ, R₂=40kΩ, R_C=5.0kΩ, R_E=3.0kΩ, β=150, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.84</strong> — V_TH=4.00V, R_TH=26.67kΩ ⇒ I_B=6.88μA, I_C=1.032mA ⇒ V_C = V_CC − I_C R_C = 6.84 V.</details>

**DRILL-ELEC-1202** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1010001₂ − 110101₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>28</strong> — 1010001₂ = 81, 110101₂ = 53 ⇒ 81 − 53 = 28.</details>

**DRILL-ELEC-1203** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 10 V, R_C = 2.5 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>46.9</strong> — I_C,sat = (10−0.2)/2.5 = 3.920 mA ⇒ I_B,min = 0.0490 mA ⇒ R_B,max = (3−0.7)/0.0490 = 46.9 kΩ.</details>

**DRILL-ELEC-1204** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 150 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>20.25</strong> — V_i,min = V_Z(1 + R_S/R_L) = 18(1 + 150/1200) = 20.25 V.</details>

**DRILL-ELEC-1205** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 11 V, R_S = 220 Ω, R_L = 470 Ω, I_ZM = 25 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>21.65</strong> — V_i,min = 16.15 V; V_i,max = V_i,min + I_ZM R_S = 16.15 + 5.50 = 21.65 V.</details>

**DRILL-ELEC-1206** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 2000, CMRR = 50, V₁ = 222 μV, V₂ = 171 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>109.86</strong> — V_d = 51 μV, V_cm = 196.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 109.86 mV.</details>

**DRILL-ELEC-1207** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 7000 Ω, V_in = 1.16 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.12</strong> — V_out = −(R_f/R₁)V_in = −(7000/1000)×1.16 = -8.12 V.</details>

**DRILL-ELEC-1208** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 80.3 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.65</strong> — r_ac = ηV_T / I = (2×26 mV)/(80.3 mA) = 0.65 Ω.</details>

**DRILL-ELEC-1209** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=18V, R₁=100kΩ, R₂=30kΩ, R_C=1.6kΩ, R_E=2.7kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>16.17</strong> — V_TH=4.15V, R_TH=23.08kΩ ⇒ I_B=14.29μA, I_C=1.143mA ⇒ V_C = V_CC − I_C R_C = 16.17 V.</details>

**DRILL-ELEC-1210** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 50, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 4.3 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>33.4</strong> — I_C,sat = (15−0.2)/4.3 = 3.442 mA ⇒ I_B,min = 0.0688 mA ⇒ R_B,max = (3−0.7)/0.0688 = 33.4 kΩ.</details>

**DRILL-ELEC-1211** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 15 V, R_S = 330 Ω, R_L = 470 Ω, I_ZM = 83 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>52.92</strong> — V_i,min = 25.53 V; V_i,max = V_i,min + I_ZM R_S = 25.53 + 27.39 = 52.92 V.</details>

**DRILL-ELEC-1212** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 4000, CMRR = 500, V₁ = 295 μV, V₂ = 254 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>166.20</strong> — V_d = 41 μV, V_cm = 274.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 166.20 mV.</details>

**DRILL-ELEC-1213** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 10000 Ω, V_in = 0.83 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.30</strong> — V_out = −(R_f/R₁)V_in = −(10000/1000)×0.83 = -8.30 V.</details>

**DRILL-ELEC-1214** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 59.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.88</strong> — r_ac = ηV_T / I = (2×26 mV)/(59.2 mA) = 0.88 Ω.</details>

**DRILL-ELEC-1215** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=40kΩ, R₂=50kΩ, R_C=1.9kΩ, R_E=3.8kΩ, β=100, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.43</strong> — V_TH=8.33V, R_TH=22.22kΩ ⇒ I_B=18.80μA, I_C=1.880mA ⇒ V_C = V_CC − I_C R_C = 11.43 V.</details>

**DRILL-ELEC-1216** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 100010₂ − 110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>28</strong> — 100010₂ = 34, 110₂ = 6 ⇒ 34 − 6 = 28.</details>

**DRILL-ELEC-1217** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 3.3 kΩ, V_BB = 3 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>86.2</strong> — I_C,sat = (9−0.2)/3.3 = 2.667 mA ⇒ I_B,min = 0.0267 mA ⇒ R_B,max = (3−0.7)/0.0267 = 86.2 kΩ.</details>

**DRILL-ELEC-1218** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 50, V₁ = 282 μV, V₂ = 226 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>610.80</strong> — V_d = 56 μV, V_cm = 254.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 610.80 mV.</details>

**DRILL-ELEC-1219** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 120 Ω, R_f = 240 Ω, V_in = 0.46 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-0.92</strong> — V_out = −(R_f/R₁)V_in = −(240/120)×0.46 = -0.92 V.</details>

**DRILL-ELEC-1220** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 31.6 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>1.65</strong> — r_ac = ηV_T / I = (2×26 mV)/(31.6 mA) = 1.65 Ω.</details>

**DRILL-ELEC-1221** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=20V, R₁=80kΩ, R₂=40kΩ, R_C=3.2kΩ, R_E=3.3kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>14.80</strong> — V_TH=6.67V, R_TH=26.67kΩ ⇒ I_B=20.30μA, I_C=1.624mA ⇒ V_C = V_CC − I_C R_C = 14.80 V.</details>

**DRILL-ELEC-1222** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111001₂ − 1001₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>48</strong> — 111001₂ = 57, 1001₂ = 9 ⇒ 57 − 9 = 48.</details>

**DRILL-ELEC-1223** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 100, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 1.1 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>53.8</strong> — I_C,sat = (9−0.2)/1.1 = 8.000 mA ⇒ I_B,min = 0.0800 mA ⇒ R_B,max = (5−0.7)/0.0800 = 53.8 kΩ.</details>

**DRILL-ELEC-1224** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 20 V, R_S = 680 Ω, R_L = 680 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>40.00</strong> — V_i,min = V_Z(1 + R_S/R_L) = 20(1 + 680/680) = 40.00 V.</details>

**DRILL-ELEC-1225** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 470 Ω, R_L = 680 Ω, I_ZM = 67 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>58.55</strong> — V_i,min = 27.06 V; V_i,max = V_i,min + I_ZM R_S = 27.06 + 31.49 = 58.55 V.</details>

**DRILL-ELEC-1226** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 100, V₁ = 143 μV, V₂ = 86 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>581.45</strong> — V_d = 57 μV, V_cm = 114.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 581.45 mV.</details>

**DRILL-ELEC-1227** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 1000 Ω, R_f = 5000 Ω, V_in = 1.75 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-8.75</strong> — V_out = −(R_f/R₁)V_in = −(5000/1000)×1.75 = -8.75 V.</details>

**DRILL-ELEC-1228** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 14.5 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.59</strong> — r_ac = ηV_T / I = (2×26 mV)/(14.5 mA) = 3.59 Ω.</details>

**DRILL-ELEC-1229** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=60kΩ, R₂=30kΩ, R_C=4.6kΩ, R_E=3.9kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>10.29</strong> — V_TH=5.00V, R_TH=20.00kΩ ⇒ I_B=12.80μA, I_C=1.024mA ⇒ V_C = V_CC − I_C R_C = 10.29 V.</details>

**DRILL-ELEC-1230** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 111101₂ − 110010₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>11</strong> — 111101₂ = 61, 110010₂ = 50 ⇒ 61 − 50 = 11.</details>

**DRILL-ELEC-1231** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 2.3 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>166.2</strong> — I_C,sat = (9−0.2)/2.3 = 3.826 mA ⇒ I_B,min = 0.0319 mA ⇒ R_B,max = (6−0.7)/0.0319 = 166.2 kΩ.</details>

**DRILL-ELEC-1232** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 18 V, R_S = 100 Ω, R_L = 1200 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>19.50</strong> — V_i,min = V_Z(1 + R_S/R_L) = 18(1 + 100/1200) = 19.50 V.</details>

**DRILL-ELEC-1233** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 100 Ω, R_L = 1000 Ω, I_ZM = 61 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>23.70</strong> — V_i,min = 17.60 V; V_i,max = V_i,min + I_ZM R_S = 17.60 + 6.10 = 23.70 V.</details>

**DRILL-ELEC-1234** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 200, V₁ = 149 μV, V₂ = 95 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>546.10</strong> — V_d = 54 μV, V_cm = 122.0 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 546.10 mV.</details>

**DRILL-ELEC-1235** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 100 Ω, R_f = 1300 Ω, V_in = 0.28 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-3.64</strong> — V_out = −(R_f/R₁)V_in = −(1300/100)×0.28 = -3.64 V.</details>

**DRILL-ELEC-1236** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 1, V_T = 26 mV) conducts I = 81.1 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>0.32</strong> — r_ac = ηV_T / I = (1×26 mV)/(81.1 mA) = 0.32 Ω.</details>

**DRILL-ELEC-1237** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=60kΩ, R₂=20kΩ, R_C=4.4kΩ, R_E=3.8kΩ, β=80, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>11.67</strong> — V_TH=3.75V, R_TH=15.00kΩ ⇒ I_B=9.45μA, I_C=0.756mA ⇒ V_C = V_CC − I_C R_C = 11.67 V.</details>

**DRILL-ELEC-1238** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1101101₂ − 101₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>104</strong> — 1101101₂ = 109, 101₂ = 5 ⇒ 109 − 5 = 104.</details>

**DRILL-ELEC-1239** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 120, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 15 V, R_C = 3.4 kΩ, V_BB = 6 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>146.1</strong> — I_C,sat = (15−0.2)/3.4 = 4.353 mA ⇒ I_B,min = 0.0363 mA ⇒ R_B,max = (6−0.7)/0.0363 = 146.1 kΩ.</details>

**DRILL-ELEC-1240** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 6 V, R_S = 100 Ω, R_L = 1000 Ω. Minimum input voltage V_i,min to turn the Zener ON is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>6.60</strong> — V_i,min = V_Z(1 + R_S/R_L) = 6(1 + 100/1000) = 6.60 V.</details>

**DRILL-ELEC-1241** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 16 V, R_S = 125 Ω, R_L = 1200 Ω, I_ZM = 59 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>25.04</strong> — V_i,min = 17.67 V; V_i,max = V_i,min + I_ZM R_S = 17.67 + 7.38 = 25.04 V.</details>

**DRILL-ELEC-1242** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 10000, CMRR = 100, V₁ = 91 μV, V₂ = 64 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>277.75</strong> — V_d = 27 μV, V_cm = 77.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 277.75 mV.</details>

**DRILL-ELEC-1243** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 3760 Ω, V_in = 0.8 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-6.40</strong> — V_out = −(R_f/R₁)V_in = −(3760/470)×0.8 = -6.40 V.</details>

**DRILL-ELEC-1244** `[p-n Junction Diode · Easy]` — Forward-biased p-n diode (η = 2, V_T = 26 mV) conducts I = 13.2 mA. Dynamic AC resistance r_ac is ____ Ω. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>3.94</strong> — r_ac = ηV_T / I = (2×26 mV)/(13.2 mA) = 3.94 Ω.</details>

**DRILL-ELEC-1245** `[BJT Biasing · Medium]` — Voltage-divider BJT: V_CC=15V, R₁=100kΩ, R₂=50kΩ, R_C=4.1kΩ, R_E=1.7kΩ, β=200, V_BE=0.7V. Collector voltage V_C is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>5.60</strong> — V_TH=5.00V, R_TH=33.33kΩ ⇒ I_B=11.47μA, I_C=2.293mA ⇒ V_C = V_CC − I_C R_C = 5.60 V.</details>

**DRILL-ELEC-1246** `[Binary Arithmetic · Easy]` — Convert to decimal and compute: 1001010₂ − 111110₂ (if negative, include sign). (Integer)
<details><summary>Answer &amp; Derivation</summary><strong>12</strong> — 1001010₂ = 74, 111110₂ = 62 ⇒ 74 − 62 = 12.</details>

**DRILL-ELEC-1247** `[BJT Saturation R_B,max · Medium]` — An NPN BJT (β = 80, V_BE = 0.7 V, V_CE,sat = 0.2 V) has V_CC = 9 V, R_C = 2.2 kΩ, V_BB = 5 V. Maximum R_B to stay just in saturation is ____ kΩ. (1 dp)
<details><summary>Answer &amp; Derivation</summary><strong>86.0</strong> — I_C,sat = (9−0.2)/2.2 = 4.000 mA ⇒ I_B,min = 0.0500 mA ⇒ R_B,max = (5−0.7)/0.0500 = 86.0 kΩ.</details>

**DRILL-ELEC-1248** `[Zener Regulator · Easy]` — Zener regulator: V_Z = 19 V, R_S = 125 Ω, R_L = 680 Ω, I_ZM = 66 mA. Max safe input voltage V_i,max is ____ V. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>30.74</strong> — V_i,min = 22.49 V; V_i,max = V_i,min + I_ZM R_S = 22.49 + 8.25 = 30.74 V.</details>

**DRILL-ELEC-1249** `[Op-Amp CMRR · Easy]` — Op-Amp: A_d = 1000, CMRR = 200, V₁ = 218 μV, V₂ = 171 μV. Output voltage V_out is ____ mV. (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>47.97</strong> — V_d = 47 μV, V_cm = 194.5 μV ⇒ V_out = A_d(V_d + V_cm/CMRR) = 47.97 mV.</details>

**DRILL-ELEC-1250** `[Ideal Op-Amp · Easy]` — Ideal inverting Op-Amp: R₁ = 470 Ω, R_f = 4230 Ω, V_in = 1.79 V. Find V_out (signed, in V). (2 dp)
<details><summary>Answer &amp; Derivation</summary><strong>-16.11</strong> — V_out = −(R_f/R₁)V_in = −(4230/470)×1.79 = -16.11 V.</details>
