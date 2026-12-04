-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Comparing the Inequalities of Physics  [cosmos-physics-inequalities], prompt 11
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#cosmos-physics-inequalities-p11
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import Mathlib

/-- Theorem 3, algebraic core: a conserved total split into an observed part
and a growing hidden defect forces the observed part to decrease. -/
theorem observed_decreases (Q₀ Qₜ D₀ Dₜ J : ℝ)
    (h₀ : Q₀ + D₀ = J) (hₜ : Qₜ + Dₜ = J) (hD : D₀ ≤ Dₜ) : Qₜ ≤ Q₀ := by
  linarith

/-- The exact form: the observed loss equals the growth of the defect. -/
theorem loss_eq_defect_growth (Q₀ Qₜ D₀ Dₜ J : ℝ)
    (h₀ : Q₀ + D₀ = J) (hₜ : Qₜ + Dₜ = J) : Q₀ - Qₜ = Dₜ - D₀ := by
  linarith

/-- Theorem 2, algebraic core: a norm split into two squares bounds each part. -/
theorem part_le_total (x Tx Lx : ℝ) (h : x ^ 2 = Tx ^ 2 + Lx ^ 2) : Tx ^ 2 ≤ x ^ 2 := by
  nlinarith [sq_nonneg Lx]
