-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: The Universal Collection  [architecture-universal-collection], prompt 9
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#architecture-universal-collection-p9
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import Mathlib
open Finset

theorem hockey (m n : ℕ) :
    ∑ i ∈ range (n + 1), Nat.choose (i + m) m = Nat.choose (n + m + 1) (m + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, show n + 1 + m = n + m + 1 by omega,
        Nat.choose_succ_succ (n + m + 1) m]
    ring
