# Ants' Walks

*Approximation — Ants' Walks*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain what linear programming is?

**ChatGPT:**

Suppose an ant can take a direct trail costing seven seconds or a two-part trail costing two seconds and then three. Let $u$ and $v$ be the fractions of a unit of traffic sent along the two routes. We want to minimize $7u+5v$ subject to $u+v=1$ and $u,v\ge0$. Substituting $v=1-u$ leaves $5+2u$, so the optimum sends everything along the second route.

That is a linear program. We choose real variables, give them linear equality or inequality constraints, and maximize or minimize a linear objective. The useful step for a large trail network is to assign a variable to each available segment. We can then describe the problem without listing all possible routes, whose number can grow exponentially with the number of junctions.

## Prompt 2

**Zvi:** Can you explain what Fermat's principle of least time is?

**ChatGPT:**

Imagine you are crossing sand to reach someone in shallow water. You run faster than you wade. Entering the water at the point where the straight line crosses the shore minimizes distance, but you might arrive sooner by running farther along the shore. If the crossing point is $P$, the time is $|A-P|/v_1+|P-B|/v_2$. Sliding $P$ along the shore and setting the derivative to zero gives $\sin\theta_1/v_1=\sin\theta_2/v_2$, with angles measured from the shore's normal.

Fermat's principle applies the same reasoning to rays of light. For local speed $v$, the travel time is the integral of $1/v$ along the path with respect to length. A physical ray makes this time stationary under small admissible variations with fixed endpoints. Multiple stationary paths are possible. For your ants we will specifically seek the smallest travel time.

## Prompt 3

**Zvi:** Can you write Fermat's principle as a differential equation?

**ChatGPT:**

Let $w=1/v$ be the time needed per unit distance. For a smooth positive $w$ and regular path $r(u)$, the travel time is
$$
T[r]=\int w(r(u))\,\|r'(u)\|\,du.
$$
Differentiate the integrand with respect to velocity to obtain $w r'/\|r'\|$, and with respect to position to obtain $\|r'\|\nabla w$. The Euler–Lagrange equation equates the derivative of the first expression to the second. Using arc length $\ell$ and unit tangent $\tau=dr/d\ell$ gives
$$
\frac{d}{d\ell}(w\tau)=\nabla w,\qquad
\frac{d\tau}{d\ell}=\frac{\nabla w-(\nabla w\cdot\tau)\tau}{w}.
$$
Only the component of the gradient perpendicular to the ray changes its direction. For constant speed in an unobstructed plane the tangent stays constant. On a curved surface, admissible variations are constrained to that surface, which changes the straight-line conclusion.

## Prompt 4

**Zvi:** Can you explain how one can use linear programming to solve linear differential equations?

**ChatGPT:**

Take $-u''(x)=2$ on $[0,1]$ with $u(0)=u(1)=0$. On a grid of spacing $h=1/N$, replace $u(jh)$ by an unknown $U_j$. The interior equations become
$$
-U_{j-1}+2U_j-U_{j+1}=2h^2.
$$
Together with $U_0=U_N=0$ these are linear constraints. They already determine a unique solution, so a linear program with constant objective suffices. For $N=2$ the only interior equation gives $U_1=1/4$, matching $u(x)=x(1-x)$. Centered differences happen to be exact for this quadratic.

Optimization becomes useful if we also have noisy measurements or bounds. With a discrete system $AU=b$, minimize $t\ge0$ subject to $-t\le(AU-b)_j\le t$ for every row, imposing boundary conditions and any physical bounds separately. This gives the smallest possible largest residual. Assessing the solution error additionally requires checking the discretization and the stability of the equations.

## Prompt 5

**Zvi:** Can you explain how to approximate a solution of Fermat's principle using linear programming?

**ChatGPT:**

Sample the domain with a mesh. Connect nearby vertices by directed segments in both directions. Give each segment $e$ the cost $c_e=\int_e w\,d\ell$, evaluated by numerical quadrature if necessary. Let $q_e\ge0$ be the flow along that segment. Minimize $\sum_e c_eq_e$ subject to outgoing flow minus incoming flow being one at the anthill, minus one at the food, and zero elsewhere.

Why does a fractional solution tell us where a single ant should walk? Decompose a feasible flow into paths and cycles. Nonnegative costs let us discard cycles. The remaining cost is a weighted average of path costs with weights summing to one, so one path does at least as well as that average. Conversely any path is a feasible unit flow. The two optimum costs coincide. Dijkstra's algorithm solves this particular linear program efficiently.

The mesh determines what the ant can do. If only horizontal and vertical moves are allowed, the corner-to-corner distance stays two no matter how fine the grid becomes. In a flat unit square the correct distance is $\sqrt2$. We need increasingly many directions as well as increasingly short segments.

## Prompt 6

**Zvi:** Assume that the ants' paths are described by Fermat's principle.
Richard Feynman described the evolution of ant navigation: At first, their paths were general and bore no obvious patterns; later, they grew shorter as a way of saving time. In the future, claimed Feynman, more ants will take shorter routes until they eventually evolve to walk in straight lines or geodesics. We assume that the terrain is described by the following function:

$$

    f:[0,1]^2 \rightarrow \mathbb{R}

$$
 
 Let us assume that an anthill is located at $\left(0,0,f(0,0)\right)$, and that the ants’ food source is located at
$\left(1,1,f(1,1)\right)$. Can you write an approximation algorithm that calculates the ants’ path over time? You may assume that the ants always walk at the same speed, whether they are moving uphill, downhill, or on a horizontal plane.

**ChatGPT:**

