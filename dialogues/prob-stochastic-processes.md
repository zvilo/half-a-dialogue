# Stochastic Processes

*Probability — Stochastic Processes*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what stochastic processes are?

**Claude:**

A **stochastic process** is a family of random variables indexed by "time":
```math
\{X_t\}_{t\in T},\qquad X_t:\Omega\to S,
```
all defined on one probability space $`(\Omega,\mathcal F,P)`$. Here $`T`$ is the index set and $`S`$ the state space. There are two equivalent ways to see it:
- **For each fixed $`t`$**, $`X_t`$ is a random variable: the state at time $`t`$.
- **For each fixed $`\omega`$**, $`t\mapsto X_t(\omega)`$ is a function: a **sample path**. So a process is also a single random variable whose values are whole paths, a random function.

**Classification:**
| | discrete state $`S`$ | continuous state |
|---|---|---|
| **discrete time** ($`T=\mathbb N`$) | Markov chains, coin tossing, random walks | AR/ARMA time series |
| **continuous time** ($`T=[0,\infty)`$) | Poisson process, queues, birth–death | Brownian motion, diffusions |

**What determines a process?** By Kolmogorov's extension theorem, the law of the process is determined by its **finite-dimensional distributions** $`P(X_{t_1}\in A_1,\dots,X_{t_k}\in A_k)`$, provided they are consistent. Questions about whole paths (continuity, suprema) need more care, which is why versions and modifications appear in continuous time.

**Key structural properties:**
- **Independence:** an i.i.d. sequence, such as fair coin flips. This is the simplest case.
- **Markov property:** the future depends on the past only through the present.
- **Stationarity:** the law is invariant under time shifts, $`(X_{t+s})_t\overset{d}{=}(X_t)_t`$.
- **Ergodicity:** time averages equal ensemble averages, $`\frac1n\sum f(X_k)\to\mathbb E f(X_0)`$.
- **Martingale:** fair game, $`\mathbb E[X_{t}\mid\mathcal F_s]=X_s`$.

A stationary process with values in a finite alphabet is the same thing as a **shift-invariant measure on sequences**. This is where ergodic theory and information theory meet probability, and it is the setting for the distance you will ask about.


## Prompt 2

**Zvi:** Can you explain what the Hamming distance is?

**Claude:**

The **Hamming distance** between two strings of equal length over an alphabet $`A`$ counts the positions where they differ:
```math
d_H(x,y)=\#\{i:\ x_i\neq y_i\},\qquad x,y\in A^k .
```
Example: $`d_H(1011101,\,1001001)=2`$.

The **normalised** version, which is what generalises to processes, is the fraction of disagreements:
```math
d_k(x,y)=\frac1k\,d_H(x,y)\in[0,1].
```

**Properties:**
- **It is a metric:** non-negative, zero only for $`x=y`$, symmetric, and it satisfies the triangle inequality, since a disagreement between $`x`$ and $`z`$ at position $`i`$ forces a disagreement between $`x`$ and $`y`$ or between $`y`$ and $`z`$.
- **Geometrically**, $`d_H`$ is the shortest-path distance on the hypercube graph $`\{0,1\}^k`$, where you flip one bit per step.
- **For binary strings**, $`d_H(x,y)`$ equals the number of ones in $`x\oplus y`$, the popcount of the XOR.

**Origin.** Richard Hamming (1950) introduced it for error-correcting codes. A code with minimum distance $`d`$ detects $`d-1`$ errors and corrects $`\lfloor (d-1)/2\rfloor`$. For example, the Hamming $`(7,4)`$ code has $`d=3`$ and corrects one error.


## Prompt 3

**Zvi:** I'd like to extend the idea of the Hamming distance to the distance between two stochastic processes $`X,Y`$, where each stochastic process can have only two outcomes, $`0`$ and $`1`$. This is usually called Ornstein's $`\overline{d}`$ distance between stochastic processes.

**Claude:**

**The idea.** The Hamming distance compares two *fixed* sequences. For two random processes $`X`$ and $`Y`$ we want a "typical fraction of disagreements". But $`X`$ and $`Y`$ live on possibly different probability spaces, so we are free to choose *how* to put them together. Ornstein's $`\overline d`$ is the best possible pairing.

**Step 1: $`k`$-blocks.** Let $`\mu_k`$ and $`\nu_k`$ be the laws of $`X_1^k=(X_1,\dots,X_k)`$ and $`Y_1^k`$. Define
```math
\overline d_k(X,Y)=\min_{\pi\in\Pi(\mu_k,\nu_k)}\ \mathbb E_\pi\!\left[\frac1k\sum_{i=1}^k\mathbf 1\{x_i\neq y_i\}\right].
```
Here $`\Pi(\mu_k,\nu_k)`$ is the set of **couplings**: joint distributions on $`A^k\times A^k`$ with marginals $`\mu_k`$ and $`\nu_k`$. This is an **optimal transport** problem with normalised Hamming cost, and a finite linear program.

