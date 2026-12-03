# Probability Distributions

*Probability — Probability Distributions*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain what the Bernoulli distribution is?

**ChatGPT:**

Suppose I send a message across a network and ask just one question. Did it arrive before the deadline? Record 1 for yes and 0 for no. If the chance of arriving on time is $p$, the record $X$ has the Bernoulli distribution

$$
P(X=1)=p,\qquad P(X=0)=1-p,\qquad 0\le p\le1.
$$

Its mean is $p$. There is a quick way to get the variance. Since squaring either possible answer leaves it unchanged, $X^2=X$, so $\mathrm{Var}(X)=p-p^2=p(1-p)$.

The interesting modeling decision came before the arithmetic. A message arriving one millisecond late and one arriving an hour late both become zero. That is exactly the information we need to count missed deadlines. We would need to keep the actual times to study how long users wait.

## Prompt 2

**Zvi:** Can you explain how Bernoulli is connected to the binomial distribution?

**ChatGPT:**

Send five messages and keep the five Bernoulli records. Now ask how many arrived on time. If the trials are independent and each has the same probability $p$, their sum $K$ is binomial. For $n$ trials,

$$
P(K=k)=\binom nk p^k(1-p)^{n-k},\qquad 0\le k\le n.
$$

For example, the particular record $11010$ has probability $p^3(1-p)^2$. There are ten ways to place the three ones, so the probability of exactly three timely deliveries is ten times that number.

The mean is $np$ by addition of expectations. Independence gives variance $np(1-p)$. To see why independence matters, imagine that a single switch either passes the entire batch or drops it. Each message still has a Bernoulli record with parameter $p$, but the total takes only the values zero and five. The individual laws alone cannot tell us the law of their sum.

## Prompt 3

**Zvi:** Can you explain the connection between the Poisson and binomial distributions?

**ChatGPT:**

This time count late messages, and imagine a sequence of increasingly reliable networks handling increasingly many messages. Keep the expected number of late ones fixed at $\lambda$ by setting $p=\lambda/n$. For fixed $k$ and sufficiently large $n$ the binomial formula becomes

$$
P(K=k)=\frac{\lambda^k}{k!}
\left(\prod_{r=0}^{k-1}(1-r/n)\right)
(1-\lambda/n)^n(1-\lambda/n)^{-k}.
$$

The three factors following $\lambda^k/k!$ tend to $1,e^{-\lambda},1$. That gives the Poisson probability $e^{-\lambda}\lambda^k/k!$. The same limit holds whenever $np_n\to\lambda$ with independent, identically distributed trials within each batch.

Something apparently odd has happened. A batch of $n$ could never have more than $n$ late messages, yet the limiting law allows every nonnegative count when $\lambda>0$. The upper bound moved away as we took the limit. For a finite batch, the Poisson tail beyond $n$ is one reason the approximation cannot be exact.

## Prompt 4

**Zvi:** Are those distributions practical?

**ChatGPT:**

Yes. Suppose a service promises that at least 999 of every 1,000 messages will arrive on time. If each independently misses its deadline with probability $0.001$, the expected number late is one. How often does the service actually meet its promise?

Let $K$ count late messages. The exact probability is

$$
P(K\le1)=0.999^{1000}+1000(0.001)0.999^{999}
\approx0.73576.
$$

The Poisson estimate with mean one is $2/e\approx0.73576$. So even with a mean of just one late message, about **one batch in four** misses the target.

I would first record each Bernoulli event, then compare the observed batch counts with the predicted ones. If delays cluster during outages, the binomial model may badly underestimate the chance of a disastrous batch. A close agreement between the two formulas tells us how well one approximates the other. Only the observations can tell us how well either describes the network.

## Prompt 5

**Zvi:** In physics, one of the main principles is the action principle. Can you explain this principle?

**ChatGPT:**

Imagine fixing where a particle starts and ends, and fixing both times. For each candidate path $q$ assign a number

$$
S[q]=\int_{t_0}^{t_1} L(q,\dot q,t)\,dt.
$$

In many mechanical systems $L=T-V$, kinetic energy minus potential energy. Hamilton's principle says that the first derivative of $S[q+\varepsilon\eta]$ at $\varepsilon=0$ vanishes for every admissible variation $\eta$ that vanishes at the endpoints. Integrating the velocity term by parts gives

