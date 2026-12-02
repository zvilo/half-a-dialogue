# Black Holes and Dark Energy

*Dark Matter and Dark Energy — Limits of Black Holes in a World with Dark Energy*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** What is the Schwarzschild–de Sitter metric? Write the metric function $`f(r)`$ in terms of the mass $`M`$ and the cosmological constant $`\Lambda`$.

**Claude:**

The **Schwarzschild–de Sitter (SdS)** metric, also called Kottler's metric (1918), describes a spherically symmetric black hole of mass $`M`$ in a universe with a positive cosmological constant $`\Lambda`$ (a model of dark energy):
```math
ds^2=-f(r)\,c^2dt^2+\frac{dr^2}{f(r)}+r^2\big(d\theta^2+\sin^2\theta\,d\phi^2\big),
```
with
```math
\boxed{\;f(r)=1-\frac{2GM}{c^2r}-\frac{\Lambda r^2}{3}\;}
```
- **Small $`r`$:** the black-hole term $`-2GM/c^2r`$ dominates, and the metric looks like Schwarzschild.
- **Large $`r`$:** the $`-\Lambda r^2/3`$ term dominates, and the metric looks like de Sitter space (exponential expansion).
- In the Newtonian limit, $`g(r)=-\frac{GM}{r^2}+\frac{\Lambda c^2}{3}r`$: attraction plus a repulsive "Hooke" term from dark energy.

Below I write $`f(r)=1-\frac ar-br^2`$, with $`a=r_s=2GM/c^2`$ and $`b=\Lambda/3`$.


## Prompt 2

**Zvi:** What are the horizons of the Schwarzschild–de Sitter spacetime? How many positive roots can the equation $`f(r)=0`$ have?

**Claude:**

Horizons are where $`f(r)=0`$, that is (multiplying by $`-r`$)
```math
b\,r^3-r+a=0 .
```
**Counting roots.** By Descartes' rule of signs ($`+,-,+`$), there are 0 or 2 positive roots, and exactly 1 negative root (unphysical).
- **Two positive roots** $`r_{\mathrm{bh}}< r_c`$ when $`0<27a^2b<4`$, i.e. $`9\Lambda(GM/c^2)^2<1`$:
  - $`r_{\mathrm{bh}}`$: the **black-hole event horizon**;
  - $`r_c`$: the **cosmological horizon**, beyond which objects recede faster than light can return.
  Between them, $`f>0`$: this is the static region where observers can hover.
- **One double root** when $`27a^2b=4`$ (the extremal, or Nariai, case).
- **No positive root** when $`27a^2b>4`$: a naked singularity, with no static region at all.

**Approximate values** when $`\Lambda`$ is small ($`a^2b\ll1`$, as for every real black hole):
```math
r_{\mathrm{bh}}\approx r_s\Big(1+\frac{\Lambda r_s^2}{3}\Big),\qquad r_c\approx\sqrt{3/\Lambda}-\frac{r_s}{2}.
```
For our universe, $`\sqrt{3/\Lambda}\approx1.7\times10^{26}`$ m, about 17.5 billion light-years.

![Several curves of f(r) with dots where they cross zero; the critical curve touches zero at r = 1.5.](fig/cosmos-black-holes-dark-energy-p02-1.svg)

*Figure 1. The Schwarzschild–de Sitter metric function from the dialogue's program. For 0 < 27a²b < 4 it has two positive roots, the black-hole horizon (slightly outside r$`_s`$) and the cosmological horizon; at b = 4/27 they merge at r = 1.5 r$`_s`$ (Nariai limit), and beyond it there is no static region.*


## Prompt 3

**Zvi:** In the Schwarzschild–de Sitter metric, is the event horizon of the black hole still exactly at $`r=r_s`$?

**Claude:**

