# Matter and Dark Energy

*Abstraction and Verification — Example: Matter and Dark Energy*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** According to general relativity, gravity changes the flow of time. Can you explain this phenomenon?

**Claude:**

In general relativity, clocks run at different rates depending on the gravitational potential where they are: a clock deeper in a gravitational well runs slower than one higher up. This is gravitational time dilation.

**The formula.** Outside a spherical mass $`M`$ (the Schwarzschild solution), a clock at radius $`r`$, at rest, ticks at
```math
d\tau=dt\,\sqrt{1-\frac{2GM}{rc^2}},
```
where $`t`$ is the time of a distant observer. In a weak field, with Newtonian potential $`\Phi=-GM/r`$,
```math
d\tau\approx\Big(1+\frac{\Phi}{c^2}\Big)dt,
```
so a clock at lower (more negative) potential runs slower by a fraction $`|\Phi|/c^2`$.

**Where it comes from.** The equivalence principle already implies it. In an accelerating rocket, light sent from the floor to the ceiling arrives redshifted, because the ceiling is moving away by the time the light arrives. Since gravity is locally equivalent to acceleration, light climbing out of a gravitational field is redshifted, and that means clocks below run slower than clocks above.

**Evidence**
- *Pound–Rebka experiment (1959):* gamma rays sent up a 22.5 m tower at Harvard showed the predicted frequency shift.
- *GPS:* satellite clocks run faster than ground clocks by about 45 microseconds per day because of the weaker gravity at altitude, and slower by about 7 microseconds per day because of their speed (special relativity), for a net of about 38 microseconds per day. Without corrections, positions would drift by kilometers per day.
- *Optical clocks* now detect the difference for a height change of a few centimeters.

**Geometrically,** time dilation is part of spacetime curvature: in the weak-field limit, the time–time component of the metric is $`g_{00}\approx-(1+2\Phi/c^2)`$, and in fact Newtonian gravity emerges mostly from this effect: objects fall because time runs at different rates at different heights.


## Prompt 2

**Zvi:** I'd like you to construct a grid in two dimensions and put a single mass $`M`$ at each grid point whose coordinates are both divisible by an integer $`k>2`$. Now, I'd like to understand what the universe looks like, since time flows at different rates. Does this mean that shortest paths are not Euclidean and that we have some kind of Snell's law?

**Claude:**

Let's set up the configuration and see what it implies. Put a mass $`M`$ at every point $`(ik,jk)`$ with $`i,j\in\mathbb{Z}`$, so the masses form a square lattice with spacing $`L=k`$.

**Time runs at different rates.** The potential $`\Phi(x,y)`$ is most negative near each mass and least negative at the centers of the squares, the points $`\big((i+\frac12)k,(j+\frac12)k\big)`$. Clocks near masses run slow; clocks at the centers of the cells run fastest. The time-rate landscape is periodic, with deep wells at the lattice points.

**Shortest paths aren't Euclidean.** Light travels along null geodesics. In a static weak field, these can be described as rays in a medium with an effective refractive index
```math
n(x,y)\approx1-\frac{2\Phi(x,y)}{c^2},
```
which is larger near masses (where $`\Phi<0`$). So the lattice of masses acts like a periodic optical medium, a gradient-index "crystal". Light paths bend toward regions of higher $`n`$, that is, toward the masses.

**Snell's law.** Yes, in a precise sense. Where the index changes sharply across an interface, rays obey Snell's law $`n_1\sin\theta_1=n_2\sin\theta_2`$; where it changes smoothly, the continuous version holds: along a ray in a medium that depends only on $`y`$, the quantity $`n(y)\cos\theta`$ (with $`\theta`$ the angle to the $`x`$-axis) is conserved. In your lattice, $`n`$ depends on both coordinates, so there's no single conserved quantity of that kind, but locally rays refract continuously according to the gradient of $`n`$.

**What the universe looks like.** An observer at one lattice point would see light from distant sources bent by every mass it passes: gravitational lensing by a regular array. Images would be multiplied and distorted, and some directions (for example, along lattice rows) would behave differently from others: the lattice makes space optically anisotropic on scales of $`k`$, even though each mass is spherically symmetric.