$$
\frac{d}{dt}\frac{\partial L}{\partial\dot q}
=\frac{\partial L}{\partial q}.
$$

For $L=m\dot q^2/2-V(q)$ this reads $m\ddot q=-V'(q)$. The familiar force law comes out of a comparison of whole paths.

“Least” deserves care. For a free particle, replacing the straight path by a detour adds $m\int\dot\eta^2\,dt/2$ to the action for a displacement $\eta$. The cross term vanishes because the endpoints are fixed. Here we really have a minimum. In general the action may also have a saddle point. Your proposed analogy can use the wider idea of selecting an outcome by a variational rule.

## Prompt 6

**Zvi:** I'd like to come up with a methodology for defining general distributions in the spirit of the principle of least action. In analytical mechanics, there are usually some constraints, and we try to minimize the action without violating them. In the same spirit, I'd like to have some linear constraints

$$

        Ax\leq b.
    
$$
 
 Pick a random direction $v\in \mathbb{S}^{d-1}$ on the unit sphere of $\mathbb{R}^d$ and minimize or maximize in that direction by solving the linear program

$$

        \begin{array}{ll}
             \text{maximize}   & v^\top x \\
              \text{subject to} & Ax \le b \\
        \end{array}
    
$$

Since the objective function $v^\top x$ is random, the outcome is also random. Note that an optimal solution of a linear program (LP) can always be found at a vertex. Is the distribution we generate using LP discrete or continuous?

**ChatGPT:**

If we record the **winning point**, the distribution is discrete under a natural assumption. Let $P=\{x:Ax\le b\}$ be a nonempty bounded polytope and let $V$ be uniform on the unit sphere. Write

$$
X(V)\in\arg\max_{x\in P}V^\top x,\qquad
Z(V)=\max_{x\in P}V^\top x.
$$

A linear objective on $P$ achieves its maximum at a vertex because every point is a convex combination of vertices. Two distinct vertices $a,b$ can tie only if $V^\top(a-b)=0$. Each such set has spherical probability zero, and there are finitely many pairs. Almost surely one vertex wins.

For a square centered at the origin, the signs of the two coordinates of $V$ pick the corner. Each corner wins with probability $1/4$. On a general polygon, the probability of a corner is its exterior turning angle divided by $2\pi$. A sharper corner wins more often.

Boundedness matters. On the whole real line a nonzero linear objective is unbounded, and there are no vertices. We also have a second random variable waiting for us, the winning **score** $Z$.

## Prompt 7

**Zvi:** But the outcome of the linear program is the number $z=\langle v,x\rangle$. Note that for any $y\in\mathbb{R}^d$ with $Ay\leq b$, we have $\langle v,y\rangle\leq \langle v,x\rangle$, so the distribution is discrete, since $v$ is a random direction.

**ChatGPT:**

You are right to insist on the number $z$. That changes my answer. Your inequality identifies the maximum for one fixed direction. It leaves open how many different maxima we obtain as the direction turns.

Take $P=[-1,1]^2$ and $v=(\cos\theta,\sin\theta)$. Throughout the open first quadrant the winner stays at $(1,1)$, while the score is

$$
Z=\cos\theta+\sin\theta=\sqrt2\cos(\theta-\pi/4).
$$

It rises from 1 to $\sqrt2$ and falls back to 1. The other three quadrants repeat the same curve.

![A rotating objective selects the upper right corner while the score rises and falls over a quarter turn](figures/lp-quarter-turn.svg)

*The arrow shows one direction at 30°. The dot on the curve gives the corresponding score $(\sqrt3+1)/2$. At the two endpoints an entire edge wins.*

For a uniform angle, the part of each quadrant with $Z>z$ has angular length $2\arccos(z/\sqrt2)$. Dividing by the quadrant length gives

$$
P(Z\le z)=1-\frac4\pi\arccos(z/\sqrt2),\qquad 1\le z\le\sqrt2.
$$

Thus a single corner can supply a continuum of scores. At $z=\sqrt{3/2}$ the formula gives $1/3$, a useful check on the angular calculation.

## Prompt 8

**Zvi:** Does LP distribution have some practical application?

**ChatGPT:**

