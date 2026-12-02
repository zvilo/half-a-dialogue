# Infinite Polynomials with Infinite Roots

*Algebra — Infinite Polynomials with Infinite Roots*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** I am interested in a theory of infinite polynomials with infinitely many roots, for example $`\sin(\pi x)`$.

**Claude:**

There's a well-developed theory for this: the theory of **entire functions**, functions given by power series that converge on the whole complex plane. They behave like polynomials of infinite degree, and the central question is exactly yours: when can such a function be written as a product over its roots?

**The motivating example.** Euler wrote
```math
\sin(\pi x)=\pi x\prod_{n=1}^{\infty}\Big(1-\frac{x^2}{n^2}\Big),
```
a "polynomial" with roots at all the integers. He compared the coefficient of $`x^3`$ on both sides: on the left it's $`-\pi^3/6`$, on the right $`-\pi\sum_n1/n^2`$. So
```math
\sum_{n=1}^\infty\frac1{n^2}=\frac{\pi^2}{6},
```
the solution of the Basel problem (1734). This is the Vieta formula $`e_1=-a_1/a_0`$, applied to infinitely many roots.

**The difficulty.** The product $`\prod(1-x/a_n)`$ only converges if $`\sum1/|a_n|< \infty`$. For $`\sin`$, Euler paired the roots $`n`$ and $`-n`$, which works because $`\sum1/n^2`$ converges. For roots like $`a_n=n`$ (only positive integers), $`\prod(1-x/n)`$ diverges, and you need correction factors: $`\prod(1-x/n)e^{x/n}`$ converges. Choosing the right corrections is the content of the Weierstrass factorization theorem.

**The dictionary between polynomials and entire functions**

| Polynomials | Entire functions |
|---|---|
| degree $`n`$ | order of growth $`\rho`$: $`\lvert f(x)\rvert\le e^{\lvert x\rvert^{\rho+\varepsilon}}`$ |
| $`n`$ roots | number of roots in a disk of radius $`r`$ grows like $`r^\rho`$ |
| $`f=c\prod(x-a_i)`$ | $`f=x^me^{g(x)}\prod E_p(x/a_n)`$ (Weierstrass–Hadamard) |
| Vieta's formulas | coefficients $`=`$ symmetric functions of $`1/a_n`$ (when convergent) |
| a polynomial with no roots is constant | an entire function with no roots is $`e^{g(x)}`$ |

The extra factor $`e^{g(x)}`$ is the genuinely new feature: roots no longer determine the function up to a constant, only up to a non-vanishing entire factor. Growth conditions (Hadamard) pin $`g`$ down to a polynomial of degree at most the order.

![Black sinc curve with three coloured partial products approaching it, all vanishing at the integers.](fig/algebra-infinite-polynomials-infinite-roots-p01-1.svg)

*Figure 1. Euler's infinite product sin(πx)/(πx) = ∏(1 − x²/n²) (Weierstrass factorisation): truncated products are ordinary polynomials with roots ±1, …, ±N and converge to the entire function. Comparing coefficients gives Σ 1/n² = π²/6, an infinite Vieta formula.*


## Prompt 2

**Zvi:** What is a central theorem about entire functions?

**Claude:**

The central theorem is the **Weierstrass factorization theorem**, refined by **Hadamard** for functions of finite order.

**Weierstrass (1876).** Let $`(a_n)`$ be any sequence of non-zero complex numbers with $`|a_n|\to\infty`$. Then there's an entire function with exactly these roots (with multiplicity), and every such function has the form
```math
f(x)=x^m e^{g(x)}\prod_{n=1}^\infty E_{p_n}\!\Big(\frac{x}{a_n}\Big),
```
where $`g`$ is entire, $`m`$ is the order of the root at $`0`$, and $`E_p`$ are the elementary factors
```math
E_p(u)=(1-u)\exp\Big(u+\frac{u^2}{2}+\dots+\frac{u^p}{p}\Big).
```
The exponential corrects for the divergence of $`\prod(1-u)`$: it cancels the first $`p`$ terms of $`\log(1-u)`$.

**Hadamard (1893).** If $`f`$ has finite order $`\rho`$, then one can take all $`p_n=p=\lfloor\rho\rfloor`$ and $`g`$ a polynomial of degree at most $`\rho`$. So an entire function of finite order is determined by its roots up to a factor $`e^{\text{polynomial}}`$ of controlled degree. For $`\sin(\pi x)`$, order 1: $`g`$ is linear, and symmetry forces it to be constant.

**Other central results**
- **Liouville:** a bounded entire function is constant.
- **Picard's little theorem:** a non-constant entire function takes every complex value, with at most one exception ($`e^x`$ misses 0).
- **Jensen's formula:** links the number of roots in a disk to the average of $`\log|f|`$ on its boundary, which is how growth controls root density.
- **Laguerre:** if $`f`$ is real entire of order less than 2 with only real roots, so is $`f'`$. More precisely, the **Laguerre–Pólya class** (limits of real-rooted polynomials, uniformly on compact sets) is closed under differentiation. This is the infinite version of the fact that the derivative of a real-rooted polynomial is real-rooted (Rolle), and of the Gauss–Lucas theorem.


## Prompt 3

**Zvi:** I'd like to connect this with representations of infinite groups.

**Claude:**

There's a beautiful and precise connection: the characters of the **infinite symmetric group** $`S_\infty`$ and of the infinite-dimensional unitary group $`U(\infty)`$ are classified by "infinite polynomials" with infinitely many roots.

**Thoma's theorem (1964).** The extreme normalized characters of $`S_\infty`$ (the group of permutations of $`\mathbb{N}`$ moving finitely many points) are parametrized by two decreasing sequences
```math
\alpha_1\ge\alpha_2\ge\dots\ge0,\qquad\beta_1\ge\beta_2\ge\dots\ge0,\qquad\sum\alpha_i+\sum\beta_i\le1 .
```
The character is encoded by a generating function: the specialization of the complete symmetric functions $`h_n`$ determined by the parameters has generating series
```math
\sum_{n\ge0}h_nz^n=e^{\gamma z}\,\frac{\prod_i(1+\beta_iz)}{\prod_i(1-\alpha_iz)},\qquad\gamma=1-\sum\alpha_i-\sum\beta_i .
```
The numerator is an entire function of genus 0 times $`e^{\gamma z}`$, with infinitely many real roots $`-1/\beta_i`$; the denominator contributes infinitely many poles.

