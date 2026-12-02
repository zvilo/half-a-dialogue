-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: When Fractals Are Connected  [graphs-fractals-connected], prompt 13
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-fractals-connected-p13
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import Mathlib

open Set

/-! ### 1. Nested intersections of compact connected sets -/

theorem isConnected_iInter_of_antitone
    {X : Type*} [TopologicalSpace X] [T2Space X]
    (K : ℕ → Set X) (hanti : Antitone K)
    (hcpt : ∀ n, IsCompact (K n)) (hconn : ∀ n, IsConnected (K n)) :
    IsConnected (⋂ n, K n) := by
  constructor
  · -- Cantor's intersection theorem: nonempty
    sorry
  · -- Preconnected: argue as in the paper proof.
    -- If ⋂ K n ⊆ U ∪ V with U, V disjoint open and meeting the intersection,
    -- then (K n \ (U ∪ V)) is a decreasing family of compact sets with empty
    -- intersection, so some K N ⊆ U ∪ V; K N is connected, contradiction.
    sorry

/-! ### 2. The digit attractor -/

variable {d m : ℕ} (D : Finset (Fin d → ℤ))

/-- The contraction associated with a digit `a`. -/
def f (m : ℕ) (a : Fin d → ℤ) (x : Fin d → ℝ) : Fin d → ℝ :=
  fun i => (x i + a i) / m

/-- Level-n approximations, starting from the unit cube. -/
def approx (m : ℕ) : ℕ → Set (Fin d → ℝ)
  | 0     => Set.pi univ (fun _ => Icc (0 : ℝ) 1)
  | n + 1 => ⋃ a ∈ D, f m a '' approx m n

/-- The digit attractor: points with expansions ∑ a_k m^{-k}, a_k ∈ D. -/
def attractor (m : ℕ) : Set (Fin d → ℝ) :=
  { x | ∃ a : ℕ → (Fin d → ℤ), (∀ k, a k ∈ D) ∧
        ∀ i, HasSum (fun k => (a k i : ℝ) / (m : ℝ) ^ (k + 1)) (x i) }

theorem attractor_eq_iInter (hm : 2 ≤ m)
    (hD : ∀ a ∈ D, ∀ i, 0 ≤ a i ∧ a i < m) :
    attractor D m = ⋂ n, approx D m n := by
  -- ⊆: truncating a digit sequence after n digits lands in approx n.
  -- ⊇: choose digits level by level (nested cubes, König/compactness),
  --    then the partial sums converge to x.
  sorry

/-! ### 3. Hata's criterion (direction ⇐) -/

theorem isConnected_attractor_of_graph (hm : 2 ≤ m)
    (hD : ∀ a ∈ D, ∀ i, 0 ≤ a i ∧ a i < m) (hne : D.Nonempty)
    (hG : -- the intersection graph on D is connected
      sorry) :
    IsConnected (attractor D m) := by
  rw [attractor_eq_iInter D hm hD]
  apply isConnected_iInter_of_antitone
  · sorry -- antitone: f a maps the unit cube into itself
  · sorry -- each approx n is compact: finite union of continuous images
  · sorry -- each approx n is connected: induction, using hG and attractor ⊆ approx n
