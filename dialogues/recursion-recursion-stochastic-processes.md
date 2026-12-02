# Recursion and Stochastic Processes

*Recursion and Induction — Recursion and Stochastic Processes*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what a martingale is?

**Claude:**

A martingale is a stochastic process whose expected future value, given everything known up to now, equals its present value: a mathematical model of a fair game.

**Definition (discrete time).** Let $`(\mathcal{F}_n)_{n\ge0}`$ be a filtration, an increasing family of $`\sigma`$-algebras representing the information available at time $`n`$. A sequence of random variables $`(M_n)`$ is a martingale with respect to $`(\mathcal{F}_n)`$ if, for all $`n`$:
1. $`M_n`$ is $`\mathcal{F}_n`$-measurable (it's known at time $`n`$);
2. $`\mathbb{E}|M_n|< \infty`$;
3. $`\mathbb{E}[M_{n+1}\mid\mathcal{F}_n]=M_n`$.

If instead $`\mathbb{E}[M_{n+1}\mid\mathcal{F}_n]\ge M_n`$ it's a *submartingale* (favorable game), and if $`\le`$, a *supermartingale*.

**Examples**
- The simple random walk $`S_n=X_1+\cdots+X_n`$ with $`\mathbb{P}(X_i=\pm1)=\frac12`$.
- $`S_n^2-n`$, for the same walk.
- A gambler's fortune in a fair game, whatever betting strategy they use (as long as the bets are decided from past information).
- Doob's martingale $`M_n=\mathbb{E}[Y\mid\mathcal{F}_n]`$ for an integrable $`Y`$: successive best predictions of $`Y`$.

**Key theorems**
- *Optional stopping:* under suitable conditions, $`\mathbb{E}[M_\tau]=\mathbb{E}[M_0]`$ for a stopping time $`\tau`$, so no strategy of stopping can turn a fair game into a favorable one.
- *Martingale convergence:* an $`L^1`$-bounded martingale converges almost surely.
- *Azuma–Hoeffding inequality:* martingales with bounded increments concentrate around their mean.


## Prompt 2

**Zvi:** Can you explain what the Doob–Meyer decomposition theorem is?

**Claude:**

The Doob decomposition (in discrete time) and its continuous-time extension, the Doob–Meyer decomposition, say that a submartingale can be split uniquely into a martingale and an increasing predictable process.

**Discrete time (Doob).** Any adapted, integrable process $`(Y_n)_{n\ge0}`$ can be written uniquely as
```math
Y_n=Y_0+M_n+A_n,
```
where $`M`$ is a martingale with $`M_0=0`$, and $`A`$ is **predictable** ($`A_n`$ is $`\mathcal{F}_{n-1}`$-measurable) with $`A_0=0`$. Explicitly,
```math
A_n=\sum_{j=1}^{n}\mathbb{E}\big[Y_j-Y_{j-1}\mid\mathcal{F}_{j-1}\big],\qquad M_n=Y_n-Y_0-A_n .
```
$`A`$ collects the predictable "drift", and $`M`$ the unpredictable "noise". $`Y`$ is a submartingale if and only if $`A`$ is non-decreasing.

**Continuous time (Doob–Meyer).** For a right-continuous submartingale of class (D) (a uniform integrability condition), there's a unique decomposition $`Y_t=M_t+A_t`$ with $`M`$ a uniformly integrable martingale and $`A`$ an increasing predictable process with $`A_0=0`$. This was proved by Meyer in the 1960s, completing Doob's discrete result, and it's fundamental for stochastic integration: for a square-integrable martingale $`M`$, applying it to $`M^2`$ gives the predictable quadratic variation $`\langle M\rangle`$, with $`M_t^2-\langle M\rangle_t`$ a martingale.

**Example.** For the simple random walk, $`Y_n=S_n^2`$: $`\mathbb{E}[S_j^2-S_{j-1}^2\mid\mathcal{F}_{j-1}]=\mathbb{E}[2S_{j-1}X_j+X_j^2\mid\mathcal{F}_{j-1}]=1`$, so $`A_n=n`$ and $`M_n=S_n^2-n`$.


## Prompt 3

**Zvi:** Let us consider the following process:
$`X_1, \ldots, X_n`$ are independent and identically distributed random variables such that

```math
\mathbb{P}(X_i = 1) = \mathbb{P}(X_i = -1) = \tfrac{1}{2}.
```

Denote $`S_n = \sum_{i=1}^n X_i`$. Can you compute the Doob–Meyer decomposition of $`S_n^k`$? What is the predictable process, and what is the martingale in the Doob–Meyer decomposition? Please write a specific formula.

**Claude:**

Yes. The key computation is the conditional expected increment. Since $`X_{j}`$ is independent of $`\mathcal{F}_{j-1}`$ and takes values $`\pm1`$,
```math
\mathbb{E}[X_j^i]=\begin{cases}1&i\text{ even},\\0&i\text{ odd}.\end{cases}
```
By the binomial theorem,
```math
\mathbb{E}\big[S_j^k-S_{j-1}^k\mid\mathcal{F}_{j-1}\big]=\sum_{i=1}^{k}\binom{k}{i}S_{j-1}^{\,k-i}\,\mathbb{E}[X_j^i]=\sum_{\substack{2\le i\le k\\ i\text{ even}}}\binom{k}{i}S_{j-1}^{\,k-i}.
```

**The Doob decomposition of $`S_n^k`$** (with $`S_0=0`$):
```math
S_n^k=M_n^{(k)}+A_n^{(k)},
```
```math
A_n^{(k)}=\sum_{j=0}^{n-1}\ \sum_{\substack{2\le i\le k\\ i\text{ even}}}\binom{k}{i}S_j^{\,k-i}\qquad\text{(predictable process)},
```
```math
M_n^{(k)}=S_n^k-A_n^{(k)}=\sum_{j=1}^{n}\Big(S_j^k-S_{j-1}^k-\sum_{i\text{ even}}\binom{k}{i}S_{j-1}^{\,k-i}\Big)\qquad\text{(martingale)}.
```
$`A_n^{(k)}`$ depends only on $`S_0,\dots,S_{n-1}`$, so it's predictable, and $`M^{(k)}`$ is a martingale because each of its increments has conditional expectation zero.

**Remark.** For even $`k`$, all terms of $`A`$ involve even powers of $`S_j`$, so $`A`$ is non-decreasing and $`S_n^k`$ is a submartingale. For odd $`k`$, $`A`$ involves odd powers, so it can decrease, and $`S_n^k`$ is neither a sub- nor a supermartingale.


## Prompt 4

**Zvi:** Can you evaluate the Doob–Meyer decomposition for $`k=2`$, $`k=3`$, and $`k=4`$? Use binomial coefficients in your formula.

**Claude:**

Using $`\binom{k}{i}`$ with even $`i\ge2`$:

**$`k=2`$.** Only $`i=2`$: $`\binom22S_j^0=1`$.
```math
A_n^{(2)}=n,\qquad M_n^{(2)}=S_n^2-n .
```

**$`k=3`$.** Only $`i=2`$: $`\binom32S_j=3S_j`$.
```math
A_n^{(3)}=3\sum_{j=0}^{n-1}S_j,\qquad M_n^{(3)}=S_n^3-3\sum_{j=0}^{n-1}S_j .
```

**$`k=4`$.** $`i=2`$: $`\binom42S_j^2=6S_j^2`$; $`i=4`$: $`\binom44=1`$.
```math
A_n^{(4)}=\sum_{j=0}^{n-1}\Big(\binom42S_j^2+\binom44\Big)=6\sum_{j=0}^{n-1}S_j^2+n,\qquad
M_n^{(4)}=S_n^4-6\sum_{j=0}^{n-1}S_j^2-n .
```

**Check for $`k=3`$:** $`\mathbb{E}[S_{n+1}^3-S_n^3\mid\mathcal{F}_n]=\mathbb{E}[3S_n^2X+3S_nX^2+X^3]=3S_n`$, which matches the increment of $`A^{(3)}`$. ✓

**Expected values.** Taking expectations, since $`\mathbb{E}M_n=0`$: $`\mathbb{E}S_n^2=n`$, $`\mathbb{E}S_n^3=3\sum_{j< n}\mathbb{E}S_j=0`$, and $`\mathbb{E}S_n^4=6\sum_{j< n}j+n=3n^2-2n`$, which agrees with the known fourth moment of the simple random walk.

![Six random paths fluctuating around a horizontal zero line, spreading out over time.](fig/recursion-recursion-stochastic-processes-p04-1.svg)

*Figure 1. Doob–Meyer decomposition for k = 2: S$`_n`$² = n + (S$`_n`$² − n), a predictable increasing part n plus a martingale. Individual paths of M$`_n`$ = S$`_n`$² − n wander widely, but their expected value stays 0; for higher k the predictable part involves sums of lower powers of S$`_j`$.*


## Prompt 5

**Zvi:** Can you write the general formula for a general natural number $`k\in \mathbb{N}`$?

**Claude:**

For general $`k\in\mathbb{N}`$:
```math
S_n^k=M_n^{(k)}+A_n^{(k)},\qquad
A_n^{(k)}=\sum_{m=1}^{\lfloor k/2\rfloor}\binom{k}{2m}\sum_{j=0}^{n-1}S_j^{\,k-2m},
```
and $`M_n^{(k)}=S_n^k-A_n^{(k)}`$. Equivalently, in terms of the "power sums along the path"
```math
\Sigma_n^{(p)}=\sum_{j=0}^{n-1}S_j^{\,p}\qquad(\text{with }\Sigma_n^{(0)}=n),
```
the predictable part is a binomial combination
```math
A_n^{(k)}=\binom{k}{2}\Sigma_n^{(k-2)}+\binom{k}{4}\Sigma_n^{(k-4)}+\binom{k}{6}\Sigma_n^{(k-6)}+\cdots .
```

**Why this is the right general form.** The increment $`\mathbb{E}[S_{j+1}^k-S_j^k\mid\mathcal{F}_j]`$ is a polynomial in $`S_j`$ with coefficients $`\binom{k}{2m}`$, and summing over $`j`$ gives the formula. The structure is a generating identity: for any $`\theta`$, the process $`e^{\theta S_n}/(\cosh\theta)^n`$ is a martingale, and expanding in powers of $`\theta`$ produces martingales built from powers of $`S_n`$; the factor $`\cosh\theta=\sum_m\frac{\theta^{2m}}{(2m)!}`$ is where the even-indexed binomial coefficients come from.


## Prompt 6

**Zvi:** I'd like to have an explicit non-recursive formula for a general natural number $`k\in \mathbb{N}`$. Again, you need to use binomial coefficients.

**Claude:**

Here's an explicit, non-recursive formula with binomial coefficients, with one important caveat about what "explicit" can mean here.

**The formula.**
```math
A_n^{(k)}=\sum_{m=1}^{\lfloor k/2\rfloor}\binom{k}{2m}\sum_{j=0}^{n-1}S_j^{\,k-2m},\qquad
M_n^{(k)}=S_n^k-\sum_{m=1}^{\lfloor k/2\rfloor}\binom{k}{2m}\sum_{j=0}^{n-1}S_j^{\,k-2m}.
```
This is non-recursive in $`k`$: it doesn't refer to decompositions of lower powers.

**The caveat.** The predictable part $`A_n^{(k)}`$ is *path-dependent*: it depends on the whole history $`S_0,\dots,S_{n-1}`$, not only on $`n`$ and $`S_n`$. So there's no formula for $`A_n^{(k)}`$ as a function of $`(n,S_n)`$ alone. For example, $`A_n^{(3)}=3\sum_{j< n}S_j`$ is the area under the path, which varies among paths with the same endpoint. Sums along the path, like $`\sum_jS_j^p`$, are unavoidable.

**What *can* be written in $`(n,S_n)`$ alone: martingale polynomials.** There are polynomials $`H_k(n,s)`$ such that $`H_k(n,S_n)`$ is a martingale with leading term $`s^k`$, discrete analogues of the Hermite polynomials:
```math
H_2=s^2-n,\qquad H_3=s^3-3ns,\qquad H_4=s^4-6ns^2+3n^2+2n .
```
(Check for $`H_3`$: $`\mathbb{E}[(S+X)^3-3(n+1)(S+X)\mid S]=S^3+3S-3(n+1)S=S^3-3nS`$.) They're the coefficients of $`\theta^k/k!`$ in $`e^{\theta s}(\cosh\theta)^{-n}`$. Then $`S_n^k=H_k(n,S_n)+\big(S_n^k-H_k(n,S_n)\big)`$, but the second term is *not* predictable, so this is a different decomposition from Doob's, which is unique.


## Prompt 7

**Zvi:** But for $`i< k`$ we can plug in the formula recursively!

**Claude:**

Yes, you can, and it's worth seeing exactly what it gives, because one of the substitutions is circular and the others are productive.

**The idea.** The decomposition of $`S_n^{p+2}`$ contains $`\binom{p+2}{2}\Sigma_n^{(p)}`$ as its leading term:
```math
S_n^{p+2}=M_n^{(p+2)}+\binom{p+2}{2}\Sigma_n^{(p)}+\binom{p+2}{4}\Sigma_n^{(p-2)}+\cdots,
```
so we can solve for the path sum:
```math
\Sigma_n^{(p)}=\binom{p+2}{2}^{-1}\Big(S_n^{p+2}-M_n^{(p+2)}-\binom{p+2}{4}\Sigma_n^{(p-2)}-\cdots\Big).
```

**Plugging into $`A^{(k)}`$.**
- *The term $`i=2`$ is circular.* $`A^{(k)}`$ contains $`\binom k2\Sigma^{(k-2)}`$, and solving for $`\Sigma^{(k-2)}`$ uses the decomposition of $`S^k`$ itself, giving back $`A^{(k)}=S_n^k-M_n^{(k)}`$: a tautology.
- *The terms $`i\ge4`$ are productive.* $`\Sigma^{(k-4)}`$, $`\Sigma^{(k-6)}`$, … can be replaced using the decompositions of $`S^{k-2}`$, $`S^{k-4}`$, …, which express them through powers of $`S_n`$, lower martingales and still lower path sums. Recursing all the way down to $`\Sigma^{(0)}=n`$ and $`\Sigma^{(1)}`$ eliminates every path sum except the leading one.

**Result.** For each $`k`$,
```math
A_n^{(k)}=\binom{k}{2}\Sigma_n^{(k-2)}+P_k(n,S_n)+\sum_{p< k}c_{k,p}\,M_n^{(p)},
```
where $`P_k`$ is a polynomial and the $`c_{k,p}`$ are rational combinations of binomial coefficients. So the recursion turns all but one path-dependent term into functions of $`(n,S_n)`$ plus martingales. The single remaining path sum $`\Sigma_n^{(k-2)}`$ (or, for small $`k`$, $`\Sigma_n^{(1)}`$) can't be removed: it carries the genuinely path-dependent part of $`A^{(k)}`$. For $`k=4`$, this gives $`A^{(4)}=6\Sigma^{(2)}+n`$, and since $`\Sigma^{(2)}`$ is the leading term, nothing simplifies; for $`k=6`$, the term $`\binom64\Sigma^{(2)}`$ can be rewritten using $`S_n^4-M_n^{(4)}-n`$.

This mirrors what happens in the martingale-polynomial approach: the recursion is how one computes the polynomials $`H_k`$, and the leftover terms are martingales, which is why the identity holds in expectation but isn't the Doob decomposition itself.
