# Discrete Calculus

*Recursion and Induction — Discrete Calculus*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Assume that $`n\in \mathbb{N}`$, let $`\alpha_i\in \mathbb{R}`$, and let $`p(x)`$ be the polynomial

```math
p(x)=\sum_{i=0}^{n} \alpha_i x^i.
```

I have the function

```math
a_m= \sum_{i=1}^m p(i).
```

I'd like to find a formula for $`a_m`$.

**Claude:**

Since the sum is linear in $`p`$, it reduces to sums of powers:
```math
a_m=\sum_{i=1}^m p(i)=\sum_{j=0}^{n}\alpha_j\,S_j(m),\qquad S_j(m)=\sum_{i=1}^m i^j .
```

**Faulhaber's formula** gives each $`S_j`$ as a polynomial of degree $`j+1`$ in $`m`$:
```math
S_j(m)=\frac{1}{j+1}\sum_{k=0}^{j}\binom{j+1}{k}B_k^{+}\,m^{\,j+1-k},
```
where $`B_k^{+}`$ are the Bernoulli numbers with the convention $`B_1^{+}=+\frac12`$: $`B_0=1`$, $`B_1^{+}=\frac12`$, $`B_2=\frac16`$, $`B_3=0`$, $`B_4=-\frac1{30}`$, …

The first few:
```math
S_0(m)=m,\quad S_1(m)=\frac{m(m+1)}{2},\quad S_2(m)=\frac{m(m+1)(2m+1)}{6},\quad S_3(m)=\Big(\frac{m(m+1)}{2}\Big)^2 .
```

**Result.** $`a_m`$ is a polynomial in $`m`$ of degree $`n+1`$ (if $`\alpha_n\ne0`$), with zero constant term:
```math
a_m=\sum_{k=1}^{n+1}\beta_k\,m^k,\qquad
\beta_k=\sum_{j=k-1}^{n}\frac{\alpha_j}{j+1}\binom{j+1}{j+1-k}B^{+}_{\,j+1-k}.
```
The leading coefficient is $`\beta_{n+1}=\frac{\alpha_n}{n+1}`$, matching the integral $`\int_0^m p(x)\,dx`$ to leading order.

**An alternative route** avoids Bernoulli numbers: write $`p`$ in the binomial basis, $`p(i)=\sum_k c_k\binom{i}{k}`$, where $`c_k=\Delta^kp(0)`$ are the forward differences of $`p`$ at 0. Then, by the hockey-stick identity,
```math
a_m=\sum_{k=0}^{n}c_k\binom{m+1}{k+1}.
```
This is the discrete analogue of integrating term by term, with $`\binom{i}{k}`$ playing the role of $`\frac{x^k}{k!}`$.


## Prompt 2

**Zvi:** I'd like to find an algorithm that computes the formula for this recursive sequence. Can you help me?

**Claude:**

Yes. Here are two algorithms; the second is simpler to implement correctly.

