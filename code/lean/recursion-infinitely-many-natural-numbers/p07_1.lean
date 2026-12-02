-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Infinitely Many Natural Numbers  [recursion-infinitely-many-natural-numbers], prompt 7
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-infinitely-many-natural-numbers-p7
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import Mathlib

theorem naturals_infinite' : ∀ n : ℕ, ∃ m : ℕ, m > n := by
  intro n
  induction n with
  | zero =>
    -- for n = 0, take m = 1
    exact ⟨1, Nat.one_pos⟩
  | succ k ih =>
    -- from m > k, get m + 1 > k + 1
    obtain ⟨m, hm⟩ := ih
    exact ⟨m + 1, Nat.succ_lt_succ hm⟩