**Not exactly.** At $`r=r_s`$:
```math
f(r_s)=1-1-\frac{\Lambda r_s^2}{3}=-\frac{\Lambda r_s^2}{3}<0 .
```
Since $`f<0`$ there, $`r_s`$ already lies inside the black-hole horizon, not in the static region. The true black-hole horizon sits slightly **outside** $`r_s`$:
```math
r_{\mathrm{bh}}\approx r_s\Big(1+\frac{\Lambda r_s^2}{3}\Big).
```
The repulsion of dark energy partially counteracts gravity near the hole, so the point where escape becomes impossible moves outward. Equivalently, the cubic's root is pushed up.

**How big is the shift?** With $`\Lambda\approx1.1\times10^{-52}`$ m⁻²:
- for the Sun ($`r_s\approx3`$ km): $`\Lambda r_s^2/3\approx3\times10^{-46}`$;
- for M87* ($`r_s\approx2\times10^{13}`$ m): about $`10^{-26}`$.

Utterly negligible for any astrophysical black hole. It matters only for black holes approaching the maximal mass of the next question.


## Prompt 4

**Zvi:** What happens when the black hole horizon and the cosmological horizon merge? What is the maximal mass of a black hole in this case?

**Claude:**

When $`27a^2b\to4`$ (that is, $`9\Lambda M^2=1`$ in units $`G=c=1`$), the black-hole horizon and the cosmological horizon move toward each other and **merge** at
```math
r_{\mathrm{bh}}=r_c=3M=\frac{3GM}{c^2}=\frac{1}{\sqrt\Lambda}.
```
This is the **Nariai limit**. The static region between the horizons shrinks to nothing, and the near-horizon geometry becomes $`dS_2\times S^2`$ (the Nariai solution).

**The maximal mass.** A black hole surrounded by a static region (an "ordinary" black hole in a de Sitter universe) exists only for
```math
\boxed{\;M< M_{\max}=\frac{c^2}{3G\sqrt\Lambda}\;}
```
At the limit, the black hole fills the whole cosmological horizon. Physically, it is the largest black hole a de Sitter universe can hold.

**Thermodynamics.** In general, the two horizons have different temperatures (the black hole is hotter), so SdS is not in equilibrium: the black hole radiates into the cosmological horizon and slowly evaporates. In the Nariai limit the temperatures become equal. Bousso and Hawking studied the Nariai solution's instability and its role in black-hole pair creation in de Sitter space.

![Blue rising curve and orange falling curve on a log axis meeting at 27a²b = 4.](fig/cosmos-black-holes-dark-energy-p04-1.svg)

*Figure 2. Horizon radii as the mass grows relative to 1/√Λ. The black-hole horizon grows from r$`_s`$ and the cosmological horizon shrinks until they meet at 9ΛM² = 1; with the measured Λ this maximal (Nariai) mass is about 4 × 10⁵² kg, comparable to the mass within the Hubble radius.*


## Prompt 5

**Zvi:** Estimate this maximal mass for the measured value of the cosmological constant, and compare it with the mass of the observable universe.

**Claude:**

