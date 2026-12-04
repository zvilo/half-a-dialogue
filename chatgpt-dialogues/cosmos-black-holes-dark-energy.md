# Black Holes and Dark Energy

*Dark Matter and Dark Energy — Black Holes and Dark Energy*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** What is the Schwarzschild–de Sitter metric? Write the metric function $f(r)$ in terms of the mass $M$ and the cosmological constant $\Lambda$.

**ChatGPT:**

Your two parameters have a useful geometric interpretation. Set $a=GM/c^2$ and $b=\Lambda/3$. Then $a$ is a length, $b$ is an inverse area, and both corrections to 1 in your function are dimensionless. The Schwarzschild–de Sitter solution, also called the Kottler solution, is

$$
ds^2=-f(r)c^2dt^2+\frac{dr^2}{f(r)}
+r^2(d\theta^2+\sin^2\theta\,d\phi^2),
\qquad
f(r)=1-\frac{2GM}{c^2r}-\frac{\Lambda r^2}{3}.
$$

Here $r$ is defined by the area $4\pi r^2$ of a sphere. Measuring radial distance with a chain of rulers at fixed time in the static region would instead give an integral of $dr/\sqrt{f}$.

We are assuming spherical symmetry, no rotation or charge, and vacuum outside the mass with a positive cosmological constant. This models dark energy as a cosmological constant. A field whose density varies in space or time would need its own equations.

The two terms have opposite ranges of influence. Halve the radius and the mass term doubles. Double the radius and the cosmological term quadruples. That gives us a reason to look for a second horizon far from the mass.

## Prompt 2

**Zvi:** What are the horizons of the Schwarzschild–de Sitter spacetime? How many positive roots can the equation $f(r)=0$ have?

**ChatGPT:**

For $a,b>0$ the graph starts below zero near the origin and ends below zero at large radius. Everything depends on whether its peak rises above zero. We can decide that without solving a cubic.

$$
f'(r)=\frac{2a}{r^2}-2br,\qquad
r_0=(a/b)^{1/3},\qquad
f(r_0)=1-3(a^2b)^{1/3}.
$$

The derivative is positive before $r_0$ and negative afterward. Define $D=27a^2b=9\Lambda(GM/c^2)^2$. Then the possibilities are exhaustive.

| Condition | Distinct positive roots | Interpretation |
|---|---:|---|
| $D<1$ | 2 | Black-hole horizon $r_h$ and cosmological horizon $r_c$ |
| $D=1$ | 1 | A double root at the limiting radius |
| $D>1$ | 0 | No static interval of this form |

Between the two simple roots, an observer can remain at fixed spatial coordinates. The inner horizon bounds the black-hole region in the usual future extension. The outer horizon limits the region from which that observer can receive signals. At either simple root the static coordinates break down, although spacetime curvature remains finite there.

Multiplying by $r$ gives $br^3-r+2a=0$. When there are two positive roots the third is negative because their sum is zero. That third algebraic solution supplies no additional physical radius.

## Prompt 3

**Zvi:** In the Schwarzschild–de Sitter metric, is the event horizon of the black hole still exactly at $r=r_s$?

**ChatGPT:**

No. Your proposed radius $r_s=2a$ gives an immediate test,

$$
f(r_s)=-br_s^2<0.
$$

Which side of the static interval are we on? At any positive root, rearrangement gives $r-2a=br^3>0$. So **both roots exceed $r_s$**. In particular the black-hole horizon lies slightly farther out than the Schwarzschild value.

We can calculate the displacement without subtracting two nearly equal numbers. Write $r_h=r_s(1+\delta)$ and $\epsilon=br_s^2$. The exact equation becomes $\delta=\epsilon(1+\delta)^3$. For the small root at weak coupling, a first substitution gives

$$
r_h-r_s\simeq\frac{\Lambda r_s^3}{3}.
$$

For a solar mass, $r_s\simeq2953$ m. With $\Lambda\simeq1.1\times10^{-52}\,\mathrm{m}^{-2}$ the shift is about $9.4\times10^{-43}$ m. This is a formal prediction of the idealized classical metric. Ordinary floating-point arithmetic would report the original radius unchanged. That would tell us about the arithmetic, not the exact location of the horizon.

## Prompt 4

**Zvi:** What happens when the black hole horizon and the cosmological horizon merge? What is the maximal mass of a black hole in this case?

**ChatGPT:**

At the threshold the graph touches the axis horizontally. The two equations $f=0$ and $f'=0$ give $a=br^3$ and $1=3br^2$. Substituting back,