**Edrei's theorem (1952)** is the same statement in analysis: a sequence $`1,a_1,a_2,\dots`$ is **totally positive** (all minors of the Toeplitz matrix $`(a_{j-i})`$ are non-negative) if and only if its generating function has exactly that form. Aissen, Schoenberg and Whitney had proved the "if" direction and conjectured the rest. Thoma's classification and Edrei's theorem turn out to be equivalent, which Vershik and Kerov explained through the asymptotics of Young diagrams.

**For $`U(\infty)`$** (Voiculescu, 1976; Boyer; Vershik–Kerov), characters are parametrized by similar data, and the generating function is a product of two such "infinite polynomial" factors, one in $`z`$ and one in $`z^{-1}`$.

**The meaning.** A finite-dimensional representation of $`S_n`$ corresponds to a Young diagram, and its character to a finite polynomial-like object. As $`n\to\infty`$, the rows and columns of the diagram, rescaled by $`n`$, converge to the Thoma parameters $`\alpha_i`$ (rows) and $`\beta_i`$ (columns): the finite polynomial becomes an entire function, and its roots become the infinitely many parameters. Borodin and Olshanski's book develops this in detail.


## Prompt 4

**Zvi:** What are the Vieta formulas for infinitely many roots?

**Claude:**

If the roots $`a_1,a_2,\dots`$ (all non-zero) satisfy $`\sum_n1/|a_n|< \infty`$, the product
```math
f(x)=\prod_{n=1}^\infty\Big(1-\frac{x}{a_n}\Big)=\sum_{k=0}^\infty c_kx^k
```
converges to an entire function with $`f(0)=1`$, and the **Vieta formulas** are
```math
c_k=(-1)^k\,e_k\Big(\frac1{a_1},\frac1{a_2},\dots\Big),
```
where $`e_k`$ is the elementary symmetric function in infinitely many variables,
```math
e_k(y_1,y_2,\dots)=\sum_{n_1< n_2< \dots< n_k}y_{n_1}y_{n_2}\cdots y_{n_k},
```
which converges absolutely under the assumption.

**Note the reciprocals.** For a polynomial normalized by its leading coefficient, Vieta gives symmetric functions of the roots. For an entire function there's no leading coefficient, so we normalize at $`x=0`$ instead ($`f(0)=1`$), and the coefficients become symmetric functions of the *reciprocals* of the roots.

**Power sums and Newton's identities.** The power sums $`p_m=\sum_n a_n^{-m}`$ are linked to the coefficients through
```math
\log f(x)=-\sum_{m\ge1}\frac{p_m}{m}x^m,
```
and equivalently through Newton's identities $`kc_k=-\sum_{i=1}^kp_ic_{k-i}`$.

**Example.** $`\dfrac{\sin(\pi x)}{\pi x}=\prod_n\Big(1-\dfrac{x^2}{n^2}\Big)`$. In the variable $`u=x^2`$, the roots are $`u=n^2`$, and
```math
e_k\Big(\frac1{1^2},\frac1{2^2},\dots\Big)=\frac{\pi^{2k}}{(2k+1)!}.
```
So $`e_1=\pi^2/6=\zeta(2)`$, $`e_2=\pi^4/120`$, and Newton's identity $`p_2=e_1^2-2e_2`$ gives $`\zeta(4)=\pi^4/36-\pi^4/60=\pi^4/90`$.

**When $`\sum1/|a_n|=\infty`$** (genus $`p\ge1`$), the coefficients of the Weierstrass product $`\prod E_p(x/a_n)`$ are still determined by the power sums $`p_m`$ for $`m>p`$ (the divergent ones are removed by the exponential factors): $`\log\prod E_p(x/a_n)=-\sum_{m>p}\frac{p_m}{m}x^m`$.


## Prompt 5

**Zvi:** What happens if we replace $`f'`$ with the fractional derivative?

**Claude:**

It depends a lot on which fractional derivative you use, and the answer is different from the classical case in an instructive way.

**Classical case.** If $`f`$ is in the Laguerre–Pólya class (real entire, only real roots, order $`<2`$ or of the right form), then $`f'`$ is too. For polynomials, this is Rolle's theorem: between two real roots of $`f`$ there's a root of $`f'`$.

**Riemann–Liouville derivative based at 0.** For $`0< \alpha<1`$,
```math
D^\alpha x^k=\frac{\Gamma(k+1)}{\Gamma(k+1-\alpha)}x^{k-\alpha},
```
so for a polynomial $`P(x)=\sum a_kx^k`$,
```math
D^\alpha P(x)=x^{-\alpha}Q(x),\qquad Q(x)=\sum_k a_k\frac{\Gamma(k+1)}{\Gamma(k+1-\alpha)}x^k .
```
The question becomes whether multiplying coefficients by $`\gamma_k=\Gamma(k+1)/\Gamma(k+1-\alpha)`$ preserves real roots, that is, whether $`(\gamma_k)`$ is a **multiplier sequence** in the sense of Pólya and Schur. For $`\alpha=1,2,\dots`$ it is ($`\gamma_k=k(k-1)\cdots`$). For non-integer $`\alpha`$, it isn't. I checked numerically: for $`P(x)=(x-1)(x-2)(x-3)(x-4)(x-5)`$ and $`\alpha=1/2`$, $`Q`$ has the pair of complex roots $`\approx2.231\pm0.251i`$. In random trials with real-rooted polynomials of degree 3–8, a large fraction lost real-rootedness for $`\alpha=0.3,\,0.5,\,0.8`$. So **real-rootedness isn't preserved**, and Rolle's theorem has no direct fractional analogue. (The Caputo derivative, which drops the constant term, behaves similarly in the examples I tried.)

**Weyl derivative (based at $`-\infty`$).** For exponentials, $`D^\alpha e^{\lambda x}=\lambda^\alpha e^{\lambda x}`$. So for $`\sin`$,
```math
D^\alpha\sin(\pi x)=\pi^\alpha\sin\Big(\pi x+\frac{\alpha\pi}{2}\Big),
```
whose roots are $`n-\alpha/2`$: all real, shifted continuously from the roots of $`\sin`$ (at $`\alpha=0`$) to those of $`\cos`$ (at $`\alpha=1`$). So for functions of exponential type built from oscillations, the Weyl derivative acts as a phase shift and preserves real roots, interpolating between $`f`$ and $`f'`$.

**The lesson:** the classical theorem relies on locality of the derivative, which ties the roots of $`f'`$ to the roots of $`f`$ (Rolle). Fractional derivatives are non-local, depend on a base point, and the base point determines whether root structure survives. The natural open-ended question is to characterize the functions whose real-rootedness is preserved by $`D^\alpha`$ for all $`\alpha\in[0,1]`$; the sine example shows the class isn't empty.


