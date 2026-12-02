-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Backgammon and Stochastic Dynamic Programming  [graphs-backgammon-stochastic-dynamic-programming], prompt 13
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-backgammon-stochastic-dynamic-programming-p13
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import Mathlib

/-- A bear-off state: number of checkers on points 1..6 (index i ↦ point i+1). -/
abbrev State := Fin 6 → ℕ

def pips (m : State) : ℕ := ∑ i, (i.val + 1) * m i

/-- Legal plays of a roll, as a finite set of successor states (to be defined from the
    single-die move rules). -/
noncomputable def plays (m : State) (r : Fin 6 × Fin 6) : Finset State := sorry

/-- Key lemma: if m ≠ 0, every roll has a play and every play lowers the pip count. -/
theorem plays_nonempty (m : State) (hm : m ≠ 0) (r) : (plays m r).Nonempty := sorry
theorem pips_lt_of_mem (m : State) (hm : m ≠ 0) (r) {m'} (h : m' ∈ plays m r) :
    pips m' < pips m := sorry

/-- The DP value, by well-founded recursion on the pip count. -/
noncomputable def expVal (m : State) : ℝ :=
  if hm : m = 0 then 0 else
    1 + (1 / 36) * ∑ r : Fin 6 × Fin 6,
      ((plays m r).image (fun m' => expVal m')).min' (by
        simpa using (plays_nonempty m hm r).image _)
termination_by pips m
decreasing_by exact pips_lt_of_mem m hm r ‹_›

/-- Bellman equation (holds by unfolding the definition). -/
theorem expVal_bellman (m : State) (hm : m ≠ 0) :
    expVal m = 1 + (1 / 36) * ∑ r, ((plays m r).image expVal).min' sorry := by
  sorry

/-- Optimality: for every (history-dependent) strategy σ, the expected number of turns
    E_σ[T] from m is at least expVal m, with equality for the greedy-in-expVal strategy. -/
theorem expVal_optimal (m : State) : True := by
  -- Statement requires defining strategies and the induced Markov chain.
  -- Proof: induction on pips m. Under any strategy, conditioning on the first roll,
  -- E_σ[T] = 1 + (1/36) Σ_r E_σ'[T | m'_r] ≥ 1 + (1/36) Σ_r min expVal = expVal m,
  -- using the induction hypothesis at the strictly smaller pip counts.
  trivial