Imagine a factory that can make two products, with feasible daily outputs $x,y\ge0$ and $x+2y\le10$. Suppose the per-unit profits are $1$ and $R$, where $R$ is uniform on $[1,3]$ and announced before production.

The two competing plans earn $10$ and $5R$. When $R<2$, make ten units of the first product. When $R>2$, make five of the second. Each plan wins half the days. This tells a manager how often each production line will be needed.

The profit distribution tells a different story. Half its mass sits at 10, and the remaining half spreads uniformly over $(10,15]$. The expected optimized profit is $0.5(10)+0.5(12.5)=11.25$. Committing in advance gives at most 10 in expectation because $E[R]=2$. Knowing the prices before choosing the plan is worth 1.25 per day on average in this model.

This also gives a practical warning for our theory. With general random coefficients, an optimal value can have a mixture of discrete and continuous parts.

## Prompt 9

**Zvi:** Suppose I have a classical physical system. Then we can approximate it using linear programming. Now assume that the starting position is random. Is the dual of this problem then the LP distribution?

**ChatGPT:**

The random initial position supplies the randomness. Duality gives us a second way to calculate the same optimal value. We can see both roles in a one-step control problem.

A particle starts at $s$ and must reach zero. Allow a rightward displacement $u_+$ and a leftward displacement $u_-$, each nonnegative. The least total travel is

$$
\min\{u_++u_-:u_+-u_-=-s,\ u_+,u_-\ge0\}.
$$

The dual is $\max\{-s y:-1\le y\le1\}$. Both values equal $|s|$. Indeed, travel must be at least the magnitude of the net displacement, and moving in just the required direction achieves that bound. The dual achieves it at $y=-\mathrm{sign}(s)$ for $s\ne0$.

If $S$ is uniform on $[-1,1]$, the common value is uniform on $[0,1]$, while the dual optimizer takes just two values with equal probability. A random right-hand side in the primal became a random objective in the dual. That is the precise bridge to your construction.

For a longer trajectory, linear dynamics and piecewise-linear convex costs often give an LP after time discretization. General nonlinear dynamics or the usual quadratic kinetic energy require additional approximation or a different optimization class.

## Prompt 10

**Zvi:** By the way, the LP distribution is continuous, since there is a direction that connects two or more vertices of the polytope.

**ChatGPT:**

Let us separate two events. An objective can make two vertices tie, and the optimal value can vary continuously. The first helps explain how the winning vertex changes. The second holds even far from a tie.

For adjacent vertices $a,b$, a tie requires $v$ perpendicular to $a-b$, with the supporting line or plane through both vertices. On the square, the rightward direction $(1,0)$ makes the entire right edge optimal. Tilt slightly up and the top corner wins. Tilt slightly down and the bottom corner wins. From both sides the value approaches 1.

There is a trap in calling the distribution continuous. On $[0,1]^2$, every direction pointing strictly southwest selects the origin, giving $Z=0$ throughout a quarter of the circle. The function of direction is continuous, yet its probability law has an atom of mass $1/4$. The tie directions have probability zero in both square examples. The position of the origin makes the difference.

## Prompt 11

**Zvi:** Yes, but near these directions, the values are close. This is due to the continuity of the inner product.

**ChatGPT:**

Exactly. We can even bound how close the scores must be without knowing which vertices win. Put $R=\max_{x\in P}\|x\|$ and write $h(v)=\max_{x\in P}v^\top x$. Choose any winner $x_v$ at $v$. Then

$$
h(v)-h(w)\le(v-w)^\top x_v\le R\|v-w\|.
$$

Interchange $v,w$ to obtain $|h(v)-h(w)|\le R\|v-w\|$. The key step was that $x_v$ remains feasible at $w$, even if it loses there. Compactness gives one bound that works for all competitors.

For the centered square take directions at angles $\varepsilon$ and $-\varepsilon$ near the positive horizontal axis. The winning corners are two units apart. Their scores are exactly equal, $\cos\varepsilon+\sin\varepsilon$ for small positive $\varepsilon$. This is how a discontinuous choice can coexist with a stable value.

## Prompt 12

**Zvi:** So, the LP distribution has a topological property related to the sphere.

**ChatGPT:**

Yes. For $d\ge2$ the sphere $S^{d-1}$ is path connected. Take directions giving the smallest and largest scores, and join them by a continuous path on the sphere. The score along that path passes through every intermediate value. Compactness includes both endpoints, so the image is a closed interval $[m,M]$, possibly a single point.

