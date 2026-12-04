# Stochastic Processes

*Probability — Stochastic Processes*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain what stochastic processes are?

**ChatGPT:**

Imagine a device that prints one bit every second. One device tosses a fresh fair coin each time. A second tosses a single fair coin at startup and prints that same bit forever. Look at any one time and both devices give you a fair bit. Look at two successive times and you can tell the models apart. The chance of a change is $1/2$ for the first and zero for the second.

A stochastic process is a family of random variables $(X_t)_{t\in T}$ defined on a common probability space. Fixing a time gives a random observation. Fixing the outcome of the whole experiment gives a path $t\mapsto X_t$. The joint distributions tell us how observations along that path depend on one another.

Both devices above are stationary. Shifting the observation times together preserves their joint law. Stationarity lets us speak about the frequency of disagreements between two devices without giving the first time on the clock any special role.

## Prompt 2

**Zvi:** Can you explain what the Hamming distance is?

**ChatGPT:**

Write two words of equal length underneath each other and count the columns where their symbols differ. For words $u,v$ of length $k$ this gives

$$
H(u,v)=\sum_{i=1}^k\mathbf 1_{\{u_i\ne v_i\}}.
$$

For example, $00101$ and $01100$ differ in columns 2 and 5. Their distance is two, or $2/5$ if we normalize by word length. The unnormalized distance also counts the minimum number of single-symbol substitutions needed to turn one word into the other.

For three words, each column where $u$ and $w$ differ must contribute a disagreement to at least one of the pairs $(u,v)$ and $(v,w)$. Summing proves the triangle inequality. We will use precisely this coordinate argument after we put probability distributions on the words.

## Prompt 3

**Zvi:** I'd like to extend the idea of the Hamming distance to the distance between two stochastic processes $X,Y$, where each stochastic process can have only two outcomes, $0$ and $1$. This is usually called Ornstein's $\overline{d}$ distance between stochastic processes.

**ChatGPT:**

Yes. A coupling tells us how to run two processes together while preserving each one's law. Take two fair-coin processes. Running them independently gives a mismatch probability of $1/2$ at each time. Giving them the same tosses gives zero. Both are legitimate couplings, and the smaller cost correctly recognizes that the two laws are identical.

For stationary processes on a finite alphabet, Ornstein's distance is

$$
\overline d(X,Y)=\inf_{\text{stationary joint laws}}\mathbb P(X_0\ne Y_0).
$$

Each joint law in the infimum has the specified process marginals. At word length $k$, define $d_k$ by minimizing $\mathbb E[H(U,V)]/k$ over couplings of the two $k$-word laws. It is a finite transportation problem. A coupling of entire processes gives a feasible word coupling, so $d_k\le\overline d$.

The costs per word $k d_k$ are superadditive. Split any coupled word into a prefix and a suffix. Each piece costs at least its own optimum, because both marginal processes are stationary. Thus $\lim_k d_k=\sup_k d_k$, although $d_k$ itself can decrease from one length to the next. This limit equals the stationary distance. To see the reverse bound, concatenate independent optimally paired blocks and randomize the origin uniformly over their length. A fixed window of $m$ symbols crosses a block boundary with probability at most $(m-1)/k$. Any subsequential weak limit as $k$ grows therefore has the required marginals, is stationary, and has mismatch probability $\lim_k d_k$.

## Prompt 4

**Zvi:** Let $Z=(Z_1,\dots,Z_{n},\dots)$ be the standard Bernoulli process of independent fair coins, and let $X$ be a Markov process with two states, 0 and 1, with stationary distribution $\lambda_0=(1/2,1/2)$ and transition matrix

$$

        P_X=\left[
            \begin{array}{cc}
            \frac{3}{4} & \frac{1}{4} \\
            \frac{1}{4} & \frac{3}{4}
            \end{array}
        \right]
    
$$

I'd like to know the $\overline{d}$ distance between $Z$ and $X$, i.e.,

$$

         \overline{d}(Z,X)
     
$$

**ChatGPT:**

The chain $X$ stays put with probability $3/4$ while $Z$ stays put with probability $1/2$. Begin with two observations. The four words in lexical order have probabilities

| Word | $Z$ | $X$ |
|---|---:|---:|
| 00 | $1/4$ | $3/8$ |
| 01 | $1/4$ | $1/8$ |
| 10 | $1/4$ | $1/8$ |
| 11 | $1/4$ | $3/8$ |

Match the overlapping mass at zero cost. Transport $1/8$ from $01$ to $00$ and $1/8$ from $10$ to $11$. Each transfer changes one bit. The cost per word is $1/4$, hence $d_2=1/8$. Optimality follows because at least $1/4$ of the probability must move to a different word.

For the infinite process, overlapping pairs must agree on their shared bits. The two-bit optimum gives a lower bound. A simple upper bound comes from drawing a fresh uniform $U$ at each step. Set the new fair bit to $\mathbf 1_{\{U<1/2\}}$ and the new Markov bit to $\mathbf 1_{\{U<p\}}$, where $p$ is $1/4$ after a zero and $3/4$ after a one. The two thresholds differ by $1/4$, giving a stationary coupling with cost $1/4$ when initialized in equilibrium. Longer words will narrow this interval.