Assume the terrain is continuously differentiable and the ant walks at constant surface speed $v>0$. Let $p=(x,y)$ and let $d$ be a horizontal displacement. The projected edge lifts to $(p+ud,f(p+ud))$ for $0\le u\le1$. Its travel time is
$$
c(p,d)=\frac1v\int_0^1\sqrt{\|d\|^2+(\nabla f(p+ud)\cdot d)^2}\,du.
$$
This charges for going up and coming down, even if both endpoints have identical height. With only height samples, subdivide each edge, lift every subdivision point, and sum the three-dimensional segment lengths divided by $v$. Refine the subdivisions wherever a ridge might be missed.

Use the unit-flow construction on grids with $N=8,16,32,\ldots$ intervals per axis. Allow integer offsets of Euclidean length at most $\lceil\sqrt N\rceil$ grid units. The maximum physical step tends to zero while available directions become dense. Keep the previous route as a candidate on the next grid, comparing both with the same accurate length calculation. This gives a sequence of improving or equal best-known routes. On the plane $f(x,y)=ax+by+c$ the exact answer is the lifted diagonal, taking $\sqrt{2+(a+b)^2}/v$ seconds. It provides a check on the implementation.

There are two time scales in your question. For an individual ant, accumulate the edge times until reaching the edge containing the desired time, then advance along that edge by surface arc length at speed $v$. For a colony learning over repeated trips, Fermat's principle specifies the goal but supplies no learning dynamics. One explicit model starts with an explored trail and lets scouts add feasible shortcuts after each trip. Recompute the shortest route on the union of all discovered edges. Its time cannot increase because all earlier routes remain available. The number of trips required depends on the scouting rule. A colony that never explores a particular valley can miss the best path indefinitely.

## Prompt 7

**Zvi:** Imagine that the ant colony is in a hot desert country with a few trees. In this case, ants, like all animals, try to escape the sun in the middle of the day. Therefore, their route is determined by the shadow of the tree. Assume that we are given a shadow function $s$ that measures the amount of radiation at the point $(x,y)$:

$$

    s:[0,1]^2 \rightarrow [0,1]

$$

where $s$ is continuous, $s(x,y)=0$ means that there is no sun radiation at the point $(x,y)$, and $s(x,y)=1$ means that there is no shadow at $(x,y)$. Write a program that computes the optimal path from
$(0,0)$ to $(1,1)$. Note that in this riddle, we assume that the unit square is flat.

**ChatGPT:**

I interpret “optimal” as minimizing **total radiation received during the walk**. With constant speed set to one the dose is $\int_\gamma s(x,y)\,d\ell$. A short stretch of full sun can be preferable to a long stretch of partial shade. If time also carries a cost, replace $s$ by $s+\lambda$ for $\lambda>0$. The default below takes $\lambda=0$, so extra distance in perfect shade is free.

The Python program takes any callable radiation function on the unit square. It uses a grid with $n$ intervals per side, evaluates several subsegment midpoints on longer moves, and computes a least-cost graph path. It returns the ordered coordinates and estimated cost. For an arbitrary continuous function, finite samples can miss a narrow band of shade. Increase the resolution and recheck the chosen route before interpreting it as a continuous optimum.

```python
from heapq import heappop, heappush
from math import ceil, exp, hypot, inf, sqrt

def route(s, n=40, time_cost=0.0):
    if not isinstance(n, int) or n < 1 or time_cost < 0:
        raise ValueError("Use a positive grid size and nonnegative time cost")
    radius = max(2, ceil(sqrt(n)))
    moves = [(i, j, hypot(i, j) / n)
             for i in range(-radius, radius + 1)
             for j in range(-radius, radius + 1)
             if 0 < i*i + j*j <= radius*radius]
    start, goal = (0, 0), (n, n)
    dist, parent, queue = {start: 0.0}, {}, [(0.0, start)]
    while queue:
        cost, u = heappop(queue)
        if cost != dist[u]:
            continue
        if u == goal:
            break
        x, y = u
        for i, j, length in moves:
            v = (x + i, y + j)
            if not (0 <= v[0] <= n and 0 <= v[1] <= n):
                continue
            count = max(abs(i), abs(j))
            total = 0.0
            for k in range(count):
                t = (k + 0.5) / count
                sun = s((x + t*i) / n, (y + t*j) / n)
                if not 0 <= sun <= 1:
                    raise ValueError("Radiation must lie in [0, 1]")
                total += sun
            trial = cost + length * (total / count + time_cost)
            if trial < dist.get(v, inf):
                dist[v] = trial
                parent[v] = u
                heappush(queue, (trial, v))
    path = [goal]
    while path[-1] != start:
        path.append(parent[path[-1]])
    return [(x/n, y/n) for x, y in reversed(path)], dist[goal]

def sunlight(x, y):
    return 1 - exp(-((x - 0.32)**2 + (y - 0.68)**2) / 0.04)

path, cost = route(sunlight)
```

For this example I placed a smooth patch of shade at $(0.32,0.68)$. At $n=40$ the program returns a cost of about $1.14941$. Independently integrating sunlight along its returned segments gives the following comparison at unit speed.

| Route | Length | Integrated radiation |
|---|---:|---:|
| Straight diagonal | 1.41421 | 1.34406 |
| Computed route | 1.50365 | 1.14948 |

The computed route is about 6.3% longer and receives about 14.5% less radiation. The difference between the program's estimate and the independent integral measures quadrature error on that route. It does not measure how far the route is from the best possible continuous path.

![A route through the darker shaded patch bends above the direct diagonal from the anthill at bottom left to food at top right.](figures/ant-shade.svg)

*The dashed diagonal minimizes travel time on flat ground. The solid path minimizes sampled dose on this grid. The color scale measures radiation, with zero at full shade.*

[Dialogue index](README.md)