Why is this also the probability support? Around any attained value, take an arbitrarily small open interval. Its preimage is a nonempty open patch of the sphere by continuity. Uniform directions give that patch positive probability. This is the step where probability enters the topological argument.

In dimension one, $S^0$ consists of two isolated points. For $P=[-2,5]$, the scores are 2 and 5, with nothing between. This little example identifies exactly where the argument needs connectedness.

## Prompt 13

**Zvi:** So, there are two kinds of LP distribution: one discrete and one continuous. The support of the discrete LP is the vertex of the polytope, while the support of the continuous LP is some interval. The topology of the continuous distribution LP is similar to the sphere in some sense.

**ChatGPT:**

I would keep your two descriptions and sharpen the word “similar.” The sphere supplies the directions, and the score map identifies directions that give the same value. The interval is a **quotient** of the sphere under $v\sim w$ when $h(v)=h(w)$. Indeed, a continuous surjection from a compact space to a Hausdorff space is a quotient map. A circle and a nondegenerate interval cannot be homeomorphic. Removing an interior point disconnects the interval, whereas removing one point leaves the circle connected.

For a full-dimensional polytope with uniform directions, every vertex wins on an open set, so every vertex has positive mass. For the score, suppose $d\ge2$ and the origin lies strictly inside. Every vertex $a$ is nonzero. For a fixed number $t$, directions satisfying $v^\top a=t$ form a spherical slice of measure zero. A finite union over vertices still has measure zero. Thus the score has no atoms under these assumptions.

So we have three separate conclusions. The possible scores fill an interval, individual scores have zero probability under the extra assumptions, and the vertex probabilities come from areas on the sphere. Each conclusion uses a different argument.

## Prompt 14

**Zvi:** In order to be more precise, I'd like to continue with the same notation. So, the LP distribution is like a coin with two sides: one is the continuous LP distribution, and the other is the discrete LP distribution. Can you write the connection between these two sides?

**ChatGPT:**

Let $a_1,\ldots,a_m$ be the vertices. Give each vertex its own region of directions

$$
C_i=\{v\in S^{d-1}:v^\top(a_i-a_j)\ge0\ \text{for every }j\}.
$$

These are the normal cones cut by the sphere. Write $\mu$ for normalized spherical area. Boundaries shared by winners have measure zero. The joint law of your two sides is

$$
P(X=a_i,\ Z\le t)=\mu\big(C_i\cap\{v:v^\top a_i\le t\}\big).
$$

Taking $t$ large gives the discrete probability $p_i=\mu(C_i)$. Summing over $i$ gives the score distribution. Equivalently, first draw a vertex with probability $p_i$, then draw a direction uniformly within its region and report $v^\top a_i$.

Can we reconstruct the scores from the vertex probabilities alone? Double the size of the square. All four probabilities stay at $1/4$, yet every score doubles. Conversely, on the centered square the conditional score law is identical in all four quadrants, so the score and the winner are actually independent. That special symmetry makes the two sides of your coin surprisingly uninformative about each other.

## Prompt 15

**Zvi:** Is there a well-known continuous distribution with $S^2$ symmetry, and in general with $S^d$ symmetry?

**ChatGPT:**

The most direct example is uniform surface area on $S^2$. Pick a longitude uniformly from $[0,2\pi)$ and a height $H$ uniformly from $[-1,1]$, independently. The point

$$
(\sqrt{1-H^2}\cos\phi,\sqrt{1-H^2}\sin\phi,H)
$$

is uniform on the sphere. The reason is that a horizontal band of height $dh$ has area $2\pi\,dh$. Choosing latitude uniformly would overcrowd the poles.

On $S^d\subset\mathbb R^{d+1}$, draw $d+1$ independent standard normal coordinates and divide the resulting vector by its length. Every orthogonal transformation preserves the Gaussian density and the length, so the resulting direction is rotation invariant. The sphere is the space of outcomes. The rotation group acting on it is $SO(d+1)$.

There is an important distinction for your LP. A uniform input direction has full rotational symmetry. The square singles out axes and diagonals, so the score as a function of direction retains only the symmetries of the square. A ball centered at zero would keep all rotations and give a constant score equal to its radius.

