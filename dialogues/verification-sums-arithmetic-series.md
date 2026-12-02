# Sums of Arithmetic Series

*Abstraction and Verification — Sums of Arithmetic Series*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you define an arithmetic sequence?

**Claude:**

An arithmetic sequence (or arithmetic progression) is a sequence in which the difference between consecutive terms is constant.

**Definition.** A sequence $`(a_n)_{n\ge1}`$ is arithmetic if there's a number $`d`$, the common difference, such that
```math
a_{n+1}-a_n=d\quad\text{for all } n\ge1 .
```
Equivalently, it's given by the recursion $`a_1=a`$, $`a_{n+1}=a_n+d`$, or by the closed form
```math
a_n=a+(n-1)d .
```

**Examples**
- $`1,2,3,4,\dots`$ ($`a=1`$, $`d=1`$)
- $`5,8,11,14,\dots`$ ($`a=5`$, $`d=3`$)
- $`10,7,4,1,-2,\dots`$ ($`a=10`$, $`d=-3`$)
- $`c,c,c,\dots`$ ($`d=0`$)

**Characterization.** A sequence is arithmetic exactly when each interior term is the average of its neighbors, $`a_n=\frac{a_{n-1}+a_{n+1}}{2}`$, or equivalently when its second differences vanish: $`a_{n+1}-2a_n+a_{n-1}=0`$. That's the discrete analogue of a function with zero second derivative, a straight line.


## Prompt 2

**Zvi:** Can you compute a formula for the sum of an arithmetic sequence?

**Claude:**

Yes. The sum of the first $`n`$ terms of an arithmetic sequence $`a_k=a+(k-1)d`$ is
```math
S_n=\sum_{k=1}^n a_k=\frac{n\,(a_1+a_n)}{2}=\frac{n\,\big(2a+(n-1)d\big)}{2}.
```

