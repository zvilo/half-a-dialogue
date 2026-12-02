# Induction

*Recursion and Induction — Induction*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Ask your favorite LLM whether it can prove the equation

```math
\sum_{i=1}^n i= \frac{n(n+1)}{2}
```

by induction in Lean 4.

**Claude:**

Yes, I can. Here's a proof in Lean 4 with Mathlib. To avoid division in the natural numbers, which is truncating, I prove the equivalent statement with the factor 2 moved to the left:
```math
2\sum_{i=1}^{n}i=n(n+1).
```

```lean
import Mathlib

open Finset

/-- Gauss's formula: 2 * (1 + 2 + ... + n) = n * (n + 1). -/
theorem gauss_sum (n : ℕ) : 2 * (∑ i ∈ Icc 1 n, i) = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [sum_Icc_succ_top (by omega : 1 ≤ k + 1), mul_add, ih]
    ring
```

**How it works**
- `induction n` sets up the two cases.
- **Base case** $`n=0`$: the sum over the empty interval $`[1,0]`$ is $`0`$, and $`0\cdot1=0`$; `simp` closes it.
- **Inductive step:** `sum_Icc_succ_top` splits off the last term, $`\sum_{i=1}^{k+1}i=\sum_{i=1}^{k}i+(k+1)`$. Distributing the 2 and using the induction hypothesis turns the goal into $`k(k+1)+2(k+1)=(k+1)(k+2)`$, which `ring` proves.

**The version with division.** If you want the formula exactly as $`\frac{n(n+1)}{2}`$:
```lean
theorem gauss_sum' (n : ℕ) : ∑ i ∈ Icc 1 n, i = n * (n + 1) / 2 := by
  rw [← gauss_sum n]
  omega
```
Here `omega` handles the division by 2, since $`2\cdot S/2=S`$.

**Mathlib already has it.** The library contains `Finset.sum_range_id_mul_two : (∑ i ∈ range n, i) * 2 = n * (n - 1)`, the same fact with the sum starting at 0 and ending at $`n-1`$.

**A caveat.** I can't run Lean here, so I haven't compiled this. The structure is standard, but lemma names in Mathlib sometimes change between versions; for example, if `sum_Icc_succ_top` isn't found, `Finset.sum_Icc_succ_top` or a version with `range` (`sum_range_succ`) will do the same job. Test it at live.lean-lang.org, and if Lean reports an error, the message will say which step to fix.

![Three boxes: base case, inductive step, conclusion, with a Lean 4 skeleton above.](fig/recursion-induction-p01-1.svg)

*Figure 1. The structure of the proof asked for: a base case and an inductive step, n(n+1)/2 + (n+1) = (n+1)(n+2)/2. In Lean 4 the division is the delicate point (natural-number division truncates), so the usual formal statement is 2·Σ i = n(n+1), which the reader is invited to try with their own LLM.*