## Prompt 6

**Zvi:** Can you find the infinite polynomials with the roots

```math
f(x)= \lim_{n\rightarrow \infty} \prod_{i=1}^n \left(1-\frac{x}{i^2}\right)
```


**Claude:**

```math
f(x)=\prod_{i=1}^\infty\Big(1-\frac{x}{i^2}\Big)=\frac{\sin(\pi\sqrt x)}{\pi\sqrt x}.
```
**Derivation.** Start from Euler's product $`\dfrac{\sin(\pi z)}{\pi z}=\displaystyle\prod_{i\ge1}\Big(1-\frac{z^2}{i^2}\Big)`$ and substitute $`z=\sqrt x`$.

**Remarks**
- The right side is a power series in $`x`$ (only even powers of $`\sqrt x`$ appear), so it's an entire function of $`x`$, independent of the choice of square root:\
$`\displaystyle f(x)=\sum_{k\ge0}\frac{(-1)^k\pi^{2k}}{(2k+1)!}x^k .`$
- Its roots are $`x=1,4,9,16,\dots`$, as required.
- It has order $`1/2`$: the roots are sparser than for $`\sin`$.
- For negative $`x=-y`$, $`f(-y)=\dfrac{\sinh(\pi\sqrt y)}{\pi\sqrt y}`$.
- Vieta: $`e_k(1/1^2,1/2^2,\dots)=\pi^{2k}/(2k+1)!`$, so $`\zeta(2)=\pi^2/6`$ again.


## Prompt 7

**Zvi:** Can you find the infinite polynomials with the roots

```math
f(x)= \lim_{n\rightarrow \infty} \prod_{i=1}^n \left(1-\frac{x}{i^3}\right)
```


**Claude:**

```math
f(x)=\prod_{i=1}^\infty\Big(1-\frac{x}{i^3}\Big)=\frac{1}{\Gamma(1-y)\,\Gamma(1-\omega y)\,\Gamma(1-\omega^2y)},\qquad y=x^{1/3},\ \omega=e^{2\pi i/3}.
```
**Derivation.**
1. Factor over cube roots of unity: $`1-\dfrac{y^3}{i^3}=\displaystyle\prod_{j=0}^{2}\Big(1-\frac{\omega^jy}{i}\Big)`$.
2. The individual products $`\prod_i(1-z/i)`$ diverge, but with Weierstrass factors they converge, and the Gamma function gives\
$`\displaystyle \prod_{i=1}^\infty\Big(1-\frac{z}{i}\Big)e^{z/i}=\frac{e^{\gamma z}}{\Gamma(1-z)},`$\
where $`\gamma`$ is the Euler–Mascheroni constant (this is the Weierstrass product of $`1/\Gamma`$).
3. Since $`1+\omega+\omega^2=0`$, the exponential factors cancel when we multiply over $`j`$: $`\prod_je^{\omega^jy/i}=1`$ and $`\prod_je^{\gamma\omega^jy}=1`$. So\
$`\displaystyle f(x)=\prod_{j=0}^{2}\frac1{\Gamma(1-\omega^jy)}.`$

**Checks**
- The expression is symmetric in the three cube roots of $`x`$, so it doesn't depend on the choice of $`x^{1/3}`$, and it's entire in $`x`$.
- Numerically, at $`x=2.7`$: the partial product up to $`i=200000`$ gives $`-0.9086338`$, and the Gamma expression gives $`-0.9086338`$.
- The same method at exponent 2 gives $`\dfrac{1}{\Gamma(1-y)\Gamma(1+y)}=\dfrac{\sin(\pi y)}{\pi y}`$ by the reflection formula, recovering the previous answer.

There's no further simplification into elementary functions: for exponent 3 the Gamma values at $`1-\omega^jy`$ don't pair into sines, because the cube roots of unity don't come in $`\pm`$ pairs.


## Prompt 8

**Zvi:** Can you find the infinite polynomials with the roots

```math
f(x)= \lim_{n\rightarrow \infty} \prod_{i=1}^n \left(1-\frac{x}{i^4}\right)
```


**Claude:**

```math
f(x)=\prod_{i=1}^\infty\Big(1-\frac{x}{i^4}\Big)=\frac{\sin(\pi x^{1/4})\,\sinh(\pi x^{1/4})}{\pi^2\sqrt x}.
```
**Derivation.** With $`y=x^{1/4}`$,
```math
1-\frac{y^4}{i^4}=\Big(1-\frac{y^2}{i^2}\Big)\Big(1+\frac{y^2}{i^2}\Big),
```
and
```math
\prod_i\Big(1-\frac{y^2}{i^2}\Big)=\frac{\sin(\pi y)}{\pi y},\qquad\prod_i\Big(1+\frac{y^2}{i^2}\Big)=\frac{\sinh(\pi y)}{\pi y}.
```
Multiply: $`\dfrac{\sin(\pi y)\sinh(\pi y)}{\pi^2y^2}`$, and $`y^2=\sqrt x`$.

**Checks**
- Replacing $`y`$ by $`iy`$ swaps $`\sin`$ and $`\sinh`$ (up to the same factor of $`i`$ in each), so the expression is independent of the choice of fourth root and entire in $`x`$.
- Numerically, at $`x=1.3`$: partial product $`-0.2685736`$, formula $`-0.2685736`$.
- It agrees with the general Gamma formula: $`\prod_{j=0}^3\Gamma(1-i^jy)^{-1}`$, with the pairs $`j\in\{0,2\}`$ and $`j\in\{1,3\}`$ combining by the reflection formula into $`\sin`$ and $`\sinh`$.
- Vieta: $`e_1=\zeta(4)=\pi^4/90`$, which you can confirm from the $`x`$-coefficient of the series of $`\sin(\pi y)\sinh(\pi y)/(\pi^2y^2)`$: it's $`-\pi^4/90`$.


## Prompt 9

**Zvi:** Can you find the infinite polynomials with the roots for general $`k`$

```math
f(x)= \lim_{n\rightarrow \infty} \prod_{i=1}^n \left(1-\frac{x}{i^k}\right)
```


**Claude:**

