---
title: Säätötekniikka
subtitle: Pikaopas · säätöpiiri, PID, varat, tilasäätö ja toteutus
---

# Säätöpiiri ja mallit

| Asia | Kaava tai sääntö |
|:-----|:-----------------|
| silmukkavahvistus | $L = GC$; karakteristinen yhtälö $1 + L(s) = 0$ |
| asetusarvo → lähtö | $T = L/(1+L)$ |
| häiriö lähdössä → lähtö | $S = 1/(1+L)$; $S + T = 1$ |
| kuormitushäiriö → lähtö | $GS = G/(1+L)$ |
| kohina → ohjaus | $CS = C/(1+L)$ |
| mallivirheen vaikutus | $\Delta T/T \approx S\,\Delta G/G$ |
| 1. kertaluku ja viive | $K e^{-Ls}/(Ts+1)$; 28,3 % hetkellä $L + T/3$, 63,2 % hetkellä $L + T$ |
| kahden pisteen malli | $T = 1{,}5\,(t_{63} - t_{28})$, $L = t_{63} - T$ |
| toinen kertaluku | ylitys $e^{-\pi\zeta/\sqrt{1-\zeta^2}}$ |
| moottori | $\tau_e = L_a/R$, $\tau_m = RJ/(k_t k_e)$, vahvistus $1/k_e$ |

# PID

| Asia | Kaava tai sääntö |
|:-----|:-----------------|
| säädin | $u = K_p\,(e + \frac{1}{T_i}\int e\,dt + T_d\,\dot{e})$; $K_i = K_p/T_i$, $K_d = K_p T_d$ |
| P-säädön virhe | $r/(1 + KK_p)$; I-osa poistaa |
| ramppivirhe | $v/K_v$, $K_v = \lim sL(s)$ |
| lambda-viritys (PI) | $K_p = T/(K(\lambda + L))$, $T_i = \min(T, 4(\lambda + L))$; aloita $\lambda = L$ |
| integroiva prosessi | $K_p = 1/(k'(\lambda + L))$, $T_i = 4(\lambda + L)$ |
| Ziegler–Nichols (PID) | $K_p = 0{,}6K_u$, $T_i = T_u/2$, $T_d = T_u/8$; usein liian tiukka |
| relekoe | $K_u \approx 4d/(\pi a)$, $T_u$ = värähtelyn jakso |
| derivaatan suodin | $K_pT_ds/(1 + T_ds/N)$, $N$ = 5–20; derivaatta mittauksesta |
| asetusarvon paino | P-osa $K_p(br - y)$, $b$ = 0–1 |
| anti-windup | $\dot{I} = K_pe/T_i + (u_\text{rajattu} - u_\text{haluttu})/T_t$ |

Käytännön PID:n ydin (koko luokka: `esimerkit/06-pid/pid.py`):

```{.python tiedosto="esimerkit/06-pid/pid.py" rivit="33-60"}
```

# Stabiilisuus ja taajuustaso

| Asia | Kaava tai sääntö |
|:-----|:-----------------|
| Nyquist | $Z = N + P$; stabiili prosessi: käyrä ei kierrä pistettä $-1$ |
| vahvistusvara | $1/\lvert L(j\omega_{180})\rvert$; vähintään 2 |
| vaihevara | $180° + \arg L(j\omega_c)$; 45–60°; vaimennussuhde ≈ vara/100 |
| herkkyyshuippu | $M_s = \max \lvert S\rvert$; 1,2–2 |
| viivevara | vaihevara (rad) $/\,\omega_c$ |
| viiveen katto | $\omega_c \lesssim 1/L$ |
| nousuaika | $\approx 1{,}5/\omega_c$ |
| vaihejohto | $K(\tau s+1)/(\alpha\tau s+1)$; $\sin\varphi_\text{max} = (1-\alpha)/(1+\alpha)$ taajuudella $1/(\tau\sqrt{\alpha})$ |
| vaihejättö | $(s+z)/(s+z/k)$; $z \approx \omega_c/10$ |
| myötäkytkentä | $F = -G_d/G$; aloita staattisesta vahvistuksesta |
| kaskadi | sisempi piiri vähintään 5 × nopeampi; viritä sisältä ulos |

# Tilasäätö ja toteutus

| Asia | Kaava tai sääntö |
|:-----|:-----------------|
| ohjattavuus | aste $[B\; AB\; \cdots\; A^{n-1}B] = n$ |
| tilasäätö | $u = -K\mathbf{x}$; navat: $A - BK$:n ominaisarvot |
| LQR | $\min\int(\mathbf{x}^\mathsf{T}Q\mathbf{x} + ru^2)\,dt$; paino ≈ 1/(sallittu poikkeama)² |
| havaitsija | $\hat{\mathbf{x}}' = A\hat{\mathbf{x}} + Bu + L(\mathbf{y} - C\hat{\mathbf{x}})$; navat 2–6 × säädintä nopeammat |
| näyteväli | $\omega_s \approx$ 20–40 $\omega_c$; pito = viive $h/2$, laskenta $+h$ |
| Tustin | $s = 2(z-1)/(h(z+1))$; takeneva Euler $s = (z-1)/(hz)$ |
| SciPy | `signal.cont2discrete`, `signal.place_poles`, `linalg.solve_continuous_are` |
| python-control | `ct.tf`, `ct.feedback`, `ct.margin`, `ct.pade`, `ct.place`, `ct.lqr`, `ct.step_info` |
