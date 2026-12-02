# Stochastic Integration

*Probability — Stochastic Integration*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what Brownian motion is?

**Claude:**

**Brownian motion** $`(B_t)_{t\ge0}`$ is the continuous random path with
- $`B_0=0`$,
- independent increments,
- $`B_t-B_s\sim\mathcal N(0,t-s)`$ for $`s<t`$,
- continuous sample paths.

Equivalently, it is the centred Gaussian process with $`\mathbb E[B_sB_t]=s\wedge t`$. Physically, it is the motion of a particle hit by innumerable small independent kicks (Brown, Einstein). Mathematically, it is the scaling limit of every random walk with finite variance (Donsker's theorem).

**The properties that matter for stochastic integration:**
1. **The paths are rough.** They are nowhere differentiable and have infinite total variation on every interval. So $`\int H\,dB`$ cannot be defined path by path as a Riemann–Stieltjes integral.
2. **Quadratic variation is deterministic.** Along partitions with mesh $`\to0`$,
   ```math
   \sum_i\big(B_{t_{i+1}}-B_{t_i}\big)^2\ \longrightarrow\ t \quad(\text{in }L^2).
   ```
   Informally, $`(dB_t)^2=dt`$. This one rule produces the extra term in Itô's lemma.
3. **Martingale structure.** With respect to its filtration $`\mathcal F_t=\sigma(B_s:s\le t)`$, the processes $`B_t`$, $`B_t^2-t`$ and $`e^{\theta B_t-\theta^2t/2}`$ are martingales. Lévy's characterisation says the first two properties together *characterise* Brownian motion among continuous processes.
4. **Markov property and the heat equation.** The generator is $`\frac12\frac{d^2}{dx^2}`$, and $`u(t,x)=\mathbb E f(x+B_t)`$ solves $`\partial_tu=\frac12u_{xx}`$.


## Prompt 2

**Zvi:** Can you explain what the Itô integral is?

**Claude:**

The **Itô integral** $`\int_0^tH_s\,dB_s`$ defines integration against Brownian motion for random integrands $`H`$ that are **adapted**: $`H_s`$ may depend only on the path up to time $`s`$.

**Step 1: simple integrands.** If $`H_s=\sum_i\xi_i\mathbf 1_{(t_i,t_{i+1}]}(s)`$, with $`\xi_i`$ known at time $`t_i`$, define
```math
\int_0^tH\,dB=\sum_i\xi_i\big(B_{t_{i+1}\wedge t}-B_{t_i\wedge t}\big).
```
The integrand is evaluated at the **left endpoint**: you place your bet before the increment is revealed.

**Step 2: the Itô isometry.** Because each increment is independent of $`\xi_i`$ and has mean $`0`$ and variance $`\Delta t`$,
```math
\mathbb E\Big[\Big(\int_0^tH\,dB\Big)^2\Big]=\mathbb E\int_0^tH_s^2\,ds .
```
**Step 3: extend by continuity.** Simple processes are dense in adapted $`L^2(\Omega\times[0,t])`$, so the integral extends uniquely. Localisation extends it further to all adapted $`H`$ with $`\int_0^tH^2ds<\infty`$ almost surely.

**Properties:**
- $`M_t=\int_0^tH\,dB`$ is a (local) martingale with mean zero and quadratic variation $`\langle M\rangle_t=\int_0^tH_s^2ds`$.
- It is linear and has continuous paths, but it is **not** a pathwise integral.

**The example that shows the difference from ordinary calculus:**
```math
\int_0^tB_s\,dB_s=\tfrac12B_t^2-\tfrac12t .
```
The $`-\frac t2`$ comes from the quadratic variation. With the midpoint rule you get the **Stratonovich integral** instead, $`\int B\circ dB=\frac12B_t^2`$, which obeys the ordinary chain rule but is not a martingale.

**Itô's lemma.** For $`X_t=X_0+\int a\,ds+\int\sigma\,dB`$ and smooth $`f(t,x)`$:
```math
df(t,X_t)=\Big(f_t+a\,f_x+\tfrac12\sigma^2f_{xx}\Big)dt+\sigma f_x\,dB_t .
```


## Prompt 3

**Zvi:** Can you explain what the Brownian bridge is and write a differential equation for it?

**Claude:**

**Definition.** The **Brownian bridge** from $`0`$ to $`e`$ on $`[0,1]`$ is Brownian motion conditioned to satisfy $`B_1=e`$. A convenient construction from one Brownian motion $`B`$ is
```math
X_t=B_t-tB_1+t\,e,\qquad 0\le t\le1 .
```
It is Gaussian, with
```math
\mathbb E X_t=te,\qquad \mathrm{Cov}(X_s,X_t)=s(1-t)\ \ (s\le t),\qquad \mathrm{Var}\,X_t=t(1-t).
```
The uncertainty is largest in the middle and vanishes at both ends.

**Stochastic differential equation.** In its own filtration, the bridge solves
```math
\boxed{\;dX_t=\frac{e-X_t}{1-t}\,dt+dW_t,\qquad X_0=0\;}
```
for a Brownian motion $`W`$. The drift pulls the process toward the target, and harder as time runs out: the remaining distance is covered in the remaining time $`1-t`$. The explicit solution is
```math
X_t=te+(1-t)\int_0^t\frac{dW_s}{1-s},
```
and you can check that $`\mathrm{Var}=(1-t)^2\int_0^t\frac{ds}{(1-s)^2}=t(1-t)`$. ✓

**Where the drift comes from.** Doob's $`h`$-transform. Conditioning Brownian motion on $`B_1=e`$ multiplies the law by $`h(t,x)=\varphi_{1-t}(e-x)`$, where $`\varphi_s`$ is the $`\mathcal N(0,s)`$ density. The new drift is
```math
\partial_x\log h=\frac{e-x}{1-t}.
```


## Prompt 4

**Zvi:** I want you to develop the Itô integral for the Brownian bridge instead of Brownian motion.

**Claude:**

**The key fact: the bridge is a semimartingale.** It is not a martingale, but it is a martingale plus a process of finite variation:
```math
X_t=W_t+\int_0^tb_s\,ds,\qquad b_s=\frac{e-X_s}{1-s}.
```
The drift looks singular at $`s=1`$, but it is integrable: $`\mathbb E|e-X_s|\asymp\sqrt{1-s}`$, so $`\int_0^1|b_s|\,ds<\infty`$ almost surely. The decomposition holds on the closed interval $`[0,1]`$.

**Definition.** For $`H`$ adapted to the bridge's filtration, with $`\int_0^1H_s^2ds<\infty`$ and $`\int_0^1|H_sb_s|\,ds<\infty`$ almost surely,
```math
\boxed{\;\int_0^tH_s\,dX_s:=\int_0^tH_s\,dW_s+\int_0^tH_s\,\frac{e-X_s}{1-s}\,ds .\;}
```
Left-endpoint Riemann sums $`\sum H_{t_i}(X_{t_{i+1}}-X_{t_i})`$ converge in probability to this. So it is the same construction as before, now with a drift.

**What changes compared with Brownian motion:**
- **It is no longer a martingale:** $`\mathbb E\int H\,dX=\mathbb E\int Hb\,ds`$, in general nonzero.
- **The plain isometry fails.** Instead,
  ```math
  \mathbb E\Big[\Big(\int H\,dX\Big)^2\Big]=\mathbb E\int H^2ds+\mathbb E\Big[\Big(\int Hb\,ds\Big)^2\Big]+2\,\mathbb E\Big[\int H\,dW\int Hb\,ds\Big].
  ```
- **Quadratic variation is unchanged:** $`\langle X\rangle_t=t`$, because the drift has finite variation. This is why Itô's lemma keeps its form in terms of $`dX`$.

**A striking example.** By Itô's lemma,
```math
\int_0^1X_t\,dX_t=\frac{X_1^2-X_0^2-\langle X\rangle_1}{2}=\frac{e^2-1}{2},
```
which is a **deterministic** number. For Brownian motion the same integral is the random variable $`(B_1^2-1)/2`$.

**Historical remark.** Itô himself (1978) used exactly this idea to integrate the *anticipating* integrand $`B_1`$. If you enlarge the filtration of Brownian motion by $`\sigma(B_1)`$, then $`B`$ becomes the semimartingale $`B_t=\beta_t+\int_0^t\frac{B_1-B_s}{1-s}ds`$, with a new Brownian motion $`\beta`$. This is the start of the theory of enlargement of filtrations (Jeulin 1980).


## Prompt 5

**Zvi:** Can you write Itô's lemma for this integral with respect to the Brownian bridge?

**Claude:**

Because $`\langle X\rangle_t=t`$, Itô's lemma has **the same form in $`dX`$ as for Brownian motion**. For $`f\in C^{1,2}`$,
```math
df(t,X_t)=\partial_tf\,dt+\partial_xf\,dX_t+\tfrac12\partial_{xx}f\,dt .
```
Substituting $`dX=\frac{e-X}{1-t}dt+dW`$ gives the drift–martingale form:
```math
\boxed{\;df(t,X_t)=\Big[\partial_tf+\frac{e-X_t}{1-t}\,\partial_xf+\tfrac12\partial_{xx}f\Big]dt+\partial_xf\,dW_t .\;}
```
The time-dependent generator is $`\mathcal L_t=\partial_t+\frac{e-x}{1-t}\partial_x+\frac12\partial_{xx}`$. Dynkin's formula says $`f(t,X_t)-\int_0^t\mathcal L_sf\,ds`$ is a martingale.

**Example 1: second moment.** Take $`f=x^2`$:
```math
d(X_t^2)=\Big[\frac{2X_t(e-X_t)}{1-t}+1\Big]dt+2X_t\,dW_t .
```
Taking expectations, with $`m_1=te`$, gives $`m_2'=\frac{2(te^2-m_2)}{1-t}+1`$. The solution is $`m_2=t^2e^2+t(1-t)`$, consistent with mean $`te`$ and variance $`t(1-t)`$. ✓

**Example 2: a martingale.** The space-time harmonic function $`f=\frac{x-e}{1-t}`$ satisfies $`\mathcal L f=0`$. So
```math
M_t=\frac{X_t-e}{1-t}=-e+\int_0^t\frac{dW_s}{1-s}
```
is a martingale, with $`\mathrm{Var}\,M_t=\frac t{1-t}\to\infty`$. It is the rescaled distance to the target, and it measures how hard the bridge has to pull.


## Prompt 6

**Zvi:** Suppose that instead of a single endpoint of the bridge, I'd like to have two different endings at time $`t=1`$: one at the point $`e_1`$ with probability $`p_1`$ and the other at the point $`e_2`$ with probability $`p_2=1-p_1`$. What is Itô's lemma in this case?

**Claude:**

Now the endpoint is random: $`E=e_1`$ with probability $`p_1`$ and $`E=e_2`$ with probability $`p_2=1-p_1`$. The process is a **mixture of bridges**:
```math
X_t=B_t-tB_1+t\,E,\qquad E\ \text{independent of }B .
```

**The answer depends on the filtration.**
- **If you know $`E`$ from the start** (enlarged filtration), you are on one of the two bridges. Itô's lemma is the one from before with $`e=E`$.
- **If you only observe the path** (its own filtration), you must *learn* the endpoint as you go. The process is an $`h`$-transform of Brownian motion with
  ```math
  h(t,x)=\sum_{i=1}^2p_i\,\frac{\varphi_{1-t}(e_i-x)}{\varphi_1(e_i)},
  ```
  and drift $`b=\partial_x\log h`$:
  ```math
  b(t,x)=\frac{\hat e(t,x)-x}{1-t},\qquad \hat e(t,x)=\sum_iw_i(t,x)\,e_i ,
  ```
  where the weights
  ```math
  w_i(t,x)=\frac{p_i\exp\!\Big(\frac{e_ix-\frac t2e_i^2}{1-t}\Big)}{\sum_jp_j\exp\!\Big(\frac{e_jx-\frac t2e_j^2}{1-t}\Big)}=P\big(E=e_i\mid X_t=x\big)
  ```
  are the **posterior probabilities** of the two endings. Since $`X_t`$ is a sufficient statistic, it is the same as conditioning on the whole past.

**Itô's lemma in its own filtration:**
```math
\boxed{\;df(t,X_t)=\Big[\partial_tf+\frac{\hat e(t,X_t)-X_t}{1-t}\,\partial_xf+\tfrac12\partial_{xx}f\Big]dt+\partial_xf\,dW_t .\;}
```
In terms of $`dX`$ it is again $`df=f_t\,dt+f_x\,dX+\frac12f_{xx}\,dt`$.

**Symmetric example:** $`e_{1,2}=\pm a`$ and $`p_1=p_2=\frac12`$:
```math
\hat e(t,x)=a\tanh\!\Big(\frac{ax}{1-t}\Big),\qquad dX_t=\frac{a\tanh\!\big(\frac{aX_t}{1-t}\big)-X_t}{1-t}\,dt+dW_t .
```
Early on, $`\tanh\approx0`$ and the process is undecided. As $`t\to1`$, the $`\tanh`$ saturates and the process commits to whichever end it is closer to. The "decision" is made gradually, through the posterior.


## Prompt 7

**Zvi:** Now suppose I want the stochastic process to be Brownian motion that starts at the origin at time 0, but whose position at time 1 is uniformly distributed on $`[-1,1]`$. Call this process a Brownian uniform bridge $`BU(t)`$.

**Claude:**

**Definition.** The Brownian uniform bridge is Brownian motion conditioned so that its position at time 1 is uniform on $`[-1,1]`$:
```math
BU(t)=B_t-tB_1+t\,U,\qquad U\sim\mathrm{Unif}[-1,1]\ \text{independent of }B .
```
Given $`U=u`$, it is a Brownian bridge from $`0`$ to $`u`$. By construction, $`BU(0)=0`$ and $`BU(1)=U`$.

**Stochastic differential equation in its own filtration** (the continuous version of the previous answer):
```math
dBU_t=\frac{\hat u(t,BU_t)-BU_t}{1-t}\,dt+dW_t,
```
where $`\hat u(t,x)=\mathbb E[U\mid BU_t=x]`$. Since $`BU_t\mid U=u\sim\mathcal N(tu,\,t(1-t))`$, the posterior of $`U`$ given $`BU_t=x`$ is a **truncated normal**: $`\mathcal N\big(\frac xt,\frac{1-t}{t}\big)`$ restricted to $`[-1,1]`$. Hence
```math
\hat u(t,x)=m+s\,\frac{\phi(\alpha)-\phi(\beta)}{\Phi(\beta)-\Phi(\alpha)},\qquad m=\frac xt,\ \ s=\sqrt{\tfrac{1-t}{t}},\ \ \alpha=\frac{-1-m}{s},\ \ \beta=\frac{1-m}{s}.
```
Here $`\phi`$ and $`\Phi`$ are the standard normal density and distribution function. Equivalently, the drift is $`\partial_x\log h`$ with $`h(t,x)=\frac12\int_{-1}^1\frac{\varphi_{1-t}(y-x)}{\varphi_1(y)}dy`$.

**Qualitative behaviour.** Near $`t=0`$ the drift is weak, and the process looks like Brownian motion. As $`t\to1`$, the process is pulled into $`[-1,1]`$, but not toward a single point. Deep inside the interval, $`\hat u\approx x/t`$, so the drift is about $`x/t`$ and stays bounded; it does not blow up like the $`\frac{e-x}{1-t}`$ of a single bridge. Only paths near or beyond $`\pm1`$ are pushed back hard.

![Two panels of six random paths: on the left all paths return to zero at t = 1; on the right they end at scattered points between -1 and 1.](fig/prob-stochastic-integration-p07-1.svg)

*Figure 1. Left: Brownian bridges B$`_t`$ − tB$`_1`$, which return to 0 at t = 1. Right: the dialogue's Brownian uniform bridge, (B$`_t`$ − tB$`_1`$) + tU with U uniform on [−1, 1], which starts at 0 and ends at a uniformly random point.*


## Prompt 8

**Zvi:** Can you compute the expectation $`\mathbb{E}[BU(t)]`$ of the Brownian uniform bridge at time $`0<t<1`$?

**Claude:**

Since $`BU(t)=(B_t-tB_1)+tU`$, the bridge part has mean $`0`$, and $`\mathbb E U=0`$:
```math
\mathbb E[BU(t)]=0+t\,\mathbb E[U]=0\qquad(0<t<1).
```
More generally, for an endpoint with mean $`\mu`$, $`\mathbb E[X_t]=t\mu`$: the mean moves on a straight line from $`0`$ to $`\mu`$.


## Prompt 9

**Zvi:** Can you compute the variance $`\operatorname{Var}[BU(t)]`$ of the Brownian uniform bridge at time $`0<t<1`$?

**Claude:**

The bridge part $`B_t-tB_1`$ is independent of $`U`$, so the variances add:
```math
\mathrm{Var}[BU(t)]=\underbrace{t(1-t)}_{\text{bridge}}+\underbrace{t^2\mathrm{Var}\,U}_{\text{endpoint}}=t(1-t)+\frac{t^2}{3}=t-\frac23t^2 .
```
At $`t=0`$ it is $`0`$, and at $`t=1`$ it is $`\frac13=\mathrm{Var}\,U`$. The derivative $`1-\frac43t`$ vanishes at $`t=\frac34`$, so the variance peaks there at $`\frac38`$ and then shrinks slightly to $`\frac13`$. Unlike the ordinary bridge, it does not collapse at the end, because the uniform endpoint keeps spread $`1/3`$.

![Three curves on [0,1]: a straight dashed line, a symmetric arch, and an orange arch peaking at t = 0.75.](fig/prob-stochastic-integration-p09-1.svg)

*Figure 2. Variances computed in the dialogue: the uniform bridge's variance t(1 − t) + t²/3 peaks at 3/8 when t = 3/4 and ends at 1/3, the variance of the uniform endpoint, instead of collapsing to 0 like the ordinary bridge.*


## Prompt 10

**Zvi:** Can you compute the moment generating function $`M(BU(t))`$?

**Claude:**

By independence of the bridge part (Gaussian with variance $`t(1-t)`$) and $`tU`$:
```math
M_{BU(t)}(s)=\mathbb E\big[e^{s\,BU(t)}\big]=e^{\frac{s^2t(1-t)}2}\cdot\mathbb E\big[e^{stU}\big]
=\boxed{\;e^{\frac{s^2t(1-t)}2}\,\frac{\sinh(st)}{st}\;}\qquad(s\neq0),
```
with $`M(0)=1`$. Here I used $`\mathbb E e^{\theta U}=\frac{\sinh\theta}{\theta}`$ for $`U\sim\mathrm{Unif}[-1,1]`$.

**Checks:**
- Expanding to second order: $`\frac{\sinh x}{x}=1+\frac{x^2}{6}+\dots`$, so $`M(s)=1+\frac{s^2}{2}\big(t(1-t)+\frac{t^2}{3}\big)+O(s^4)`$. This gives mean $`0`$ and the variance from before. ✓
- At $`t=1`$: $`M=\frac{\sinh s}{s}`$, the uniform distribution. At $`t\to0`$: $`M\to1`$, the point mass at $`0`$. ✓

The density of $`BU(t)`$ is the convolution of $`\mathcal N(0,t(1-t))`$ with $`\mathrm{Unif}[-t,t]`$:
```math
f_t(x)=\frac{1}{2t}\Big[\Phi\Big(\frac{x+t}{\sqrt{t(1-t)}}\Big)-\Phi\Big(\frac{x-t}{\sqrt{t(1-t)}}\Big)\Big].
```


## Prompt 11

**Zvi:** Can you generalize the Brownian uniform bridge to any stochastic process that starts from the origin and ends at time 1 with a general continuous distribution $`f`$ with generating function $`M_f`$?

**Claude:**

**General construction.** For any law $`f`$ with generating function $`M_f`$, let $`Y\sim f`$ be independent of $`B`$, and set
```math
X_t=B_t-tB_1+t\,Y,\qquad 0\le t\le1 .
```
This is Brownian motion from $`0`$ conditioned to have $`X_1\sim f`$: a mixture of bridges. The uniform case is $`Y\sim\mathrm{Unif}[-1,1]`$.

**Distribution at time $`t`$:**
```math
\boxed{\;M_{X_t}(s)=e^{\frac{s^2t(1-t)}{2}}\,M_f(st)\;},\qquad f_t(x)=\int f(y)\,\varphi_{t(1-t)}(x-ty)\,dy .
```
In cumulants this is especially clean: $`\kappa_1=t\,\kappa_1(f)`$, $`\kappa_2=t(1-t)+t^2\kappa_2(f)`$, and $`\kappa_n=t^n\kappa_n(f)`$ for $`n\ge3`$. In particular, the mean is $`t\mu_f`$ and the variance is $`t(1-t)+t^2\sigma_f^2`$.

**Stochastic differential equation and Itô's lemma.** In its own filtration,
```math
dX_t=\frac{\mathbb E[Y\mid X_t]-X_t}{1-t}\,dt+dW_t .
```
The posterior of $`Y`$ given $`X_t=x`$ is proportional to $`f(y)\exp\!\big(-\frac{(x-ty)^2}{2t(1-t)}\big)`$. Equivalently, the drift is $`\partial_x\log h(t,x)`$ with
```math
h(t,x)=\int\frac{f(y)}{\varphi_1(y)}\,\varphi_{1-t}(y-x)\,dy,
```
and Itô's lemma reads $`df=\big[f_t+b\,f_x+\frac12f_{xx}\big]dt+f_x\,dW`$.

**Optimality: the Föllmer process.** Among *all* processes that start at $`0`$, end with law $`f`$ at time $`1`$, and have the form $`dX=b\,dt+dW`$, this mixture of bridges has the smallest relative entropy with respect to Wiener measure. That entropy equals $`D(f\,\|\,\mathcal N(0,1))`$ (Föllmer 1985). In words: it is the most Brownian way to reach the distribution $`f`$. Diffusion-model samplers in machine learning are built on exactly this kind of process.


## Prompt 12

**Zvi:** Now suppose both ends of the bridge have the same distribution $`f`$, i.e., at time 0 the process starts at a position distributed according to $`f`$, and at time 1 its position is again distributed according to $`f`$, but in between the process behaves like Brownian motion.

**Claude:**

Here there is a genuine choice to make. **The two marginals do not determine the process**: you must also specify how the starting point and the endpoint are coupled. Two natural choices follow.

**Option A: independent ends.** Let $`X_0,X_1`$ be i.i.d. with law $`f`$, and run a Brownian bridge between them:
```math
X_t=(1-t)X_0+tX_1+\big(B_t-tB_1\big).
```
Then
```math
M_{X_t}(s)=M_f\big((1-t)s\big)\,M_f(ts)\,e^{\frac{s^2t(1-t)}{2}},\qquad
\mathrm{Var}\,X_t=\big((1-t)^2+t^2\big)\sigma_f^2+t(1-t).
```
**A pretty special case.** If $`f=\mathcal N(0,\frac12)`$, then $`\mathrm{Var}\,X_t=\frac12`$ for all $`t`$, and
```math
\mathrm{Cov}(X_s,X_t)=\tfrac12-\tfrac12|t-s| .
```
The process is **stationary** and has the law of the **Slepian process** $`\frac{1}{\sqrt2}(B_{t+1}-B_t)`$, normalised Brownian increments over a sliding unit window. For other $`f`$ the intermediate marginals differ from $`f`$: the variance dips in the middle if $`\sigma_f^2>\frac12`$, and rises if $`\sigma_f^2<\frac12`$.

**Option B: the Schrödinger bridge (the most Brownian process).** Among all processes with $`X_0\sim f`$, $`X_1\sim f`$, choose the one closest in relative entropy to Brownian motion started from $`f`$. This is **Schrödinger's problem** (1931). The solution is a Markov $`h`$-transform of Brownian motion whose endpoint coupling is the entropic optimal transport plan
```math
\pi(x,y)=a(x)\,a(y)\,\varphi_1(y-x),
```
where the potential $`a`$ is fixed by the marginal condition $`\int\pi(x,y)\,dy=f(x)`$. By symmetry the same $`a`$ appears twice. Given the ends, the path is again a Brownian bridge.

**Gaussian example.** With $`f=\mathcal N(0,\sigma^2)`$ the coupling is Gaussian, with
```math
\mathrm{Cov}(X_0,X_1)=c=\frac{\sqrt{1+4\sigma^4}-1}{2},
```
so
```math
\mathrm{Var}\,X_t=\big((1-t)^2+t^2\big)\sigma^2+2t(1-t)\,c+t(1-t).
```
For $`\sigma^2=\frac12`$, $`c=\frac{\sqrt2-1}{2}\approx0.21`$: the ends are *positively correlated*, unlike Option A, because staying near your starting point is cheaper for Brownian motion than travelling.

**Summary.** "Starts with $`f`$, ends with $`f`$, Brownian in between" is a family of processes. Option A is the simplest. Option B is the canonical one: the stochastic version of optimal transport, and the basis of modern Schrödinger-bridge methods in machine learning.
