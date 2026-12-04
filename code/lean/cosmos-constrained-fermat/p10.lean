-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Fermat's Principle with Constraints  [cosmos-constrained-fermat], prompt 10
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#cosmos-constrained-fermat-p10
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import Mathlib

noncomputable section
open Real

/-- The algebraic heart of the positivity argument. -/
theorem fermat_second_variation_positive
    (a b C lam : ℝ) (hb : 0 < b)
    (hbound : a ≤ C * b) (hlam : C / 2 < lam) :
    0 < -a + 2 * lam * b := by
  have hpos : 0 < 2 * lam - C := by linarith
  have hmul := mul_pos hpos hb
  nlinarith

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

/-- The second variation, with the Jacobi operator `J`. -/
def secondVariation (J : H → H) (lam : ℝ) (V : H) : ℝ :=
  -inner ℝ (J V) V + 2 * lam * ‖J V‖ ^ 2

/-- If ‖V‖ ≤ C ‖J V‖ for all V, and lam > C/2, the second variation is positive. -/
theorem generalized_fermat_stability
    (J : H → H) (C lam : ℝ)
    (hEstimate : ∀ V : H, ‖V‖ ≤ C * ‖J V‖)
    (hlam : C / 2 < lam) (V : H) (hV : V ≠ 0) :
    0 < secondVariation J lam V := by
  have hJV : J V ≠ 0 := by
    intro hz
    have h := hEstimate V
    rw [hz, norm_zero, mul_zero] at h
    exact hV (norm_eq_zero.mp (le_antisymm h (norm_nonneg V)))
  have hn : 0 < ‖J V‖ := norm_pos_iff.mpr hJV
  have hbound : inner ℝ (J V) V ≤ C * ‖J V‖ ^ 2 := by
    calc inner ℝ (J V) V ≤ ‖J V‖ * ‖V‖ := real_inner_le_norm _ _
      _ ≤ ‖J V‖ * (C * ‖J V‖) := mul_le_mul_of_nonneg_left (hEstimate V) (norm_nonneg _)
      _ = C * ‖J V‖ ^ 2 := by ring
  have hpositive : 0 < (2 * lam - C) * ‖J V‖ ^ 2 :=
    mul_pos (by linarith) (pow_pos hn 2)
  unfold secondVariation
  nlinarith

end
