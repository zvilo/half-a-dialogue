# Queueing Theory

*Probability — Queueing Theory*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain the purpose of queueing theory?

**ChatGPT:**

Suppose a server can finish ten jobs an hour and receives eight. Why should anyone ever wait? Because the two spare slots in a quiet hour cannot be saved for the next burst. Queueing theory asks how the timing of demand and service translates into congestion.

Imagine eight jobs arriving exactly 7.5 minutes apart, each requiring six minutes. Nobody waits. Now let the same eight arrive together at the start of each hour. In order of service they wait $0,6,\ldots,42$ minutes, averaging 21 minutes. The server is busy 80 percent of the time in both experiments.

That difference matters when choosing capacity. A manager may care about the fraction of jobs finished within fifteen minutes, while an engineer needs the probability that a finite buffer overflows. A queueing model connects those questions to quantities we can measure or change, including arrival patterns, service times, staffing and the order of service.

## Prompt 2

**Zvi:** I'd like you to explain the $M/M/1$ queue to me.

**ChatGPT:**

Let us keep the eight arrivals and ten potential completions per hour, but randomize both clocks. The first $M$ means that arrivals form a Poisson process of rate $\lambda$. The second means that service times are independent exponential variables of rate $\mu$, independent of arrivals. The 1 means one server. Assume unlimited waiting room, first come first served, and a server that works whenever a job is present.

The memoryless property lets us keep just the number present, including the customer in service. From state $n$ an arrival takes us to $n+1$ at rate $\lambda$. A completion takes us to $n-1$ at rate $\mu$ only when $n>0$. Even with ten customers present there is just one service clock.

Write $\rho=\lambda/\mu$. In equilibrium, crossings between $n$ and $n+1$ must balance in the two directions. Thus $\lambda\pi_n=\mu\pi_{n+1}$, giving $\pi_n=\pi_0\rho^n$. Normalizing gives

$$
\pi_n=(1-\rho)\rho^n,\qquad n=0,1,\ldots,\quad 0<\lambda<\mu.
$$

At our rates the system is empty 20 percent of the time. Yet the probability of finding at least ten jobs is $0.8^{10}\approx0.1074$. At $\rho\ge1$ the proposed stationary probabilities cannot sum to one. All equilibrium calculations below assume $\rho<1$.

## Prompt 3

**Zvi:** I'd like to know the moment generating function of the number of customers in the system, $L$. Use $s$ as the variable of the generating function, $M(s)=\mathbb{E}[e^{sL}]$.

**ChatGPT:**

I will use $L$ for the random stationary count, so its mean is $\mathbb E[L]$. Multiply each probability by $e^{sn}$ and sum. The exponential weight simply changes the ratio of the geometric series.

$$
M_L(s)=(1-\rho)\sum_{n=0}^{\infty}(\rho e^s)^n
=\frac{1-\rho}{1-\rho e^s},\qquad s<\log(1/\rho).
$$

At the boundary the terms stop decreasing to zero. Beyond it the algebraic fraction no longer represents an expectation. At $s=0$ we get one, as required.

For the mean and variance, differentiate the logarithm $K_L(s)=\log M_L(s)$. Its first derivative is $\rho e^s/(1-\rho e^s)$ and its second is $\rho e^s/(1-\rho e^s)^2$. Hence

$$
\mathbb E[L]=\frac{\rho}{1-\rho},\qquad
\mathrm{Var}(L)=\frac{\rho}{(1-\rho)^2}.
$$

At $\rho=0.8$ the mean is four and the variance is twenty. A queue with a mean of four can easily fluctuate by more than its mean.

## Prompt 4

**Zvi:** I'd like to know the moment generating function of the waiting-plus-service time $W$; you may assume stationarity. Use $s$ as the variable of the generating function, $M(s)=\mathbb{E}[e^{sW}]$.

**ChatGPT:**

Follow a customer arriving in equilibrium. Poisson arrivals see the time-average state probabilities because the arrival rate is the same in every state. If the customer sees $n$ customers ahead, $n+1$ services must finish before departure. The remaining service of the current customer is exponential by memorylessness. Later arrivals join behind our customer.

