-- Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
-- Dialogue: Birkhoff Polytopes  [geometry-birkhoff-polytopes], prompt 11
-- Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#geometry-birkhoff-polytopes-p11
-- Status: NOT COMPILED: no Lean 4 / Mathlib toolchain was available; lemma names may need fixing.
-- Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import Mathlib

open Set

/-- The unit cube `[0,1]^ι` in the function space `ι → ℝ`. -/
def cube (ι : Type*) : Set (ι → ℝ) := {x | ∀ i, 0 ≤ x i ∧ x i ≤ 1}

lemma convex_cube (ι : Type*) : Convex ℝ (cube ι) := by
  intro x hx y hy a b ha hb hab i
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  obtain ⟨hx0, hx1⟩ := hx i
  obtain ⟨hy0, hy1⟩ := hy i
  constructor
  · nlinarith [mul_nonneg ha hx0, mul_nonneg hb hy0]
  · nlinarith [mul_le_mul_of_nonneg_left hx1 ha, mul_le_mul_of_nonneg_left hy1 hb]

/-- A 0/1 point is an extreme point of the cube. -/
lemma mem_extremePoints_cube {ι : Type*} {x : ι → ℝ} (hx : ∀ i, x i = 0 ∨ x i = 1) :
    x ∈ (cube ι).extremePoints ℝ := by
  rw [mem_extremePoints]
  refine ⟨fun i => by rcases hx i with h | h <;> simp [h], ?_⟩
  intro x₁ hx₁ x₂ hx₂ hseg
  obtain ⟨a, b, ha, hb, hab, hxe⟩ := hseg
  -- coordinatewise: a * x₁ i + b * x₂ i = x i with a, b > 0
  have key : ∀ i, x₁ i = x i ∧ x₂ i = x i := by
    intro i
    have e : a * x₁ i + b * x₂ i = x i := by
      have := congrFun hxe i
      simpa [Pi.add_apply, Pi.smul_apply, smul_eq_mul] using this
    obtain ⟨h10, h11⟩ := hx₁ i
    obtain ⟨h20, h21⟩ := hx₂ i
    rcases hx i with h | h
    · rw [h] at e ⊢
      constructor
      · nlinarith [mul_nonneg hb.le h20, mul_pos ha hb]
      · nlinarith [mul_nonneg ha.le h10, mul_pos ha hb]
    · rw [h] at e ⊢
      constructor
      · nlinarith [mul_nonneg hb.le (sub_nonneg.mpr h21), mul_pos ha hb]
      · nlinarith [mul_nonneg ha.le (sub_nonneg.mpr h11), mul_pos ha hb]
  exact ⟨funext fun i => (key i).1, funext fun i => (key i).2⟩

/-- The axial permutation tensor `Σ_i e_i ⊗ e_{σ i} ⊗ e_{τ i}`. -/
def permTensor {n : ℕ} (σ τ : Equiv.Perm (Fin n)) : Fin n × Fin n × Fin n → ℝ :=
  fun p => if p.2.1 = σ p.1 ∧ p.2.2 = τ p.1 then 1 else 0

/-- The set of all permutation tensors. -/
def permTensors (n : ℕ) : Set (Fin n × Fin n × Fin n → ℝ) :=
  range fun st : Equiv.Perm (Fin n) × Equiv.Perm (Fin n) => permTensor st.1 st.2

lemma permTensor_zero_one {n : ℕ} (σ τ : Equiv.Perm (Fin n)) (p : Fin n × Fin n × Fin n) :
    permTensor σ τ p = 0 ∨ permTensor σ τ p = 1 := by
  unfold permTensor; split_ifs <;> simp

/-- **Theorem.** The extreme points of the tensor permutation polytope are exactly
the permutation tensors. -/
theorem extremePoints_tensorPolytope (n : ℕ) :
    (convexHull ℝ (permTensors n)).extremePoints ℝ = permTensors n := by
  apply Subset.antisymm extremePoints_convexHull_subset
  rintro _ ⟨⟨σ, τ⟩, rfl⟩
  -- the convex hull lies in the cube
  have hsub : convexHull ℝ (permTensors n) ⊆ cube _ := by
    refine convexHull_min ?_ (convex_cube _)
    rintro _ ⟨⟨σ', τ'⟩, rfl⟩ p
    rcases permTensor_zero_one σ' τ' p with h | h <;> simp [h]
  -- extreme in the cube and contained in the hull ⇒ extreme in the hull
  exact inter_extremePoints_subset_extremePoints_of_subset hsub
    ⟨subset_convexHull ℝ _ ⟨⟨σ, τ⟩, rfl⟩,
     mem_extremePoints_cube (permTensor_zero_one σ τ)⟩