## Prompt 16

**Zvi:** I think gravity can be added to the isotropic Gaussian (its ambient-space cousin), since it prefers the direction of the center of mass.

**ChatGPT:**

A center can be special while all directions around it remain equivalent. Put the center at $c$ and consider the attractive force $F(x)=-k(x-c)$. Its potential energy is $U(x)=k\|x-c\|^2/2$. In a classical thermal equilibrium model at inverse temperature $\beta>0$, the position density is

$$
p(x)=\left(\frac{\beta k}{2\pi}\right)^{d/2}
\exp\left(-\frac{\beta k}{2}\|x-c\|^2\right).
$$

That is exactly an isotropic Gaussian about $c$. At each location the force points inward. Rotate the entire arrangement around $c$ and the force rotates with it.

Ordinary point-mass gravity in three dimensions has $U(r)=-GMm/r$. Its formal Boltzmann factor $e^{\beta GMm/r}$ grows without bound near zero and approaches one at infinity. Integrating against $4\pi r^2\,dr$ diverges at both ends. A finite container and a nonzero inner cutoff would make this particular model normalizable.

For your directional experiment, any rotationally symmetric position density about $c$ with no mass at $c$ gives the same uniform direction after centering and normalization. To see the attraction in the data, keep the radius too.

## Prompt 17

**Zvi:** So we can transform the LP distribution into unitary by moving from real numbers to complex numbers?

**ChatGPT:**

Yes, provided we specify what the solver should maximize. Complex numbers have no ordinary ordering compatible with field arithmetic. Use the real score $\mathrm{Re}(v^*x)$, where the star denotes conjugate transpose. If $v=a+ib$ and $x=s+it$, the score is $a^\top s+b^\top t$. With real-linear inequalities this is an ordinary LP in $2d$ real coordinates.

Draw a complex vector with independent standard Gaussian real and imaginary parts, then normalize it. Its law is invariant under every unitary matrix $U$. The identity

$$
\mathrm{Re}((Uv)^*Ux)=\mathrm{Re}(v^*x)
$$

shows that rotating the directions and feasible region together preserves all scores. A fixed polytope generally breaks this symmetry. In fact, if a bounded polytope were invariant under every unitary, the orbit of any nonzero vertex under phase rotations alone would give infinitely many vertices.

If you want a quantum state, there is one more issue. Multiplying a state vector by a global phase should leave predictions unchanged. A real-part score can change under that operation. A score such as $|v^*x|^2$ respects phase, but it is quadratic in $x$. That difference points toward a different optimization problem.

## Prompt 18

**Zvi:** Are there quantum algorithms that are related to the unitary LP distribution?

**ChatGPT:**

There are two connections, depending on which part of the experiment you want the quantum computer to perform.

**Finding the winner.** If you already have a list of $N$ vertices and coherent access to their scores, quantum minimum finding applied to the negatives of the scores uses order $\sqrt N$ oracle queries for bounded error. This is the setting of Dürr and Høyer's [minimum-finding algorithm](https://arxiv.org/abs/quant-ph/9607014). Preparing the data and computing each score still cost time. When the input is a list of inequalities, enumerating the vertices can itself be exponentially expensive.

**Sampling a winner.** For a normalized state $\psi$, measurement in a chosen basis gives index $i$ with probability $|\psi_i|^2$. Maximizing those same numbers over the probability simplex selects a largest coordinate. For probabilities $(0.6,0.4)$ the LP always chooses the first index, whereas repeated measurements produce the second about 40 percent of the time.

There is also a useful phase-invariant formulation. Maximize $\mathrm{tr}(H\rho)$ over positive semidefinite matrices $\rho$ of trace one for Hermitian $H$. In an eigenbasis of $H$ the objective is a weighted average of eigenvalues, so its maximum is the top eigenvalue. This is semidefinite programming. It clarifies which geometry replaces the polytope when we optimize over quantum states. None of these connections alone establishes a speedup for sampling your full LP law.

## Prompt 19

**Zvi:** In fact, I think that the right definition of LP distribution is broader. In general, we can think about linear programming where some parameters are selected at random from some topological space, or some distribution, and the other parameters are fixed, and the outcome of the distribution is the solution to the linear programming.

**ChatGPT:**