**Derivation (Gauss's pairing trick).** Write the sum forwards and backwards:
```math
\begin{aligned}
S_n&=a_1+a_2+\cdots+a_n,\\ S_n&=a_n+a_{n-1}+\cdots+a_1 .
\end{aligned}
```
Adding term by term, each pair sums to $`a_1+a_n`$ (since moving one step in from each end adds $`d`$ to one term and subtracts $`d`$ from the other), and there are $`n`$ pairs:
```math
2S_n=n\,(a_1+a_n).
```

**Special case.** For $`1+2+\cdots+n`$ ($`a=1`$, $`d=1`$):
```math
\sum_{k=1}^n k=\frac{n(n+1)}{2}.
```

**Check:** $`5+8+11+14`$: $`n=4`$, $`a_1=5`$, $`a_4=14`$, so $`S_4=\frac{4\cdot19}{2}=38`$. Directly, $`5+8+11+14=38`$. ✓

![A staircase of blue squares and its complementary orange staircase filling a 6 by 7 rectangle.](fig/verification-sums-arithmetic-series-p02-1.svg)

*Figure 1. Gauss's pairing as a picture: two copies of the staircase 1 + 2 + … + n (blue and orange) fill an n × (n + 1) rectangle, so the sum is n(n + 1)/2. The same idea gives the sum of any arithmetic sequence: (first + last) × number of terms / 2.*


## Prompt 3

**Zvi:** Can you provide a Lean 4 proof of the formula?

**Claude:**

Here's a Lean 4 proof using Mathlib. To avoid natural-number subtraction, which makes induction proofs awkward, I state the formula multiplied out: for $`a_k=a+dk`$ with $`k=0,\dots,n-1`$,
```math
2\sum_{k=0}^{n-1}(a+dk)+dn=n\,(2a+dn),
```
which is equivalent to $`\sum_{k=0}^{n-1}(a+dk)=na+d\frac{n(n-1)}{2}`$.

```lean
import Mathlib

open Finset

/-- Sum of an arithmetic sequence a, a+d, ..., a+d(n-1), stated without subtraction. -/
theorem arith_sum (a d n : ℕ) :
    2 * (∑ k ∈ range n, (a + d * k)) + d * n = n * (2 * a + d * n) := by
  induction n with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ]
    -- goal: 2 * (S + (a + d * m)) + d * (m + 1) = (m + 1) * (2 * a + d * (m + 1))
    nlinarith [ih]

/-- Gauss's formula, the case a = 0, d = 1 shifted to 1 + ... + n. -/
theorem gauss_sum (n : ℕ) : 2 * (∑ k ∈ range (n + 1), k) = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, mul_add, ih]
    ring
```

**How the proof works.** Induction on $`n`$. The base case is $`0=0`$. In the step, `sum_range_succ` splits off the last term, and the induction hypothesis turns the goal into a polynomial identity, which `ring` (for Gauss's formula) or `nlinarith` (using the hypothesis) closes.

**Notes**
- Mathlib already contains Gauss's formula as `Finset.sum_range_id_mul_two`, so in practice you can cite it.
- Recent Mathlib writes `∑ k ∈ range n, f k`; older versions use `∑ k in range n, f k`.
- I haven't compiled this here. The `gauss_sum` proof is a standard pattern; if `nlinarith` doesn't close the step in `arith_sum`, replacing it with `ring_nf; ring_nf at ih; omega` won't work (omega can't handle products of variables), but `linear_combination ih` should, since the goal minus the hypothesis is an identity.


## Prompt 4

**Zvi:** What about the sum of sums of an arithmetic sequence? For example, consider

```math
s^{(2)}_n=\sum_{i=1}^{n} i= \frac{n(n+1)}{2}
```

and define

```math
s^{(3)}_n= \sum_{i=1}^{n} s^{(2)}_i.
```

Can you find a formula for $`s^{(3)}_n`$?

**Claude:**

Yes. Define $`s^{(1)}_n=n`$ (the sum of $`n`$ ones), $`s^{(2)}_n=\sum_{i=1}^n i`$ and $`s^{(3)}_n=\sum_{i=1}^n s^{(2)}_i`$. Then
```math
s^{(3)}_n=\sum_{i=1}^n\frac{i(i+1)}{2}=\frac{n(n+1)(n+2)}{6}=\binom{n+2}{3}.
```

**Derivation.**
```math
\sum_{i=1}^n\frac{i(i+1)}{2}=\frac12\Big(\sum i^2+\sum i\Big)=\frac12\Big(\frac{n(n+1)(2n+1)}{6}+\frac{n(n+1)}{2}\Big)=\frac{n(n+1)(n+2)}{6}.
```

**These are the tetrahedral numbers:** $`1,4,10,20,35,\dots`$, the number of balls in a triangular pyramid with $`n`$ layers, just as $`s^{(2)}_n`$ are the triangular numbers.

**The general pattern.**
```math
s^{(1)}_n=\binom{n}{1},\quad s^{(2)}_n=\binom{n+1}{2},\quad s^{(3)}_n=\binom{n+2}{3},\quad\text{and in general}\quad s^{(k)}_n=\binom{n+k-1}{k}.
```
It follows from the **hockey-stick identity**
```math
\sum_{i=0}^{n}\binom{i+m}{m}=\binom{n+m+1}{m+1},
```
which is a consequence of Pascal's rule $`\binom{N+1}{m+1}=\binom{N}{m}+\binom{N}{m+1}`$ applied repeatedly. Summing $`s^{(k)}_i=\binom{i+k-1}{k}`$ over $`i`$ is exactly a hockey-stick sum, giving $`\binom{n+k}{k+1}=s^{(k+1)}_n`$.

Geometrically, $`s^{(k)}_n`$ counts the lattice points in a $`k`$-dimensional simplex: segments, triangles, tetrahedra and their higher-dimensional analogues.

![Four rising point series on a log axis, each steeper than the last.](fig/verification-sums-arithmetic-series-p04-1.svg)

*Figure 2. Iterating the sum: s$`^{(1)}_n`$ = n, s$`^{(2)}_n`$ = n(n+1)/2 (triangular numbers), s$`^{(3)}_n`$ = n(n+1)(n+2)/6 (tetrahedral numbers), and in general s$`^{(k)}_n`$ = C(n + k − 1, k), a polynomial of degree k in n, which is the statement the Lean 4 proof establishes by induction.*


## Prompt 5

**Zvi:** Can you provide a Lean 4 proof of the general formula?

**Claude:**

Here's a Lean 4 proof of the general formula, through the hockey-stick identity. To keep natural-number subtraction out of the statements, I index so that the $`k`$-fold sum starting from $`s^{(1)}_n=n`$ is
```math
t_k(n)=\binom{n+k}{k+1},\qquad t_0(n)=n,\qquad t_{k+1}(n)=\sum_{i=0}^{n}t_k(i),
```
so $`t_k=s^{(k+1)}`$. (Including $`i=0`$ in the sum changes nothing, since $`t_k(0)=0`$.)

```lean
import Mathlib

open Finset

/-- Hockey-stick identity: ∑_{i=0}^{n} C(i+m, m) = C(n+m+1, m+1). -/
theorem hockey (m n : ℕ) :
    ∑ i ∈ range (n + 1), Nat.choose (i + m) m = Nat.choose (n + m + 1) (m + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih]
    -- C(n+m+1, m+1) + C(n+1+m, m) = C(n+1+m+1, m+1)
    rw [show n + 1 + m = n + m + 1 by omega, Nat.choose_succ_succ (n + m + 1) m]
    ring

/-- Iterated sums of 1, 2, 3, ...: t k n = ∑_{i ≤ n} t (k-1) i, with t 0 n = n. -/
def t : ℕ → ℕ → ℕ
  | 0, n => n
  | k + 1, n => ∑ i ∈ range (n + 1), t k i

theorem t_eq (k n : ℕ) : t k n = Nat.choose (n + k) (k + 1) := by
  induction k generalizing n with
  | zero => simp [t]
  | succ k ih =>
    simp only [t, ih]
    -- ∑_{i ≤ n} C(i+k, k+1) = C(n+k+1, k+2): the hockey stick after shifting
    sorry -- see note below
```

**The structure of the proof.**
1. `hockey` is proved by induction on $`n`$: split off the last term, use the induction hypothesis, and apply Pascal's rule `Nat.choose_succ_succ`, instantiated explicitly so that it rewrites the right-hand side and not the first binomial coefficient it finds.
2. `t_eq` is proved by induction on $`k`$. The step reduces to $`\sum_{i=0}^{n}\binom{i+k}{k+1}=\binom{n+k+1}{k+2}`$, which is the hockey stick with $`m=k+1`$ after discarding the zero terms $`i<1`$ (because $`\binom{i+k}{k+1}=0`$ for $`i=0`$).

I've left a `sorry` in the final step because the index shift (removing the $`i=0`$ term and reindexing $`i\mapsto i-1`$, which needs `Finset.sum_range_succ'`) is fiddly to get exactly right without running Lean, and I'd rather mark it than give you a proof that looks complete and doesn't compile. If you paste the error messages from Lean, I can finish it; the cleanest route is to prove the variant `∑ i ∈ range (n + 1), Nat.choose (i + k) (k + 1) = Nat.choose (n + k + 1) (k + 2)` directly by the same induction as `hockey`, which avoids reindexing altogether.

Mathlib may also contain the hockey-stick identity under a name like `Nat.sum_range_choose` or in the `Finset.sum_range_choose_succ` family; searching for it with `exact?` is worth a try.
