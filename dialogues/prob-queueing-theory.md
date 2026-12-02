# Queueing Theory

*Probability — Queueing Theory*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain the purpose of queueing theory?

**Claude:**

Queueing theory is the mathematics of **waiting**. Whenever demand arrives at random and service takes a random amount of time (customers at a bank, packets at a router, jobs on a CPU, calls at a call centre, patients in an emergency room), a queue forms. Queueing theory turns that situation into a stochastic model and asks:

- **How long is the line?** The distribution of the number in the system, $`L`$, or in the queue, $`L_q`$.
- **How long do I wait?** The distribution of the waiting time $`W_q`$ and of the total time in the system $`W`$ (waiting plus service).
- **How busy is the server?** The utilisation $`\rho`$, the probability that the system is idle, and the length of busy periods.
- **When does it blow up?** Stability conditions (typically $`\rho<1`$) and how fast delays grow as $`\rho\to1`$.

**Why it matters.** It started with A. K. Erlang's 1909 work on the Copenhagen telephone exchange: how many trunk lines do you need so that few callers get a busy signal? Today the same mathematics sizes data centres, staffs hospitals, designs network protocols, and sets service-level agreements.

**The main lessons are often counter-intuitive:**
1. **Variability costs, not just load.** Two systems with the same average load can have very different delays. In the Pollaczek–Khinchine formula for the M/G/1 queue, the mean wait grows with the *second moment* of the service time.
2. **Delays explode non-linearly.** In many models the mean delay behaves like $`1/(1-\rho)`$. Going from 80% to 90% utilisation doubles the delay; going from 90% to 95% doubles it again.
3. **Pooling helps.** One shared queue feeding $`c`$ servers beats $`c`$ separate queues.
4. **Some laws hold almost universally.** Little's law, $`\mathbb E[L]=\lambda\,\mathbb E[W]`$, holds under very weak assumptions, whatever the arrival or service distributions.