## Prompt 5

**Zvi:** What happens when we look at words of length 3 instead of 2?

**ChatGPT:**

There is a small surprise. The optimum **per bit decreases**. Count the masses in units of $1/32$. Every fair word has mass 4. Each constant Markov word has mass 9, each alternating word has mass 1, and each word with exactly one switch has mass 3.

To transform the fair distribution into the Markov one, $000$ needs five extra units. Take one each from $001$ and $100$ and three from $010$. All five travel one bit flip. Complement every word in this instruction to supply the five units needed by $111$. This uses every surplus and costs ten units. Any transportation must move at least ten units to a different word, so the plan is optimal.

$$
3d_3=10/32,\qquad d_3=5/48<1/8.
$$

The cost per word grew from $1/4$ to $5/16$. Its denominator grew from two bits to three. The two-bit lower bound on the infinite process remains valid because every stationary joining must obey the constraints at **every** length.

## Prompt 6

**Zvi:** I'd like to know the value of

$$

         \lim_{k\rightarrow \infty}\overline{d}(Z_{1}^{k},X_{1}^k).
     
$$

**ChatGPT:**

An exact computable value can be given as a convergent series with an explicit error bound. For each length $k$, let $w$ range over binary words, and let $s(w)$ count internal switches. Form the two masses

$$
p(w)=\frac{3^{k-1-s(w)}}{2\cdot4^{k-1}},\qquad b(w)=2^{-k}.
$$

Define $C_k$ as the maximum of $\sum_w f(w)(p(w)-b(w))$ over integer functions with $f(0^k)=0$ whose values differ by at most one across a single bit flip. Then $d_k=C_k/k$. Indeed, sending probability along edges of the binary cube costs one per edge. A shortest route between two words costs their Hamming distance. Finite minimum-cost flow duality gives the stated potential maximization, and an integer potential attains the maximum because edge lengths are integers. Thus each coefficient below is given entirely by finite arithmetic.

$$
\overline d(Z,X)=\sum_{j=0}^{\infty}\big(d_{2^{j+1}}-d_{2^j}\big),
\qquad 0\le \overline d(Z,X)-d_k\le\frac{1}{2k}.
$$

The series telescopes since $d_1=0$. Doubling the block length gives nonnegative summands by superadditivity. The error bound is specific to these chains. Generate the Markov marginal of each independent optimal block afresh. Couple it to a continuous Markov chain across the block boundary. At the first bit the fresh distribution is fair and the continuing chain requires probability $1/4$ or $3/4$ of one. A shared uniform draw gives disagreement probability $1/4$. Inside the block use the same uniforms for the two transition rules. Equal states stay paired, and unequal states disagree after another step with probability $1/2$. The expected additional cost is therefore at most $\sum_{i\ge0}(1/4)2^{-i}=1/2$ per block. Draw the fair block conditional on the fresh Markov block using the optimal plan. The fair blocks remain independent. Randomizing block phase gives a stationary coupling, or equivalently one can take a stationary limit of time shifts. The coordinate triangle inequality now gives the bound.

At length eight this yields the certified enclosure

$$
0.1280517578125=\frac{1049}{8192}\ \le\ \overline d(Z,X)\
\le\ \frac{1561}{8192}=0.1905517578125.
$$

The endpoints are finite-resolution bounds. The series specifies the limit to arbitrary precision, at a computational cost exponential in the block length or greater.

## Prompt 7

**Zvi:** I think

$$

         \lim_{k\rightarrow \infty}\overline{d}(Z_{1}^{k},X_{1}^k)>\frac{1}{8}.
     
$$

**ChatGPT:**

Yes. Length six suffices for a strict inequality. The table gives a certificate that can be checked using only small integers. Use the first three bits as the row number and the last three as the column, both in binary order. Call the resulting entry $f(w)$.

| |000|001|010|011|100|101|110|111|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|000|0|-1|-1|0|-1|-2|-2|-1|
|001|-1|-2|-2|-1|-2|-1|-1|0|
|010|-1|-2|-2|-1|-2|-3|-3|-2|
|011|-2|-3|-3|-2|-1|-2|-2|-1|
|100|-1|-2|-2|-1|-2|-3|-3|-2|
|101|-2|-3|-3|-2|-1|-2|-2|-1|
|110|0|-1|-1|-2|-1|-2|-2|-1|
|111|-1|-2|-2|-1|0|-1|-1|0|

Flipping any one bit changes the entry by at most one. Hence $f(X)-f(Z)\le H(X,Z)$ for every pair of words. Averaging and dividing by six proves

$$
\overline d(Z,X)\ge
\frac{1}{6}\sum_w f(w)\big(p(w)-1/64\big)
=\frac{389}{3072}
=\frac18+\frac{5}{3072}.
$$

Here is reproducible Python for the finite optima quoted above. The flow uses integer supplies, demands and costs.

~~~python
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