With the measured cosmological constant ($`\Lambda\approx1.09\times10^{-52}`$ m⁻², from Planck's $`\Omega_\Lambda\approx0.685`$ and $`H_0\approx67.4`$ km/s/Mpc):
```math
M_{\max}=\frac{c^2}{3G\sqrt\Lambda}\approx4.3\times10^{52}\ \text{kg}\approx2\times10^{22}\,M_\odot,
```
with merged horizons at $`r=1/\sqrt\Lambda\approx9.6\times10^{25}`$ m, about $`10`$ billion light-years.

**Comparison with the observable universe** (radius about 46.5 billion light-years):
| quantity | mass |
|---|---|
| $`M_{\max}`$ (Nariai) | $`\approx4\times10^{52}`$ kg |
| baryonic matter in the observable universe | $`\approx1.5\times10^{53}`$ kg |
| all matter (baryonic + dark) | $`\approx1\times10^{54}`$ kg |
| critical-density mass equivalent | $`\approx3\times10^{54}`$ kg |

So the largest possible black hole in our de Sitter universe has about **a quarter of the baryonic mass** of the observable universe, or about **4% of all its matter**. The largest known black holes ($`\sim10^{10}\,M_\odot`$) are smaller by a factor of about $`10^{12}`$, so the limit is irrelevant for astrophysics today. It is a cosmological ceiling: in the far future, when everything gravitationally bound has merged, no black hole can exceed it.

There is a natural coincidence of scales: $`M_{\max}`$ is of the same order as the mass-equivalent within the Hubble radius, because both are set by $`c^2/(G\sqrt\Lambda)\sim c^3/(GH)`$ when dark energy dominates.


## Prompt 6

**Zvi:** Where is the photon sphere of the Schwarzschild–de Sitter black hole? Does dark energy change it?

**Claude:**

**For Schwarzschild**, circular photon orbits are at $`r=3GM/c^2=1.5\,r_s`$ (the photon sphere).

**For Schwarzschild–de Sitter:** the radial equation for light is $`\dot r^2+V_{\mathrm{eff}}(r)=E^2/L^2`$, with
```math
V_{\mathrm{eff}}=\frac{f(r)}{r^2}=\frac{1}{r^2}-\frac{a}{r^3}-b .
```
Circular photon orbits are where $`V_{\mathrm{eff}}'(r)=0`$:
```math
-\frac{2}{r^3}+\frac{3a}{r^4}=0\quad\Longrightarrow\quad r_{\mathrm{ph}}=\frac32a=\frac{3GM}{c^2}.
```
**The cosmological constant drops out.** The term $`-b`$ is constant, so it disappears from the derivative. **The photon sphere is exactly where it is without dark energy.**

**What dark energy *does* change:**
- **The critical impact parameter** (the shadow size measured by a static observer, and the bending angle): $`b_c^{-2}=V_{\mathrm{eff}}(r_{\mathrm{ph}})=\frac{1}{27M^2}-\frac\Lambda3`$ (in units $`G=c=1`$), so the shadow's angular size depends on $`\Lambda`$ and on the observer's position. This has been discussed for lensing in SdS (Rindler & Ishak 2007), with a subtle and debated observable effect.
- **The time-like orbits** of massive particles: the innermost stable circular orbit shifts slightly, and there is an *outermost* stable orbit, beyond which dark-energy repulsion wins.

So dark energy leaves the photon sphere untouched, but alters what observers measure around it.

![Three identical-shaped curves shifted vertically, all peaking at r = 1.5.](fig/cosmos-black-holes-dark-energy-p06-1.svg)

*Figure 3. Effective potential for light, V = f(r)/r² = 1/r² − a/r³ − b. The cosmological term only subtracts a constant, so the maximum, the unstable circular photon orbit, stays at r = 3GM/c² for any Λ.*


## Prompt 7

**Zvi:** Write a Python program that plots $`f(r)`$ for several values of $`a`$ and $`b`$ and finds its roots numerically.

**Claude:**

Here is a program that plots $`f(r)=1-a/r-br^2`$ for several values of $`b`$ (with $`a=r_s=1`$) and finds the horizons as positive roots of $`br^3-r+a=0`$.

```python
"""Schwarzschild-de Sitter metric function f(r) = 1 - a/r - b r^2
(a = r_s = 2GM/c^2, b = Lambda/3).  Plots f and finds the horizons f(r)=0,
i.e. the roots of  b r^3 - r + a = 0."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def f(r, a, b):
    return 1 - a / r - b * r**2

def horizons(a, b):
    roots = np.roots([b, 0.0, -1.0, a])                   # b r^3 - r + a = 0
    real = sorted(x.real for x in roots if abs(x.imag) < 1e-9 and x.real > 0)
    return real

if __name__ == "__main__":
    a = 1.0                                                # units: r_s = 1
    b_crit = 4 / (27 * a**2)                               # merger (Nariai): 9 Lambda M^2 = 1
    r = np.linspace(0.3, 6, 2000)
    plt.figure(figsize=(7, 4.5))
    for b in (0.0, 0.02, 0.05, 0.1, b_crit, 0.2):
        hs = horizons(a, b) if b > 0 else [a]
        lab = f"b={b:.4f}  horizons: " + (", ".join(f"{h:.3f}" for h in hs) if hs else "none")
        plt.plot(r, f(r, a, b), label=lab)
        print(lab)
    plt.axhline(0, color="k", lw=0.8)
    plt.ylim(-2, 1.2); plt.xlabel("r / r_s"); plt.ylabel("f(r)")
    plt.title("Schwarzschild-de Sitter: f(r) = 1 - a/r - b r^2  (a = r_s = 1)")
    plt.legend(fontsize=7); plt.tight_layout(); plt.savefig("sds_f.png", dpi=130)
    print("critical b =", b_crit, " double root at r =", 1.5 * a)
```

**Output:**
```
b=0.0000  horizons: 1.000
b=0.0200  horizons: 1.021, 6.505
b=0.0500  horizons: 1.059, 3.847
b=0.1000  horizons: 1.153, 2.424
b=0.1481  horizons: 1.500, 1.500
b=0.2000  horizons: none
critical b = 0.14814814814814814  double root at r = 1.5
```

**Reading the results:**
- As $`b`$ (dark energy) grows, the black-hole horizon moves **outward** from $`r_s=1`$, and the cosmological horizon moves **inward**.
- At $`b=4/27\approx0.148`$ they **merge** at $`r=1.5\,r_s=3GM/c^2`$: the Nariai limit, matching $`9\Lambda M^2=1`$.
- For larger $`b`$ there is no horizon, hence no static region: the naked-singularity regime.

The figure `sds_f.png` shows the curves crossing zero at the horizons. To see the same merger as the mass increases, vary $`a`$ instead at fixed $`b`$. Near the double root, floating-point roots can pick up a tiny imaginary part; loosen the `1e-9` tolerance if a root goes missing.


## Prompt 8

**Zvi:** Can you analyze the dialogue using the simplex model of learning $`(\mathcal{L},\mathcal{U},\mathcal{D})`$?

**Claude:**

In the simplex model, the dialogue looks like this:

**Universe $`\mathcal U`$.** A black hole embedded in an accelerating universe: an idealised model (SdS), connected to the real universe through the measured $`\Lambda`$ and the masses of real black holes and of the observable universe.

**Discourse $`\mathcal D`$.** General relativity (the Kottler/SdS solution, horizons, photon spheres, the Nariai limit) and cosmology ($`\Lambda`$ from Planck). Plus elementary algebra: Descartes' rule of signs and the discriminant of a cubic did real work here.

**Learner $`\mathcal L`$.** You, asking a sequence of sharp, checkable questions: Is the horizon still at $`r_s`$? What if the horizons merge? How big is that mass? Does dark energy move the photon sphere?

**Dynamics:**
- **The questions had definite answers that could be derived, not just quoted.** Each answer came with a derivation (the cubic's roots, $`f(r_s)<0`$, $`V'_{\mathrm{eff}}=0`$) that the learner could reproduce. This makes the $`\mathcal L`$–$`\mathcal D`$ edge strong: the knowledge is reconstructible.
- **Two "surprises" carried most of the learning value:**
  - the maximal mass $`M_{\max}=c^2/(3G\sqrt\Lambda)`$ is comparable to the mass of the observable universe (a quarter of its baryons);
  - the photon sphere is *independent* of $`\Lambda`$.
  Surprises like these force the learner to check the reasoning, which strengthens understanding.
- **The program closed the loop numerically:** the merger at $`b=4/27`$, $`r=1.5`$ was confirmed computationally, matching the analytic condition. Agreement between analysis and computation is a strong form of $`\mathcal U`$-feedback within mathematics.
- **What could be explored next:** the two temperatures (black hole versus cosmological horizon) and the slow evaporation toward equilibrium. Or embedding the result in the far future of our universe: what happens to the largest structures as $`t\to\infty`$?
