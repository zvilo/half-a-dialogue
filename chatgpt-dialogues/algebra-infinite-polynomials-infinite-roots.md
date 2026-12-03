# Infinite Polynomials with Infinite Roots

*Algebra — Infinite Polynomials with Infinite Roots*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** I am interested in a theory of infinite polynomials with infinitely many roots, for example $\sin(\pi x)$.

**ChatGPT:**

Your example has two descriptions that a polynomial also enjoys. Its Taylor series tells us its coefficients, while Euler's product displays its roots:
$$
\sin(\pi z)=\sum_{j=0}^\infty\frac{(-1)^j(\pi z)^{2j+1}}{(2j+1)!}
=\pi z\prod_{n=1}^\infty(1-z^2/n^2).
$$
The product pairs the roots $n$ and $-n$. On a disk of radius $R$ the deviations of these factors from one sum in absolute value to at most $R^2\sum n^{-2}$. Thus the partial products converge uniformly on every bounded disk. The resulting function is **entire**, meaning complex differentiable throughout the plane. A nonzero entire function has isolated zeros. All the integers are possible, whereas prescribing all the numbers $1/n$ would force the function to vanish identically because they accumulate at zero.

## Prompt 2

**Zvi:** What is a central theorem about entire functions?

**ChatGPT:**

The Weierstrass factorization theorem answers your inverse question. Given nonzero roots $a_j$ tending to infinity, repeated according to their desired multiplicities, one can choose integers $p_j\ge0$ so that a function with precisely those zeros and a zero of order $m$ at the origin has the form
$$
f(z)=z^m e^{g(z)}\prod_j E_{p_j}(z/a_j),\qquad
E_p(w)=(1-w)\exp\left(\sum_{\ell=1}^p w^\ell/\ell\right).
$$
Here $g$ is entire and the empty sum is zero. The exponential cancels the first terms in the series for $\log(1-w)$, making the remaining tail small. The factor $e^g$ explains an important freedom. Both $\sin(\pi z)$ and $e^z\sin(\pi z)$ have the same zeros and the same derivative at zero. Even that normalization leaves room for different functions.

## Prompt 3

**Zvi:** I'd like to connect this with representations of infinite groups.

**ChatGPT:**

Let the additive group $\mathbb R$ act on periodic functions by translation, $(T_t h)(u)=h(u+t)$, with period one. On the Fourier mode $h_n(u)=e^{2\pi inu}$ the action is multiplication by $e^{2\pi int}$. This one-dimensional representation sees the integer frequency $n$. The operator $D=(2\pi i)^{-1}d/du$ has $Dh_n=nh_n$, so the zeros of $\sin(\pi z)$ record its spectrum.

We can even recover the product in finite stages. Restrict $D$ to the modes $1\le |n|\le N$ and take $\det(I-zD^{-1})$ there. Pairing the positive and negative modes gives $\prod_{n=1}^N(1-z^2/n^2)$. The zero mode has to be handled separately, giving the factor $z$. This construction connects the infinite product to actual finite-dimensional determinants and specifies the order of the limit.

## Prompt 4

**Zvi:** What are the Vieta formulas for infinitely many roots?

**ChatGPT:**