For an integer $`k\ge2`$, with $`\zeta_k=e^{2\pi i/k}`$ and $`y=x^{1/k}`$:
```math
f_k(x)=\prod_{i=1}^\infty\Big(1-\frac{x}{i^k}\Big)=\prod_{j=0}^{k-1}\frac{1}{\Gamma(1-\zeta_k^{\,j}y)}.
```
**Derivation.** As for $`k=3`$: factor $`1-y^k/i^k=\prod_j(1-\zeta_k^jy/i)`$, insert the Weierstrass factors $`e^{\zeta_k^jy/i}`$, whose product over $`j`$ is 1 because $`\sum_j\zeta_k^j=0`$, and use $`\prod_i(1-z/i)e^{z/i}=e^{\gamma z}/\Gamma(1-z)`$. The factors $`e^{\gamma\zeta_k^jy}`$ also multiply to 1.

**Even $`k`$: elementary form.** Pairing $`j`$ with $`j+k/2`$ (so $`\zeta_k^{j+k/2}=-\zeta_k^j`$) and using $`\Gamma(1-u)\Gamma(1+u)=\pi u/\sin(\pi u)`$:
```math
f_k(x)=\prod_{j=0}^{k/2-1}\frac{\sin(\pi\zeta_k^{\,j}y)}{\pi\zeta_k^{\,j}y}.
```
$`k=2`$ gives $`\sin(\pi\sqrt x)/(\pi\sqrt x)`$; $`k=4`$ gives the $`\sin\cdot\sinh`$ formula.

