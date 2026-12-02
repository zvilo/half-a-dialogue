-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Infinitely Many Natural Numbers  [recursion-infinitely-many-natural-numbers], prompt 9
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#recursion-infinitely-many-natural-numbers-p9
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

theorem primes_infinite_euclid :
    ∀ n : ℕ, ∃ p : ℕ, Nat.Prime p ∧ p > n := by
  intro n
  have hN : (n.factorial + 1) ≠ 1 := by
    have := Nat.factorial_pos n
    omega
  set p := Nat.minFac (n.factorial + 1) with hpdef
  have hp : Nat.Prime p := Nat.minFac_prime hN
  refine ⟨p, hp, ?_⟩
  by_contra h
  push_neg at h
  -- p ≤ n, so p divides n!
  have h1 : p ∣ n.factorial := Nat.dvd_factorial hp.pos h
  -- p divides n! + 1
  have h2 : p ∣ n.factorial + 1 := Nat.minFac_dvd _
  -- so p divides 1
  have h3 : p ∣ 1 := (Nat.dvd_add_right h1).mp h2
  exact hp.one_lt.ne' (Nat.dvd_one.mp h3)