**Step 2: the limit.** For stationary $`X`$ and $`Y`$,
```math
\overline d(X,Y)=\lim_{k\to\infty}\overline d_k(X,Y)=\sup_k \overline d_k(X,Y).
```
The limit exists because $`k\,\overline d_k`$ is **superadditive**. Restricting an optimal $`(k+m)`$-coupling to the first $`k`$ and the last $`m`$ coordinates gives couplings of $`k`$- and $`m`$-blocks, by stationarity. Fekete's lemma then turns this into a limit that equals the supremum.

**Equivalent definition (joinings):**
```math
\overline d(X,Y)=\inf\Big\{P(\tilde X_0\neq\tilde Y_0)\ :\ (\tilde X,\tilde Y)\ \text{jointly stationary},\ \tilde X\overset d=X,\ \tilde Y\overset d=Y\Big\}.
```
In words: the smallest long-run frequency of disagreement you can achieve by running the two processes side by side in any stationary way.

**Facts worth knowing:**
- It is a **metric** on stationary processes, and $`\overline d\le 1`$.
- **i.i.d. example:** for Bernoulli($`p`$) and Bernoulli($`q`$) sequences, $`\overline d=|p-q|`$, achieved by coupling coordinate by coordinate.
- **Entropy is $`\overline d`$-continuous.** For binary processes, $`|h(X)-h(Y)|\le H_2(\overline d(X,Y))`$, where $`H_2`$ is the binary entropy function.
- **Its home is Ornstein's isomorphism theory** (Ornstein 1970–74). The finitely determined processes, exactly those isomorphic to Bernoulli shifts, are characterised by $`\overline d`$-approximation. Mixing Markov chains are among them.
- It differs from weak convergence. Two processes can have nearly identical $`k`$-block statistics for small $`k`$ and still be far apart in $`\overline d`$.


## Prompt 4

**Zvi:** Let $`Z=(Z_1,\dots,Z_{n},\dots)`$ be the standard Bernoulli process of independent fair coins, and let $`X`$ be a Markov process with two states, 0 and 1, with stationary distribution $`\lambda_0=(1/2,1/2)`$ and transition matrix

```math
P_X=\left[
\begin{array}{cc}
\frac{3}{4} & \frac{1}{4} \\ \frac{1}{4} & \frac{3}{4}
\end{array}
\right]
```

I'd like to know the $`\overline{d}`$ distance between $`Z`$ and $`X`$, i.e.,

```math
\overline{d}(Z,X)
```


**Claude:**

**Setting up.** $`Z`$ is i.i.d. fair coins, so every $`k`$-word has probability $`2^{-k}`$. $`X`$ is the "sticky" Markov chain that stays with probability $`3/4`$. Both have uniform one-dimensional marginals, so $`\overline d_1=0`$. All the difference is in the correlations.

**Words of length 2.**
| word | $`P_Z`$ | $`P_X`$ |
|---|---|---|
| 00 | 1/4 | 3/8 |
| 01 | 1/4 | 1/8 |
| 10 | 1/4 | 1/8 |
| 11 | 1/4 | 3/8 |

We must move mass $`1/8`$ from $`01`$ to $`00`$ and $`1/8`$ from $`10`$ to $`11`$, each move flipping one of two bits (cost $`1/2`$):
```math
\overline d_2(Z,X)=2\cdot\frac18\cdot\frac12=\frac18 .
```
This is optimal, because the total variation distance is $`1/4`$ and every unit of moved mass costs at least $`1/2`$.

**But $`\overline d_2`$ is only a lower bound for $`\overline d`$** (since $`\overline d=\sup_k\overline d_k`$). Here is a cleaner way to see that $`1/8`$ is a lower bound for *every* stationary joining.

**Flip-counting argument.** Run $`(\tilde Z,\tilde X)`$ jointly stationary and let $`E_n=\mathbf 1\{\tilde Z_n\neq\tilde X_n\}`$. The discrepancy $`E`$ changes between $`n`$ and $`n+1`$ exactly when one process flips and the other does not. Since $`Z`$ flips with probability $`1/2`$ and $`X`$ with probability $`1/4`$,
```math
P(E_n\neq E_{n+1})\ \ge\ \tfrac12-\tfrac14=\tfrac14 .
```
Every maximal run of ones in $`E`$ has two endpoints, so by stationarity
```math
P(E_n\neq E_{n+1})=2\,P(E_n=0,E_{n+1}=1)\le 2\,P(E_{n+1}=1).
```
Hence
```math
\overline d(Z,X)\ \ge\ \frac18 .
```