For one service the MGF is $\int_0^\infty \mu e^{-(\mu-s)t}\,dt=\mu/(\mu-s)$ for $s<\mu$. Conditional on $n$, raise this to the power $n+1$. Averaging gives

$$
M_W(s)=\sum_{n\ge0}(1-\rho)\rho^n
\left(\frac{\mu}{\mu-s}\right)^{n+1}
=\frac{\mu-\lambda}{\mu-\lambda-s},\qquad s<\mu-\lambda.
$$

So $W$ is exponential with rate $\mu-\lambda$. The mixture of many possible numbers of service stages has simplified to a single exponential law.

For our example, the mean stay is half an hour. Six minutes are service on average, leaving 24 minutes of waiting. Waiting alone has a probability $0.2$ of being zero. The total stay has no atom at zero. That distinction matters whenever someone quotes a “waiting time” formula.

## Prompt 5

**Zvi:** Can you write Little's law for generating functions?

**ChatGPT:**

The ordinary law says $\mathbb E[L]=\lambda\mathbb E[W]$. In this queue we can go further. Let $G_L(z)=\mathbb E[z^L]$ be the probability generating function. Then

$$
G_L(z)=M_W(\lambda(z-1)),\qquad
M_L(s)=M_W\big(\lambda(e^s-1)\big).
$$

The first formula holds for $0\le z\le1$ and extends wherever both series converge. To see why, stand at the exit. Who is still there just after our customer leaves? Exactly those who arrived during that customer's stay. Conditional on a stay of length $w$, their count is Poisson with mean $\lambda w$, since later arrivals cannot affect the tagged customer's service or place in line. Its generating function is $e^{\lambda w(z-1)}$.

Why may we identify the post-departure count with the stationary count in distribution? Every upward crossing from $n$ to $n+1$ must eventually be balanced in long-run rate by a downward crossing back to $n$. The first rate is $\lambda\pi_n$. Dividing the second by the total departure rate $\lambda$ gives $\pi_n$.

This is a distributional version of Little's law. The usual mean identity survives in many systems where the argument about who remains at departure fails.

## Prompt 6

**Zvi:** No, I'd like to get an infinite number of equations: one for the mean, one for the variance, i.e., one equation for each moment.

**ChatGPT:**

The cleanest infinite family pairs **factorial moments of the count** with ordinary moments of time. Write $(L)_k=L(L-1)\cdots(L-k+1)$. Differentiating $G_L(z)=M_W(\lambda(z-1))$ at $z=1$ gives

$$
\mathbb E[(L)_k]=\lambda^k\mathbb E[W^k],\qquad k=1,2,\ldots.
$$

For $k=2$, use $L^2=L(L-1)+L$ and subtract the squared mean. This gives the extra term that a direct scaling of variance would miss.

$$
\mathrm{Var}(L)=\lambda\mathbb E[W]+\lambda^2\mathrm{Var}(W).
$$

Even a fixed stay would allow a random number of arrivals. The first term captures that Poisson variation. The second captures variation in the length of the stay. At our rates they contribute $4+16=20$.

For ordinary moments of every order, use the Stirling numbers of the second kind $S(k,j)$, which count partitions of $k$ labeled objects into $j$ nonempty groups. Group the factors in $L^k$ by how many distinct customers they refer to. Then

$$
\mathbb E[L^k]=\sum_{j=1}^k S(k,j)\lambda^j\mathbb E[W^j].
$$

For example, $\mathbb E[L^3]=\lambda\mathbb E[W]+3\lambda^2\mathbb E[W^2]+\lambda^3\mathbb E[W^3]$. With $r=\mu-\lambda$ we have $\mathbb E[W^j]=j!/r^j$, giving $4+96+384=484$. If you prefer cumulants, taking logarithms before differentiating the MGF identity gives the same Stirling sum with cumulants in place of raw moments on both sides.

## Prompt 7

