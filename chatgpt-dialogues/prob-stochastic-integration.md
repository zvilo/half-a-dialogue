# Stochastic Integration

*Probability — Stochastic Integration*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain what Brownian motion is?

**ChatGPT:**

Imagine a particle starting at the origin. At time $t$ you record its position $B_t$. Standard Brownian motion has continuous paths, starts at $B_0=0$, and makes independent displacements over disjoint intervals. Over an interval of duration $h$ the displacement is Gaussian with mean zero and variance $h$.

Suppose you know the particle is at 2 after half a second. Its position at one second, conditional on everything observed so far, has mean 2 and variance $1/2$. Later we will ask what happens to that prediction when someone tells us the destination.

For integration, watch what happens to the small displacements. Divide $[0,t]$ into $n$ equal pieces. The sum of the squared displacements has mean $t$ and variance $2t^2/n$, since a centered normal variable of variance $v$ has fourth moment $3v^2$. The sum therefore approaches $t$ in mean square. This surviving quantity is the quadratic variation $[B]_t$. It explains the extra term we will meet in the chain rule.

## Prompt 2

**Zvi:** Can you explain what the Itô integral is?

**ChatGPT:**

Suppose you can adjust the sensitivity of a measuring device at times $t_i$. You set the gain $H_i$ using the information available at $t_i$, then multiply the next displacement by that gain. The accumulated reading is

$$
I=\sum_i H_i(B_{t_{i+1}}-B_{t_i}).
$$

For square-integrable gains the reading has mean zero. In the square of the sum, each cross term has expectation zero because the later increment has conditional mean zero given everything known at its start. The diagonal terms give the Itô isometry

$$
\mathbb E[I^2]=\mathbb E\sum_i H_i^2(t_{i+1}-t_i).
$$

It follows that approximating a predictable $H$ in mean square over time gives a unique mean-square limit of the readings whenever $\mathbb E\int_0^t H_s^2\,ds<\infty$. We call that limit $\int_0^t H_s\,dB_s$.

Try setting the gain equal to the current position. Expanding the difference of two successive squares gives $2B_{t_i}\Delta B_i=\Delta(B^2)_i-(\Delta B_i)^2$. Summing and using our first calculation yields

$$
\int_0^t B_s\,dB_s=\frac{B_t^2-t}{2}.
$$

The subtraction of $t$ makes the expected reading zero, just as the measurement rule predicts.

## Prompt 3

**Zvi:** Can you explain what the Brownian bridge is and write a differential equation for it?

**ChatGPT:**

A Brownian bridge from 0 to $e$ over one unit of time has the conditional path law of Brownian motion given $B_1=e$. Although that event has probability zero, the Gaussian conditional law has an explicit construction. Write

$$
\beta_t=B_t-tB_1,\qquad X_t=te+\beta_t.
$$

The residual $\beta_t$ has covariance $t-t=0$ with $B_1$. Joint Gaussianity gives independence of the residual process and the endpoint. We can therefore replace $B_1$ by $e$ while keeping the residual. The mean of $X_t$ is $te$ and its covariance at times $s,t$ is $\min(s,t)-st$.

To simulate the bridge as time advances, use a driving Brownian motion $W$ and solve

$$
dX_t=\frac{e-X_t}{1-t}\,dt+dW_t,\qquad X_0=0,\quad t<1.
$$

Indeed, dividing $X_t-te$ by $1-t$ cancels the drift and gives the solution $X_t=te+(1-t)\int_0^t(1-s)^{-1}dW_s$. For $s\le t$ its residual covariance is $(1-s)(1-t)\int_0^s(1-u)^{-2}du=s(1-t)$. This agrees with the first construction and gives a continuous extension to $X_1=e$.

Return to the particle at 2 halfway through the journey. If it must finish at zero, the current drift is $-4$. The expected position a quarter second later is 1. The bridge continually recalculates the displacement still required per unit of remaining time.

## Prompt 4

**Zvi:** I want you to develop the Itô integral for the Brownian bridge instead of Brownian motion.

**ChatGPT:**

Use the same left-endpoint measurement rule with the observed increments of $X$. The resulting integral now has two components. Substituting the bridge equation into the sums gives

$$
\int_0^t H_s\,dX_s
=\int_0^t H_s\,dW_s+
\int_0^t H_s\frac{e-X_s}{1-s}\,ds.
$$