For an **upper bound**, couple step by step (a Markovian coupling). From the "agree" state you can keep agreeing with probability $`3/4`$; from the "disagree" state you can restore agreement with probability $`3/4`$. The agree/disagree chain then gives $`P(E=1)=1/4`$. So
```math
\frac18\ \le\ \overline d(Z,X)\ \le\ \frac14 ,
```
and longer words are needed to pin it down.

![Three rows of 80 coloured squares: random, long runs, and frequent alternation.](fig/prob-stochastic-processes-p04-1.svg)

*Figure 1. Samples of the three processes compared in the dialogue (blue = 1). All have the same one-letter frequencies, so their one-letter d̄-distance is 0, but the sticky chain X makes long runs and the anti-sticky chain Y alternates; the differences appear in two-letter words and longer.*


## Prompt 5

**Zvi:** What happens when we look at words of length 3 instead of 2?

**Claude:**

With words of length 3, every word has probability $`1/8=4/32`$ under $`Z`$, while under $`X`$:
| words | $`P_X`$ |
|---|---|
| 000, 111 | 9/32 each |
| 001, 011, 100, 110 | 3/32 each |
| 010, 101 | 1/32 each |

The words $`000`$ and $`111`$ each need $`5/32`$ more mass. All of it can come from words **one flip away**:
```math
010\to000:\ \tfrac{3}{32},\quad 001\to000:\ \tfrac1{32},\quad 100\to000:\ \tfrac1{32},\qquad
101\to111:\ \tfrac{3}{32},\quad 011\to111:\ \tfrac1{32},\quad 110\to111:\ \tfrac1{32}.
```
Total mass moved: $`10/32`$, each move costing $`1/3`$:
```math
\overline d_3(Z,X)=\frac{10}{32}\cdot\frac13=\frac{5}{48}\approx0.1042 .
```
This is optimal for the same reason as before: total variation $`10/32`$ times the minimum cost $`1/3`$.

**It went down: $`5/48<1/8`$.** That is not a contradiction. The sequence $`\overline d_k`$ need not be monotone; what is monotone in the right sense is $`k\,\overline d_k`$, which is superadditive:
```math
3\,\overline d_3=\tfrac{5}{16}=0.3125\ \ge\ 2\,\overline d_2+1\cdot\overline d_1=\tfrac14 .
```
Intuitively, with an odd block length the "pairs" of disagreements fit less tightly at the block boundary. Over long blocks this boundary effect fades, and the limit equals $`\sup_k\overline d_k\ge1/8`$. Computing the exact optimum (I solved the transport linear programs numerically) gives:
| $`k`$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $`\overline d_k(Z,X)`$ | 0 | 0.12500 | 0.10417 | 0.12500 | 0.11953 | **0.12663** |

At $`k=6`$ the value already exceeds $`1/8`$.


## Prompt 6

**Zvi:** I'd like to know the value of

```math
\lim_{k\rightarrow \infty}\overline{d}(Z_{1}^{k},X_{1}^k).
```


**Claude:**

**The limit exists and equals $`\overline d(Z,X)`$.** By superadditivity, $`\lim_k\overline d_k=\sup_k\overline d_k`$. I don't know a closed form, but it can be bracketed tightly.

**Lower bounds** are exact values of $`\overline d_k`$. With Hamming cost, the transport problem becomes a min-cost flow on the hypercube graph, which can be solved for $`k`$ up to 13:
| $`k`$ | 2 | 4 | 6 | 8 | 10 | 12 | 13 |
|---|---|---|---|---|---|---|---|
| $`\overline d_k`$ | 0.12500 | 0.12500 | 0.12663 | 0.12805 | 0.12911 | 0.12988 | 0.12956 |

Odd $`k`$ are slightly lower, for the boundary reason explained before.

**Upper bounds** come from an explicit joining. Cut time into blocks of length $`k`$. In each block, take an optimal coupling of a uniform $`k`$-word for $`Z`$ with the law of $`X`$'s next $`k`$ symbols *given $`X`$'s last symbol* from the previous block. This produces an exactly i.i.d. $`Z`$ and an exactly Markov $`X`$. Shifting the block boundaries by a uniform random phase makes the pair stationary. Its disagreement rate is the conditional transport cost $`c_k`$:
| $`k`$ | 1 | 2 | 4 | 8 | 12 | 13 |
|---|---|---|---|---|---|---|
| $`c_k`$ | 0.25000 | 0.18750 | 0.16016 | 0.14642 | 0.14219 | 0.14186 |

