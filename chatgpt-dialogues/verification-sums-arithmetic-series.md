# Sums of Arithmetic Series

*Abstraction and Verification — Sums of Arithmetic Series*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you define an arithmetic sequence?

**ChatGPT:**

An arithmetic progression is a sequence with constant successive difference $d$. If the first term is $a$, term $j+1$ is $a+jd$ for $j=0,1,\ldots$.

## Prompt 2

**Zvi:** Can you compute a formula for the sum of an arithmetic sequence?

**ChatGPT:**

Add the list of $n$ terms to its reversal. Each of the $n$ pairs sums to $2a+(n-1)d$, so $S_n=n[2a+(n-1)d]/2$. For $n=0$ the sum is zero.

## Prompt 3

**Zvi:** Can you provide a Lean 4 proof of the formula?

**ChatGPT:**

Here is the doubled formula over the integers, which avoids ambiguity about division. Cast the index to an integer before subtracting one. The proof uses the next-term identity and ring arithmetic. 
~~~lean
import Mathlib
open Finset
example (a d : ℤ) (n : ℕ) :
    2 * (∑ i ∈ range n, (a + (i : ℤ) * d)) =
      (n : ℤ) * (2*a + ((n : ℤ)-1)*d) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, mul_add, ih]
    push_cast
    ring
~~~
This listing is uncompiled.

## Prompt 4

**Zvi:** What about the sum of sums of an arithmetic sequence? For example, consider

$$

    s^{(2)}_n=\sum_{i=1}^{n} i= \frac{n(n+1)}{2}

$$

and define

$$

    s^{(3)}_n= \sum_{i=1}^{n} s^{(2)}_i.

$$

Can you find a formula for $s^{(3)}_n$?

**ChatGPT:**

The triangular number is $\binom{i+1}{2}$. Pascal's identity expresses it as $\binom{i+2}{3}-\binom{i+1}{3}$. Summing telescopes, giving $s_n^{(3)}=\binom{n+2}{3}=n(n+1)(n+2)/6$. Repeating the same step gives $s_n^{(k)}=\binom{n+k-1}{k}$ when $s_n^{(1)}=n$.

## Prompt 5

**Zvi:** Can you provide a Lean 4 proof of the general formula?

**ChatGPT:**

The following general hockey-stick identity gives each summation step. Summing $\binom{i+k}{k}$ for $0\le i<n$ yields $\binom{n+k}{k+1}$, with zero at $n=0$. 
~~~lean
import Mathlib
open Finset
example (n k : ℕ) :
    (∑ i ∈ range n, Nat.choose (i+k) k) = Nat.choose (n+k) (k+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, Nat.succ_add, Nat.choose_succ_succ]
    omega
~~~
This is an uncompiled Mathlib proof; the mathematical induction is Pascal's identity at the upper endpoint.

[Dialogue index](README.md)
