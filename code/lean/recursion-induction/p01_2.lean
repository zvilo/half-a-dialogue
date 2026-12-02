-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Induction  [recursion-induction], prompt 1
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-induction-p1
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

theorem gauss_sum' (n : ℕ) : ∑ i ∈ Icc 1 n, i = n * (n + 1) / 2 := by
  rw [← gauss_sum n]
  omega
