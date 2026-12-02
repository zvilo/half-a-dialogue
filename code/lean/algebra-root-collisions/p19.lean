-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Root Collisions  [algebra-root-collisions], prompt 19
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#algebra-root-collisions-p19
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import Mathlib

open Complex

/-- If s^2 = 1 - 4t, then (-1 ± s)/2 are roots of z^2 + z + t. -/
theorem root_plus (t s : ℂ) (hs : s ^ 2 = 1 - 4 * t) :
    ((-1 + s) / 2) ^ 2 + (-1 + s) / 2 + t = 0 := by
  linear_combination hs / 4

theorem root_minus (t s : ℂ) (hs : s ^ 2 = 1 - 4 * t) :
    ((-1 - s) / 2) ^ 2 + (-1 - s) / 2 + t = 0 := by
  linear_combination hs / 4

/-- "Momentum conservation": the sum of the roots is -1 for every t. -/
theorem roots_sum (s : ℂ) : (-1 + s) / 2 + (-1 - s) / 2 = -1 := by
  ring

/-- Orthogonality: a real separation (before) and a purely imaginary separation (after)
    are orthogonal as vectors in ℝ², i.e. Re (u * conj v) = 0. -/
theorem orthogonal_separation (u v : ℝ) :
    ((u : ℂ) * (starRingEnd ℂ) ((v : ℂ) * I)).re = 0 := by
  simp [Complex.mul_re, Complex.conj_re, Complex.conj_im]
