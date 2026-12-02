-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Infinitely Many Natural Numbers  [recursion-infinitely-many-natural-numbers], prompt 9
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-infinitely-many-natural-numbers-p9
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import Mathlib

theorem primes_infinite' :
    ∀ n : ℕ, ∃ p : ℕ, Nat.Prime p ∧ p > n := by
  intro n
  obtain ⟨p, hle, hp⟩ := Nat.exists_infinite_primes (n + 1)
  exact ⟨p, hp, by omega⟩
