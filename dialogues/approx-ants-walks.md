# Ants' Walks

*Approximation — Ants' Walks*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what linear programming is?

**Claude:**

**Linear programming (LP)** is optimizing a linear function subject to linear inequality constraints.

**Standard form.**
```math
\max\ c^Tx\quad\text{subject to}\quad Ax\le b,\ x\ge0,
```
with $`x\in\mathbb{R}^n`$ the decision variables, $`c`$ the objective coefficients, and $`Ax\le b`$ the constraints.

**Geometry.** The feasible set is a convex polyhedron. A linear objective attains its optimum (if it exists) at a vertex, which is why algorithms can move along the polyhedron's edges.

**Example.** A bakery makes bread ($`x_1`$) and cakes ($`x_2`$) with profits 3 and 5, using flour ($`x_1+2x_2\le14`$) and oven time ($`3x_1+x_2\le18`$): maximize $`3x_1+5x_2`$. The optimum is at the vertex where both constraints are tight, $`x=(4.4,\,4.8)`$, profit $`37.2`$.

**Algorithms**
- **Simplex method** (Dantzig, 1947): walks from vertex to vertex, improving the objective. Exponential in the worst case (Klee–Minty), but very fast in practice.
- **Ellipsoid method** (Khachiyan, 1979): the first polynomial-time algorithm, mostly of theoretical importance.
- **Interior-point methods** (Karmarkar, 1984): polynomial time and practical for large problems.

**Duality.** Every LP has a dual LP, and their optimal values coincide. In the example, the dual variables are the "shadow prices" of flour and oven time: how much profit an extra unit of each would bring.

**Uses.** Scheduling, transportation, network flows, shortest paths, game theory (zero-sum games are LPs), and approximation of functions in the max-norm.


## Prompt 2

**Zvi:** Can you explain what Fermat's principle of least time is?

**Claude:**

**Fermat's principle** (1662): light travels between two points along the path that takes the least time; more precisely, a path for which the travel time is **stationary** under small variations.

**Travel time.** In a medium with refractive index $`n(\mathbf r)`$, the speed of light is $`c/n`$, so the time along a path $`\gamma`$ is
```math
T=\frac1c\int_\gamma n(\mathbf r)\,ds,
```
and $`\int n\,ds`$ is the **optical path length**.