The notation $`A/S/c`$ (Kendall's notation) names the model: the arrival process, the service distribution and the number of servers. **M** means Markovian (memoryless, exponential), **G** means general, **D** means deterministic.


## Prompt 2

**Zvi:** I'd like you to explain the $`M/M/1`$ queue to me.

**Claude:**

**The model.**
- **Arrivals (first M):** a Poisson process with rate $`\lambda`$, so inter-arrival times are i.i.d. $`\mathrm{Exp}(\lambda)`$.
- **Service (second M):** i.i.d. $`\mathrm{Exp}(\mu)`$ service times, independent of the arrivals.
- **1 server**, unlimited waiting room, first-come-first-served (FCFS).

The key parameter is the **traffic intensity**
```math
\rho=\frac{\lambda}{\mu}\quad(\text{arrival rate} / \text{service rate}).
```

**Why it is tractable.** Thanks to memorylessness, the number in the system $`L(t)`$ is a continuous-time Markov chain on $`\{0,1,2,\dots\}`$, a **birth–death process**: $`n\to n+1`$ at rate $`\lambda`$, and $`n\to n-1`$ at rate $`\mu`$ (for $`n\ge1`$).

**Stationary distribution** (it exists if and only if $`\rho<1`$). The balance equations across the cut between $`n`$ and $`n+1`$ read $`\lambda\pi_n=\mu\pi_{n+1}`$, so
```math
\pi_n=(1-\rho)\rho^n,\qquad n=0,1,2,\dots
```
$`L`$ is **geometric**.

**Performance measures:**
| quantity | formula |
|---|---|
| $`P(\text{server idle})`$ | $`1-\rho`$ |
| $`\mathbb E[L]`$ | $`\dfrac{\rho}{1-\rho}`$ |
| $`\mathrm{Var}(L)`$ | $`\dfrac{\rho}{(1-\rho)^2}`$ |
| $`\mathbb E[L_q]`$ | $`\dfrac{\rho^2}{1-\rho}`$ |
| $`\mathbb E[W]`$ | $`\dfrac{1}{\mu-\lambda}`$ |
| $`\mathbb E[W_q]`$ | $`\dfrac{\rho}{\mu-\lambda}`$ |

Check with Little's law: $`\lambda\,\mathbb E[W]=\lambda/(\mu-\lambda)=\rho/(1-\rho)=\mathbb E[L]`$. ✓.

**Reading the formulas.** Everything blows up like $`1/(1-\rho)`$ as $`\rho\to1`$. At $`\rho=0.9`$ there are on average 9 customers in the system, and at $`\rho=0.99`$ there are 99. The M/M/1 queue is the "hydrogen atom" of queueing theory: simple enough to solve completely, rich enough to show the main phenomena.


## Prompt 3

**Zvi:** I'd like to know the moment generating function of the number of customers in the system, $`L`$. Use $`s`$ as the variable of the generating function, $`M(s)=\mathbb{E}[e^{sL}]`$.

**Claude:**

Since $`L`$ is geometric, $`P(L=n)=(1-\rho)\rho^n`$:
```math
M_L(s)=\mathbb E\!\left[e^{sL}\right]=\sum_{n=0}^{\infty}(1-\rho)\rho^n e^{sn}=\frac{1-\rho}{1-\rho e^{s}},\qquad s< \ln\frac1\rho .
```
The domain matters. $`M_L(s)`$ is finite only for $`s<-\ln\rho`$, and the singularity at $`s=\ln(1/\rho)`$ encodes the exponential tail $`P(L\ge n)=\rho^n`$.

**Moments from it.** Writing $`K_L(s)=\ln M_L(s)=\ln(1-\rho)-\ln(1-\rho e^s)`$:
```math
K_L'(0)=\frac{\rho}{1-\rho}=\mathbb E[L],\qquad K_L''(0)=\frac{\rho}{(1-\rho)^2}=\mathrm{Var}(L).
```

The probability generating function, the more common object for counts, is the same function with $`z=e^s`$:
```math
G_L(z)=\mathbb E[z^L]=\frac{1-\rho}{1-\rho z}.
```

![Grouped bars decaying geometrically for three utilisations.](fig/prob-queueing-theory-p03-1.svg)

*Figure 1. Stationary distribution of the number in an M/M/1 system: geometric, P(L = n) = (1 − ρ)ρⁿ, with generating function (1 − ρ)/(1 − ρz). Its exponential tail is the "too well concentrated" behaviour criticised in prompt 7.*


## Prompt 4

**Zvi:** I'd like to know the moment generating function of the waiting-plus-service time $`W`$; you may assume stationarity. Use $`s`$ as the variable of the generating function, $`M(s)=\mathbb{E}[e^{sW}]`$.

**Claude:**

For FCFS M/M/1 in steady state, an arriving customer sees the stationary distribution (PASTA: Poisson Arrivals See Time Averages), so finds $`n`$ customers ahead with probability $`(1-\rho)\rho^n`$. By memorylessness, the residual service of the customer in service is again $`\mathrm{Exp}(\mu)`$. So the arriving customer's total time is a sum of $`n+1`$ independent $`\mathrm{Exp}(\mu)`$ variables:
```math
\mathbb E\!\left[e^{sW}\mid n\right]=\left(\frac{\mu}{\mu-s}\right)^{n+1}.
```
Averaging over the geometric $`n`$:
```math
M_W(s)=\sum_{n\ge0}(1-\rho)\rho^n\left(\frac{\mu}{\mu-s}\right)^{n+1}
=\frac{(1-\rho)\mu}{\mu-s}\cdot\frac{1}{1-\frac{\lambda}{\mu-s}}
=\frac{\mu-\lambda}{\mu-\lambda-s},\qquad s< \mu-\lambda .
```
So
```math
W\sim\mathrm{Exp}(\mu-\lambda).
```
A geometric number of exponentials is again exponential. The mean is $`1/(\mu-\lambda)`$, and the tail is $`P(W>t)=e^{-(\mu-\lambda)t}`$.

For the waiting time in the queue only, $`W_q`$ has an atom at $`0`$ (with probability $`1-\rho`$, you're served immediately):
```math
M_{W_q}(s)=(1-\rho)+\rho\,\frac{\mu-\lambda}{\mu-\lambda-s}.
```


## Prompt 5

**Zvi:** Can you write Little's law for generating functions?

**Claude:**

Yes, and it is a beautiful result. It is called the **distributional Little's law** (Keilson & Servi 1988; Bertsimas & Nakazato 1995).

**Statement.** Suppose arrivals are Poisson with rate $`\lambda`$, customers leave in the order they arrived (FCFS), and the system is stationary. Then
```math
\boxed{\;G_L(z)=\mathbb E\!\left[z^{L}\right]=\mathbb E\!\left[e^{-\lambda(1-z)W}\right]=M_W\big(\lambda(z-1)\big)\;}
```
and in the moment-generating-function variable, with $`z=e^s`$,
```math
M_L(s)=M_W\!\big(\lambda(e^{s}-1)\big).
```

**Why it holds.** Look at a customer at the moment they depart. Because of FCFS, the customers they leave behind are exactly those who arrived during their sojourn time $`W`$. Given $`W=w`$, that number is $`\mathrm{Poisson}(\lambda w)`$. So the number left behind is a Poisson mixture: $`L\mid W\sim\mathrm{Poisson}(\lambda W)`$. By PASTA and the level-crossing argument, the distribution left behind by departures equals the time-stationary distribution of $`L`$.

**Check on M/M/1:**
```math
M_W(\lambda(z-1))=\frac{\mu-\lambda}{\mu-\lambda-\lambda z+\lambda}=\frac{\mu-\lambda}{\mu-\lambda z}=\frac{1-\rho}{1-\rho z}=G_L(z). \ ✓
```
Taking the first derivative at $`z=1`$ recovers ordinary Little's law: $`\mathbb E[L]=\lambda\mathbb E[W]`$.


## Prompt 6

**Zvi:** No, I'd like to get an infinite number of equations: one for the mean, one for the variance, i.e., one equation for each moment.

**Claude:**

Then differentiate the distributional law $`k`$ times at $`z=1`$. Since $`G_L(z)=\mathbb E\big[e^{-\lambda(1-z)W}\big]`$,
```math
\frac{d^k}{dz^k}G_L(z)\Big|_{z=1}=\mathbb E\big[L(L-1)\cdots(L-k+1)\big],\qquad
\frac{d^k}{dz^k}\mathbb E\big[e^{-\lambda(1-z)W}\big]\Big|_{z=1}=\lambda^k\,\mathbb E[W^k].
```
So you get one equation for every $`k`$, in terms of factorial moments:
```math
\boxed{\;\mathbb E\big[L^{\underline k}\big]=\mathbb E\big[L(L-1)\cdots(L-k+1)\big]=\lambda^k\,\mathbb E\big[W^k\big],\qquad k=1,2,3,\dots\;}
```

**In ordinary moments**, using Stirling numbers of the second kind $`S(k,j)`$ (since $`x^k=\sum_j S(k,j)\,x^{\underline j}`$):
```math
\mathbb E[L^k]=\sum_{j=1}^{k}S(k,j)\,\lambda^j\,\mathbb E[W^j].
```

**The first few:**
- $`k=1`$: $`\mathbb E[L]=\lambda\mathbb E[W]`$. This is ordinary Little's law.
- $`k=2`$: $`\mathbb E[L^2]-\mathbb E[L]=\lambda^2\mathbb E[W^2]`$. Equivalently, for the variance,\
$`\displaystyle \mathrm{Var}(L)=\lambda\,\mathbb E[W]+\lambda^2\mathrm{Var}(W).`$\
This is the law of total variance for the Poisson mixture: Poisson noise plus the variability of $`W`$.
- $`k=3`$: $`\mathbb E[L^3]=\lambda\mathbb E[W]+3\lambda^2\mathbb E[W^2]+\lambda^3\mathbb E[W^3]`$.

**Check on M/M/1.** Here $`\mathbb E[W^k]=k!/(\mu-\lambda)^k`$, so $`\mathbb E[L^{\underline k}]=k!\,\rho^k/(1-\rho)^k`$, which are exactly the factorial moments of the geometric distribution. For the variance: $`\lambda/(\mu-\lambda)+\lambda^2/(\mu-\lambda)^2=\rho/(1-\rho)+\rho^2/(1-\rho)^2=\rho/(1-\rho)^2`$. ✓

**A caution:** these hold under the same assumptions as the distributional law (Poisson arrivals, FCFS or more generally no overtaking, stationarity). Ordinary Little's law ($`k=1`$) needs far less. A useful consequence: $`\mathbb E[L^k]< \infty`$ if and only if $`\mathbb E[W^k]< \infty`$, which becomes relevant for your next question.


## Prompt 7

**Zvi:** One of the main criticisms of $`M/M/1`$ is that it is well concentrated, i.e., it has exponential decay, while in practice many queueing systems have heavy-tailed distributions. Can you elaborate on this behavior?

**Claude:**

The criticism is fair, with one correction to the wording.

**A correction first.** M/M/1 has light (exponential) tails, but it is *not* well concentrated in the sense of fluctuations being small compared with the mean. Its coefficient of variation is
```math
\frac{\sqrt{\mathrm{Var}\,L}}{\mathbb E L}=\frac{\sqrt{\rho}/(1-\rho)}{\rho/(1-\rho)}=\frac{1}{\sqrt\rho}\ \ge 1 ,
```
so the standard deviation is always at least the mean. What M/M/1 has is an **exponentially decaying tail**: $`P(L\ge n)=\rho^n`$ and $`P(W>t)=e^{-(\mu-\lambda)t}`$. All moments are finite, and very long delays are astronomically rare.

**What real systems often show.** Measurements of computer and communication systems repeatedly found **heavy tails**, $`P(X>x)\approx c\,x^{-\alpha}`$:
- **Job and file sizes:** UNIX process lifetimes, web file sizes and transfer durations are approximately Pareto, often with $`1< \alpha<2`$ (Crovella & Bestavros 1997; Harchol-Balter's work on job sizes).
- **Traffic:** Ethernet and web traffic are self-similar with long-range dependence (Leland, Taqqu, Willinger & Wilson 1994). Burstiness persists across time scales instead of averaging out, as Poisson traffic would.

**What heavy tails do to a queue.**
1. **Heavy-tailed service gives a heavier-tailed delay.** For M/G/1 with regularly varying service time, $`P(S>x)\sim x^{-\alpha}`$, the waiting time satisfies (Cohen 1973; Pakes 1975)\
$`\displaystyle P(W_q>x)\sim\frac{\rho}{1-\rho}\cdot\frac{1}{\mathbb E S}\int_x^\infty P(S>u)\,du\ \propto\ x^{-(\alpha-1)} .`$\
The delay tail is **one index heavier** than the service tail.
2. **Moments disappear.** By Pollaczek–Khinchine, $`\mathbb E[W_q]=\lambda\mathbb E[S^2]/(2(1-\rho))`$. If $`1< \alpha\le2`$, then $`\mathbb E[S^2]=\infty`$ and **the mean wait is infinite, even at low load**. By the moment equations from the previous answer, the corresponding moments of $`L`$ are infinite too.
3. **Long-range dependent input changes the shape.** With fractional-Brownian-motion input with Hurst index $`H>1/2`$, the queue tail is Weibull-like, $`\exp(-c\,x^{2-2H})`$ (Norros 1994). That is slower than exponential, and buffers barely help.
4. **Policy matters a lot.** Under FCFS one huge job blocks everyone behind it. Processor sharing, or size-based scheduling (SRPT), isolates small jobs and can restore finite mean response times.

**The light/heavy dichotomy.** For light-tailed service, Cramér–Lundberg theory gives exponential delay tails $`P(W>x)\approx Ce^{-\gamma x}`$, the M/M/1 picture. For subexponential service, "one big job" dominates: a long delay is almost always caused by a single huge service requirement, not by many moderately long ones. That is the principle of a single big jump.


## Prompt 8

**Zvi:** Can you write the differential equation of $`M/M/1`$?

**Claude:**

The transient M/M/1 is a birth–death chain. Let $`p_n(t)=P(L(t)=n)`$. The **Kolmogorov forward (master) equations** are
```math
\begin{aligned}
p_0'(t)&=-\lambda p_0(t)+\mu p_1(t),\\
p_n'(t)&=\lambda p_{n-1}(t)-(\lambda+\mu)p_n(t)+\mu p_{n+1}(t),\qquad n\ge1 .
\end{aligned}
```
In matrix form this is $`\mathbf p'(t)=\mathbf p(t)\,Q`$, where the tridiagonal generator $`Q`$ has $`Q_{n,n+1}=\lambda`$, $`Q_{n,n-1}=\mu`$ and $`Q_{nn}=-(\lambda+\mu\,\mathbf 1_{n\ge1})`$. The solution is $`\mathbf p(t)=\mathbf p(0)e^{tQ}`$.

**As one PDE.** With $`G(z,t)=\sum_n p_n(t)z^n`$, multiplying by $`z^n`$ and summing gives
```math
\boxed{\;\frac{\partial G}{\partial t}=(1-z)\left[\Big(\frac{\mu}{z}-\lambda\Big)G(z,t)-\frac{\mu}{z}\,p_0(t)\right].\;}
```
The boundary term $`p_0(t)`$ comes from the server being idle. It is the only thing that makes the equation non-trivial.

**Stationary check.** Setting $`\partial_tG=0`$ gives $`G=\mu p_0/(\mu-\lambda z)`$. Normalising with $`G(1)=1`$ gives $`p_0=1-\rho`$, so $`G(z)=(1-\rho)/(1-\rho z)`$. ✓

**Transient solution.** In Laplace transform ($`t\to\sigma`$), starting from $`i`$ customers, define
```math
\alpha(\sigma)=\frac{(\lambda+\mu+\sigma)-\sqrt{(\lambda+\mu+\sigma)^2-4\lambda\mu}}{2\lambda}
```
as the root of $`\lambda z^2-(\lambda+\mu+\sigma)z+\mu=0`$ inside the unit disc. Then
```math
\tilde G(z,\sigma)=\frac{z^{\,i+1}-(1-z)\,\dfrac{\alpha^{\,i+1}}{1-\alpha}}{(\lambda+\mu+\sigma)z-\lambda z^2-\mu},\qquad
\tilde p_0(\sigma)=\frac{\alpha(\sigma)^{\,i+1}}{\mu\,(1-\alpha(\sigma))}.
```
The unknown $`\tilde p_0`$ is fixed by requiring the numerator to vanish where the denominator does. Inverting gives the classical Bessel-function formulas (Bailey 1954; Takács). Convergence to the stationary law is **exponentially fast**: the relaxation rate is $`(\sqrt\mu-\sqrt\lambda)^2`$.


## Prompt 9

**Zvi:** What happens to the queueing system if, instead of the differential equation you wrote, we use the Caputo fractional derivative?

**Claude:**

You replace $`\frac{d}{dt}`$ by the Caputo derivative of order $`\beta\in(0,1)`$:
```math
{}^{C}\!D_t^{\beta}p_n(t)=\frac{1}{\Gamma(1-\beta)}\int_0^t\frac{p_n'(u)}{(t-u)^{\beta}}\,du,\qquad
{}^{C}\!D_t^{\beta}\,\mathbf p(t)=\mathbf p(t)\,Q .
```
This is the **fractional M/M/1 queue**, studied for example by Cahoy, Polito & Phoha (2015). It is the queueing analogue of the fractional Poisson process of Laskin (2003) and Mainardi, Gorenflo & Scalas (2004).

**1. Exponentials become Mittag-Leffler functions.** The solution is
```math
\mathbf p(t)=\mathbf p(0)\,E_\beta(Q\,t^\beta),\qquad E_\beta(x)=\sum_{k\ge0}\frac{x^k}{\Gamma(\beta k+1)} .
```
For $`\beta=1`$ this is $`e^{tQ}`$.

**2. It is a random time change.** The fractional system has the same one-time distributions as $`L(\mathcal E_\beta(t))`$. Here $`L`$ is the ordinary M/M/1 process, and $`\mathcal E_\beta`$ is an independent **inverse $`\beta`$-stable subordinator** (Meerschaert, Nane & Vellaisamy 2011). Queue dynamics run in "operational time", and the physical clock occasionally gets **stuck** for long, heavy-tailed periods.

**3. Holding times become heavy-tailed.** In the natural process interpretation (a semi-Markov process, or continuous-time random walk), the time spent in a state with total exit rate $`q`$ satisfies
```math
P(T>t)=E_\beta(-q\,t^\beta)\ \sim\ \frac{t^{-\beta}}{q\,\Gamma(1-\beta)}\quad(t\to\infty) .
```
This tail is so heavy that the mean is infinite. Memorylessness is lost: the system now has memory, and the Caputo kernel $`(t-u)^{-\beta}`$ is exactly that memory.

**4. The stationary distribution does not change.** A time change reorders nothing; it only stretches time. Since $`\mathcal E_\beta(t)\to\infty`$, we still get $`p_n(t)\to(1-\rho)\rho^n`$.

**5. Relaxation becomes a power law.** Exponential convergence becomes $`|p_n(t)-\pi_n|\sim C\,t^{-\beta}`$: slow, ageing dynamics. A queue that starts empty "remembers" this for a very long time.

**6. Arrivals become bursty.** Arrivals are no longer Poisson in real time. The number of arrivals by time $`t`$ grows like $`t^{\beta}`$, not $`t`$, with long silences between bursts.

So the Caputo derivative is one way to answer the criticism from before. It keeps the M/M/1 skeleton (the same geometric distribution of $`L`$) but gives the *time* variables the power-law tails seen in practice.

![Log-scale plot: a straight blue exponential decay and an orange curve that decays fast at first and then much more slowly.](fig/prob-queueing-theory-p09-1.svg)

*Figure 2. Solution of the relaxation equation D$`^α`$x = −x with α = 1 (exponential) and with a Caputo derivative of order 1/2 (a Mittag-Leffler function, here e$`^t`$ erfc √t). The fractional version decays like t$`^{−1/2}`$/√π: long memory and a heavy tail, the effect prompt 9 asks about.*


## Prompt 10

**Zvi:** Can you compute the generating functions of $`L`$ and $`W`$ when we use the Caputo fractional derivative?

**Claude:**

**The generating function of $`L`$.** The Caputo version of the PDE is
```math
{}^{C}\!D_t^{\beta}G(z,t)=(1-z)\left[\Big(\frac{\mu}{z}-\lambda\Big)G-\frac{\mu}{z}p_0(t)\right].
```
The Laplace transform of a Caputo derivative is $`\sigma^\beta\tilde f(\sigma)-\sigma^{\beta-1}f(0)`$. So the transformed equation is the classical one with $`\sigma\mapsto\sigma^\beta`$, multiplied by $`\sigma^{\beta-1}`$:
```math
\boxed{\;\tilde G_\beta(z,\sigma)=\sigma^{\beta-1}\,\tilde G_1(z,\sigma^\beta)
=\sigma^{\beta-1}\,\frac{z^{\,i+1}-(1-z)\,\dfrac{\alpha(\sigma^\beta)^{\,i+1}}{1-\alpha(\sigma^\beta)}}{(\lambda+\mu+\sigma^\beta)z-\lambda z^2-\mu}\;}
```
Here $`\alpha(\cdot)`$ is the root from the previous answer. In the time domain, this is the subordination formula $`G_\beta(z,t)=\int_0^\infty G_1(z,u)\,h_\beta(u,t)\,du`$, where $`h_\beta(\cdot,t)`$ is the density of $`\mathcal E_\beta(t)`$.

**Stationary limit.** As $`\sigma\to0`$, $`\tilde G_\beta\sim\sigma^{-1}(1-\rho)/(1-\rho z)`$, so
```math
G_L(z)=\frac{1-\rho}{1-\rho z},\qquad M_L(s)=\frac{1-\rho}{1-\rho e^{s}} \quad(\text{unchanged}).
```
The next term in the expansion is of order $`\sigma^{\beta-1}`$, which is the $`t^{-\beta}`$ approach to equilibrium.

**The generating function of $`W`$.** A tagged customer needs an amount $`V\sim\mathrm{Exp}(\mu-\lambda)`$ of *operational* time. In real time this takes $`D(V)`$, where $`D`$ is the $`\beta`$-stable subordinator inverse to $`\mathcal E_\beta`$, with $`\mathbb E[e^{-\theta D(u)}]=e^{-u\theta^\beta}`$. Here I use the semi-Markov interpretation, and the customer arrives at a time where $`D`$ is continuous, which holds almost surely. So
```math
\boxed{\;\tilde W_\beta(\theta)=\mathbb E\big[e^{-\theta W_\beta}\big]=\mathbb E\big[e^{-V\theta^\beta}\big]=\frac{\mu-\lambda}{\mu-\lambda+\theta^{\beta}}\;}
\qquad\Longleftrightarrow\qquad P(W_\beta>t)=E_\beta\!\big(-(\mu-\lambda)t^\beta\big).
```
This is the **Mittag-Leffler distribution** (Pillai 1990). Its tail is $`\sim t^{-\beta}/\big((\mu-\lambda)\Gamma(1-\beta)\big)`$, so $`\mathbb E[W_\beta]=\infty`$.

**Note:** the moment generating function $`M_{W_\beta}(s)=\mathbb E[e^{sW_\beta}]`$ is **infinite for every $`s>0`$**. The analogue of your earlier formula $`\frac{\mu-\lambda}{\mu-\lambda-s}`$ only exists as a Laplace transform, $`s=-\theta\le0`$. That is the precise sense in which the fractional queue is heavy-tailed.

**What becomes of Little's law.** The classical identity $`G_L(z)=\tilde W_1(\lambda(1-z))`$ combines with $`\tilde W_\beta(\theta)=\tilde W_1(\theta^\beta)`$ into
```math
G_L(z)=\tilde W_\beta\!\Big(\big(\lambda(1-z)\big)^{1/\beta}\Big).
```
Check: $`\frac{\mu-\lambda}{\mu-\lambda+\lambda(1-z)}=\frac{1-\rho}{1-\rho z}`$. ✓ The ordinary form $`\mathbb E[L]=\lambda_{\text{real}}\mathbb E[W]`$ degenerates to $`0\cdot\infty`$: the long-run arrival rate in real time is $`0`$ (arrivals grow like $`t^\beta`$), while the mean sojourn is infinite. $`\mathbb E[L]=\rho/(1-\rho)`$ stays finite.

*Caveat:* the Caputo equation alone fixes only the one-time distributions $`p_n(t)`$. The statement about $`W_\beta`$ uses the standard process-level interpretation (time change by an inverse stable subordinator). Other processes with the same marginals are possible.