**Algorithm A (Bernoulli numbers)**
1. Compute $`B_0,\dots,B_n`$ with the recurrence $`\sum_{k=0}^{m}\binom{m+1}{k}B_k=0`$ for $`m\ge1`$ (this gives $`B_1=-\frac12`$; switch to $`B_1^+=+\frac12`$ for Faulhaber's formula).
2. For each $`j=0,\dots,n`$, compute the coefficients of $`S_j(m)`$ from Faulhaber's formula.
3. Combine: $`\beta_k=\sum_j\alpha_j\,[m^k]S_j(m)`$.

**Algorithm B (finite differences)**
1. Evaluate $`p(0),p(1),\dots,p(n)`$.
2. Compute the forward differences $`c_k=\Delta^kp(0)`$ with a difference table.
3. Then $`a_m=\sum_{k=0}^n c_k\binom{m+1}{k+1}`$. If the monomial coefficients $`\beta_k`$ are needed, expand each $`\binom{m+1}{k+1}`$ as a polynomial in $`m`$ and add.

Both use only exact rational arithmetic and are easy to test against direct summation for small $`m`$.


## Prompt 3

**Zvi:** What is the time complexity of this algorithm?

**Claude:**

For Algorithm B, counting arithmetic operations on rational numbers:
- evaluating $`p`$ at $`n+1`$ points with Horner's rule: $`O(n)`$ each, $`O(n^2)`$ total;
- the difference table: $`O(n^2)`$ subtractions;
- expanding $`\sum c_k\binom{m+1}{k+1}`$ into monomials: each binomial is a polynomial of degree $`k+1`$, and computing them all incrementally (each from the previous by one multiplication by a linear factor) costs $`O(n^2)`$.

So the total is $`O(n^2)`$ arithmetic operations. Algorithm A is also $`O(n^2)`$: the Bernoulli recurrence takes $`O(n^2)`$ operations, and combining the Faulhaber polynomials takes $`O(n^2)`$.

If only the *value* $`a_m`$ for one specific $`m`$ is needed, without the formula, direct summation costs $`O(mn)`$ (or $`O(m)`$ with Horner and incremental evaluation), and the formula is better as soon as $`m`$ is larger than about $`n`$.


## Prompt 4

**Zvi:** What is the time complexity of computing the coefficients $`\beta_j`$?

**Claude:**

Computing the coefficients $`\beta_k`$ of the final polynomial takes $`O(n^2)`$ arithmetic operations in either algorithm:

- **Algorithm A:** $`\beta_k=\sum_{j\ge k-1}\alpha_j\,[m^k]S_j(m)`$. There are $`n+1`$ values of $`k`$, each a sum of up to $`n+1`$ terms, so $`O(n^2)`$, once the coefficients of the $`S_j`$ are known. Computing those coefficients for all $`j`$ is also $`O(n^2)`$, given the Bernoulli numbers.
- **Algorithm B:** expanding $`\sum_k c_k\binom{m+1}{k+1}`$ into monomials. Building the polynomials $`\binom{m+1}{k+1}`$ incrementally costs $`O(k)`$ each from the previous one, and adding $`c_k`$ times each into the result costs $`O(k)`$, so $`O(n^2)`$ in total.

One caveat: these are counts of arithmetic operations on rationals. The numbers involved grow, as Bernoulli numbers and binomial coefficients get large, so the bit complexity is higher than $`O(n^2)`$, roughly by a factor proportional to the size of the numbers, which grows polynomially in $`n`$.


## Prompt 5

**Zvi:** So the time complexity of computing the formula is $`O(n^2)`$?

**Claude:**

Yes, $`O(n^2)`$ arithmetic operations, with two qualifications.

1. **Bit complexity.** Measured in operations on bits, the cost is higher, because the numbers grow: the Bernoulli number $`B_{2k}`$ has a numerator with roughly $`2k\log k`$ digits, and binomial coefficients up to $`\binom{n+1}{k}`$ have up to $`n`$ bits. A more realistic estimate is $`O(n^2)`$ operations on numbers of $`O(n\log n)`$ bits, so roughly $`O(n^3\log n)`$ bit operations with schoolbook arithmetic.
2. **It isn't optimal.** With fast polynomial arithmetic, the change of basis between monomials and binomial coefficients, and the computation of Bernoulli numbers through power series inversion of $`\frac{x}{e^x-1}`$, can be done in about $`O(n\log n)`$ arithmetic operations (up to logarithmic factors) using FFT-based multiplication. For moderate $`n`$, the simple $`O(n^2)`$ algorithm is perfectly fine.

So for the book's purposes: $`O(n^2)`$ arithmetic operations is the right answer for the straightforward algorithms, and $`O(n^{1+o(1)})`$ is achievable in principle.


## Prompt 6

**Zvi:** Can you write the code? Be careful: the code can be wrong, and you need to check it.

**Claude:**

Here's Python code for both algorithms with exact rational arithmetic, and, as you suggest, a check against direct summation, since code like this is easy to get subtly wrong (off-by-one in indices, the sign convention of $`B_1`$).

```python
from fractions import Fraction
from math import comb

def bernoulli_plus(n):
    """B_0..B_n with the convention B_1 = +1/2."""
    B = [Fraction(0)] * (n + 1)
    B[0] = Fraction(1)
    for m in range(1, n + 1):
        B[m] = -sum(comb(m + 1, k) * B[k] for k in range(m)) / (m + 1)
    if n >= 1:
        B[1] = Fraction(1, 2)          # switch from B_1 = -1/2 to +1/2
    return B

def sum_poly_bernoulli(alpha):
    """alpha[j] = coefficient of x^j in p. Returns beta with a_m = sum beta[k] m^k."""
    n = len(alpha) - 1
    B = bernoulli_plus(n)
    beta = [Fraction(0)] * (n + 2)
    for j, a in enumerate(alpha):
        for k in range(j + 1):          # Faulhaber: S_j = 1/(j+1) sum C(j+1,k) B_k m^(j+1-k)
            beta[j + 1 - k] += Fraction(a) * comb(j + 1, k) * B[k] / (j + 1)
    return beta

def sum_poly_differences(alpha):
    """Same result via forward differences and C(m+1, k+1)."""
    n = len(alpha) - 1
    p = lambda x: sum(Fraction(a) * x**j for j, a in enumerate(alpha))
    vals = [p(i) for i in range(n + 1)]
    c = []
    while vals:                          # c_k = Delta^k p(0)
        c.append(vals[0])
        vals = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
    beta = [Fraction(0)] * (n + 2)
    for k, ck in enumerate(c):
        # expand C(m+1, k+1) = prod_{t=0}^{k} (m + 1 - t) / (k+1)!
        poly = [Fraction(1)]
        for t in range(k + 1):           # multiply by (m + 1 - t)
            new = [Fraction(0)] * (len(poly) + 1)
            for d, coef in enumerate(poly):
                new[d] += coef * (1 - t)
                new[d + 1] += coef
            poly = new
        fact = 1
        for t in range(1, k + 2): fact *= t
        for d, coef in enumerate(poly):
            beta[d] += ck * coef / fact
    return beta

def evaluate(beta, m):
    return sum(b * m**k for k, b in enumerate(beta))

# --- tests against direct summation ---
import random
for trial in range(200):
    n = random.randint(0, 6)
    alpha = [Fraction(random.randint(-5, 5)) for _ in range(n + 1)]   # alpha_0 may be nonzero
    b1, b2 = sum_poly_bernoulli(alpha), sum_poly_differences(alpha)
    assert b1 == b2, (alpha, b1, b2)
    for m in range(0, 12):
        direct = sum(sum(a * Fraction(i)**j for j, a in enumerate(alpha)) for i in range(1, m + 1))
        assert evaluate(b1, m) == direct, (alpha, m)
print("both algorithms agree with direct summation")
```

The tests deliberately include a nonzero constant term $`\alpha_0`$, the case $`n=0`$, and $`m=0`$ (empty sum), which are the edge cases where errors usually hide. I can't run code here, so please execute it; if an assertion fails, it prints the failing case.


## Prompt 7

**Zvi:** I noticed that the formula for $`a_m`$ is a polynomial in $`m`$ of degree $`n+1`$. So we can write a linear system of equations and compute the coefficients.

**Claude:**

Yes, that's a good approach. Since $`a_m`$ is a polynomial of degree $`n+1`$ in $`m`$, write
```math
a_m=\sum_{k=0}^{n+1}\beta_km^k,
```
and determine the $`n+2`$ unknowns from $`n+2`$ values. Compute $`a_0,a_1,\dots,a_{n+1}`$ by direct summation, and solve the Vandermonde system
```math
\begin{pmatrix}1&0&0&\cdots&0\\1&1&1&\cdots&1\\1&2&4&\cdots&2^{n+1}\\\vdots&&&&\vdots\\1&n{+}1&(n{+}1)^2&\cdots&(n{+}1)^{n+1}\end{pmatrix}
\begin{pmatrix}\beta_0\\\beta_1\\\vdots\\\beta_{n+1}\end{pmatrix}
=\begin{pmatrix}a_0\\a_1\\\vdots\\a_{n+1}\end{pmatrix}.
```
The Vandermonde matrix with distinct nodes is invertible, so the solution is unique. Since $`a_0=0`$ (an empty sum), we already know $`\beta_0=0`$, and could drop one unknown.

This method is attractive because it needs no Bernoulli numbers and no theory of sums of powers: only the observation that the answer is a polynomial of known degree. That observation itself follows from the fact that the difference operator $`\Delta a_m=a_m-a_{m-1}=p(m)`$ lowers degree by one, so summation raises it by one.

Two practical warnings: in floating point, Vandermonde systems are badly conditioned, so for $`n`$ beyond 10 or so use exact rational arithmetic; and the computed values $`a_0,\dots,a_{n+1}`$ must include the constant term $`\alpha_0`$ correctly.

![Four curves on a log axis decreasing towards dotted levels 1/2, 1/3, 1/4 and 1/5.](fig/recursion-discrete-calculus-p07-1.svg)

*Figure 1. The observation of prompt 7: Σ$`_{i≤m}`$ iᵏ is a polynomial in m of degree k + 1, so it can be found by solving a linear system for its k + 2 coefficients (interpolation). Its leading coefficient 1/(k + 1) shows up as the limit of the ratios plotted here.*


## Prompt 8

**Zvi:** *At this point in our conversation, the LLM got it wrong: it assumed that*

```math
\alpha_0=0.
```


**Claude:**

Thanks for flagging it; that's an easy error to make, and worth checking explicitly. The constant term matters: $`\alpha_0`$ contributes $`\alpha_0\sum_{i=1}^m1=\alpha_0m`$ to $`a_m`$. If a derivation silently assumes $`\alpha_0=0`$, it loses the linear term $`\alpha_0m`$, and the result is wrong for every polynomial with a nonzero constant term.

**A quick test that catches it:** take $`p(x)=1`$ ($`n=0`$, $`\alpha_0=1`$). Then $`a_m=m`$. Any formula that gives $`a_m=0`$, or that has no linear term coming from $`\alpha_0`$, is wrong.

In the formulas I gave:
- In Faulhaber's form, the $`j=0`$ term is $`\alpha_0S_0(m)=\alpha_0m`$, which is included.
- In the finite-difference form, $`c_0=p(0)=\alpha_0`$ contributes $`\alpha_0\binom{m+1}{1}`$, but notice that this is $`\alpha_0(m+1)`$, not $`\alpha_0m`$! The difference form, as I wrote it, sums from $`i=0`$ to $`m`$, including $`p(0)=\alpha_0`$. For the sum from $`i=1`$, subtract $`p(0)`$:
  ```math
  a_m=\sum_{k=0}^{n}c_k\binom{m+1}{k+1}-\alpha_0 .
  ```
  So my earlier statement of the difference formula was off by exactly this term when $`\alpha_0\ne0`$, the same family of error you saw. The code's `sum_poly_differences` inherits it, and its test against direct summation (which includes nonzero $`\alpha_0`$ and starts at $`i=1`$) would fail on the first random case with $`\alpha_0\ne0`$, which is precisely what the test is for. The fix in the code is to subtract `alpha[0]` from `beta[0]` at the end.

This is a good example for the book: the error hides in a constant term, appears only for a subset of inputs, and is caught immediately by a test that includes those inputs.


## Prompt 9

**Zvi:** What is the time complexity of solving the linear system?

**Claude:**

Solving the $`(n+2)\times(n+2)`$ linear system costs:

- **Gaussian elimination:** $`O(n^3)`$ arithmetic operations. With exact rationals, the entries can grow, so bit complexity is higher, though fraction-free elimination (Bareiss's algorithm) keeps the growth polynomial.
- **Exploiting the Vandermonde structure:** $`O(n^2)`$ operations. Newton's divided differences, or the Björck–Pereyra algorithm, solve Vandermonde systems in quadratic time, and they're also more numerically stable than general elimination in floating point.
- **Fast algorithms:** with fast polynomial multiplication, interpolation at $`n+2`$ points can be done in $`O(n\log^2n)`$ operations using subproduct trees.

There's also the cost of computing the right-hand side, $`a_0,\dots,a_{n+1}`$: evaluating $`p`$ at $`n+1`$ points and accumulating, $`O(n^2)`$ with Horner's rule.

**Summary**

| Method | Operations |
|---|---|
| Direct linear system (Gaussian elimination) | $`O(n^3)`$ |
| Vandermonde-specific (Newton, Björck–Pereyra) | $`O(n^2)`$ |
| Fast interpolation | $`O(n\log^2n)`$ |
| Faulhaber or finite differences | $`O(n^2)`$ |

So the linear-system approach matches the other methods if you use the Vandermonde structure, and is slower by a factor of $`n`$ if you treat it as a general system.