**Zvi:** One of the main criticisms of $M/M/1$ is that it is well concentrated, i.e., it has exponential decay, while in practice many queueing systems have heavy-tailed distributions. Can you elaborate on this behavior?

**ChatGPT:**

The exponential tail is a strong prediction about *additional* delay. In our example $P(W>t)=e^{-2t}$ with time in hours. Among customers still present after one hour, the fraction who will remain another hour is $e^{-2}$. Among those still present after five hours, the prediction is identical. This is a sharper claim than saying the mean is small. In fact the standard deviation of $W$ equals its mean.

Compare a service time $B$ with survival probability $(1+t/b)^{-a}$ for $b>0$ and $1<a<2$. Then

$$
P(B>2t\mid B>t)=\left(\frac{1+t/b}{1+2t/b}\right)^a\longrightarrow 2^{-a}.
$$

For exponential service the same conditional probability tends to zero. A very long job in the power-law model has a substantial chance of lasting at least as long again.

Here is how that affects people behind it. A service lasting $u$ contributes an area $u^2/2$ under its remaining-service curve. Poisson arrivals sample this curve in time. In a stable single-server queue with independent service times, the mean unfinished portion of the job in service, counting idle time as zero, is therefore $\lambda\mathbb E[B^2]/2$. For our power law the mean service is finite but its second moment is infinite. Even with $\lambda\mathbb E[B]<1$, the mean first-come-first-served delay is infinite.

In data I would examine service durations separately from waits. A mixture of quiet and overloaded periods can also produce many long delays. A long queue alone cannot identify which mechanism produced it.

## Prompt 8

**Zvi:** Can you write the differential equation of $M/M/1$?

**ChatGPT:**

Let $p_n(t)=P(L(t)=n)$. Over a short interval of length $h$, a single arrival has probability $\lambda h+o(h)$, and a completion when busy has probability $\mu h+o(h)$. Keeping the gains and losses of probability at each state gives the forward equations

$$
\begin{aligned}
p_0'(t)&=\mu p_1(t)-\lambda p_0(t),\\
p_n'(t)&=\lambda p_{n-1}(t)-(\lambda+\mu)p_n(t)+\mu p_{n+1}(t),\quad n\ge1.
\end{aligned}
$$

For an empty start take $p_0(0)=1$ and all other initial probabilities zero. In particular $p_0'(0)=-\lambda$. A service completion cannot empty an already empty system.

Multiply by $z^n$ and sum. For $G(z,t)=\sum_{n\ge0}p_n(t)z^n$ and $0<z\le1$ we obtain

$$
\partial_t G=\lambda(z-1)G+\mu(z^{-1}-1)(G-p_0).
$$

Subtracting $p_0$ removes the nonexistent service transition at zero. At $z=1$ the right side vanishes, preserving total probability. Differentiating there gives $d\mathbb E[L(t)]/dt=\lambda-\mu(1-p_0(t))$. In steady state this recovers $p_0=1-\rho$. It also shows why the mean alone cannot describe the transient dynamics. We need the chance that the server is idle.

## Prompt 9

**Zvi:** What happens to the queueing system if, instead of the differential equation you wrote, we use the Caputo fractional derivative?

**ChatGPT:**

For $0<\alpha<1$, replace each time derivative on the left by