$$
r_N=\frac{1}{\sqrt{\Lambda}},\qquad
a_N=\frac{1}{3\sqrt{\Lambda}},\qquad
M_N=\frac{c^2}{3G\sqrt{\Lambda}}.
$$

This is the **Nariai limit**. It bounds the mass parameter for which the Schwarzschild–de Sitter family has the familiar pair of horizons, with distinct horizons requiring $M<M_N$.

Here is a geometric surprise. The two areal radii approach equality, yet the proper distance between the horizons along a static spatial slice has a nonzero limit. Near the maximum, $f''(r_0)=-6b=-2\Lambda$. Write $d=\sqrt{f(r_0)/\Lambda}$. Close to the threshold the graph is approximately $\Lambda[d^2-(r-r_0)^2]$. The corresponding limiting distance is

$$
\frac{1}{\sqrt{\Lambda}}\int_{-d}^{d}
\frac{dx}{\sqrt{d^2-x^2}}=\frac{\pi}{\sqrt{\Lambda}}.
$$

The shrinking coordinate gap is compensated by the growing radial metric factor. Rescaling the coordinates to retain that interval yields the Nariai geometry, a product of two-dimensional de Sitter spacetime and a sphere of constant radius. Simply substituting the double root into the static metric would hide this structure.

## Prompt 5

**Zvi:** Estimate this maximal mass for the measured value of the cosmological constant, and compare it with the mass of the observable universe.

**ChatGPT:**

Using the flat cosmological model in the manuscript's Planck reference, take $H_0\simeq67.4$ km/s/Mpc and $\Omega_\Lambda\simeq0.685$. These are model-dependent inputs. They imply $\Lambda=3\Omega_\Lambda H_0^2/c^2\simeq1.1\times10^{-52}\,\mathrm{m}^{-2}$. Our limiting values are then

$$
r_N\simeq9.5\times10^{25}\,\mathrm m,\qquad
M_N\simeq4.3\times10^{52}\,\mathrm{kg}
\simeq2.2\times10^{22}M_\odot.
$$

For the comparison, let's count ordinary and dark matter inside today's observable sphere. Take its present proper radius as roughly $4.4\times10^{26}$ m and use $\Omega_m=0.315$. In the spatially flat model the mean matter density is $\Omega_m$ times the critical density. Thus

$$
M_{\rm matter}=\frac{4\pi R^3}{3}\frac{3\Omega_m H_0^2}{8\pi G}
=\frac{\Omega_m H_0^2R^3}{2G}
\simeq9.6\times10^{53}\,\mathrm{kg}.
$$

That is about **22 times the limiting mass**. Including vacuum energy as a mass equivalent would increase the comparison value further.

Does that mean the observable universe exceeds its allowed mass? The bound was derived for one central mass surrounded by vacuum with $\Lambda$. The second calculation integrates a nearly homogeneous density on an expanding spatial slice out to the particle horizon. That horizon and the static cosmological horizon answer different causal questions. There is no requirement that the second mass fit inside the first solution.

## Prompt 6

**Zvi:** Where is the photon sphere of the Schwarzschild–de Sitter black hole? Does dark energy change it?

**ChatGPT:**

For fixed $M$, the photon sphere stays at **$r_{\rm ph}=3GM/c^2$** throughout the range with two distinct horizons. The cancellation that protects this radius is quite specific.

Take an equatorial light ray. In units $c=1$, let $E=f\dot t$ and $L=r^2\dot\phi$, with dots denoting an affine parameter. Setting $ds^2=0$ gives $\dot r^2+L^2f/r^2=E^2$. A circular orbit requires a stationary point of the effective potential,

$$
\frac{f}{r^2}=\frac1{r^2}-\frac{2a}{r^3}-b,\qquad
\frac{d}{dr}\frac{f}{r^2}=\frac{2(3a-r)}{r^4}.
$$

The cosmological term becomes a constant. The derivative changes from positive to negative at $3a$, so the orbit is unstable. And $f(3a)=(1-D)/3>0$, placing it inside the static interval.

But the **height** of the potential changes. The critical ratio in this time coordinate is

$$
(L/E)_{\rm crit}=\frac{3\sqrt3\,a}{\sqrt{1-D}}.
$$

A static observer at $r_o>3a$ inside the cosmological horizon measures a critical angle satisfying $\sin\alpha=(L/E)_{\rm crit}\sqrt{f(r_o)}/r_o$. Both factors carry information about the geometry. The orbit can have an unchanged areal radius while its apparent angular size changes. At the limiting mass the ordinary static-observer construction breaks down.

## Prompt 7

**Zvi:** Write a Python program that plots $f(r)$ for several values of $a$ and $b$ and finds its roots numerically.

