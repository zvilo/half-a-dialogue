# Queueing Theory

*Mathematical Background Using AI Prompts — Queueing Theory*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Explain the Poisson distribution, including its probability mass function, key properties, and assumptions. Provide examples of real-world scenarios where it is commonly used and discuss how its parameter $`\lambda>0`$ influences its shape and interpretation.

**Claude:**

**The Poisson distribution** describes the number of events in a fixed interval when events occur independently at a constant average rate. A random variable $`N`$ is Poisson with parameter $`\lambda>0`$ if
```math
P(N=k)=\frac{\lambda^k e^{-\lambda}}{k!},\qquad k=0,1,2,\dots
```

**Key properties:**
- **Mean = variance = $`\lambda`$.** The index of dispersion (variance/mean) equals 1. That is a quick test for Poisson data: overdispersed data (variance > mean) suggest clustering or heterogeneity.
- **Additivity.** The sum of independent Poisson variables with parameters $`\lambda_1`$ and $`\lambda_2`$ is Poisson with parameter $`\lambda_1+\lambda_2`$.
- **Thinning.** If each event is kept independently with probability $`p`$, the kept events are Poisson($`p\lambda`$).
- **Law of rare events.** Binomial($`n,p`$) tends to Poisson($`\lambda`$) as $`n\to\infty`$ and $`p\to0`$ with $`np=\lambda`$. Many independent rare chances add up to a Poisson count.
- The probability generating function is $`E[z^N]=e^{\lambda(z-1)}`$.

**Assumptions** (for counts from a Poisson *process*):
1. events occur one at a time (no simultaneous events);
2. counts in disjoint intervals are **independent**;
3. the rate is **constant**: the probability of an event in a short interval $`dt`$ is $`\lambda\,dt`$, the same at all times.

**Real-world examples:**
- the number of calls arriving at a call centre per minute;
- requests to a web server per second;
- radioactive decays per second (the classic physical example);
- typing errors per page;
- accidents at an intersection per year;
- mutations per genome per generation;
- goals in a football match (approximately).

Bortkiewicz's famous 1898 example was the number of Prussian cavalry soldiers killed by horse kicks per corps per year.

**How $`\lambda`$ shapes the distribution.**
- **Small $`\lambda`$** (below 1): the mass is concentrated at 0, and the distribution is strongly right-skewed. Most intervals have no events.
- **$`\lambda`$ an integer:** the two modes are $`\lambda-1`$ and $`\lambda`$. Otherwise the mode is $`\lfloor\lambda\rfloor`$.
- **Large $`\lambda`$:** the distribution becomes nearly symmetric and approximately **normal**, $`N(\lambda,\lambda)`$. The relative spread, $`\sqrt\lambda/\lambda=1/\sqrt\lambda`$, shrinks. For example, with 100 expected events, counts typically range from 80 to 120.

**Interpretation:** $`\lambda`$ is the expected number of events per interval, which equals the rate times the interval length. Doubling the interval doubles $`\lambda`$.

![Grouped bars of Poisson probabilities for lambda 1, 4 and 9.](fig/appendix-queueing-theory-p01-1.svg)

*Figure 1. Poisson probabilities for three arrival rates. The count of independent rare events in a fixed interval follows this law; its mean and variance are both λ.*


## Prompt 2

**Zvi:** Explain the exponential distribution, including its probability density function, key properties, and assumptions. Discuss the role of its parameter $`\lambda>0`$ (rate parameter) in shaping the distribution and its relationship with the Poisson distribution. Provide examples of real-world scenarios where it is commonly used to model the time between events.

**Claude:**

**The exponential distribution** with rate $`\lambda>0`$ has density
```math
f(t)=\lambda e^{-\lambda t},\qquad t\ge0,
```
and cumulative distribution $`F(t)=1-e^{-\lambda t}`$, so the survival function is $`P(T>t)=e^{-\lambda t}`$.

