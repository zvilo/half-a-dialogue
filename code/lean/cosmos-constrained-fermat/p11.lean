-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Fermat's Principle with Constraints  [cosmos-constrained-fermat], prompt 11
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#cosmos-constrained-fermat-p11
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import Mathlib

/-- Coercivity of the second variation (variable `lam` instead of the reserved `λ`). -/
theorem fermat_coercive {X Y : Type*} [NormedAddCommGroup X] [NormedAddCommGroup Y]
    (J : X → Y) (I : X → ℝ) (C lam : ℝ)
    (hC : 0 < C) (hlam : C / 2 < lam)
    (hJ : ∀ v, ‖v‖ ≤ C * ‖J v‖)
    (hI : ∀ v, -C * ‖J v‖ ^ 2 ≤ I v) (v : X) :
    (2 * lam - C) * (‖v‖ / C) ^ 2 ≤ I v + 2 * lam * ‖J v‖ ^ 2 := by
  have hc : 0 ≤ 2 * lam - C := by linarith
  have hd : ‖v‖ / C ≤ ‖J v‖ := (div_le_iff₀ hC).2 (by simpa [mul_comm] using hJ v)
  have hp : 0 ≤ ‖v‖ / C := div_nonneg (norm_nonneg v) hC.le
  have hs : (‖v‖ / C) ^ 2 ≤ ‖J v‖ ^ 2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hd) (add_nonneg (norm_nonneg (J v)) hp)]
  calc (2 * lam - C) * (‖v‖ / C) ^ 2 ≤ (2 * lam - C) * ‖J v‖ ^ 2 :=
        mul_le_mul_of_nonneg_left hs hc
    _ ≤ I v + 2 * lam * ‖J v‖ ^ 2 := by linarith [hI v]

/-- From a Taylor expansion with a small remainder to a strict minimum. -/
theorem strict_minimum_from_taylor (S S₀ B r n a : ℝ) (ha : 0 < a) (hn : 0 < n)
    (hB : a * n ^ 2 ≤ B) (hr : |r| ≤ a / 4 * n ^ 2)
    (hTaylor : S - S₀ = B / 2 + r) : S₀ < S := by
  have hr_lower : -(a / 4 * n ^ 2) ≤ r := (abs_le.mp hr).1
  have hpos : 0 < a * n ^ 2 := mul_pos ha (pow_pos hn 2)
  linarith