For bounded predictable $H$ this defines the integral on each $[0,t]$ with $t<1$. More generally the first term requires local square integrability and the second requires absolute integrability against the drift. For continuous adapted integrands the usual left sums converge in probability under localization.

The apparent singularity at one deserves a check. Since $e-X_s=(1-s)e-\beta_s$,

$$
\mathbb E\frac{|e-X_s|}{1-s}
\le |e|+\sqrt{\frac{s}{1-s}}.
$$

The bound is integrable up to one. Thus bounded gains work all the way to the endpoint, and continuous gains on the closed interval work by localization.

For a bridge back to zero take $H_s=1$. The final reading is $X_1-X_0=0$ on every path. The Brownian part alone has variance one, so the drift integral must cancel it exactly. Applying the Brownian isometry to the entire bridge integral would miss that cancellation.

## Prompt 5

**Zvi:** Can you write Itô's lemma for this integral with respect to the Brownian bridge?

**ChatGPT:**

The drift has finite variation, so the bridge retains the quadratic variation $[X]_t=t$. For a function $F(t,x)$ with one continuous time derivative and two continuous space derivatives, the chain rule is

$$
dF(t,X_t)=F_x(t,X_t)\,dX_t+
\left(F_t(t,X_t)+\tfrac12 F_{xx}(t,X_t)\right)dt.
$$

Writing out the driver makes the destination visible. With derivatives evaluated at $(t,X_t)$,

$$
dF=\left(F_t+\frac{e-X_t}{1-t}F_x+\tfrac12F_{xx}\right)dt+F_x\,dW_t.
$$

Choose $F=x^2$. Then $\int_0^t X_s\,dX_s=(X_t^2-t)/2$. Taking the endpoint limit gives

$$
\int_0^1 X_s\,dX_s=\frac{e^2-1}{2}.
$$

For a bridge returning to zero the answer is exactly $-1/2$. Every realization can make different excursions, yet the endpoint and the quadratic variation together determine the final integral.

## Prompt 6

**Zvi:** Suppose that instead of a single endpoint of the bridge, I'd like to have two different endings at time $t=1$: one at the point $e_1$ with probability $p_1$ and the other at the point $e_2$ with probability $p_2=1-p_1$. What is Itô's lemma in this case?

**ChatGPT:**

Draw a destination $E$ with probabilities $p_1,p_2$ and take an independent centered bridge $\beta$. Set $X_t=tE+\beta_t$. The choice of information available to the observer now matters.

**If the destination is announced at time zero**, use the previous formula with $e=E$. The observer knows which drift acts.

**If the observer sees only the path**, let $q_i(t,x)$ be the conditional probability of destination $e_i$ at position $x$. Given $E=e_i$, the current position is normal with mean $te_i$ and variance $t(1-t)$. Bayes' rule gives, for $0<t<1$,

$$
q_i(t,x)=\frac{p_i\exp(-(x-te_i)^2/[2t(1-t)])}
{\sum_{j=1}^2p_j\exp(-(x-te_j)^2/[2t(1-t)])}.
$$

The past before $t$, conditional on $X_t=x$, is a bridge to $x$ under either destination. Thus the current position contains all the information in the observed path about $E$. Write $m(t,x)=\sum_i e_iq_i(t,x)$. Conditioning the drift on observations and subtracting it leaves a continuous martingale of quadratic variation $t$, hence an observation-based Brownian motion $\widehat W$. Itô's formula becomes

$$
dF=\left(F_t+\frac{m(t,X_t)-X_t}{1-t}F_x+
\tfrac12F_{xx}\right)dt+F_x\,d\widehat W_t.
$$

For equally likely destinations $+1$ and $-1$, their posterior odds are $\exp(2x/(1-t))$, so $m(t,x)=\tanh(x/(1-t))$. A small positive displacement close to the deadline is much stronger evidence for the positive destination than the same displacement early on.

## Prompt 7

**Zvi:** Now suppose I want the stochastic process to be Brownian motion that starts at the origin at time 0, but whose position at time 1 is uniformly distributed on $[-1,1]$. Call this process a Brownian uniform bridge $BU(t)$.

**ChatGPT:**

Let $U$ be uniform on $[-1,1]$, independent of a standard Brownian motion $B$. Your Brownian uniform bridge can be constructed as