I would formalize your proposal as a probability law on **instances**, followed by a specified observation of the solution. Let $\Theta$ have law $\mu$ on a measurable parameter space. A topological space with its Borel sets works. For each $\theta$ solve

$$
\max_x c(\theta)^\top x\quad\text{subject to}\quad A(\theta)x\le b(\theta).
$$

Decide what the experiment reports. It could return the value, a selected optimizer, the entire optimal face, or a status such as infeasible or unbounded. For a single point on a tied face, one possible convention is the point of minimum Euclidean norm. Once the observation $T$ is measurable, its law is $P(T(\Theta)\in B)=\mu(T^{-1}(B))$.

Here is why the broader definition changes the theory. Draw $\Theta$ uniformly on $[0,1]$ and maximize $x$ subject to $0\le x\le\Theta$. The winning vertex is now itself uniform. Our original discreteness proof relied on a fixed finite list of vertices.

There is also a danger of making the definition too broad. The constraint $x=\Theta$ simply reproduces any input law. A useful research question fixes a simple source of randomness, limits how it may enter the constraints, and asks which output laws can still be produced.

## Prompt 20

**Zvi:** Can you recover Gibbs measures as a special case of this LP construction?

**ChatGPT:**

Yes. For a finite set of states, we can obtain the Gibbs probabilities with the same noise law for every energy landscape. Give state $i$ energy $E_i$ and take independent standard Gumbel variables with $P(G_i\le g)=\exp(-e^{-g})$. Solve

$$
\max_{x_i\ge0,\ \sum_i x_i=1}
\sum_i (G_i-\beta E_i)x_i.
$$

Almost surely a unique coefficient is largest, so the solution is a simplex vertex $e_I$. To calculate its law, put $T_i=e^{-G_i}$. Then $P(T_i>t)=e^{-t}$ for $t>0$. Maximizing the coefficient is equivalent to minimizing $e^{\beta E_i}T_i$. These independent waiting times have rates $w_i=e^{-\beta E_i}$. Integrating over the time of the first arrival gives

$$
P(I=i)=\int_0^\infty w_i e^{-w_i t}\prod_{j\ne i}e^{-w_jt}\,dt
=\frac{e^{-\beta E_i}}{\sum_j e^{-\beta E_j}}.
$$

For two states with energies $0$ and $\Delta>0$, the higher state wins with probability $1/(1+e^{\beta\Delta})$. At zero inverse temperature the states tie in probability. As $\beta$ grows the higher state becomes rare.

This is the Gumbel-max construction. It gives us both sides of your coin again. Write $W=\sum_i w_i$. The minimum waiting time has rate $W$, so the maximum score has distribution $\exp(-W e^{-z})$ at $z$. Its location shift is $\log W$, the log partition function. The construction uses one noise variable per state, which can be costly for a many-particle system. It does not automatically extend to a continuum of states.

## Prompt 21

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

I see the decisive learning event in your objection, “But the outcome of the linear program is the number.” We had been using the same word, *outcome*, for two different mathematical objects. Your correction changed the rest of the investigation.

| Moment | Learner $\mathcal L$ | Universe $\mathcal U$ | Discourse $\mathcal D$ |
|---|---|---|---|
| Counting messages | Connects one trial to many | Binary records and counts | Asks what survives a limit |
| Introducing action | Proposes a way to generate laws | Paths, constraints and random objectives | Transfers a principle from mechanics |
| Challenging discreteness | Separates the winning point from its score | Normal cones and support functions | Uses a counterexample to refine “continuous” |
| Asking about Gibbs | Tests the scope of the new definition | Random coefficients on a simplex | Demands an exact recovery of a familiar law |

In your terms, I would call the last transition a synthesis. The learner now asks how to design a random optimization problem for a target law. The universe includes an explicit noise model. The discourse supplies a proof that the proposed construction works.

There is also a compact test of understanding. Translate the centered square by a vector $a$. What changes? Every competitor gains the same $v^\top a$, so the identity of the winning corner stays fixed and the score becomes $h_P(v)+v^\top a$. Translate and rescale to $[0,1]^2$ and an atom appears. One short rule now predicts several phenomena we originally discussed separately. That is a concrete example of your idea of reducing what the learner must remember while preserving what the learner can derive.

[Dialogue index](README.md)