**Consequences**
- In a homogeneous medium: straight lines.
- **Reflection:** angle of incidence equals angle of reflection (Heron of Alexandria already derived this from shortest length).
- **Refraction (Snell's law):** light going from medium 1 to medium 2 crosses the interface at the point minimizing $`n_1d_1+n_2d_2`$, which gives\
$`\displaystyle n_1\sin\theta_1=n_2\sin\theta_2 .`$
- **Mirages:** in hot air near the ground, $`n`$ increases with height, so light curves upward, and you see the sky reflected on the road.

**Why "stationary," not "least."** For reflection in a concave mirror, the actual path can be a maximum of the time among nearby paths. Fermat's principle is the optical ancestor of the **principle of least action** in mechanics, and in quantum mechanics it emerges from Feynman's sum over paths: near the stationary path the phases add constructively.

![Two coloured half-planes; a dotted straight line and an orange broken path from nest to food, bending at the boundary.](fig/approx-ants-walks-p02-1.svg)

*Figure 1. The least-time route between two points on ground of different speeds crosses the boundary where sin θ₁/sin θ₂ = v₁/v₂ (Snell's law), so it spends less of its length on the slow ground. The dialogue relates this to experiments in which fire ants followed such refracted paths.*


## Prompt 3

**Zvi:** Can you write Fermat's principle as a differential equation?

**Claude:**

Yes. Fermat's principle is a variational problem, and its Euler–Lagrange equation is the differential equation of light rays.

**In two dimensions,** for a ray written as a graph $`y(x)`$, the optical length is
```math
\int n(x,y)\sqrt{1+y'^2}\,dx .
```
With Lagrangian $`\mathcal L=n(x,y)\sqrt{1+y'^2}`$, the Euler–Lagrange equation $`\frac{d}{dx}\frac{\partial\mathcal L}{\partial y'}=\frac{\partial\mathcal L}{\partial y}`$ is
```math
\frac{d}{dx}\left(\frac{n\,y'}{\sqrt{1+y'^2}}\right)=\frac{\partial n}{\partial y}\sqrt{1+y'^2} .
```
If $`n`$ depends only on $`y`$ (layered medium), this integrates once: $`\dfrac{n(y)}{\sqrt{1+y'^2}}=\text{const}`$, which is Snell's law in continuous form ($`n\cos\alpha`$ is constant, with $`\alpha`$ the angle to the $`x`$-axis).

**In vector form,** with arc length $`s`$, the **ray equation**:
```math
\frac{d}{ds}\Big(n\,\frac{d\mathbf r}{ds}\Big)=\nabla n .
```

**Equivalent PDE: the eikonal equation.** The travel time $`T(\mathbf r)`$ from a source satisfies
```math
|\nabla T|=\frac{n(\mathbf r)}{c},
```
and rays are the curves orthogonal to the level sets of $`T`$ (the wavefronts). This form is the one used in numerical methods (fast marching, and the LP formulation below).


## Prompt 4

**Zvi:** Can you explain how one can use linear programming to solve linear differential equations?

**Claude:**

The idea is to **discretize** and turn "the equation holds approximately" into linear inequalities, minimizing the worst (or total) error.

**Setup.** Take a linear ODE, for example
```math
Ly:=y''+p(x)y'+q(x)y=r(x),\qquad y(0)=\alpha,\ y(1)=\beta .
```
Approximate $`y(x)\approx\sum_{j=0}^Nc_j\phi_j(x)`$ in some basis (polynomials, splines). Then $`Ly`$ is linear in the coefficients $`c_j`$.

**LP formulation (Chebyshev / min–max collocation).** Choose collocation points $`x_1,\dots,x_M`$ and minimize the maximum residual:
```math
\min_{c,\,t}\ t\quad\text{subject to}\quad -t\le\sum_jc_j(L\phi_j)(x_i)-r(x_i)\le t,\quad i=1,\dots,M,
```
plus the boundary conditions as linear equalities. That's an LP in the variables $`(c,t)`$. Minimizing $`\sum_i|{\mathrm{residual}}_i|`$ instead also gives an LP ($`L_1`$ fit).

**Why LP rather than least squares?**
- The max-norm error is often what you want to guarantee.
- **Inequality constraints** can be added naturally: positivity of the solution, monotonicity, bounds from physics.
- **Bounds on the true solution:** for equations with a maximum principle, sub- and supersolutions satisfy linear inequalities, so LPs can compute rigorous upper and lower bounds.

**Example.** For $`y'=y`$, $`y(0)=1`$ with a degree-5 polynomial and minimax residual on $`[0,1]`$, the LP gives an approximation to $`e^x`$ whose residual equioscillates, in the spirit of Chebyshev approximation.

This approach was surveyed early on by Rabinowitz (1968); it's used for ODEs, PDEs and integral equations.


## Prompt 5

**Zvi:** Can you explain how to approximate a solution of Fermat's principle using linear programming?

**Claude:**

There are two complementary LP formulations, and they're dual to each other.

**Discretize the plane into a graph.** Put a grid on the domain and connect each node to its neighbors (8 directions, or 16 for better accuracy). Give the edge $`uv`$ the cost
```math
c_{uv}=\bar n_{uv}\,|uv|,
```
the length times the average refractive index along the edge. A light path becomes a path in the graph, and its optical length becomes the sum of edge costs.

**Primal LP: shortest path as min-cost flow.** Send one unit of flow from source $`A`$ to target $`B`$:
```math
\min\sum_{uv}c_{uv}x_{uv}\quad\text{s.t.}\quad\sum_vx_{uv}-\sum_vx_{vu}=\begin{cases}1&u=A\\-1&u=B\\0&\text{else}\end{cases},\quad x\ge0 .
```
The constraint matrix is totally unimodular, so the LP has an integral optimal solution: $`x_{uv}\in\{0,1\}`$ marks the edges of the optimal path.

**Dual LP: a discrete eikonal equation.** Assign a travel time $`T(u)`$ to each node:
```math
\max\ T(B)\quad\text{s.t.}\quad T(v)-T(u)\le c_{uv}\ \text{for all edges},\quad T(A)=0 .
```
The constraint $`T(v)-T(u)\le c_{uv}`$ is a discrete form of $`|\nabla T|\le n`$; at the optimum, $`T`$ is the travel time from $`A`$, and the ray is traced back along the tight constraints. This is exactly Fermat's principle in LP form: the dual variable is the arrival time of the wavefront.

**Accuracy.** On a grid, paths can only use the allowed directions, so the computed length overestimates the true optical length (metrication error): with 8 directions, a straight line at $`22.5^\circ`$ is approximated by a zigzag about 8% too long. Using 16 or 32 directions reduces the worst case to about 3% and 1.3%. In practice, Dijkstra's algorithm solves the same LP faster, and fast marching solves the continuous eikonal equation directly; the LP formulation is valuable because it makes the structure (and its dual meaning) explicit.


## Prompt 6

**Zvi:** Assume that the ants' paths are described by Fermat's principle.
Richard Feynman described the evolution of ant navigation: At first, their paths were general and bore no obvious patterns; later, they grew shorter as a way of saving time. In the future, claimed Feynman, more ants will take shorter routes until they eventually evolve to walk in straight lines or geodesics. We assume that the terrain is described by the following function:

```math
f:[0,1]^2 \rightarrow \mathbb{R}
```


Let us assume that an anthill is located at $`\left(0,0,f(0,0)\right)`$, and that the ants’ food source is located at
$`\left(1,1,f(1,1)\right)`$. Can you write an approximation algorithm that calculates the ants’ path over time? You may assume that the ants always walk at the same speed, whether they are moving uphill, downhill, or on a horizontal plane.

**Claude:**

Here's a two-part answer: the **target** (the trail the ants converge to) is a geodesic of the terrain, and the **evolution over time** can be modeled by each generation shortcutting the previous trail.

**1. The target: a geodesic.** At constant walking speed, least time is least length, measured on the surface $`z=f(x,y)`$. A planar path $`(x(t),y(t))`$ has surface length
```math
\int\sqrt{\dot x^2+\dot y^2+\big(f_x\dot x+f_y\dot y\big)^2}\,dt,
```
so ants minimize length in the metric $`ds^2=(1+f_x^2)dx^2+2f_xf_y\,dx\,dy+(1+f_y^2)dy^2`$. Fermat's principle with "refractive index" replaced by this metric. A grid graph with edge weights $`\sqrt{\Delta x^2+\Delta y^2+\Delta f^2}`$ and Dijkstra (the LP from before) gives the global optimum.

**2. The evolution: shortcutting trails.** Feynman's observation (in *Surely You're Joking*) was that each ant roughly follows the previous trail but cuts corners. Bruckstein (1993) made this precise: if each ant pursues the ant ahead of it, the trails converge to a straight line, and on a surface, to a geodesic. A simple discrete model: represent the trail as a polyline, and in each generation move every interior vertex a small step in the direction that shortens the 3D length, then re-space the vertices evenly (constant walking speed).

```python
import numpy as np

def trail_evolution(f, generations=300, m=60, step=0.25, seed=0):
    """Ant trails on terrain z = f(x, y) over [0,1]^2, from (0,0) to (1,1).
    Generation 0 is a random wiggly trail; each generation shortcuts the previous one."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, m)
    P = np.stack([t, t], 1)
    P[1:-1] += 0.15 * rng.standard_normal((m - 2, 2)).cumsum(0) / np.sqrt(m)
    P = np.clip(P, 0, 1)

    def length(P):
        Z = f(P[:, 0], P[:, 1])
        return np.sum(np.sqrt(np.sum(np.diff(P, axis=0)**2, 1) + np.diff(Z)**2))

    history, trails, eps = [length(P)], [P.copy()], 1e-5
    for g in range(generations):
        Z = f(P[:, 0], P[:, 1])
        G = np.zeros_like(P)
        seg, segz = np.diff(P, axis=0), np.diff(Z)
        L = np.sqrt(np.sum(seg**2, 1) + segz**2)
        for k in (0, 1):                                  # gradient of 3D length
            d = np.zeros(2); d[k] = eps
            dz = (f(P[:, 0] + d[0], P[:, 1] + d[1]) - Z) / eps
            a = (seg[:, k] + segz * dz[1:]) / L
            b = (seg[:, k] + segz * dz[:-1]) / L
            G[1:-1, k] = a[:-1] - b[1:]
        spacing = np.mean(np.linalg.norm(seg, axis=1))
        P[1:-1] -= step * spacing * G[1:-1]               # shortcut a little
        P = np.clip(P, 0, 1)
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        u = np.linspace(0, s[-1], m)                      # constant walking speed
        P = np.stack([np.interp(u, s, P[:, 0]), np.interp(u, s, P[:, 1])], 1)
        history.append(length(P)); trails.append(P.copy())
    return trails, history

hill = lambda x, y: 0.4 * np.exp(-((x - 0.5)**2 + (y - 0.5)**2) / 0.02)
trails, history = trail_evolution(hill)
print(history[0], history[50], history[-1])
```

**Result for a hill of height 0.4 in the middle.** The trail length dropped from 2.013 (random initial trail) to 1.568 after 50 generations and 1.495 after 300. The final trail goes **around** the hill (its midpoint is near $`(0.37,0.65)`$, at height 0.05), which beats walking straight over the top (length 1.857 along the diagonal). The flat straight line would be $`\sqrt2\approx1.414`$.

**Caveat.** Local shortcutting converges to a *locally* shortest trail, which may not be the global one (on a terrain with several valleys, the trail can get stuck on the wrong side of a hill), just as real ant trails depend on history. Running the Dijkstra computation alongside shows whether the evolved trail is globally optimal.


## Prompt 7

**Zvi:** Imagine that the ant colony is in a hot desert country with a few trees. In this case, ants, like all animals, try to escape the sun in the middle of the day. Therefore, their route is determined by the shadow of the tree. Assume that we are given a shadow function $`s`$ that measures the amount of radiation at the point $`(x,y)`$:

```math
s:[0,1]^2 \rightarrow [0,1]
```

where $`s`$ is continuous, $`s(x,y)=0`$ means that there is no sun radiation at the point $`(x,y)`$, and $`s(x,y)=1`$ means that there is no shadow at $`(x,y)`$. Write a program that computes the optimal path from
$`(0,0)`$ to $`(1,1)`$. Note that in this discussion, we assume that the unit square is flat.

**Claude:**

Now the cost isn't length but sun exposure. A natural model: the ants minimize
```math
J(\gamma)=\int_\gamma\big(\lambda+s(x,y)\big)\,ds,
```
where $`s`$ is the radiation and $`\lambda>0`$ is the cost of time (walking at constant speed, time is proportional to length).

**Why $`\lambda`$ is needed.** With $`\lambda=0`$, any path inside fully shaded regions ($`s=0`$) costs nothing, so arbitrarily long detours through shade would be "optimal," and the problem has no well-defined solution. With $`\lambda>0`$, the ants trade time against exposure: small $`\lambda`$ means "stay in the shade at almost any cost," large $`\lambda`$ means "go nearly straight."

This is Fermat's principle again, with refractive index $`n(x,y)=\lambda+s(x,y)`$: shade is "fast," sun is "slow."

**Program: Dijkstra on a grid with a 16-direction neighborhood**

```python
import heapq, math
import numpy as np

def best_path(s, n=101, lam=0.1, radius=2):
    """Minimize the integral of (lam + s(x,y)) ds from (0,0) to (1,1).
    s: vectorized function on [0,1]^2 with values in [0,1].
    radius=2 gives 16 directions (radius=1 gives 8)."""
    h = 1.0 / (n - 1)
    moves = [(di, dj) for di in range(-radius, radius + 1)
             for dj in range(-radius, radius + 1)
             if (di, dj) != (0, 0) and math.gcd(abs(di), abs(dj)) == 1]
    ts = np.linspace(0, 1, 5)
    dist = np.full((n, n), np.inf); dist[0, 0] = 0.0
    prev, pq = {}, [(0.0, 0, 0)]
    while pq:
        d, i, j = heapq.heappop(pq)
        if d > dist[i, j]:
            continue
        if (i, j) == (n - 1, n - 1):
            break
        for di, dj in moves:
            a, b = i + di, j + dj
            if 0 <= a < n and 0 <= b < n:
                w = lam + s((i + ts * di) * h, (j + ts * dj) * h)   # weight along edge
                c = h * math.hypot(di, dj) * (w[0] / 2 + w[1:-1].sum() + w[-1] / 2) / 4
                if d + c < dist[a, b]:
                    dist[a, b] = d + c
                    prev[(a, b)] = (i, j)
                    heapq.heappush(pq, (d + c, a, b))
    path = [(n - 1, n - 1)]
    while path[-1] != (0, 0):
        path.append(prev[path[-1]])
    return dist[n - 1, n - 1], [(i * h, j * h) for i, j in reversed(path)]

def shade(x, y):          # example: three trees with round shadows
    r = 1.0
    for cx, cy, rad in [(0.3, 0.6, 0.18), (0.7, 0.35, 0.2), (0.75, 0.8, 0.12)]:
        r = r * (1 - np.exp(-((x - cx)**2 + (y - cy)**2) / (2 * (rad / 2)**2)))
    return r

cost, path = best_path(shade, n=81, lam=0.1)
print(cost, path[::8])
```

**Result for the example** (three trees, $`\lambda=0.1`$, $`81\times81`$ grid): the optimal cost is $`1.260`$, against $`1.404`$ for the straight diagonal. The path leaves the diagonal to pass through the shadow of the tree at $`(0.3,0.6)`$, then through the shadow of the tree at $`(0.75,0.8)`$, before reaching $`(1,1)`$: it hops from shade to shade.

**Notes**
- The edge cost uses the trapezoid rule along each edge, so thin shadows aren't missed.
- Complexity: $`O(n^2\log n)`$ for an $`n\times n`$ grid. Refining the grid and increasing `radius` reduces the metrication error.
- For a smooth final path, run the trail-shortening step from the previous answer on the Dijkstra path, with weight $`\lambda+s`$ in place of the terrain metric.
- If the sun moves during the day, $`s`$ depends on time, and the problem becomes a time-dependent shortest path; the same Dijkstra works on a space–time grid.

![Square map with four green shade discs; an orange path from bottom-left to top-right bends through three of them; a dotted straight line for comparison.](fig/approx-ants-walks-p07-1.svg)

*Figure 2. A model of prompt 7: ants walk three times faster in the shade of trees (green discs) than in the hot sun. The least-time path, computed by Dijkstra's algorithm on a grid, detours from the straight line to pass from shade to shade.*