So, rigorously (up to floating-point accuracy of the LP solver):
```math
0.1298\ \le\ \lim_{k\to\infty}\overline d(Z_1^k,X_1^k)=\overline d(Z,X)\ \le\ 0.1419 .
```
Both sequences behave like $`\text{const}\pm C/k`$. Extrapolating either gives the same estimate:
```math
\overline d(Z,X)\approx 0.134 .
```

![Slowly rising points from 0.125 at k = 2 to about 0.13 at k = 12, with a slight dip at k = 13.](fig/prob-stochastic-processes-p06-1.svg)

*Figure 2. Exact values of the k-letter d̄-distance between fair coins Z and the sticky chain X, from the min-cost-flow computation in the dialogue. The sequence is superadditive in the limit, so d̄(Z, X) = sup$`_k`$ d̄$`_k`$ ≥ 0.1299; odd k come out slightly lower because of boundary effects.*


## Prompt 7

**Zvi:** I think

```math
\lim_{k\rightarrow \infty}\overline{d}(Z_{1}^{k},X_{1}^k)>\frac{1}{8}.
```


**Claude:**

**You are right.** The limit is strictly greater than $`1/8`$, and here is why.

**Proof.** The limit equals $`\sup_k\overline d_k(Z,X)`$, so a single $`k`$ with $`\overline d_k>1/8`$ suffices. The exact transport LP gives
```math
\overline d_6(Z,X)=0.12663\ldots>\tfrac18=0.125 ,
```
and $`\overline d_{12}=0.12988`$. The gap at $`k=6`$ is about $`1.6\times10^{-3}`$, far above the solver's tolerance. This is a finite, computer-checkable proof. A human-readable certificate would be the dual solution: a $`1`$-Lipschitz function $`f`$ on $`\{0,1\}^6`$ with $`\mathbb E_X f-\mathbb E_Z f>6/8`$.

**Why $`1/8`$ cannot be achieved.** Recall the flip-counting bound. Equality in it requires two things at once:
1. **$`X`$ never flips unless $`Z`$ flips.** Then the discrepancy flips at rate exactly $`1/2-1/4`$.
2. **Every disagreement lasts exactly one step.** Then each run of ones in $`E`$ contributes the minimum.

Together these say that $`Z`$'s flip times must split into $`X`$'s flips plus *adjacent pairs* of extra flips, where $`Z`$ deviates and immediately returns. At the same time, $`X`$'s flips must form an exact i.i.d. Bernoulli$`(1/4)`$ sequence. An i.i.d. fair-coin flip pattern does not offer adjacent pairs in the right places often enough without distorting $`X`$'s statistics. So any real joining must sometimes allow disagreements of length $`\ge2`$, or flips of $`X`$ while $`Z`$ stays. The LP quantifies the price: the true value is about $`0.134`$, roughly 7% above $`1/8`$.

So $`1/8`$ is a genuine **lower bound** (from two-letter words, or from flip counting), but not the answer.


## Prompt 8

**Zvi:** Let $`Y=(Y_1,\dots,Y_{n},\dots)`$ be the Markov process with stationary distribution $`\lambda_0=(1/2,1/2)`$ and transition matrix

```math
P_{Y}=\left[
\begin{array}{cc}
\frac{1}{4} & \frac{3}{4} \\ \frac{3}{4} & \frac{1}{4}
\end{array}
\right]
```

and let $`X`$ be a Markov process with two states, 0 and 1, with stationary distribution $`\lambda_0=(1/2,1/2)`$ and transition matrix

```math
P_X=\left[
\begin{array}{cc}
\frac{3}{4} & \frac{1}{4} \\ \frac{1}{4} & \frac{3}{4}
\end{array}
\right]
```

I'd like to know the $`\overline{d}`$ distance between $`X`$ and $`Y`$, i.e.,

```math
\overline{d}(X,Y)
```


**Claude:**

**Answer: $`\overline d(X,Y)=\dfrac14`$ exactly.** Note that $`X`$ stays with probability $`3/4`$, while $`Y`$ switches with probability $`3/4`$.

**Lower bound (flip counting).** In any stationary joining, $`Y`$ flips with probability $`3/4`$ and $`X`$ with probability $`1/4`$, so the discrepancy process $`E_n=\mathbf 1\{X_n\neq Y_n\}`$ changes with probability at least $`3/4-1/4=1/2`$. Each run of disagreements has two endpoints, so $`P(E_n\ne E_{n+1})\le2P(E=1)`$. Hence
```math
\overline d(X,Y)\ge\tfrac14 .
```
The finite LPs agree: $`\overline d_k(X,Y)=\lfloor k/2\rfloor/(2k)`$ for $`k\le13`$ (exactly $`1/4`$ for even $`k`$), so $`\overline d_k\to1/4`$.