def block_distance(k):
    n = 2**k
    scale = 2 * 4**(k - 1)
    demand = []
    for w in range(n):
        switches = ((w ^ (w >> 1)) % 2**(k-1)).bit_count()
        demand.append(3**(k-1-switches) - scale // n)
    source = np.repeat(np.arange(n), k)
    target = source ^ np.tile(1 << np.arange(k), n)
    edge = np.arange(n*k)
    ones = np.ones(n*k, dtype=int)
    incidence = coo_matrix((np.r_[-ones, ones],
                            (np.r_[source, target], np.r_[edge, edge])),
                           shape=(n, n*k)).tocsr()
    result = linprog(ones, A_eq=incidence, b_eq=demand, method="highs")
    assert result.success
    flow = np.rint(result.x).astype(int)
    f = np.rint(result.eqlin.marginals).astype(int)
    assert min(flow) >= 0 and np.array_equal(incidence @ flow, demand)
    assert max(f[target] - f[source]) <= 1
    assert flow.sum() == f @ demand
    return Fraction(int(flow.sum()), scale*k)

print([str(block_distance(k)) for k in (2, 3, 6, 8)])
~~~

The output is $1/8,\ 5/48,\ 389/3072,\ 1049/8192$. Your conjecture follows already from the displayed six-bit potential. The eight-bit calculation strengthens it.

## Prompt 8

**Zvi:** Let $Y=(Y_1,\dots,Y_{n},\dots)$ be the Markov process with stationary distribution $\lambda_0=(1/2,1/2)$ and transition matrix

$$

        P_{Y}=\left[
            \begin{array}{cc}
            \frac{1}{4} & \frac{3}{4} \\
            \frac{3}{4} & \frac{1}{4}
            \end{array}
        \right]
    
$$

and let $X$ be a Markov process with two states, 0 and 1, with stationary distribution $\lambda_0=(1/2,1/2)$ and transition matrix

$$

        P_X=\left[
            \begin{array}{cc}
            \frac{3}{4} & \frac{1}{4} \\
            \frac{1}{4} & \frac{3}{4}
            \end{array}
        \right]
    
$$

I'd like to know the $\overline{d}$ distance between $X$ and $Y$, i.e.,

$$

         \overline{d}(X,Y)
     
$$

**ChatGPT:**

For these two chains the exact distance is **$1/4$**. First consider their switch indicators at two consecutive times. The probabilities of switching differ by $3/4-1/4=1/2$. In any coupling, the indicators disagree with probability at least $1/2$. When they disagree, at least one of the two paired bits must disagree. If the stationary mismatch probability per bit is $\delta$, the union bound gives $2\delta\ge1/2$.

We can attain this lower bound by coupling every other bit perfectly. Looking two steps ahead, either chain switches its endpoint precisely when exactly one of the two steps switches. The probability is $2(1/4)(3/4)=3/8$ in both chains. Generate a single stationary chain on the even sites with that two-step transition law and let $X$ and $Y$ share it.

Now fill in the middle bit between successive even sites, conditioning on the two endpoints. If the endpoints differ, each possible middle bit requires one stay and one switch. Both conditional laws are fair, so choose the same bit. If the endpoints agree, the probability the middle bit equals them is $9/10$ for $X$ and $1/10$ for $Y$. Compare the path weights $(3/4)^2$ and $(1/4)^2$ to see the ratio nine to one. A common uniform draw gives a mismatch with probability $4/5$ in this case.

Fill the different gaps independently given the shared endpoints, as required by the Markov property. The endpoints agree with probability $5/8$. The mismatch probability is thus $(5/8)(4/5)=1/2$ on odd sites and zero on even sites. A fair random choice of which parity plays the role of even makes the joining stationary under a one-site shift. Its cost is exactly $1/4$.

## Prompt 9

**Zvi:** But I think it is possible to show that

$$

         \overline{d}(X,Y)<1/4<1/3
     
$$

This follows from the triangle inequality for the $\overline{d}$ distance.

**ChatGPT:**

The strict inequality with $1/3$ holds. At $1/4$ we have equality. There is a particularly quick test for any proposed smaller number. Over two steps of observation, the chance of the event “the two bits differ” changes by $1/2$ between the chains. One mismatched coordinate can account for at most one unit of difference in that event indicator. Stationarity therefore requires at least $1/4$ mismatches per coordinate. The even-site construction attains this cost.

What does the triangle through the fair process actually say? Flip every other bit in both paths. This converts a stay into a switch and carries $X$ into a process with the law of $Y$. It preserves the fair independent law and preserves Hamming disagreement at each site. Randomize the parity of the flip to preserve stationarity of the joining. The operation works in both directions, so $\overline d(Z,X)=\overline d(Z,Y)$. Consequently

$$
\frac14=\overline d(X,Y)
\le\overline d(X,Z)+\overline d(Z,Y)
=2\overline d(X,Z).
$$

Your preceding strict lower bound makes the right side **larger** than $1/4$. The triangle leaves room for a more economical coupling directly between $X$ and $Y$. The common even-site chain supplies exactly that coupling.

[Dialogue index](README.md)