Suppose $f(0)=1$ and $f(z)=\prod_j(1-z/a_j)$ with $\sum_j|a_j|^{-1}<\infty$. The coefficient of $z^r$ is $(-1)^r$ times the sum of products of $r$ distinct reciprocal roots. These sums converge absolutely because their absolute values are bounded by $(\sum |a_j|^{-1})^r/r!$. Near zero,
$$
-\frac{f'(z)}{f(z)}=\sum_j\frac{1}{a_j-z}
=\sum_{r\ge0}z^r\sum_j a_j^{-r-1}.
$$
So the ordinary coefficients give elementary symmetric sums, and the logarithmic derivative gives power sums. For sine the unpaired reciprocal integers fail absolute convergence. Grouping opposite roots first gives $\sin(\pi z)/(\pi z)=1-\pi^2z^2/6+\cdots$, hence $\sum_{n\ge1}n^{-2}=\pi^2/6$. Extra exponential factors in a general Weierstrass product contribute additional terms to the logarithmic derivative.

## Prompt 5

**Zvi:** What happens if we replace $f'$ with the fractional derivative?

**ChatGPT:**

We need to choose the fractional derivative and its starting point. For $0<\alpha<1$ take the Caputo derivative based at zero on the positive real axis. If $f(x)=\sum c_jx^j$ is entire, integrating its ordinary derivative against $(x-t)^{-\alpha}/\Gamma(1-\alpha)$ gives
$$
{}^C D^\alpha_0 f(x)=\sum_{j\ge1}c_j\frac{\Gamma(j+1)}{\Gamma(j+1-\alpha)}x^{j-\alpha}.
$$
Thus the reciprocal Vieta sums still appear through $c_j$, now with fractional powers and gamma weights. For a single factor $f(x)=1-x/a$, the negative fractional derivative divided by $f$ is $x^{1-\alpha}/[\Gamma(2-\alpha)(a-x)]$. Even this example has a nonconstant weight. The ordinary logarithmic derivative's clean addition rule for products cannot simply be carried over. As $\alpha$ tends to one the weight returns to one.

## Prompt 6

**Zvi:** Can you find the infinite polynomials with the roots

$$

        f(x)= \lim_{n\rightarrow \infty} \prod_{i=1}^n \left(1-\frac{x}{i^2}\right)
    
$$

**ChatGPT:**

Set $z^2=x$ in Euler's sine product. Then
$$
F_2(x)=\prod_{n\ge1}(1-x/n^2)=\frac{\sin(\pi\sqrt{x})}{\pi\sqrt{x}}
=\sum_{j\ge0}\frac{(-1)^j\pi^{2j}x^j}{(2j+1)!}.
$$
The apparent singularity at zero is removable, with value one. The series shows why the choice of square root makes no difference. The zeros $1,4,9,\ldots$ are simple. Reading the coefficient of $x^2$ gives $\sum_{i<j}1/(i^2j^2)=\pi^4/120$. The restriction $i<j$ matters here. The single sum $\sum n^{-4}$ instead equals $\pi^4/90$.

## Prompt 7

**Zvi:** Can you find the infinite polynomials with the roots

$$

        f(x)= \lim_{n\rightarrow \infty} \prod_{i=1}^n \left(1-\frac{x}{i^3}\right)
    
$$

**ChatGPT:**

Choose $t^3=x$ and $\omega=e^{2\pi i/3}$. Each factor splits into the three factors $1-\omega^jt/n$ for $j=0,1,2$. The reciprocal gamma product
$$
1/\Gamma(1-u)=e^{-\gamma u}\prod_{n\ge1}(1-u/n)e^{u/n}
$$
contains compensating exponentials, and they all cancel across the three directions because $1+\omega+\omega^2=0$. Hence
$$
F_3(x)=\frac{1}{\Gamma(1-t)\Gamma(1-\omega t)\Gamma(1-\omega^2t)}.
$$
Changing the cube root simply permutes the factors. As checks, $F_3(0)=1$, the first zeros are $1,8,27$, and the first two nonconstant coefficients are $-\zeta(3)$ and $(\zeta(3)^2-\zeta(6))/2$.

## Prompt 8

**Zvi:** Can you find the infinite polynomials with the roots

$$

        f(x)= \lim_{n\rightarrow \infty} \prod_{i=1}^n \left(1-\frac{x}{i^4}\right)
    
$$

**ChatGPT:**

Let $t^4=x$. Split each term as $(1-t^2/n^2)(1+t^2/n^2)$ and use the sine product at $t$ and $it$. This yields
$$
F_4(x)=\frac{\sin(\pi t)\sinh(\pi t)}{\pi^2t^2}.
$$
The numerator and denominator both change sign under $t\mapsto it$, so the formula is single-valued in $x$. At zero its limit is one. The terms in $t^2$ cancel when the normalized sine and hyperbolic sine series are multiplied, and the first correction is $-\pi^4t^4/90$. This recovers $\zeta(4)$ from the coefficient of $x$.

## Prompt 9

**Zvi:** Can you find the infinite polynomials with the roots for general $k$

$$

        f(x)= \lim_{n\rightarrow \infty} \prod_{i=1}^n \left(1-\frac{x}{i^k}\right)
    
$$

**ChatGPT:**

For any integer $k\ge2$, choose $t^k=x$ and put $\omega=e^{2\pi i/k}$. The same cancellation gives
$$
F_k(x)=\prod_{j=0}^{k-1}\frac{1}{\Gamma(1-\omega^j t)}.
$$
Indeed the $k$ linear terms at each $n$ multiply to $1-x/n^k$, and the sum of their directions vanishes. A second formula useful for computing coefficients follows by expanding the logarithm at zero:
$$
\log F_k(x)=-\sum_{r\ge1}\frac{\zeta(kr)}{r}x^r,\qquad |x|<1.
$$
The product converges on the entire plane, while this logarithm series encounters the first zero at one. At $k=1$ the ordinary product has divergent reciprocal sum and needs a correction factor.

## Prompt 10

**Zvi:** Can you find the infinite polynomials with the roots for general $k\in \mathbb{Q}$

$$

        f(x)= \lim_{n\rightarrow \infty} \prod_{i=1}^n \left(1-\frac{x}{i^k}\right)
    
$$

**ChatGPT:**

For every real $k>1$, including rational exponents, the ordinary product converges locally uniformly because $\sum n^{-k}$ converges. The logarithmic series above still applies. Rationality can also give a finite identity. For $k=p/q>1$ and $\xi=e^{2\pi i/q}$, multiplying the $q$ rotated copies gives
$$
\prod_{j=0}^{q-1}F_{p/q}(\xi^j x)=F_p(x^q).
$$
This determines the combined product. Taking a $q$th root would incorrectly give each copy the same zeros.

For $0<k\le1$, the original limit is zero at every real $0<x<1$ by $\log(1-u)\le-u$, yet equals one at zero. It cannot represent an entire function. A convergent replacement uses $E_h(x/n^k)$ with $k(h+1)>1$. For $k<0$ the desired zeros accumulate at zero, and for $k=0$ the repeated factor would prescribe infinite multiplicity at one. Neither gives a nonzero entire function with those multiplicities.

## Prompt 11

**Zvi:** Can you find the infinite polynomials with the roots for general $1<k\in \mathbb{Q}$

$$

        f(x)= \lim_{n\rightarrow \infty} \prod_{i=1}^n \left(1-\frac{x^2}{i^{2k}}\right)
    
$$

**ChatGPT:**

With the notation just introduced, your symmetric product is
$$
G_k(x)=F_k(x)F_k(-x)=F_{2k}(x^2).
$$
It has simple roots $\pm n^k$ and only even powers in its series. For $k=3/2$ we get $F_3(x^2)$, so the previous three-gamma formula applies with $t^3=x^2$. Its leading terms are $1-\zeta(3)x^2+(\zeta(3)^2-\zeta(6))x^4/2$. Pairing has a further benefit. This product already converges for $k>1/2$ because $\sum n^{-2k}$ converges, even in cases where the two separate unpaired products require regularization.

## Prompt 12

**Zvi:** From your answer, I understand that it will be easy to find the formula for highly symmetric sets of infinitely many roots. For example, one may define, for each $m\in \mathbb{N}$, the set of complex roots of unity

$$

        \mu_{m}=\{ z\in \mathbb{C}: z^m=1\}
    
$$

and then take the set

$$

        r_m=\{z s\in \mathbb{C}: z\in \mathbb{Z}, s\in \mu_{m}\}.
    
$$

Can we now compute the function whose roots are all these points?

**ChatGPT:**

Both positive and negative integers occur in your definition. Consequently the directions are the group generated by $\mu_m$ and $-1$. Set $d$ equal to the least common multiple of $m$ and two. The distinct nonzero points at radius $n$ are exactly $n\mu_d$. A function with each point, including zero, counted once is
$$
H_m(z)=z\prod_{n\ge1}(1-z^d/n^d)=z F_d(z^d).
$$
There are $d/2$ unoriented lines. Choosing one representative $s$ from each opposite pair, we can equivalently multiply $z$ by the factors $\sin(\pi z/s)/(\pi z/s)$ over those representatives. The normalization gives $H_m'(0)=1$. For $m=3$ and $m=6$ the zero sets coincide because both give $d=6$.

![At each of three radii, three directions from positive integers interleave with three from negative integers.](figures/rotated-integer-roots.svg)

*For $m=3$ the positive integers supply the circles and the negative integers supply the triangles. The origin occurs once. The first three nonzero radii already show the sixfold symmetry.*

## Prompt 13

**Zvi:** Let

$$

        P(x)=\sum_{i=0}^{n} a_i x^i
    
$$

and assume the roots of $P(x)$ are

$$

        \alpha_1,...,\alpha_n
    
$$

We can write the Vieta formulas for the numbers

$$

    \alpha_{1}^{-1},...,\alpha_{n}^{-1}
    
$$

**ChatGPT:**

Assume $a_0a_n\ne0$ so that the degree is $n$ and every root has a reciprocal. Normalize at zero to write
$$
P(x)/a_0=\prod_{j=1}^n(1-x/\alpha_j).
$$
Selecting the negative term from exactly $r$ factors gives $e_r(\alpha_1^{-1},\ldots,\alpha_n^{-1})=(-1)^r a_r/a_0$. For instance, $P(x)=(x-2)(x-3)=6-5x+x^2$ gives reciprocal sum $5/6$ and reciprocal product $1/6$. The same two answers follow by applying ordinary Vieta to the reversed polynomial $t^nP(1/t)$.

## Prompt 14

**Zvi:** There is a mistake in your formulation. In the reciprocal Vieta formulas, the index changes from $i$ to $n-i$ in the coefficients of the polynomial, while the symmetric polynomial stays the same.

**ChatGPT:**

Yes, holding the **order of the elementary symmetric polynomial** fixed makes the reversal explicit. With your ascending coefficient convention,
$$
e_i(\alpha)=(-1)^i\frac{a_{n-i}}{a_n},\qquad
e_i(\alpha^{-1})=(-1)^i\frac{a_i}{a_0}.
$$
The numerator index switches between $n-i$ and $i$, and the normalizing coefficient switches ends too. A different identity, $e_i(\alpha^{-1})=e_{n-i}(\alpha)/e_n(\alpha)$, changes the symmetric index because it expresses everything using the original roots. It follows by taking the complement of each chosen subset. Keeping these two operations separate prevents the indexing error.

## Prompt 15

**Zvi:** Can you give me some applications of the reciprocal Vieta formula?

**ChatGPT:**

Suppose a characteristic polynomial $P(t)=\det(tI-A)$ is available for an invertible matrix. The trace of $A^{-1}$ is $-a_1/a_0$, even if $A$ has Jordan blocks. For a second example, squaring the reciprocal sum and removing cross terms gives $\sum_j\alpha_j^{-2}=(a_1/a_0)^2-2a_2/a_0$. For $6-5x+x^2$ this is $13/36$, exactly $1/4+1/9$.

A third application is a bound on the nearest positive root when all roots are positive. Let $S=-a_1/a_0$. The largest reciprocal lies between the average $S/n$ and the sum $S$, so $1/S\le\min_j\alpha_j\le n/S$. The positivity assumption prevents cancellations that would defeat this estimate.

## Prompt 16

**Zvi:** What about Newton inequalities?

**ChatGPT:**

For positive reciprocals $b_j=1/\alpha_j$, write $e_r^{(N)}$ for the elementary symmetric sum of order $r$ in the first $N$ terms. Newton's inequalities for the normalized coefficients give
$$
(e_r^{(N)})^2\ge
\frac{(r+1)(N-r+1)}{r(N-r)}e_{r-1}^{(N)}e_{r+1}^{(N)}
\qquad(1\le r<N).
$$
If $\sum b_j<\infty$, each fixed-order sum has a finite limit. Passing to the limit gives $e_r^2\ge (r+1)e_{r-1}e_{r+1}/r$. For $b_j=j^{-2}$ we already know $e_r=\pi^{2r}/(2r+1)!$. At $r=1$ the inequality reads $\pi^4/36\ge\pi^4/60$. These coefficients sum over distinct indices. Ordinary zeta values are power sums, and their inequality goes the other way.

## Prompt 17

**Zvi:** Can you provide a reference for the log-concavity statement on zeta values inequality and Bernoulli numbers inequality?

**ChatGPT:**

The direction needs correcting for ordinary zeta values. For $s-h>1$ and $h>0$, apply Cauchy–Schwarz to the sequences $n^{-(s-h)/2}$ and $n^{-(s+h)/2}$. They are not proportional, so
$$
\zeta(s)^2<\zeta(s-h)\zeta(s+h).
$$
This is strict **log-convexity**. Euler's even-value formula gives $|B_{2r}|=2(2r)!\zeta(2r)/(2\pi)^{2r}$. The factorial sequence is also log-convex, as its successive ratios increase. Multiplication by a geometric sequence preserves the inequality. Hence $|B_{2r}|^2<|B_{2r-2}||B_{2r+2}|$ for $r\ge2$. The reciprocal sequences are strictly log-concave. The restriction excludes $B_0$, where the positive-series proof does not apply.

The defining series and Euler's identity are given in the NIST Digital Library of Mathematical Functions, [§25.2](https://dlmf.nist.gov/25.2) and [§25.6](https://dlmf.nist.gov/25.6). The argument above derives the inequalities from those two formulas.

## Prompt 18

**Zvi:** What is the meaning of $\binom{\infty}{k}$ or $\frac{1}{\binom{\infty}{k}}$?

**ChatGPT:**

For fixed positive integer $r$, the finite quantity $\binom Nr$ grows like $N^r/r!$. Its reciprocal tends to zero. At $r=0$ both are one. Consequently dividing a convergent $e_r^{(N)}$ by $\binom Nr$ sends it to zero for every positive $r$. That limit discards the information we wanted.

Instead, combine the three factors in Newton's inequality before taking the limit. Exact cancellation gives
$$
\frac{\binom Nr^2}{\binom N{r-1}\binom N{r+1}}
=\frac{(r+1)(N-r+1)}{r(N-r)}
\longrightarrow\frac{r+1}{r}.
$$
This finite ratio is the source of the factor in the infinite inequality. No arithmetic with an infinite binomial coefficient is required.

## Prompt 19

**Zvi:** But what about log-concavity statement on zeta values?

**ChatGPT:**

There is a genuine zeta log-concavity result if we keep track of which index varies. Fix $s>1$ and define the multiple zeta value $Z_r=\sum_{n_1<\cdots<n_r}(n_1\cdots n_r)^{-s}$, with $Z_0=1$. These are exactly the coefficients in the product $\prod_n(1+t/n^s)$. The limiting Newton inequality proves that $r!Z_r$ is log-concave in the depth $r$. At depth two, $Z_2=(\zeta(s)^2-\zeta(2s))/2$, since squaring the single sum counts the diagonal once and each distinct pair twice.

For comparison, the single values $\zeta(rs)$ are log-convex in $r$ wherever the neighboring series converge. At $s=2$ one can check both directions directly. The ratio $\zeta(4)^2/(\zeta(2)\zeta(6))$ is $7/10$, whereas $Z_1^2/(Z_0Z_2)=10/3$. The distinction comes from allowing a single index to carry a higher power versus choosing several distinct indices.

## Prompt 20

**Zvi:** Is it possible to write a general inequality for $f(x)$ when $f$ is an entire function with infinitely many real (or integer) roots $a_1,a_2,\dots$?

**ChatGPT:**

For a real entire function that is a locally uniform limit of real polynomials with only real roots, the Laguerre inequality holds at every real $x$:
$$
f'(x)^2-f(x)f''(x)\ge0.
$$
For a polynomial $P$, logarithmic differentiation away from its zeros gives $P'^2-PP''=P^2\sum_j(x-a_j)^{-2}$. Continuity handles the roots, and locally uniform convergence of holomorphic functions gives convergence of their derivatives on compact subsets. This proves the assertion and, by Rolle's theorem applied before passing to the limit, the corresponding inequality for every derivative. A direct check for $f(x)=\sin(\pi x)$ gives the constant $\pi^2$ on the left.

Real zeros alone cannot guarantee this inequality. Consider $f(x)=e^{cx^2}\sin(\pi x)$ with exactly the same integer zeros. Away from them,
$$
\frac{f'^2-ff''}{f^2}=\pi^2\csc^2(\pi x)-2c.
$$
At $x=1/2$ this is negative whenever $c>\pi^2/2$. The counterexample brings us back to the freedom in Weierstrass factorization. The zeros determine the pole terms of the logarithmic derivative, but an unrestricted exponential factor can reverse the inequality.

[Dialogue index](README.md)