One caveat about dimension: if this is a two-dimensional universe, gravity behaves differently from 3D (in 2D general relativity there's no gravitational attraction between masses at all, and a "Newtonian" 2D gravity has a logarithmic potential). If it's a plane slice of a 3D universe with masses in the plane, the potential is the usual $`1/r`$. The qualitative picture is the same; the formulas differ.

![Filled contour map with dark wells at the orange lattice points and lighter cell centres.](fig/verification-matter-dark-energy-p02-1.svg)

*Figure 1. Gravitational potential in the plane of a 21 × 21 lattice of equal point masses (1/r potential, central region shown). Clocks run slowest at the masses and fastest at the centres of the cells; for light the lattice acts as a periodic gradient-index medium with n ≈ 1 − 2Φ/c².*


## Prompt 3

**Zvi:** According to Fermat's principle, light travels along the path of least time. The speed of light changes with the distance to the masses $`M`$, and therefore it is highest midway between masses. Moreover, distance itself changes in a similar way, i.e., distance is shorter near a mass. What I'd like to understand is the structure of a geodesic path.

**Claude:**

Good: Fermat's principle is the right tool. One correction first, then the structure of geodesics.

**A correction on distances.** In the weak-field metric (in isotropic coordinates),
```math
ds^2=-\Big(1+\frac{2\Phi}{c^2}\Big)c^2dt^2+\Big(1-\frac{2\Phi}{c^2}\Big)\big(dx^2+dy^2+dz^2\big),
```
the spatial factor $`1-2\Phi/c^2`$ is *greater* than 1 near a mass (since $`\Phi<0`$). So proper distances are *longer* near a mass, not shorter, compared with the coordinate distance. For light, $`ds^2=0`$ gives the coordinate speed
```math
\frac{|d\mathbf{x}|}{dt}=c\sqrt{\frac{1+2\Phi/c^2}{1-2\Phi/c^2}}\approx c\Big(1+\frac{2\Phi}{c^2}\Big),
```
so the effective index is $`n\approx1-2\Phi/c^2`$. Half of the "2" comes from time dilation and half from the stretching of space. This factor of 2 is exactly why Einstein's prediction for the bending of starlight by the Sun (1.75 arcseconds) is twice the "Newtonian" value.

And yes, the coordinate speed of light is highest midway between masses, where $`\Phi`$ is least negative.

**Structure of geodesics.** By Fermat's principle, light minimizes (more precisely, makes stationary) the optical path length
```math
\int n(x,y)\,ds .
```
Consequences:
1. **Bending toward masses.** A ray passing a mass is deflected toward it, by a small angle approximately $`\frac{4GM}{bc^2}`$ for impact parameter $`b`$ (in 3D).
2. **Trade-off.** A path from $`A`$ to $`B`$ balances length against index: it may curve away from a mass to avoid the slow region, or toward a mass if that shortens the coordinate path. In a lattice, the optimal path from one point to another often threads between masses, through the high-speed channels at the cell centers, if those are roughly on the way.
3. **Multiple geodesics.** Between two points there can be several locally optimal paths, passing on different sides of a mass, which is how multiple images arise in lensing.
4. **Symmetry lines are geodesics.** The lines through lattice points ($`x=ik`$ or $`y=jk`$), the diagonals, and the lines midway between rows are symmetry axes of $`n`$, so rays launched along them stay on them. These are the "straight" geodesics; generic rays oscillate around or wander between them.
5. **Chaos.** Rays in a periodic array of scatterers behave like trajectories in a Sinai billiard or a Lorentz gas, which is chaotic for hard scatterers. With weak smooth potentials, the dynamics is mostly regular with chaotic regions near the masses.


## Prompt 4

**Zvi:** I'd like to get a formula for the refractive index $`n(x,y)`$ in my grid. You may use Jacobi elliptic functions and the Weierstrass function.

**Claude:**

Here's a closed form, under one modeling choice that the elliptic functions require: a **two-dimensional (logarithmic) potential**, as for infinite parallel line masses perpendicular to the plane, or for Newtonian gravity in a 2D universe. For point masses in 3D ($`1/r`$ potential) the lattice sum has no closed form in elliptic functions.

**The potential.** Use the complex coordinate $`z=x+iy`$ and let the lattice of masses be $`\Lambda=\{L(a+ib):a,b\in\mathbb{Z}\}`$ with spacing $`L=k`$ and half-periods $`\omega_1=L/2`$, $`\omega_3=iL/2`$. With $`\sigma`$ the Weierstrass sigma function of this lattice, define
```math
h(z)=\log\big|\sigma(z)\big|-\frac{\pi}{2L^2}|z|^2 .
```
Then:
- $`h`$ is doubly periodic (with period $`L`$ in $`x`$ and in $`y`$). The quadratic term exactly cancels the quasi-periodicity of $`\sigma`$; for the square lattice, Legendre's relation gives $`\eta_1=\pi/(2L)`$, which fixes the coefficient $`\pi/(2L^2)`$.
- $`\nabla^2h=2\pi\sum_{\omega\in\Lambda}\delta(z-\omega)-\dfrac{2\pi}{L^2}`$: a point source at each lattice site plus a uniform negative background, so the total "charge" per cell is zero. An infinite lattice of masses has a divergent potential unless the mean density is subtracted, which is what this term does.

The gravitational potential is $`\Phi=\kappa\,h+C`$, where $`\kappa=2G\mu`$ for line masses of linear density $`\mu`$, and the refractive index is
```math
n(x,y)=1-\frac{2\Phi}{c^2}=1-\varepsilon\big(h(z)-h(z_c)\big),\qquad \varepsilon=\frac{2\kappa}{c^2},
```
where I've chosen $`C`$ so that $`n=1`$ at the cell center $`z_c=\frac{L}{2}(1+i)`$.

**Field and tidal tensor.** The derivatives involve the other Weierstrass functions:
```math
\partial_xh-i\,\partial_yh=\zeta(z)-\frac{\pi}{L^2}\bar z,\qquad \partial_z^2h=-\tfrac12\,\wp(z).
```
So the force field is given by the zeta function, and the tidal (shear) field, which controls how bundles of rays are focused or sheared, is given by $`\wp`$.

**Jacobi form.** For the square lattice, $`g_3=0`$ and the roots of $`4t^3-g_2t`$ are $`e_1=\frac{\sqrt{g_2}}{2}`$, $`e_2=0`$, $`e_3=-\frac{\sqrt{g_2}}{2}`$. Then
```math
\wp(z)=e_3+\frac{e_1-e_3}{\mathrm{sn}^2\!\big(\sqrt{e_1-e_3}\,z\mid m\big)},\qquad m=\frac{e_2-e_3}{e_1-e_3}=\frac12,
```
the "lemniscatic" case. So the tidal field can be written entirely with $`\mathrm{sn}`$ at modulus $`m=\frac12`$.

**A physical remark.** The background term $`-\frac{\pi\kappa}{2L^2}|z|^2`$ is a repulsive quadratic potential. It's mathematically forced by periodicity, and it has the same form as the Newtonian limit of a cosmological constant, $`\Phi_\Lambda=-\frac{\Lambda c^2}{6}r^2`$. So in this lattice model, making the infinite universe of masses well defined requires a uniform repulsive term that looks like dark energy. That's an analogy, not a derivation, but it fits the theme of this section nicely.


## Prompt 5

**Zvi:** Can you write the geodesic equation explicitly?

**Claude:**

The geodesics are the light rays of the medium $`n(x,y)`$. Here are two equivalent forms.

**Ray equation (arclength $`s`$).** With $`\mathbf r(s)=(x(s),y(s))`$ and unit tangent $`\mathbf T=\mathbf r'`$:
```math
\frac{d}{ds}\Big(n\,\frac{d\mathbf r}{ds}\Big)=\nabla n .
```
Expanding and using $`|\mathbf r'|=1`$:
```math
\mathbf r''=\frac{1}{n}\Big(\nabla n-(\nabla n\cdot\mathbf r')\,\mathbf r'\Big),
```
so the curvature of the ray is the component of $`\nabla\ln n`$ perpendicular to the ray. In components,
```math
x''=\frac{n_x-(n_xx'+n_yy')\,x'}{n},\qquad y''=\frac{n_y-(n_xx'+n_yy')\,y'}{n}.
```

**Angle form.** Writing $`\mathbf r'=(\cos\theta,\sin\theta)`$:
```math
\frac{d\theta}{ds}=\frac{-n_x\sin\theta+n_y\cos\theta}{n},\qquad x'=\cos\theta,\quad y'=\sin\theta .
```
This is a 3-dimensional first-order system, convenient for numerics.

**With the lattice potential.** Since $`n=1-\varepsilon(h-h_c)`$, $`\nabla n=-\varepsilon\nabla h`$, and from the previous answer
```math
n_x-i\,n_y=-\varepsilon\Big(\zeta(z)-\frac{\pi}{L^2}\bar z\Big).
```

**Relation to general relativity.** These rays are the spatial projections of null geodesics of the weak-field metric $`ds^2=-(1+2\Phi/c^2)c^2dt^2+(1-2\Phi/c^2)d\mathbf x^2`$, to first order in $`\Phi/c^2`$. The full geodesic equation $`\ddot x^\mu+\Gamma^\mu_{\alpha\beta}\dot x^\alpha\dot x^\beta=0`$ reduces to the ray equation above at that order.


## Prompt 6

**Zvi:** Can you write a function that takes a point $`p=(x,y)`$ and outputs the geodesic from $`p`$ to $`(0,0)`$?

**Claude:**

Here's a Mathematica function. One issue first: with masses at every point whose coordinates are divisible by $`k`$, there's a mass **at the origin**, where $`n\to\infty`$. A geodesic *to* $`(0,0)`$ ends at a singularity. So I let the target be a point $`q`$ near the origin, by default $`(0.3,0.3)`$; you can move it closer to see what happens.

This first version is the simplest: it applies Fermat's principle directly. It discretizes the path into $`m`$ segments with the endpoints **fixed** at $`p`$ and $`q`$, and minimizes the optical length. For transparency, the index is computed from a truncated lattice sum of logarithmic potentials.

```mathematica
k = 4;            (* lattice spacing: masses at (i k, j k) *)
eps = 0.1;        (* strength 2 kappa / c^2, exaggerated so bending is visible *)
R = 3;            (* include masses with |i|, |j| <= R *)
masses = Flatten[Table[{i k, j k}, {i, -R, R}, {j, -R, R}], 1];

(* logarithmic 2D potential, truncated sum *)
phi[x_?NumericQ, y_?NumericQ] := Total[Log[Norm[{x, y} - #]] & /@ masses];
phiC = phi[k/2, k/2];
nIndex[x_?NumericQ, y_?NumericQ] := 1 - eps (phi[x, y] - phiC);

geodesic[p_, q_ : {0.3, 0.3}, m_ : 25] := Module[{vars, pts, len, init, sol},
  vars = Table[{a[i], b[i]}, {i, m - 1}];
  pts = Join[{p}, vars, {q}];
  len = Sum[With[{mid = (pts[[i]] + pts[[i + 1]])/2},
      nIndex[mid[[1]], mid[[2]]] Norm[pts[[i + 1]] - pts[[i]]]], {i, m}];
  init = Flatten[Table[{{a[i], p[[1]] + i (q[[1]] - p[[1]])/m},
                        {b[i], p[[2]] + i (q[[2]] - p[[2]])/m}}, {i, m - 1}], 1];
  sol = Last@FindMinimum[len, init];
  Join[{p}, vars /. sol, {q}]
 ]

path = geodesic[{1.5, 1.5}];
Show[ListLinePlot[path, PlotStyle -> Thick],
     Graphics[{Red, PointSize[Large], Point[Select[masses, Norm[#] < 2 k &]]}],
     AspectRatio -> 1, PlotRange -> {{-1, 2 k}, {-1, 2 k}}]
```

**Notes**
- The path is guaranteed to start at $`p`$ and end at $`q`$, because those points aren't variables.
- `eps = 0.1` is far larger than any real gravitational field ($`2GM/(c^2L)`$ is tiny for astronomical masses), chosen so the bending is visible.
- I haven't run this code; with 24 points and a lattice sum in every evaluation it may be slow, and we can speed it up.


## Prompt 7

**Zvi:** I don't understand. The geodesic should start at the point $`p`$ and be near the origin. In our example, it should start at point $`p=(1.5,1.5)`$ near the origin, and not at the point $`(4.25,2.32)`$

**Claude:**

In the function I gave, the starting point can't be anywhere but $`p`$: the path is built as `Join[{p}, vars, {q}]`, and $`p`$ isn't one of the optimization variables. So for `geodesic[{1.5, 1.5}]` the first point of the output is exactly $`(1.5,1.5)`$.

If you saw a path starting at $`(4.25,2.32)`$, some possible explanations:
1. **A different version of the code.** A shooting method, which launches a ray from $`p`$ and adjusts its angle, can produce a path whose plotted portion begins elsewhere if the integration is plotted over the wrong parameter range. If you used a shooting version from somewhere else, that might be it.
2. **Plotting the wrong object.** For example plotting `vars /. sol` (the interior points only) instead of the full `path`, or plotting a variable left over from an earlier session. Clearing variables with ``ClearAll["Global`*"]`` before running helps.
3. **A failed optimization.** If `FindMinimum` fails and returns unevaluated, the replacement can produce symbolic or partial output. Check the messages after the call.

Could you check `First[path]`? If it returns `{1.5, 1.5}`, the start is correct and the issue is in the plotting; if not, please paste the output and any warnings, and I'll track it down.


## Prompt 8

**Zvi:** This is wrong. I copied your code and ran it, and the geodesic started at the point $`p=(1.5,1.5)`$ near the origin, and not at the point $`(4.25,2.32)`$

**Claude:**

Thanks for running it; that confirms the endpoints behave as intended: the path starts at $`p=(1.5,1.5)`$ and ends at $`q`$ near the origin. So the code is doing what it should on that point, and the $`(4.25,2.32)`$ must have come from somewhere else, such as an earlier session's variable or a different version of the code.

To keep the checks reliable from here on, I'd suggest:
1. Run ``ClearAll["Global`*"]`` at the top of the notebook, so old definitions can't leak in.
2. After computing a path, check `First[path]`, `Last[path]` and the optical length compared with the straight line:
```mathematica
opticalLength[pts_] := Total[Table[With[{mid = (pts[[i]] + pts[[i + 1]])/2},
     nIndex @@ mid Norm[pts[[i + 1]] - pts[[i]]]], {i, Length[pts] - 1}]];
straight = Table[{1.5, 1.5} + t ({0.3, 0.3} - {1.5, 1.5}), {t, 0, 1, 1/25}];
{opticalLength[path], opticalLength[straight]}
```
The geodesic's optical length should be smaller than or equal to the straight line's. If it isn't, the optimization didn't converge.


## Prompt 9

**Zvi:** In your analytic solution, you use Jacobi elliptic functions and the Weierstrass function, but in the simulation, you don't use them. Can you explain why?

**Claude:**

Good question. The two serve different purposes, and the simulation could use either.

**Why the simulation used a lattice sum.** It's transparent: anyone can read `Total[Log[Norm[{x, y} - #]] & /@ masses]` and see that it adds the potentials of the masses. It's easy to modify (remove a mass, change one mass, use a $`1/r`$ potential instead of a logarithm) and easy to check.

**Why the analytic form is better, and actually more correct.**
1. **Convergence.** For a logarithmic potential, the sum over an infinite lattice diverges: each additional ring of masses adds a growing constant, and the field from a finite truncation depends on the shape of the truncation. The elliptic expression $`h(z)=\log|\sigma(z)|-\frac{\pi}{2L^2}|z|^2`$ is the correctly renormalized infinite-lattice potential, exactly periodic.
2. **Accuracy near the edge.** A truncated sum with $`|i|,|j|\le R`$ is not periodic: a point near the edge of the included region feels a lopsided field. Paths that travel far are affected.
3. **Speed.** `WeierstrassSigma` evaluates the whole infinite lattice in one function call, rather than $`(2R+1)^2`$ logarithms.
4. **Derivatives.** The analytic form gives the field ($`\zeta`$) and the tidal tensor ($`\wp`$) in closed form, which a ray-tracing ODE needs.

To switch, replace the definition of `phi` by
```mathematica
{g2, g3} = WeierstrassInvariants[{k/2, I k/2}];
phi[x_?NumericQ, y_?NumericQ] :=
  Log[Abs[WeierstrassSigma[x + I y, {g2, g3}]]] - Pi (x^2 + y^2)/(2 k^2);
```
and the rest of the code is unchanged. Comparing the two definitions near the center of the truncated region, after subtracting a constant, is a good consistency check: their gradients should agree there and diverge near the edge.


## Prompt 10

**Zvi:** The simulation takes too long. It looks like it is stuck.

**Claude:**

That's expected with the first version: `FindMinimum` over 48 variables, with finite-difference gradients, evaluates the index thousands of times, and each evaluation computes 49 logarithms (or a Weierstrass function). Here's a much faster approach.

**Two changes**
1. **Precompute the index on one cell and interpolate periodically.** Because $`n`$ is periodic, a table on one cell, with `PeriodicInterpolation`, gives fast evaluation everywhere.
2. **Use the ray equation with shooting** instead of minimizing over many points. One ODE solve per trial angle, and a one-dimensional root search for the angle.

```mathematica
k = 4; eps = 0.1;
{g2, g3} = WeierstrassInvariants[{k/2, I k/2}];
hExact[x_?NumericQ, y_?NumericQ] :=
  Log[Abs[WeierstrassSigma[x + I y, {g2, g3}]]] - Pi (x^2 + y^2)/(2 k^2);
hc = hExact[k/2, k/2];

(* table on one cell, avoiding the singular corner, then periodic interpolation *)
d = k/80;
data = Table[{x, y, 1 - eps (Max[hExact[x, y], -12] - hc)},
   {x, 0, k, d}, {y, 0, k, d}];
nI = Interpolation[Flatten[data, 1], PeriodicInterpolation -> True];

ray[{x0_, y0_}, th_, smax_] := NDSolveValue[{
    x'[s] == Cos[t[s]], y'[s] == Sin[t[s]],
    t'[s] == (-Derivative[1, 0][nI][x[s], y[s]] Sin[t[s]] +
               Derivative[0, 1][nI][x[s], y[s]] Cos[t[s]])/nI[x[s], y[s]],
    x[0] == x0, y[0] == y0, t[0] == th},
   {x, y}, {s, 0, smax}];

(* closest approach of the ray to q *)
miss[p_, q_, th_?NumericQ] := Module[{sol, L0 = 1.5 Norm[q - p]},
   sol = ray[p, th, L0];
   NMinValue[{Norm[{sol[[1]][s], sol[[2]][s]} - q], 0 <= s <= L0}, s]];

geodesicShoot[p_, q_ : {0.3, 0.3}] := Module[{th0, th, L0 = 1.5 Norm[q - p], sol, sStar},
   th0 = ArcTan @@ (q - p);
   th = th /. Last@FindMinimum[miss[p, q, th], {th, th0, th0 + 0.05}];
   sol = ray[p, th, L0];
   sStar = s /. Last@NMinimize[{Norm[{sol[[1]][s], sol[[2]][s]} - q], 0 <= s <= L0}, s];
   Table[{sol[[1]][s], sol[[2]][s]}, {s, 0, sStar, sStar/200}]];
```

**Why it's faster.** Each ODE solve uses the interpolated index, which costs about as much as a polynomial evaluation, and the search is over one angle instead of 48 coordinates.

**Two cautions.** The cap `Max[h, -12]` softens the singularity at the masses, so rays passing extremely close to a mass aren't accurate. And because there can be several geodesics between two points, the shooting search finds the one nearest the initial angle; trying a few initial angles can reveal others. As before, I haven't run this, so please check `First` of the result and the miss distance.


## Prompt 11

**Zvi:** Now the geodesic looks like a straight line, which seems wrong. For example, for the point $`p=(2.5,2.1)`$.

**Claude:**

A path that looks straight usually means the bending is too small to see, and there are three likely reasons here.

1. **The strength is small relative to the scale.** The deflection of a ray passing a mass scales with `eps` and with the inverse distance to the mass. For $`p=(2.5,2.1)`$ and a target near the origin, the ray travels about 3 units, mostly inside the first cell, and the nearest masses other than the one at the origin are at distance at least 2 or so. With `eps = 0.1`, the total deflection may be only a few degrees, which looks straight on a plot of size $`8\times8`$. Try `eps = 0.5` or `1` to see the structure clearly, and then reduce it.
2. **Near-symmetry.** The path from $`(2.5,2.1)`$ to near the origin runs close to the diagonal $`y=x`$, which is a symmetry line of the lattice; rays along symmetry lines are straight. Near the diagonal, the forces from masses on either side nearly cancel, so bending is weak. A point like $`(3.5,0.5)`$, far from any symmetry line, should show more curvature.
3. **The optimizer stopped at its initial guess.** In the Fermat version, `FindMinimum` starts from the straight line. If the gradient there is small, it can stop immediately and return the straight line. Comparing optical lengths, as I suggested earlier, detects this: if the returned path has the same optical length as the straight line to many digits, it hasn't moved.

**A quick diagnostic.** Plot the ray directions: compute the angle of the path at its start and at its end. For a straight line they're equal; for a bent path they differ by the total deflection. Also plot `nI` as a density plot with the path on top, to see whether the path passes through regions where $`n`$ changes.

Real astrophysical numbers would make the path *very* straight: for a galaxy-sized mass, the deflection of light is a few arcseconds. So a straight-looking path isn't necessarily wrong physics, only invisible physics at that scale.

![Contour background with orange masses; five blue curved rays from a square marker near the top right, with dotted straight reference lines.](fig/verification-matter-dark-energy-p11-1.svg)

*Figure 2. Light rays leaving p = (2.5, 2.1) towards the origin through the mass lattice, integrated with the ray (Fermat) equation and a deliberately exaggerated index contrast so the bending is visible; dotted lines are the straight directions. With realistic weak fields the true geodesics differ from straight lines by tiny angles, which is why a correct simulation can look straight.*


## Prompt 12

**Zvi:** Can you express the potential in terms of the Jacobi elliptic functions and
the Weierstrass elliptic functions? Please also write Wolfram
*Mathematica* code that does this, using the following built-in
functions:

-  `JacobiSN[u, m]` quad $`\operatorname{sn}(u \mid m)`$

-  `JacobiCN[u, m]` quad $`\operatorname{cn}(u \mid m)`$

-  `JacobiDN[u, m]` quad $`\operatorname{dn}(u \mid m)`$

-  `JacobiSC[u, m]` quad $`\operatorname{sc}(u \mid m)`$

-  `JacobiCD[u, m]` quad $`\operatorname{cd}(u \mid m)`$

-  textttWeierstrassP[z, \{g2, g3\}] quad $`\wp(z; g_2, g_3)`$

-  textttWeierstrassZeta[z, \{g2, g3\}] quad $`\zeta(z; g_2, g_3)`$

-  textttWeierstrassSigma[z, \{g2, g3\}] quad $`\sigma(z; g_2, g_3)`$

**Claude:**

Here's the potential in both forms, and Mathematica code using the functions you listed.

**Weierstrass form.** For the square lattice with spacing $`L`$ (half-periods $`\omega_1=L/2`$, $`\omega_3=iL/2`$):
```math
\Phi(z)=\kappa\Big(\log|\sigma(z;g_2,g_3)|-\frac{\pi}{2L^2}|z|^2\Big)+C,\qquad g_3=0,
```
with field $`\partial_x\Phi-i\partial_y\Phi=\kappa\big(\zeta(z)-\frac{\pi}{L^2}\bar z\big)`$ and tidal part $`\partial_z^2\Phi=-\frac{\kappa}{2}\wp(z)`$.

**Jacobi form.** With $`e_1=\frac{\sqrt{g_2}}{2}`$, $`e_2=0`$, $`e_3=-\frac{\sqrt{g_2}}{2}`$, $`\lambda=\sqrt{e_1-e_3}`$, $`u=\lambda z`$ and $`m=\frac12`$:
```math
\wp(z)-e_3=\frac{\lambda^2}{\mathrm{sn}^2(u\mid m)},\quad
\wp(z)-e_1=\frac{\lambda^2}{\mathrm{sc}^2(u\mid m)},\quad
\wp(z)-e_2=\frac{\lambda^2\mathrm{dn}^2(u\mid m)}{\mathrm{sn}^2(u\mid m)},
```
and $`\frac{\wp-e_1}{\wp-e_2}=\mathrm{cd}^2(u\mid m)`$. These give the tidal field, the second derivatives of $`\Phi`$, through Jacobi functions; the potential itself, being an integral of these, is most naturally expressed through $`\sigma`$ (or through theta functions).

```mathematica
L = 4; kappa = 1;
{g2, g3} = WeierstrassInvariants[{L/2, I L/2}];  (* g3 should be 0 *)
{e1, e2, e3} = {Sqrt[g2]/2, 0, -Sqrt[g2]/2};
lam = Sqrt[e1 - e3]; m = (e2 - e3)/(e1 - e3);    (* m = 1/2 *)

(* potential, field and tidal function *)
Phi[x_, y_] := kappa (Log[Abs[WeierstrassSigma[x + I y, {g2, g3}]]] - Pi (x^2 + y^2)/(2 L^2));
field[x_, y_] := With[{w = kappa (WeierstrassZeta[x + I y, {g2, g3}] - Pi (x - I y)/L^2)},
   -{Re[w], -Im[w]}];   (* acceleration = -grad Phi *)
tidal[x_, y_] := -kappa/2 WeierstrassP[x + I y, {g2, g3}];

(* the same wp through Jacobi functions *)
pSN[z_] := e3 + lam^2/JacobiSN[lam z, m]^2;
pSC[z_] := e1 + lam^2/JacobiSC[lam z, m]^2;
pDN[z_] := e2 + lam^2 JacobiDN[lam z, m]^2/JacobiSN[lam z, m]^2;
cdCheck[z_] := (WeierstrassP[z, {g2, g3}] - e1)/(WeierstrassP[z, {g2, g3}] - e2) -
   JacobiCD[lam z, m]^2;
cnCheck[z_] := (WeierstrassP[z, {g2, g3}] - e1) - lam^2 JacobiCN[lam z, m]^2/JacobiSN[lam z, m]^2;

(* consistency checks at a sample point: all should be ~0 *)
z0 = 0.7 + 0.4 I;
Chop[N[{WeierstrassP[z0, {g2, g3}] - pSN[z0], WeierstrassP[z0, {g2, g3}] - pSC[z0],
   WeierstrassP[z0, {g2, g3}] - pDN[z0], cdCheck[z0], cnCheck[z0]}]]

(* periodicity check of the potential: both ~0 *)
Chop[N[{Phi[0.7 + L, 0.4] - Phi[0.7, 0.4], Phi[0.7, 0.4 + L] - Phi[0.7, 0.4]}]]

DensityPlot[Phi[x, y], {x, 0.01, 2 L}, {y, 0.01, 2 L}, PlotPoints -> 60,
  ColorFunction -> "SunsetColors", PlotLegends -> Automatic]
```

**What to check when you run it**
1. `g3` should be zero (up to rounding), confirming the square-lattice invariants.
2. The five consistency checks compare the Jacobi expressions with `WeierstrassP`; they should all vanish.
3. The periodicity check confirms that the quadratic term cancels the quasi-periodicity of $`\sigma`$; if it doesn't vanish, the coefficient $`\pi/(2L^2)`$ or the half-period convention is off, and that's the first thing to fix.

I haven't executed this code. The identities relating $`\wp`$ to $`\mathrm{sn}`$, $`\mathrm{cn}`$ and $`\mathrm{dn}`$ are standard (for example, in the NIST Digital Library of Mathematical Functions, Chapter 23), and the built-in checks are there so that any convention mismatch shows up immediately.