**ChatGPT:**

I would locate the peak before asking a numerical solver to find zeros. A solver looking for opposite signs on either side of a root can miss the most interesting example in your question, the double root.

![Three metric functions. The green curve crosses zero twice, the purple curve touches zero at three, and the orange curve stays negative.](figures/horizons-sds.svg)

*The first two curves hold $b$ fixed and increase the mass parameter. The last two hold $a$ fixed and increase the cosmological term. Dots mark positive roots.*

The script uses a common length unit for $r$ and $a$, with $b$ in inverse square units. Enter the parameters as fractions so that the test for exact equality survives rounding. The two simple roots are bracketed by $2a$, the peak and $1/\sqrt b$. The outer endpoint works because $f(1/\sqrt b)=-2a\sqrt b<0$.

~~~python
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq
from fractions import Fraction as F

def f(r, a, b):
    return 1 - 2*a/r - b*r*r

def horizons(a, b):
    # Positive rational inputs allow an exact multiplicity test.
    if min(a, b) <= 0:
        raise ValueError("Use positive a and b")
    D = 27*a*a*b
    if D > 1:
        return []
    if D == 1:
        return [float(3*a)]  # double
    A, B = float(a), float(b)
    peak = (A/B)**(1/3)
    if f(peak,A,B) <= 0:
        raise ArithmeticError("Increase precision near the double root")
    return [brentq(f,lo,hi,args=(A,B)) for lo,hi in
            [(2*A,peak),(peak,1/np.sqrt(B))]]

plt.rcParams.update({"svg.fonttype":"none","font.size":12})
fig, ax = plt.subplots(figsize=(9,5),layout="constrained")
r = np.linspace(0.45,6,1500)
ax.axhline(0,color="#27384a",lw=1)
cases = [(F(1,2),F(1,27)),(F(1),F(1,27)),(F(1),F(1,18))]
for (a,b), color, style in zip(cases,["#007567","#7946a0","#b4481a"],
                               ["-","--","-."]):
    roots = horizons(a,b)
    print(a,b,roots)
    ax.plot(r,f(r,float(a),float(b)),style,color=color,lw=2.5,
            label=f"a = {a}, b = {b}")
    ax.scatter(roots,[0]*len(roots),color=color,zorder=5,s=62)
ax.set(xlim=(0.45,6),ylim=(-1,0.6),xlabel="Areal radius r",
       ylabel="Metric function f(r)",title="Positive horizons occur where f(r) reaches zero")
ax.legend(loc="lower center")
fig.savefig("horizons-sds.svg")
~~~

Running it with NumPy, SciPy and Matplotlib gives the following values.

| $a$ | $b$ | Positive radii |
|---:|---:|---|
| $1/2$ | $1/27$ | $1.041889$, $4.596267$ |
| $1$ | $1/27$ | $3$ (double) |
| $1$ | $1/18$ | None |

For an independent check on the middle row, multiply the cubic by 27. It factors as $(r-3)^2(r+6)$. The curve has a horizontal tangent at 3 and there is no second distinct positive radius. The plot uses a finite window, while the root routine uses the analytical brackets independently of the window. For almost coincident horizons, use higher precision if the peak cannot be resolved numerically.

## Prompt 8

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

I would track how your criterion for accepting an answer changes. In the introduction you give the reader $r_s$ as the horizon. By the third question you ask the reader to test that very statement. A single substitution overturns an assumption that sounds authoritative.

**The learner $\mathcal L$.** The useful skill here is deciding what must be recomputed after changing a model. A learner might infer from the shifted horizon that every characteristic radius must shift. Your photon-sphere question supplies a counterexample. The learner has to ask which equation defines each radius.

**The universe $\mathcal U$.** Adding $\Lambda$ changes the family of geometries under consideration. The comparison with the observable universe then tests the boundary of that family. A static vacuum exterior and an expanding matter distribution can share a value of $\Lambda$ while supporting different conclusions about mass.

**The discourse $\mathcal D$.** The same function appears as a metric coefficient, a graph, a cubic and part of an effective potential. Each representation makes a different question easy. The graph reveals the merger, the cubic checks multiplicity, and division by $r^2$ explains the cancellation for light.

Here is a transfer problem I would give after the dialogue. Double $M$ and divide $\Lambda$ by four. What happens to the picture? The combination $D$ stays fixed, and substituting $2r$ into the new function reproduces the old function at $r$. Every horizon radius and the photon-sphere radius double. A learner who predicts that before running the program has compressed the examples into a scaling law that generates new predictions.

[Dialogue index](README.md)