**Properties**
- $`f_k`$ is entire of order $`1/k`$ in $`x`$; the formula is symmetric under $`y\mapsto\zeta_ky`$, so it's independent of the choice of root.
- Logarithm and Vieta: for $`|x|<1`$,\
$`\displaystyle \log f_k(x)=-\sum_{m\ge1}\frac{\zeta(km)}{m}x^m,`$\
so the power sums of the reciprocal roots are $`p_m=\zeta(km)`$, and the coefficients $`e_m(1/i^k)`$ are the corresponding polynomials in $`\zeta(k),\zeta(2k),\dots`$ via Newton's identities.
- For even $`k`$ the coefficients are rational multiples of $`\pi^{km}`$ (consistent with Euler's evaluation of $`\zeta`$ at even integers); for odd $`k`$, they involve the odd zeta values, whose arithmetic nature is mostly unknown.


## Prompt 10

**Zvi:** Can you find the infinite polynomials with the roots for general $`k\in \mathbb{Q}`$

```math
f(x)= \lim_{n\rightarrow \infty} \prod_{i=1}^n \left(1-\frac{x}{i^k}\right)
```


**Claude:**

For rational $`k`$ the answer splits into two parts: the product itself always has a power-series description, but a closed form in Gamma functions exists only for a "norm" of it.

**Convergence first.** $`\prod_i(1-x/i^k)`$ converges iff $`\sum_ii^{-k}< \infty`$, i.e. $`k>1`$. For $`0< k\le1`$, you need Weierstrass factors: $`\prod_iE_p(x/i^k)`$ with $`p\ge\lfloor1/k\rfloor`$ chosen so that $`\sum i^{-k(p+1)}< \infty`$. For $`k\le0`$, the "roots" $`i^k`$ don't go to infinity, so no non-zero entire function has them.

**For every real $`k>1`$ (rational or not):**
```math
f_k(x)=\exp\Big(-\sum_{m\ge1}\frac{\zeta(km)}{m}x^m\Big)\qquad(|x|<1),
```
which extends to an entire function of order $`1/k`$; its Taylor coefficients are the polynomials in $`\zeta(k),\zeta(2k),\dots`$ given by Newton's identities.

**For $`k=p/q`$ in lowest terms, $`p>q\ge1`$:** multiply over the $`q`$-th roots of unity $`\zeta_q`$. Since
```math
\prod_{j=0}^{q-1}\Big(1-\frac{\zeta_q^jx}{i^{p/q}}\Big)=1-\frac{x^q}{i^p},
```
we get
```math
\prod_{j=0}^{q-1}f_{p/q}(\zeta_q^jx)=f_p(x^q)=\prod_{l=0}^{p-1}\frac{1}{\Gamma\big(1-\zeta_p^{\,l}x^{q/p}\big)}
```
(for $`p\ge2`$). So the *norm* of $`f_{p/q}`$, the product over its $`q`$ rotations, has the Gamma closed form, while $`f_{p/q}`$ itself is one "factor" of it.

**Example $`k=3/2`$:** $`f_{3/2}(x)f_{3/2}(-x)=f_3(x^2)=\prod_{l=0}^{2}\Gamma(1-\omega^lx^{2/3})^{-1}`$. The function $`f_{3/2}`$ is not even, so it isn't determined by this product alone; it is determined by the power series $`\exp(-\sum\zeta(3m/2)x^m/m)`$, which involves the values $`\zeta(3/2),\zeta(3),\zeta(9/2),\dots`$, and I don't know of a closed form for it in classical special functions.


## Prompt 11

**Zvi:** Can you find the infinite polynomials with the roots for general $`1< k\in \mathbb{Q}`$

```math
f(x)= \lim_{n\rightarrow \infty} \prod_{i=1}^n \left(1-\frac{x^2}{i^{2k}}\right)
```


**Claude:**

```math
g_k(x)=\prod_{i=1}^\infty\Big(1-\frac{x^2}{i^{2k}}\Big)=f_k(x)\,f_k(-x),
```
where $`f_k(x)=\prod_i(1-x/i^k)`$ from the previous answer. It converges for $`k>1/2`$ (since $`\sum i^{-2k}< \infty`$), so your condition $`k>1`$ is more than enough.

**Power series (any real $`k>1/2`$).** For $`|x|<1`$:
```math
\log g_k(x)=-\sum_{m\ge1}\frac{\zeta(2km)}{m}x^{2m},
```
an even function, entire of order $`1/k`$.

**Integer $`k`$: elementary closed form.** With $`y=x^{1/k}`$ and $`\zeta_{2k}=e^{i\pi/k}`$,
```math
g_k(x)=\prod_{j=0}^{2k-1}\frac{1}{\Gamma(1-\zeta_{2k}^{\,j}y)}=\prod_{j=0}^{k-1}\frac{\sin(\pi\zeta_{2k}^{\,j}x^{1/k})}{\pi\zeta_{2k}^{\,j}x^{1/k}},
```
since $`\zeta_{2k}^{\,k}=-1`$ pairs the factors by the reflection formula. For $`k=1`$ this is $`\sin(\pi x)/(\pi x)`$; for $`k=2`$, $`\dfrac{\sin(\pi\sqrt x)\sinh(\pi\sqrt x)}{\pi^2x}`$.

**Rational $`k=p/q`$.** The norm trick works with the $`q`$-th roots of unity acting on $`x^2`$:
```math
\prod_{j=0}^{q-1}\Big(1-\frac{\zeta_q^jx^2}{i^{2p/q}}\Big)=1-\frac{x^{2q}}{i^{2p}},
```
so $`\prod_jg_{p/q}(\zeta_{2q}^{\,j}x)`$ over $`j=0,\dots,q-1`$ equals $`g_p(x^q)`$, which has the sine product form above. As in the previous case, $`g_{p/q}`$ itself is one factor of this and is described by its zeta power series.


## Prompt 12

**Zvi:** From your answer, I understand that it will be easy to find the formula for highly symmetric sets of infinitely many roots. For example, one may define, for each $`m\in \mathbb{N}`$, the set of complex roots of unity

```math
\mu_{m}=\{ z\in \mathbb{C}: z^m=1\}
```

and then take the set

```math
r_m=\{z s\in \mathbb{C}: z\in \mathbb{Z}, s\in \mu_{m}\}.
```

Can we now compute the function whose roots are all these points?

**Claude:**

Yes, and the symmetry makes it clean.

**The set of roots.** $`r_m=\{zs:\ z\in\mathbb{Z},\ s\in\mu_m\}`$ consists of $`0`$ and the points $`ns`$ with $`n\ge1`$, $`s\in\pm\mu_m`$. Since $`-\mu_m=\mu_m`$ when $`m`$ is even, and $`\mu_m\cup(-\mu_m)=\mu_{2m}`$ when $`m`$ is odd,
```math
r_m=\{0\}\cup\{n\,s:\ n\ge1,\ s\in\mu_M\},\qquad M=\mathrm{lcm}(m,2).
```
So the roots lie on $`M`$ rays, at integer distances from the origin.

**The function.** For each $`n`$, $`\prod_{s\in\mu_M}\Big(1-\dfrac{x}{ns}\Big)=1-\dfrac{x^M}{n^M}`$, so
```math
F_m(x)=x\prod_{n=1}^\infty\Big(1-\frac{x^M}{n^M}\Big),
```
which converges since $`M\ge2`$. By the previous formulas (with $`k=M`$, $`y=x`$):
```math
F_m(x)=\frac{x}{\prod_{j=0}^{M-1}\Gamma(1-\zeta_M^{\,j}x)}=x\prod_{j=0}^{M/2-1}\frac{\sin(\pi\zeta_M^{\,j}x)}{\pi\zeta_M^{\,j}x}.
```

**Examples**
- $`m=1`$ or $`2`$ ($`M=2`$): $`F(x)=\dfrac{\sin(\pi x)}{\pi}`$, roots $`\mathbb{Z}`$.
- $`m=4`$ ($`M=4`$): $`F(x)=\dfrac{\sin(\pi x)\sinh(\pi x)}{\pi^2x}`$, roots $`\mathbb{Z}\cup i\mathbb{Z}`$.
- $`m=3`$ ($`M=6`$): roots on the six rays at angles $`k\pi/3`$; $`F(x)=x\displaystyle\prod_{j=0}^{2}\frac{\sin(\pi\zeta_6^jx)}{\pi\zeta_6^jx}`$.

Each $`F_m`$ has order 1 (the number of roots in a disk of radius $`r`$ is about $`Mr`$), and it satisfies $`F_m(\zeta_Mx)=\zeta_MF_m(x)`$, reflecting the rotational symmetry of the roots.

**A contrast worth noting.** If instead you take *all* points of the ring $`\mathbb{Z}[\mu_m]`$ (for $`m=4`$: the Gaussian integers $`a+bi`$), the roots fill a lattice, the count in a disk grows like $`r^2`$, and the function is the Weierstrass $`\sigma`$-function, of order 2, a genuinely different object. Your set $`r_m`$, integers times roots of unity, lies on rays, which is why sines suffice.


## Prompt 13

**Zvi:** Let

```math
P(x)=\sum_{i=0}^{n} a_i x^i
```

and assume the roots of $`P(x)`$ are

```math
\alpha_1,...,\alpha_n
```

We can write the Vieta formulas for the numbers

```math
\alpha_{1}^{-1},...,\alpha_{n}^{-1}
```


**Claude:**

Yes. Assume $`a_0\ne0`$ and $`a_n\ne0`$, so all roots are non-zero.

**The reversed polynomial.** The numbers $`1/\alpha_i`$ are the roots of
```math
x^nP(1/x)=\sum_{i=0}^na_ix^{n-i}=a_0x^n+a_1x^{n-1}+\dots+a_n .
```
Its leading coefficient is $`a_0`$, and its coefficients are those of $`P`$ in reverse order.

**Reciprocal Vieta formulas.** Apply ordinary Vieta to the reversed polynomial: for $`k=1,\dots,n`$,
```math
e_k\Big(\frac1{\alpha_1},\dots,\frac1{\alpha_n}\Big)=(-1)^k\frac{a_k}{a_0}.
```
Compare with the ordinary formulas, $`e_k(\alpha_1,\dots,\alpha_n)=(-1)^k\dfrac{a_{n-k}}{a_n}`$: the symmetric polynomial is the same, $`e_k`$, and the coefficient indices are reversed, $`i\leftrightarrow n-i`$ (so $`a_{n-k}\to a_k`$ and $`a_n\to a_0`$).

**Examples**
- $`k=1`$: $`\displaystyle\sum_i\frac1{\alpha_i}=-\frac{a_1}{a_0}`$.
- $`k=n`$: $`\displaystyle\prod_i\frac1{\alpha_i}=(-1)^n\frac{a_n}{a_0}`$.

**An equivalent identity.** Since $`e_k(1/\alpha)=e_{n-k}(\alpha)/e_n(\alpha)`$, the same formula can be derived from ordinary Vieta without reversing the polynomial: $`\dfrac{e_{n-k}(\alpha)}{e_n(\alpha)}=\dfrac{(-1)^{n-k}a_k/a_n}{(-1)^na_0/a_n}=(-1)^k\dfrac{a_k}{a_0}`$.

**Why it matters for infinite products.** For $`f(x)=\prod(1-x/a_i)=\sum c_kx^k`$, normalized by $`c_0=f(0)=1`$, there is no leading coefficient, and the reciprocal form is the only one that survives: $`e_k(1/a_1,1/a_2,\dots)=(-1)^kc_k`$. That's exactly the infinite Vieta formula from before.


## Prompt 14

**Zvi:** There is a mistake in your formulation. In the reciprocal Vieta formulas, the index changes from $`i`$ to $`n-i`$ in the coefficients of the polynomial, while the symmetric polynomial stays the same.

**Claude:**

Let me check against what I wrote. The formula I gave was
```math
e_k\Big(\frac1{\alpha_1},\dots,\frac1{\alpha_n}\Big)=(-1)^k\frac{a_k}{a_0},
```
and I compared it with $`e_k(\alpha)=(-1)^k a_{n-k}/a_n`$. That's exactly the rule you describe: the symmetric polynomial stays $`e_k`$, and the coefficient index changes from $`n-k`$ to $`k`$ (with $`a_n`$ replaced by $`a_0`$). So I believe this formula is correct, and it agrees with your formulation.

What may have looked wrong is the second identity I added, $`e_k(1/\alpha)=e_{n-k}(\alpha)/e_n(\alpha)`$. That one *does* change the symmetric polynomial (from $`e_k`$ to $`e_{n-k}`$), but it's a different, equivalent statement, not the reciprocal Vieta formula itself. I agree that the clean statement is yours:

> **Reciprocal Vieta.** Reverse the coefficients, $`a_i\mapsto a_{n-i}`$, and keep the same elementary symmetric polynomial $`e_k`$, now evaluated at the reciprocals of the roots.

The reason is structural: reversing the coefficient sequence of $`P`$ gives the polynomial $`x^nP(1/x)`$, whose roots are the reciprocals. Coefficient reversal and root inversion are the same operation seen from two sides.


## Prompt 15

**Zvi:** Can you give me some applications of the reciprocal Vieta formula?

**Claude:**

Here are several, from classical to current.

**1. Euler's evaluation of $`\zeta(2k)`$.** For $`f(x)=\sin(\pi\sqrt x)/(\pi\sqrt x)`$, with roots $`n^2`$, the reciprocal Vieta formula gives $`\sum1/n^2=-c_1/c_0=\pi^2/6`$, and combined with Newton's identities, all $`\zeta(2k)`$.

**2. Rayleigh sums for Bessel zeros.** The zeros $`j_{\nu,1}< j_{\nu,2}< \dots`$ of the Bessel function $`J_\nu`$ are the roots (in $`x^2`$) of an entire function with explicit Taylor coefficients. Reciprocal Vieta and Newton give the **Rayleigh sums**:
```math
\sum_k\frac1{j_{\nu,k}^2}=\frac{1}{4(\nu+1)},\qquad\sum_k\frac1{j_{\nu,k}^4}=\frac1{16(\nu+1)^2(\nu+2)}.
```

**3. Bounds on the smallest root.** If the reciprocals $`t_k=1/a_k`$ are positive with $`t_1`$ the largest, then $`t_1^m\le p_m`$ and $`p_{m+1}\le t_1p_m`$, so
```math
\frac{p_{m+1}}{p_m}\le t_1\le p_m^{1/m}.
```
For $`J_0`$ (with $`t_k=1/j_{0,k}^2`$, $`p_1=1/4`$, $`p_2=1/32`$): $`32^{1/4}\le j_{0,1}\le\sqrt8`$, i.e. $`2.378\le j_{0,1}\le2.828`$. The true value is $`2.405`$. Using higher power sums tightens the bounds; this is the idea behind Bernoulli's and Graeffe's methods for the smallest root.

**4. Trace of an inverse matrix.** If $`p(x)=\det(xI-A)=\sum a_ix^i`$, the eigenvalues are the roots, so
```math
\mathrm{tr}(A^{-1})=\sum_i\frac1{\lambda_i}=-\frac{a_1}{a_0},
```
computable from the characteristic polynomial without inverting $`A`$.

**5. Graphs: the Kirchhoff index.** For a connected graph with Laplacian eigenvalues $`0=\mu_0< \mu_1\le\dots\le\mu_{n-1}`$, the coefficients of the Laplacian characteristic polynomial count spanning forests (Kelmans–Chelnokov): the coefficient of $`x`$ is $`\pm n\tau(G)`$ ($`\tau`$ = number of spanning trees), and the coefficient of $`x^2`$ is $`\pm\sum_F|T_1||T_2|`$ over spanning forests $`F`$ with two trees $`T_1,T_2`$. Reciprocal Vieta for the non-zero eigenvalues gives
```math
\sum_{i\ge1}\frac1{\mu_i}=\frac{\sum_F|T_1||T_2|}{n\,\tau(G)},
```
and $`n\sum1/\mu_i`$ is the **Kirchhoff index**, the sum of effective resistances between all pairs of vertices. This connects to the spanning-tree counting with eigenvalues in the graph-algorithms chapter.

**6. Numerical stability.** Reversing the polynomial maps large roots to small ones, so root-finding algorithms that are accurate near 0 can be applied to large roots of $`P`$ by working with the reversed polynomial.


## Prompt 16

**Zvi:** What about Newton inequalities?

**Claude:**

**Newton's inequalities.** For real numbers $`x_1,\dots,x_n`$, let $`E_k=e_k(x_1,\dots,x_n)/\binom nk`$ be the normalized elementary symmetric means. Then
```math
E_k^2\ge E_{k-1}E_{k+1},\qquad 1\le k\le n-1,
```
with equality iff all $`x_i`$ are equal. For a real-rooted polynomial $`P(x)=\sum a_ix^i`$ of degree $`n`$, this says
```math
a_k^2\ge a_{k-1}a_{k+1}\Big(1+\frac1k\Big)\Big(1+\frac1{n-k}\Big).
```
In particular, the coefficients are log-concave (and with positive coefficients, unimodal).

**Passing to infinitely many roots.** Apply the inequality to the first $`N`$ reciprocal roots and let $`N\to\infty`$. The factor $`(1+1/(N-k))\to1`$, so for real $`a_i`$ with $`\sum1/|a_i|< \infty`$:
```math
e_k^2\ge\Big(1+\frac1k\Big)e_{k-1}e_{k+1},\qquad e_k=e_k\Big(\frac1{a_1},\frac1{a_2},\dots\Big).
```
Equivalently, if $`f(x)=\sum\gamma_kx^k/k!`$ is in the Laguerre–Pólya class, the **Turán inequalities** hold: $`\gamma_k^2-\gamma_{k-1}\gamma_{k+1}\ge0`$.

**Example.** For $`\sin(\pi\sqrt x)/(\pi\sqrt x)`$, $`e_k=\pi^{2k}/(2k+1)!`$, and the inequality reduces to $`\dfrac{(2k+3)(k+1)}{(2k+1)k}\ge\dfrac{k+1}{k}`$, which is true.

**Consequences for zeta values.** Using Newton's identities to write $`e_k(1/n^s)`$ in terms of $`\zeta(s),\zeta(2s),\zeta(3s),\dots`$, each Newton inequality becomes an inequality among zeta values. For $`k=2`$, writing $`\zeta_j=\zeta(js)`$:
```math
\zeta_1^2\zeta_2+\zeta_2^2\ \ge\ 2\zeta_1\zeta_3\qquad(s>1).
```
I checked it numerically for $`s=1.5,2,3,4,7`$; it holds in each case (for $`s=2`$ the difference is about $`0.753`$).

**The power sums go the other way.** The power sums $`p_m=\sum t_n^m`$ of positive numbers are **log-convex** in $`m`$ (by Cauchy–Schwarz or Hölder): $`p_m^2\le p_{m-1}p_{m+1}`$. For $`t_n=1/n^2`$ this says
```math
\zeta(2m)^2\le\zeta(2m-2)\,\zeta(2m+2),
```
and more generally $`s\mapsto\log\zeta(s)`$ is convex on $`(1,\infty)`$. Via $`\zeta(2m)=\dfrac{(-1)^{m+1}B_{2m}(2\pi)^{2m}}{2(2m)!}`$, this gives an inequality for Bernoulli numbers:
```math
\Big(\frac{|B_{2m}|}{(2m)!}\Big)^2\le\frac{|B_{2m-2}|}{(2m-2)!}\cdot\frac{|B_{2m+2}|}{(2m+2)!},
```
so the sequence $`|B_{2m}|/(2m)!`$ is log-convex. Elementary symmetric functions are log-concave; power sums are log-convex.


## Prompt 17

**Zvi:** Can you provide a reference for the log-concavity statement on zeta values inequality and Bernoulli numbers inequality?

**Claude:**

Here's where each statement comes from. I checked that these papers exist; please confirm the exact statements against the papers themselves.

**Newton's inequalities and their limit form**
- Hardy, Littlewood and Pólya, *Inequalities* (§2.22 and nearby): Newton's inequalities with proof.
- C. P. Niculescu, "A new look at Newton's inequalities," *J. Inequal. Pure Appl. Math.* 1 (2000): a survey with extensions.

**Turán inequalities for entire functions (the limit of Newton's inequalities)**
- G. Csordas, T. S. Norfolk and R. S. Varga, "The Riemann hypothesis and the Turán inequalities," *Trans. Amer. Math. Soc.* 296 (1986), 521–541. They proved the Turán inequalities for the Taylor coefficients of the Riemann $`\xi`$-function, solving a problem of Pólya from 1927.
- D. K. Dimitrov, "Higher order Turán inequalities," *Proc. Amer. Math. Soc.* 126 (1998), 2033–2037.

**Log-convexity of zeta values.** This follows directly from Hölder's inequality applied to the Dirichlet series $`\sum n^{-s}`$, and is usually stated as an exercise rather than a theorem. For the Bernoulli numbers:
- Y. Shuang, B.-N. Guo and F. Qi, "Logarithmic convexity and increasing property of the Bernoulli numbers and their ratios," *RACSAM* 115 (2021). This is the closest reference to the log-convexity statement for Bernoulli numbers.
- F. Qi, "A double inequality for the ratio of two non-zero neighbouring Bernoulli numbers," *J. Comput. Appl. Math.* 351 (2019), 1–5, which proves bounds on $`|B_{2k+2}|/|B_{2k}|`$ using properties of $`\zeta`$.
- H. Alzer, "Sharp bounds for the Bernoulli numbers," *Arch. Math.* 74 (2000), 207–211, which gives the best constants in bounds of the form $`|B_{2n}|\approx2(2n)!/(2\pi)^{2n}`$.

**A correction to the terminology in the question.** What these sources support for zeta values and Bernoulli numbers is **log-convexity** (of $`\zeta(s)`$ in $`s`$, and of $`|B_{2m}|/(2m)!`$ in $`m`$), not log-concavity. Log-concavity holds for the elementary symmetric functions $`e_k`$, as in Newton's inequalities.


## Prompt 18

**Zvi:** What is the meaning of $`\binom{\infty}{k}`$ or $`\frac{1}{\binom{\infty}{k}}`$?

**Claude:**

Literally, $`\binom{\infty}{k}`$ is infinite and $`1/\binom{\infty}k=0`$, so they have no direct meaning. But they have a precise meaning as a **limit inside Newton's inequalities**, because only ratios of binomial coefficients appear there.

**What actually enters.** Newton's inequality $`E_k^2\ge E_{k-1}E_{k+1}`$, with $`E_k=e_k/\binom nk`$, is equivalent to
```math
e_k^2\ge e_{k-1}e_{k+1}\cdot\frac{\binom nk^2}{\binom n{k-1}\binom n{k+1}}=e_{k-1}e_{k+1}\Big(1+\frac1k\Big)\Big(1+\frac1{n-k}\Big).
```
As $`n\to\infty`$, the ratio tends to $`1+1/k`$.

**The interpretation.** Since $`\binom nk=\dfrac{n^k}{k!}\big(1+O(1/n)\big)`$, we can write
```math
\binom{\infty}{k}\ \text{"}=\text{"}\ \frac{n^k}{k!}\quad\text{for an infinitely large }n,
```
and the powers $`n^k`$ cancel in every homogeneous inequality (each side has total degree $`2k`$ in $`n`$). What's left is the $`1/k!`$. So for infinitely many variables the right normalization is
```math
E_k:=k!\,e_k,
```
i.e. "$`1/\binom{\infty}{k}`$" acts as $`k!`$ (up to the common factor $`n^{-k}`$), and Newton's inequality becomes $`E_k^2\ge E_{k-1}E_{k+1}`$ again, with no correction factor.

**This is exactly the Turán normalization.** Writing an entire function as $`f(x)=\sum\gamma_kx^k/k!`$ means $`\gamma_k=k!\,c_k=(-1)^kk!\,e_k`$, so the Turán inequalities $`\gamma_k^2\ge\gamma_{k-1}\gamma_{k+1}`$ are Newton's inequalities with $`\binom\infty k`$ interpreted as above. The $`k!`$ in the Taylor expansion is the "infinite binomial coefficient."

A rigorous version uses the polynomial $`\binom xk=x(x-1)\cdots(x-k+1)/k!`$ and takes leading terms as $`x\to\infty`$, or nonstandard analysis with an infinite integer $`n`$, but the content is the same.


## Prompt 19

**Zvi:** But what about log-concavity statement on zeta values?

**Claude:**

There is a genuine log-concavity statement involving zeta, but it isn't about the values $`\zeta(n)`$ themselves, which are log-convex. There are two places where log-concavity appears.

**1. Symmetric functions of $`1/n^s`$ (elementary).** Newton's inequalities for the infinitely many numbers $`1/n^s`$ say that $`k!\,e_k(1/n^s)`$ is log-concave in $`k`$. Since each $`e_k`$ is a polynomial in $`\zeta(s),\zeta(2s),\dots,\zeta(ks)`$, this yields a family of inequalities. The first, as computed before:
```math
\zeta(s)^2\zeta(2s)+\zeta(2s)^2\ \ge\ 2\,\zeta(s)\,\zeta(3s).
```
Compare with log-convexity, $`\zeta(2s)^2\le\zeta(s)\zeta(3s)`$: the Newton inequality points the other way, with the correction term $`\zeta(s)^2\zeta(2s)`$.

**2. The Riemann $`\xi`$-function (deep).** The function $`\Xi(x)=\xi(\tfrac12+ix)`$ is an even entire function whose zeros are the non-trivial zeros of $`\zeta`$, shifted and rotated. Write $`\Xi(\sqrt x)`$ (up to normalization) as $`\sum_k\gamma_kx^k/k!`$ with alternating signs absorbed.
- The **Riemann hypothesis** says that all zeros of $`\Xi`$ are real, which is equivalent to this function being in the Laguerre–Pólya class.
- If RH holds, the coefficients satisfy the **Turán inequalities** $`\gamma_k^2\ge\gamma_{k-1}\gamma_{k+1}`$, a log-concavity statement.
- Pólya asked in 1927 whether these inequalities hold, and Csordas, Norfolk and Varga proved them unconditionally in 1986. Dimitrov and Lucas (2011) proved the higher-order Turán inequalities for $`\xi`$.
- Pólya showed RH is equivalent to all the **Jensen polynomials** $`J^{d,n}(X)=\sum_{j=0}^d\binom dj\gamma_{n+j}X^j`$ having only real roots, for all $`d,n`$. Griffin, Ono, Rolen and Zagier (2019) proved that for each fixed $`d`$, this holds for all sufficiently large $`n`$. The case $`d=2`$ is the Turán inequalities.

So the log-concavity that matters for zeta is the log-concavity of the Taylor coefficients of $`\xi`$, the "infinite polynomial" whose roots are the zeros of $`\zeta`$. It's a necessary condition for RH, it's proved, and its infinitely many higher-order analogues together are equivalent to RH.


## Prompt 20

**Zvi:** Is it possible to write a general inequality for $`f(x)`$ when $`f`$ is an entire function with infinitely many real (or integer) roots $`a_1,a_2,\dots`$?

**Claude:**

Yes. For entire functions with only real roots, there is a whole hierarchy of inequalities, all coming from the **Laguerre–Pólya class**.

**The class.** A real entire function $`f`$ is in the Laguerre–Pólya class $`\mathcal{LP}`$ if
```math
f(x)=cx^me^{-ax^2+bx}\prod_{n}\Big(1-\frac{x}{a_n}\Big)e^{x/a_n},\qquad a\ge0,\ b,c,a_n\in\mathbb{R},\ \sum\frac1{a_n^2}< \infty .
```
These are exactly the uniform limits on compact sets of real-rooted polynomials (Laguerre, Pólya).

**1. Laguerre inequality (pointwise).** For $`f\in\mathcal{LP}`$ and real $`x`$,
```math
f'(x)^2-f(x)f''(x)\ge0 .
```
*Proof:* where $`f\ne0`$, $`\big(f'/f\big)'=-2a-\sum_n\dfrac{1}{(x-a_n)^2}\le0`$, and $`f'^2-ff''=-f^2(f'/f)'`$. Higher-order versions (Jensen; Csordas–Varga) state that $`\sum_{j=0}^{2n}(-1)^{j+n}\binom{2n}{j}f^{(j)}(x)f^{(2n-j)}(x)\ge0`$ for all $`n`$, and together these characterize $`\mathcal{LP}`$ among entire functions of suitable growth.

**2. Turán inequalities (coefficients).** If $`f(x)=\sum\gamma_kx^k/k!`$, then $`\gamma_k^2-\gamma_{k-1}\gamma_{k+1}\ge0`$; higher-order Turán inequalities (Dimitrov) also hold. These come from Laguerre's inequality at $`x=0`$ applied to the derivatives $`f^{(k-1)}`$, which stay in $`\mathcal{LP}`$.

**3. Jensen polynomials (characterization).** $`f\in\mathcal{LP}`$ iff all its Jensen polynomials $`\sum_j\binom dj\gamma_{n+j}X^j`$ are real-rooted (Pólya–Schur). So the inequalities in 1 and 2 are necessary consequences of one condition, and that condition is also sufficient.

**4. With positive roots (genus 0).** If $`f(x)=\prod(1-x/a_n)`$ with $`a_n>0`$ and $`\sum1/a_n< \infty`$, the coefficients alternate in sign and satisfy Newton's limit inequality $`c_k^2\ge(1+1/k)\,c_{k-1}c_{k+1}`$, while the power sums $`p_m=\sum a_n^{-m}`$ are log-convex in $`m`$.

**5. Integer roots: a comparison bound.** If $`f(x)=\prod_n(1-x^2/a_n^2)`$ with distinct positive integers $`a_n`$, then $`a_n\ge n`$ after sorting, so
```math
|f(x)|\le\prod_n\Big(1+\frac{|x|^2}{a_n^2}\Big)\le\prod_n\Big(1+\frac{|x|^2}{n^2}\Big)=\frac{\sinh(\pi|x|)}{\pi|x|},
```
and coefficientwise $`|c_{2k}|=e_k(1/a_n^2)\le e_k(1/n^2)=\dfrac{\pi^{2k}}{(2k+1)!}`$, since $`e_k`$ is increasing in each positive variable. So among even functions with distinct integer roots and $`f(0)=1`$, $`\sin(\pi x)/(\pi x)`$ has the largest coefficients in absolute value.

In short: real roots imply Laguerre and Turán inequalities, real roots are equivalent to the full Jensen-polynomial family, and integer roots add comparison bounds against the sine product.