$$
BU(t)=tU+B_t-tB_1,\qquad 0\le t\le1.
$$

The initial position is zero, the final position is exactly $U$, and conditional on $U=u$ the whole path is a Brownian bridge to $u$. This specifies what “behaves like Brownian motion” means between observations. Ordinary unconstrained Brownian motion would have a normal endpoint.

There is another tempting experiment. Run Brownian motion and keep only paths that finish inside $[-1,1]$. Their endpoints have density proportional to $e^{-u^2/2}$ on that interval, favoring the center. Your construction gives equal probability to any two subintervals of the same length.

For an observer who has yet to learn the endpoint, the previous posterior formula now uses an integral. The conditional density of $U$ given $BU(t)=x$ is proportional on $[-1,1]$ to $\exp(-(x-tu)^2/[2t(1-t)])$. Its mean replaces $m$ in the drift above. The bounded endpoint still allows a path to travel beyond the interval before time one.

## Prompt 8

**Zvi:** Can you compute the expectation $\mathbb{E}[BU(t)]$ of the Brownian uniform bridge at time $0<t<1$?

**ChatGPT:**

Condition first on the destination. The centered bridge contributes zero to the conditional mean, so

$$
\mathbb E[BU(t)\mid U=u]=tu,\qquad
\mathbb E[BU(t)]=\frac12\int_{-1}^{1}tu\,du=0.
$$

There is also a pathwise symmetry behind this calculation. Replace $(U,B)$ by $(-U,-B)$. The inputs have the same joint law, and every point of the resulting path changes sign. Thus the entire collection of reflected trajectories has the same probability law.

The zero mean hides information about individual journeys. If I tell you only that the destination is positive, its conditional mean becomes $1/2$, so your expected position at time $t$ becomes $t/2$. At the midpoint the forecast moves from zero to $1/4$ before you have observed even one position.

## Prompt 9

**Zvi:** Can you compute the variance $\mathrm{Var}[BU(t)]$ of the Brownian uniform bridge at time $0<t<1$?

**ChatGPT:**

There are two sources of variation. Even if I reveal the destination, paths fluctuate around the straight line to it. Across destinations, that straight line also moves. The law of total variance gives

$$
\begin{aligned}
\mathrm{Var}(BU(t))
&=\mathbb E[\mathrm{Var}(BU(t)\mid U)]
+\mathrm{Var}(\mathbb E[BU(t)\mid U])\\
&=t(1-t)+t^2/3=t-\tfrac23t^2.
\end{aligned}
$$

At $t=1/2$ the contributions are $1/4$ and $1/12$, totaling $1/3$. Surprisingly, the variance is already as large halfway through as it will be at the destination. Its derivative $1-4t/3$ vanishes at $t=3/4$, where the variance reaches $3/8$.

![Variance of a bridge to a fixed endpoint and a uniform endpoint. The uniform bridge peaks at time three quarters.](figures/uniform-bridge-variance.svg)

*The vertical gap is $t^2/3$. Near time one the fluctuations around each individual destination disappear, leaving the spread of the destinations themselves.*

The covariance follows from the same decomposition. For $s\le t$ it is $s(1-t)+st/3$. Setting $t=1$ gives $s/3$, a direct measure of how the present position is associated with the final one.

## Prompt 10

**Zvi:** Can you compute the moment generating function $M(BU(t))$?

**ChatGPT:**

Use $s$ as the transform variable and hold $t$ fixed. Given the endpoint $u$, the Gaussian bridge has MGF $\exp(stu+s^2t(1-t)/2)$. Averaging over the endpoint gives

$$
M_t(s)=\mathbb E[e^{sBU(t)}]
=e^{s^2t(1-t)/2}\frac12\int_{-1}^1 e^{stu}\,du
=e^{s^2t(1-t)/2}\frac{\sinh(st)}{st}.
$$

At $st=0$ the ratio has limiting value one. The formula is finite for every real $s$. At time zero it gives one, and at time one it gives the MGF of the uniform destination.

We can use this answer to detect a feature that the variance missed. Expand the logarithm near zero.

$$
\log M_t(s)=\frac{s^2}{2}\left(t-\frac23t^2\right)
-\frac{s^4t^4}{180}+O(s^6).
$$