$$
{}^C D_t^\alpha f(t)=\frac{1}{\Gamma(1-\alpha)}
\int_0^t\frac{f'(v)}{(t-v)^\alpha}\,dv.
$$

Two probability curves with the same present height can now have different derivatives of fractional order because the integral remembers their earlier changes. The coefficients on the right have units of time to the power $-\alpha$. Equivalently, measure time in fixed dimensionless units before comparing orders.

Here is one explicit process realizing these equations. Run the ordinary queue $N(u)$ in operational time $u$. Independently choose an increasing stable process $D(u)$ with stationary independent increments and $\mathbb E[e^{-qD(u)}]=e^{-u q^\alpha}$. Its inverse $E(t)=\inf\{u:D(u)>t\}$ tells us how much operational time has elapsed by physical time $t$. Observe $L_\alpha(t)=N(E(t))$. One shared clock governs arrivals and service.

Why does this work? From $P(E(t)>u)=P(D(u)\le t)$, taking a Laplace transform in $t$ gives $e^{-uq^\alpha}/q$. Differentiating the negative of that expression in $u$ gives the transformed clock density. Hence for row probabilities and ordinary generator $Q$,

$$
\widetilde p_\alpha(q)=q^{\alpha-1}p(0)(q^\alpha I-Q)^{-1}.
$$

Multiplying through yields $q^\alpha\widetilde p_\alpha-q^{\alpha-1}p(0)=\widetilde p_\alpha Q$, precisely the transformed Caputo equations.

A jump of $D$ creates a stretch of physical time during which the queue is frozen. The order of events is preserved. If we start with the equilibrium count law, every fixed-time count still has that law. The time spent waiting for events can nevertheless change drastically.

## Prompt 10

**Zvi:** Can you compute the generating functions of $L$ and $W$ when we use the Caputo fractional derivative?

**ChatGPT:**

Yes, once we specify how to tag a customer. I will use the shared clock above, start the operational queue in equilibrium, and tag a typical **operational arrival**. The count equations alone do not specify a customer's trajectory. Sampling a customer already present at a physical observation time would introduce a different selection rule.

**The count.** Since the independent clock mixes identical one-time equilibrium laws,

$$
G_{L_\alpha}(z)=\frac{1-\rho}{1-\rho z},\qquad
M_{L_\alpha}(s)=\frac{1-\rho}{1-\rho e^s},\quad s<\log(1/\rho).
$$

For a nonstationary initial count the corresponding transform is $\widetilde G_\alpha(z,q)=q^{\alpha-1}\widetilde G_1(z,q^\alpha)$, where the tilde transforms physical or operational time, respectively.

**The customer's stay.** If the operational arrival is at $A$ and the operational stay is $W$, the elapsed physical time is $W_\alpha=D(A+W)-D(A)$. The independent clock has no jump at either of these independently specified endpoints almost surely. Conditional on $A,W$, its increment has Laplace transform $e^{-Wq^\alpha}$. Average over the exponential stay of rate $r=\mu-\lambda$ to obtain

$$
\mathbb E[e^{-qW_\alpha}]=\frac{r}{r+q^\alpha},\qquad q\ge0.
$$

In your MGF notation, $M_{W_\alpha}(s)=r/(r+(-s)^\alpha)$ for $s\le0$. For $0<\alpha<1$ it is infinite for every $s>0$. Indeed, the negative derivative of the Laplace transform tends to infinity as $q\downarrow0$, giving infinite mean, and $e^{sW_\alpha}\ge1+sW_\alpha$.

The survival function has transform $q^{\alpha-1}/(q^\alpha+r)$. Inverting gives $P(W_\alpha>t)=E_\alpha(-rt^\alpha)$, where $E_\alpha(x)=\sum_{k\ge0}x^k/\Gamma(1+\alpha k)$. You can check the transform by integrating the series term by term for $q^\alpha>r$ and summing the geometric series.

![Survival probabilities for ordinary and half-order clocks at unit operational rate difference](figures/queue-clock.svg)

*With $r=1$ in normalized units, the half-order curve is $e^t\mathrm{erfc}(\sqrt t)$. At time 4 about 25.54 percent remain under that clock, compared with 1.83 percent under the ordinary clock.*

At $\alpha=1$ we recover the ordinary exponential transform. For smaller orders, how can a finite mean count coexist with an infinite mean stay? The physical arrival process has also slowed. Its expected count by time $t$ is $\lambda\mathbb E[E(t)]=\lambda t^\alpha/\Gamma(1+\alpha)$, obtained by integrating the transformed clock tail above over $u$. Divide by $t$ and the average rate tends to zero. Substituting the operational rate into a physical-time Little's law would mix two clocks. The equilibrium snapshot conceals precisely the change your fractional derivative introduced.

[Dialogue index](README.md)