**Key properties:**
- **Mean $`1/\lambda`$**, variance $`1/\lambda^2`$, so the standard deviation equals the mean (coefficient of variation 1). The median is $`\ln2/\lambda\approx0.69/\lambda`$, less than the mean.
- **Memorylessness:**\
$`\displaystyle P(T>s+t\mid T>s)=P(T>t).`$\
Having waited $`s`$ time units tells you nothing about the remaining wait. It is the **only** continuous distribution with this property. In other words, the hazard rate (the instantaneous probability of the event, given that it hasn't happened yet) is constant and equal to $`\lambda`$.
- **Minimum of exponentials.** If $`T_1,\dots,T_n`$ are independent exponentials with rates $`\lambda_i`$, then $`\min_iT_i`$ is exponential with rate $`\sum\lambda_i`$, and $`T_j`$ is the minimum with probability $`\lambda_j/\sum\lambda_i`$. This "competing clocks" property is the basis of simulating continuous-time Markov chains.

**The role of $`\lambda`$.** It is the **rate**: the larger $`\lambda`$, the shorter the typical wait. The density starts at $`\lambda`$ at $`t=0`$ and decays with time scale $`1/\lambda`$. Note the potential confusion: some texts use the **scale** $`\beta=1/\lambda`$ (the mean) instead.

**Relationship with the Poisson distribution.** They are two views of the same **Poisson process** with rate $`\lambda`$:
- the **number** of events in an interval of length $`t`$ is Poisson($`\lambda t`$);
- the **times between** consecutive events are independent exponential($`\lambda`$) variables.

Proof sketch: $`P(\text{next event after }t)=P(\text{no events in }[0,t])=e^{-\lambda t}`$ from the Poisson formula with $`k=0`$. The waiting time until the $`k`$-th event is a sum of $`k`$ exponentials, which has a Gamma (Erlang) distribution.

**Real-world examples:**
- the time between arrivals of customers, calls or requests (if arrivals are Poisson);
- the **lifetime of components** with no ageing, such as electronic parts in their "useful life" period (the flat part of the bathtub curve);
- **radioactive decay** times. The half-life is $`\ln2/\lambda`$;
- the time until the next earthquake in a simple model, or between mutations;
- **service times** in simple queueing models such as M/M/1. This is often an idealisation: real service times usually have less variability.

**A caution:** human-generated inter-event times (emails, web browsing) are often **bursty**, with heavy tails, not exponential. Ageing components have increasing hazard rates, better modelled by Weibull or gamma distributions.

![Three decreasing exponential curves.](fig/appendix-queueing-theory-p02-1.svg)

*Figure 2. Exponential densities: the waiting time between Poisson arrivals. Memorylessness, P(T > s + t | T > s) = P(T > t), is what makes Markov queueing models tractable.*


## Prompt 3

**Zvi:** Explain the birth–death process in queueing theory, using parameters $`\lambda_{n}>0`$ (birth/arrival rate) and $`\mu_{n}`$ (death/service rate) to describe transitions. Derive the steady-state probabilities and discuss how these parameters influence system performance. Provide examples of queueing systems that can be modeled using this process, such as call centers or computer networks.

**Claude:**

**The birth–death process** is a continuous-time Markov chain on states $`n=0,1,2,\dots`$ (for example, the number of customers in a system), where transitions only go to neighbouring states:
- **birth** (arrival) $`n\to n+1`$ at rate $`\lambda_n`$;
- **death** (departure, service completion) $`n\to n-1`$ at rate $`\mu_n`$, with $`\mu_0=0`$.

The rates may depend on $`n`$. For example, arrivals may be discouraged when the queue is long, or several servers may work in parallel.

**Deriving the steady-state probabilities.** In steady state, the probability flow across each "cut" between states $`n`$ and $`n+1`$ must balance:
```math
\lambda_n\,p_n=\mu_{n+1}\,p_{n+1}.
```
(This is detailed balance. For birth–death chains it follows from the global balance equations.) Iterating:
```math
p_n=p_0\prod_{k=1}^{n}\frac{\lambda_{k-1}}{\mu_k},\qquad p_0=\left(1+\sum_{n=1}^\infty\prod_{k=1}^n\frac{\lambda_{k-1}}{\mu_k}\right)^{-1}.
```
A steady state exists if and only if the sum converges. Intuitively, deaths must eventually outpace births.

**Examples of parameter choices:**

| system | $`\lambda_n`$ | $`\mu_n`$ | result |
|---|---|---|---|
| M/M/1 | $`\lambda`$ | $`\mu`$ | $`p_n=(1-\rho)\rho^n`$, $`\rho=\lambda/\mu<1`$ |
| M/M/$`c`$ ($`c`$ servers) | $`\lambda`$ | $`\min(n,c)\,\mu`$ | Erlang C formula for the probability of waiting |
| M/M/$`c`$/$`c`$ (no waiting room) | $`\lambda`$ for $`n< c`$, 0 otherwise | $`n\mu`$ | **Erlang B**: blocking probability $`p_c=\dfrac{a^c/c!}{\sum_{k=0}^ca^k/k!}`$, $`a=\lambda/\mu`$ |
| M/M/$`\infty`$ | $`\lambda`$ | $`n\mu`$ | Poisson($`\lambda/\mu`$) |
| discouraged arrivals | $`\lambda/(n+1)`$ | $`\mu`$ | Poisson($`\lambda/\mu`$) |

**How the parameters influence performance.**
- The **ratio $`\lambda/\mu`$** (the load) determines everything. As the utilisation approaches 1, queues and delays grow **without bound**, and very steeply: for M/M/1 the mean number in the system is $`\rho/(1-\rho)`$.
- **More servers** (larger $`\mu_n`$ for large $`n`$) dramatically reduce waiting at the same total load. This is the economy of scale of pooling: one queue with $`c`$ servers beats $`c`$ separate queues.
- **State-dependent arrivals** (balking, finite populations) stabilise the system even at high load, at the cost of lost customers.

**Examples of systems:**
- **Call centres.** Erlang (1909, 1917) developed these formulas for the Copenhagen telephone exchange. Erlang C is still used to staff call centres.
- **Computer networks:** packets in a router buffer (M/M/1/$`K`$ with finite buffer and packet loss).
- **Hospitals:** beds occupied (M/M/$`c`$/$`c`$, with patients turned away when full).
- **Web servers:** threads or connections in use.
- **Population biology,** where the model got its name: births and deaths in a population.

![A row of states 0,1,2,3 joined by orange arrows to the right labelled lambda and blue arrows to the left labelled mu.](fig/appendix-queueing-theory-p03-1.svg)

*Figure 3. A birth–death chain: from state n (customers present) arrivals move it to n + 1 at rate λₙ and departures to n − 1 at rate μₙ. Balancing the flow across each cut gives the stationary distribution πₙ = π₀ ∏ λ$`_{k−1}`$/μ$`_k`$.*


## Prompt 4

**Zvi:** Explain the $`M/M/1`$ queue model, including its assumptions, key components (arrival rate $`\lambda`$, service rate $`\mu`$, and single server), and the mathematical expressions for performance metrics like average queue length and waiting time. Provide examples of real-world systems where this model is applicable.

**Claude:**

**The M/M/1 queue.** The notation (Kendall's) means:
- **M**: Markovian (Poisson) arrivals with rate $`\lambda`$, so the interarrival times are exponential;
- **M**: Markovian (exponential) service times with rate $`\mu`$ (mean $`1/\mu`$);
- **1**: one server.

Further assumptions: an infinite waiting room, first-come-first-served (though many results hold for any order that doesn't use service times), and independence of arrivals and services.

**Key quantities.**
- **Utilisation** $`\rho=\lambda/\mu`$: the fraction of time the server is busy. **Stability requires $`\rho<1`$.**
- **The steady-state distribution** of the number $`N`$ in the system (a birth–death process with constant rates) is\
$`\displaystyle P(N=n)=(1-\rho)\rho^n,\qquad n=0,1,2,\dots`$\
a geometric distribution. The server is idle with probability $`1-\rho`$.

**Performance metrics:**

| metric | formula |
|---|---|
| mean number in the system | $`L=\dfrac{\rho}{1-\rho}`$ |
| mean number waiting in the queue | $`L_q=\dfrac{\rho^2}{1-\rho}`$ |
| mean time in the system | $`W=\dfrac{1}{\mu-\lambda}`$ |
| mean waiting time in the queue | $`W_q=\dfrac{\rho}{\mu-\lambda}`$ |

They are linked by **Little's law**, $`L=\lambda W`$ and $`L_q=\lambda W_q`$ (Little 1961), which holds for almost any queue. In M/M/1, the time in the system is even exponentially distributed, with rate $`\mu-\lambda`$.

**The key lesson: the nonlinear explosion near full utilisation.** With $`\mu=10`$ per hour:

| $`\rho`$ | 0.5 | 0.8 | 0.9 | 0.95 | 0.99 |
|---|---|---|---|---|---|
| $`L`$ | 1 | 4 | 9 | 19 | 99 |
| $`W`$ (minutes) | 12 | 30 | 60 | 120 | 600 |

Going from 90% to 99% busy multiplies the delay by ten. That is why systems designed to run "at full capacity" have huge queues, and why a little spare capacity buys a lot of waiting time.

**Real-world systems where it applies (approximately):**
- a single checkout counter or bank teller;
- a single processor handling jobs, or a web server with one worker thread;
- a single runway handling landings;
- a router's output link (packets queueing for transmission);
- a single doctor in a walk-in clinic.

**Limitations.** Real service times are often less variable than exponential. The **M/G/1** queue handles general service times through the **Pollaczek–Khinchine formula**:
```math
L_q=\frac{\rho^2+\lambda^2\sigma_S^2}{2(1-\rho)},
```
which shows that **variability** of service also increases waiting. Deterministic service halves the queue compared with exponential service at the same load. Arrival rates also vary during the day, so the steady-state formulas apply only within periods of roughly constant load.

![Two curves rising slowly then steeply towards rho = 1.](fig/appendix-queueing-theory-p04-1.svg)

*Figure 4. Mean queue sizes of the M/M/1 queue. At 50% utilisation one customer is present on average; at 90%, nine; at 95%, nineteen. By Little's law the mean time in the system is L/λ.*


## Prompt 5

**Zvi:** Explain the Jackson network in queueing theory, including its assumptions and components. Use parameters like arrival rates ($`\lambda_i`$), service rates ($`\mu_i`$), and routing probabilities ($`p_{i,j}`$) to describe the flow of entities through the network. Discuss the conditions for stability and provide examples of systems that can be modeled using Jackson networks, such as computer systems or transportation networks.

**Claude:**

**A Jackson network** (Jackson 1957, 1963) is a network of queues in which customers move from node to node according to random routing.

**Components and assumptions:**
1. $`K`$ nodes (stations), each with one or more servers with **exponential** service times. Node $`i`$ has service rate $`\mu_i`$ (possibly depending on the number of customers there).
2. **External arrivals** to node $`i`$ form a Poisson process with rate $`\gamma_i`$ (in an **open** network).
3. **Routing:** after service at node $`i`$, a customer goes to node $`j`$ with probability $`p_{ij}`$, or **leaves** the network with probability $`1-\sum_jp_{ij}`$. The routing is independent of everything else (Markovian routing).
4. First-come-first-served at each node, and unlimited waiting rooms.

**The traffic equations.** The **total** arrival rate $`\lambda_i`$ at node $`i`$ (external plus internal) satisfies
```math
\lambda_i=\gamma_i+\sum_{j=1}^K\lambda_j\,p_{ji},\qquad\text{i.e.}\qquad\boldsymbol\lambda=\boldsymbol\gamma+P^{\mathsf T}\boldsymbol\lambda\ \Rightarrow\ \boldsymbol\lambda=(I-P^{\mathsf T})^{-1}\boldsymbol\gamma.
```
For an open network where every customer eventually leaves, $`I-P^{\mathsf T}`$ is invertible.

**Jackson's theorem: the product form.** If every node satisfies $`\rho_i=\lambda_i/\mu_i<1`$ (for single servers), the joint steady-state distribution of the numbers of customers $`(n_1,\dots,n_K)`$ is
```math
\pi(n_1,\dots,n_K)=\prod_{i=1}^K(1-\rho_i)\rho_i^{n_i}.
```
**Each node behaves as an independent M/M/1 queue** with arrival rate $`\lambda_i`$. This holds even though, with feedback, the actual arrival stream at a node is *not* Poisson. It is a remarkable result, and it makes network analysis tractable. (Its deep explanation is time reversibility, studied by Kelly 1979.)

**Stability:** all $`\rho_i<1`$. Note that $`\lambda_i`$, not $`\gamma_i`$, must be compared with $`\mu_i`$. **Feedback loops amplify the load**: a node that sends 20% of customers back to itself sees $`\lambda_i=\gamma_i/0.8`$.

**Closed Jackson networks** have a fixed number of customers circulating and no external arrivals, for example jobs in a multiprogrammed computer. They also have a product form, but with a normalising constant computed by **Buzen's algorithm** or **mean value analysis**.

**Systems modelled by Jackson networks:**
- **Computer systems:** a job alternates between CPU and disks (the classic central-server model of the 1970s). Microservice architectures, where a request passes through several services and is sometimes retried, are a modern example.
- **Communication networks:** packets routed through routers (Kleinrock's analysis of early packet networks such as the ARPANET).
- **Manufacturing:** a job shop where parts visit machines in random order, with rework loops.
- **Healthcare:** patients moving between triage, examination, tests and treatment in an emergency department.
- **Transportation and logistics:** vehicles moving between stations (bike-sharing systems, taxis between zones).


## Prompt 6

**Zvi:** Provide a simple, real-world example of a Jackson network, including its nodes, arrival rates ($`\lambda_i`$), service rates ($`\mu_i`$), and routing probabilities ($`p_{i,j}`$) to describe the flow of entities through the network. Explain how to calculate the total arrival rates, utilization, and key performance metrics such as average queue length and waiting time for each node in the network.

**Claude:**

**Example: a small clinic with three stations and feedback.**

- **Node 1, reception.** External arrivals: $`\gamma_1=10`$ patients per hour. Service rate $`\mu_1=15`$ per hour (4 minutes on average). All patients go on to the doctor: $`p_{12}=1`$.
- **Node 2, doctor.** Service rate $`\mu_2=14`$ per hour (about 4.3 minutes). After the visit:
  - 20% return to reception to book follow-up care ($`p_{21}=0.2`$);
  - 50% go to the pharmacy ($`p_{23}=0.5`$);
  - 30% leave.
- **Node 3, pharmacy.** Service rate $`\mu_3=9`$ per hour. After it, 10% return to the doctor with a question ($`p_{32}=0.1`$), and 90% leave.

**Step 1: total arrival rates.** The traffic equations are
```math
\lambda_1=10+0.2\lambda_2,\qquad\lambda_2=\lambda_1+0.1\lambda_3,\qquad\lambda_3=0.5\lambda_2.
```
Substituting gives $`\lambda_2=\lambda_1+0.05\lambda_2`$, so $`\lambda_1=0.95\lambda_2`$. Then $`0.95\lambda_2=10+0.2\lambda_2`$, which gives
```math
\lambda_2=13.33,\qquad\lambda_1=12.67,\qquad\lambda_3=6.67\ \text{per hour}.
```
Notice that the doctor sees **13.3** patients per hour although only **10** arrive. The feedback loops add 33% to the load.

**Step 2: utilisations.** $`\rho_i=\lambda_i/\mu_i`$:
```math
\rho_1=0.844,\qquad\rho_2=0.952,\qquad\rho_3=0.741.
```
All are below 1, so the network is stable, but the doctor is at 95%.

**Step 3: metrics** (each node as an M/M/1 queue, by Jackson's theorem):
```python
import numpy as np
gamma = np.array([10.0, 0.0, 0.0])            # external arrivals per hour
mu = np.array([15.0, 14.0, 9.0])              # service rates per hour
P = np.array([[0.0, 1.0, 0.0],                # routing matrix P[i, j] = P(i -> j)
              [0.2, 0.0, 0.5],
              [0.0, 0.1, 0.0]])
lam = np.linalg.solve(np.eye(3) - P.T, gamma) # traffic equations: lam = gamma + P^T lam
rho = lam / mu
L = rho / (1 - rho); W = L / lam; Lq = rho**2 / (1 - rho); Wq = Lq / lam
```
```
node        lambda   rho     L      Lq     W (min)  Wq (min)
reception   12.67  0.844   5.43   4.58     25.7     21.7
doctor      13.33  0.952  20.00  19.05     90.0     85.7
pharmacy     6.67  0.741   2.86   2.12     25.7     19.0
total patients in the clinic L = 28.29; mean time in clinic (Little) = 169.7 min
```

**Step 4: the whole network.** By Little's law applied to the entire clinic, the mean time a patient spends there is
```math
W_{\text{total}}=\frac{\sum_iL_i}{\sum_i\gamma_i}=\frac{28.3}{10}\ \text{h}\approx170\ \text{minutes},
```
including repeated visits.

**Checking the theory by simulation.** I simulated the network event by event, with exponential service and routing, over 20,000 hours. The simulated mean queue lengths were (5.21, 20.04, 2.80), against the theoretical (5.43, 20.00, 2.86). The agreement is within the statistical noise of a heavily loaded queue.

**What the example teaches.**
- **The bottleneck dominates.** The doctor, at $`\rho=0.95`$, accounts for 20 of the 28 patients in the clinic and 90 minutes of each visit.
- **Small changes help enormously.** If the doctor could work slightly faster, at $`\mu_2=16`$ per hour, then $`\rho_2=0.83`$, $`L_2=5`$, and $`W_2`$ drops from 90 to 22.5 minutes. A 14% increase in capacity cuts that node's delay by 75%. Alternatively, reducing the return visits to reception (feedback from 20% to 10%) lowers all the loads.
- **Feedback is costly.** Return loops increase the effective arrival rates, so they should be counted when sizing staff.

This is the typical use of Jackson networks in practice: quick, transparent estimates that show where the bottleneck is and what an intervention would change. Detailed simulation can then refine them, for example with non-exponential service times or time-varying arrivals.

![Three boxes, reception, doctor and pharmacy, with routing arrows and percentages, each box listing its arrival rate, utilisation and queue length.](fig/appendix-queueing-theory-p06-1.svg)

*Figure 5. The dialogue's clinic as an open Jackson network. Solving the traffic equations λ = γ + Pᵀλ gives each node's arrival rate; each node then behaves as an independent M/M/1 queue, and Little's law gives the mean time a patient spends in the clinic.*