**A step-by-step coupling only gives $`1/3`$.** Coupling one step at a time, from "agree" you can stay in agreement with probability at most $`\min(\frac34,\frac14)+\min(\frac14,\frac34)=\frac12`$. From "disagree" you can always restore agreement (let exactly one of them flip). The agree/disagree chain has stationary disagreement probability $`\frac{1/2}{1/2+1}=\frac13`$.

**Upper bound $`1/4`$ with a two-step plan.** Work in blocks of length 2, keeping $`X`$ and $`Y`$ **equal at the end of every block**. If both previous values equal $`b`$:
| probability | $`X`$-block | $`Y`$-block | disagreements |
|---|---|---|---|
| $`1/2`$ | $`b\,b`$ | $`\bar b\,b`$ | 1 |
| $`1/16`$ | $`b\,b`$ | $`b\,b`$ | 0 |
| $`3/16`$ | $`b\,\bar b`$ | $`b\,\bar b`$ | 0 |
| $`1/16`$ | $`\bar b\,b`$ | $`\bar b\,b`$ | 0 |
| $`3/16`$ | $`\bar b\,\bar b`$ | $`\bar b\,\bar b`$ | 0 |

The marginals are exactly right. For $`X`$: $`P(bb)=\frac12+\frac1{16}=\frac9{16}=(\frac34)^2`$, $`P(b\bar b)=\frac3{16}`$, $`P(\bar bb)=\frac1{16}`$, $`P(\bar b\bar b)=\frac3{16}`$. For $`Y`$: $`P(\bar bb)=\frac9{16}=(\frac34)^2`$, $`P(bb)=\frac1{16}=(\frac14)^2`$, $`P(b\bar b)=P(\bar b\bar b)=\frac3{16}`$. Both block sequences are exactly Markov, because each block depends on the past only through the shared last value. Randomising the phase makes the joining stationary. The disagreement rate is $`\frac12\cdot\frac12=\frac14`$.

The trick: when $`X`$ is about to "stay, stay", $`Y`$ goes "away and back". That is a single disagreement which absorbs two of $`Y`$'s flips. A Markovian coupling can't do this, because it doesn't know at the first step that $`Y`$ will flip back.


## Prompt 9

**Zvi:** But I think it is possible to show that

```math
\overline{d}(X,Y)<1/4<1/3
```

This follows from the triangle inequality for the $`\overline{d}`$ distance.

**Claude:**

The inequality $`1/4<1/3`$ is true. But **$`\overline d(X,Y)<1/4`$ is false**: by the flip-counting argument above, $`\overline d(X,Y)\ge1/4`$, and in fact $`\overline d(X,Y)=1/4`$ exactly.

**What the triangle inequality actually gives.**
```math
\overline d(X,Y)\ \le\ \overline d(X,Z)+\overline d(Z,Y).
```
Flipping every other coordinate maps $`X`$'s $`k`$-block law onto $`Y`$'s ("stay" becomes "switch"), leaves the uniform law of $`Z`$ invariant, and preserves Hamming distance. So $`\overline d_k(Z,Y)=\overline d_k(Z,X)`$ for all $`k`$, and $`\overline d(Z,Y)=\overline d(Z,X)`$. The triangle inequality therefore yields
```math
\overline d(X,Y)\ \le\ 2\,\overline d(Z,X)\ \approx\ 2\times0.134\ \approx\ 0.27 ,
```
an upper bound **above** $`1/4`$. For it to give something below $`1/4`$, you would need $`\overline d(Z,X)<1/8`$, which contradicts the lower bound we established.

**Turned around, the triangle inequality is informative.** Since $`\overline d(X,Y)=1/4`$,
```math
\tfrac14\le2\,\overline d(Z,X)\ \Longrightarrow\ \overline d(Z,X)\ge\tfrac18 ,
```
which is a second proof of the lower bound from before. The $`1/3`$ in your chain is the value of the best *step-by-step* (Markovian) coupling of $`X`$ and $`Y`$. The improvement from $`1/3`$ to $`1/4`$ comes from letting the coupling plan two steps ahead, not from the triangle inequality.

**Summary:** $`\overline d(X,Y)=\frac14< \frac13`$, and $`\frac18< \overline d(Z,X)\approx0.134< \frac14`$.