The fourth cumulant is $-2t^4/15$. It is negative for every positive time, whereas a Gaussian has zero fourth cumulant. Even at the midpoint, where the variance matches that of the endpoint, the two distributions have different fourth cumulants.

## Prompt 11

**Zvi:** Can you generalize the Brownian uniform bridge to any stochastic process that starts from the origin and ends at time 1 with a general continuous distribution $f$ with generating function $M_f$?

**ChatGPT:**

For a Brownian bridge with an arbitrary destination $Y$ of density $f$, take $Y$ independent of $\beta$ and set $X_t=tY+\beta_t$. Independence immediately gives

$$
M_{X_t}(s)=e^{s^2t(1-t)/2}M_f(ts).
$$

This holds wherever the endpoint transform is finite. For heavy-tailed destinations one can always use the characteristic function $\phi_{X_t}(\xi)=e^{-\xi^2t(1-t)/2}\phi_f(t\xi)$. When the first two moments exist, the mean is $t\mathbb E[Y]$ and the variance is $t(1-t)+t^2\mathrm{Var}(Y)$.

A revealing test is $Y\sim N(0,1)$. The process is then jointly Gaussian, and its covariance is $\min(s,t)-st+st=\min(s,t)$. We have reconstructed ordinary Brownian motion by restoring the original endpoint distribution.

For a general reference process starting at zero, specify a conditional path law $K_y$ given its endpoint $y$. Draw $Y$ with density $f$ and then draw a path from $K_Y$. The resulting law of a path event $A$ is $\int K_y(A)f(y)\,dy$. On standard path spaces regular conditional laws exist, with their values determined only almost everywhere under the original endpoint law. If the new endpoint law is absolutely continuous with respect to the old one, this ambiguity disappears after integration. Otherwise the extra bridges need an explicit definition.

For a Markov reference with transition densities $p_{s,t}$ the intermediate density becomes

$$
g_t(x)=\int\frac{p_{0,t}(0,x)p_{t,1}(x,y)}{p_{0,1}(0,y)}f(y)\,dy
$$

where the denominator is positive for almost every requested endpoint. The simple product of MGFs came from the independent Gaussian residual. The conditional path construction explains what survives for other processes.

## Prompt 12

**Zvi:** Now suppose both ends of the bridge have the same distribution $f$, i.e., at time 0 the process starts at a position distributed according to $f$, and at time 1 its position is again distributed according to $f$, but in between the process behaves like Brownian motion.

**ChatGPT:**

We now have a choice that affects even the midpoint. Let $A$ and $C$ have the same marginal density $f$ and choose their joint law. Independently draw a centered bridge $\beta$. Set

$$
X_t=(1-t)A+tC+\beta_t.
$$

Given both endpoints this is the usual Brownian bridge between them. If $M_{A,C}(u,v)=\mathbb E[e^{uA+vC}]$, then

$$
M_{X_t}(s)=e^{s^2t(1-t)/2}M_{A,C}((1-t)s,ts).
$$

For independent endpoints the last factor becomes $M_f((1-t)s)M_f(ts)$. If you want every path to return to its own starting location, set $C=A$. The factor then reduces to $M_f(s)$.

Take uniform endpoints on $[-1,1]$. Three experiments obey your endpoint condition.

| How the destination is chosen | Midpoint | Midpoint variance |
|---|---|---:|
| Return to the start | $A+\beta_{1/2}$ | $7/12$ |
| Draw independently | $(A+C)/2+\beta_{1/2}$ | $5/12$ |
| Reflect across zero | $\beta_{1/2}$ | $1/4$ |

There is a further possibility hidden in your question. Could the law be $f$ at *every* time? If the common variance is $v$ and the endpoint covariance is $c$, then

$$
\mathrm{Var}(X_t)=v+t(1-t)\big(1-2(v-c)\big).
$$

Constant variance requires $\mathbb E[(C-A)^2]=1$. For a concrete solution, draw independent $N(0,1/2)$ endpoints. Every intermediate variable is Gaussian with mean zero and variance $1/2$. In fact the covariance at lag $h$ is $(1-|h|)/2$ for $|h|\le1$, so even the joint laws are invariant under shifts within the interval. The same process in law can be observed by sliding a unit window along a Brownian path and recording $(B_{t+1}-B_t)/\sqrt2$. The overlap of two windows gives precisely that covariance.

[Dialogue index](README.md)
