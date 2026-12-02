-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Sums of Arithmetic Series  [verification-sums-arithmetic-series], prompt 3
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#verification-sums-arithmetic-series-p3
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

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
