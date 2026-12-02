# Induction

*Recursion and Induction — Induction*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Ask your favorite LLM whether it can prove the equation

$$

    \sum_{i=1}^n i= \frac{n(n+1)}{2}

$$

by induction in Lean 4.

**ChatGPT:**

Here is a Lean 4 induction using Mathlib. The summand is indexed from zero, so adding one to the index gives exactly the integers $1$ through $n$. The auxiliary doubled identity keeps division out of the induction. The code has not been compiled here. 
~~~lean
import Mathlib
open Finset
theorem triangular (n : ℕ) : (∑ i ∈ range n, (i + 1)) = n * (n + 1) / 2 := by
  have h : ∀ k : ℕ, 2 * (∑ i ∈ range k, (i + 1)) = k * (k + 1) := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [sum_range_succ, Nat.mul_add, ih]
      ring
  have hn := h n
  omega
~~~

[Dialogue index](README.md)
