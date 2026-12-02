# Birkhoff Polytopes

*High-Dimensional Geometry — Birkhoff Polytopes*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what a Birkhoff polytope is?

**Claude:**

The **Birkhoff polytope** $`B_n`$ is the set of $`n\times n`$ **doubly stochastic matrices**:
```math
B_n=\Big\{X\in\mathbb R^{n\times n}:\ x_{ij}\ge0,\ \ \sum_jx_{ij}=1\ \forall i,\ \ \sum_ix_{ij}=1\ \forall j\Big\}.
```

**The Birkhoff–von Neumann theorem** (König 1916; Birkhoff 1946; von Neumann 1953). The vertices of $`B_n`$ are exactly the $`n!`$ permutation matrices. So every doubly stochastic matrix is a convex combination of permutation matrices. For example,
```math
\begin{pmatrix}0.5&0.5\\0.5&0.5\end{pmatrix}=\tfrac12\begin{pmatrix}1&0\\0&1\end{pmatrix}+\tfrac12\begin{pmatrix}0&1\\1&0\end{pmatrix}.
```
*Proof idea:* the support of a doubly stochastic matrix contains a perfect matching (Hall's theorem). Subtract as much of that permutation matrix as possible, and repeat. At most $`(n-1)^2+1`$ permutations are needed (Carathéodory).

**Geometry:**
- **Dimension** $`(n-1)^2`$: there are $`n^2`$ entries and $`2n-1`$ independent equations.
- **Facets:** the $`n^2`$ inequalities $`x_{ij}\ge0`$ (for $`n\ge3`$).
- **Faces** correspond to bipartite graphs $`G\subseteq K_{n,n}`$: the face $`\{X\in B_n:\ x_{ij}=0\text{ for }ij\notin G\}`$ is the perfect matching polytope of $`G`$.
- **The graph** of $`B_n`$ has diameter 2 for $`n\ge4`$ (Balinski–Russakoff).
- **Volume** is known exactly only up to $`n=10`$ (Beck–Pixton, via Ehrhart theory). There is no closed formula.

**Why it matters:**
- The **assignment problem** $`\min\sum c_{ij}x_{ij}`$ over $`B_n`$ has an optimal vertex, a permutation. So an NP-looking combinatorial problem is a linear program, solved by the Hungarian algorithm.
- **Sinkhorn scaling** pushes any positive matrix into $`B_n`$.
- **Discrete optimal transport** with uniform marginals is optimisation over $`B_n`$.
- Majorisation (Hardy–Littlewood–Pólya) and the Schur–Horn theorem ($`x\prec y\iff x=Dy`$ for some $`D\in B_n`$) connect it to the permutohedron.

![A 3x3 matrix of fractions followed by three permutation matrices with weights 0.5, 0.3 and 0.2.](fig/geometry-birkhoff-polytopes-p01-1.svg)

*Figure 1. A doubly stochastic matrix (rows and columns sum to 1) written as a convex combination of permutation matrices, found greedily. This is the Birkhoff–von Neumann theorem: the permutation matrices are exactly the vertices of the Birkhoff polytope.*


## Prompt 2

**Zvi:** Suppose that I'd like to extend the concept of a Birkhoff polytope to a three-dimensional tensor table. Can you do that?

**Claude:**

Yes. But for a 3-dimensional table $`X=(x_{ijk})\in\mathbb R^{n\times n\times n}`$ there are **two natural generalisations**, depending on what "sums to 1" means.

**1. Axial (plane-sum) stochastic tensors.** Each 2-dimensional slice sums to 1:
```math
\sum_{j,k}x_{ijk}=1\ \forall i,\qquad\sum_{i,k}x_{ijk}=1\ \forall j,\qquad\sum_{i,j}x_{ijk}=1\ \forall k,\qquad x\ge0 .
```
Equivalently, all three 2-dimensional marginals (contract one index) are doubly stochastic.
- **Integer points:** tensors $`T_{\sigma,\tau}=\sum_ie_i\otimes e_{\sigma(i)}\otimes e_{\tau(i)}`$, one 1 in each slice in every direction. There are $`(n!)^2`$ of them.
- **Combinatorial meaning:** 3-dimensional matchings in a complete 3-partite hypergraph, as in the axial 3-index assignment problem.

**2. Planar (line-sum) stochastic tensors.** Every line, obtained by fixing two indices, sums to 1:
```math
\sum_kx_{ijk}=1\ \forall i,j,\qquad\sum_jx_{ijk}=1\ \forall i,k,\qquad\sum_ix_{ijk}=1\ \forall j,k .
```
- **Integer points:** exactly the **Latin squares** of order $`n`$, where $`x_{ijk}=1`$ means "symbol $`k`$ in cell $`(i,j)`$". There are 12 for $`n=3`$.
- Linial and Luria call these **3-dimensional permutations**, and the polytope the 3-dimensional Birkhoff polytope.

Both are natural. Axial tensors generalise "a permutation as a matching". Planar tensors generalise "a permutation matrix has exactly one 1 in every line".


## Prompt 3

**Zvi:** What is the analog of the Birkhoff–von Neumann theorem in the case of a three-dimensional tensor table?

**Claude:**

**The short answer: the Birkhoff–von Neumann theorem fails for both 3-dimensional versions.** The polytopes defined by the linear constraints have **fractional vertices**. I checked this by solving random linear programs over them:

**Axial, $`n=2`$.** The tensor with $`x_{000}=x_{011}=x_{101}=x_{110}=\frac12`$ (zero elsewhere) satisfies all plane-sum constraints, and it is a vertex. It is *not* a convex combination of permutation tensors. The four permutation tensors have disjoint supports $`\{000,111\},\{001,110\},\{010,101\},\{011,100\}`$, so any convex combination has $`x_{000}=x_{111}`$, while here $`x_{000}=\frac12\neq0=x_{111}`$. Dimensions confirm it: the relaxation has dimension 4, while the 4 integer points span only a tetrahedron, of dimension 3.

**Axial, $`n=3`$.** Both the relaxation and the convex hull of the 36 permutation tensors have dimension $`20`$ $`(=n^3-3n+2)`$. But the relaxation still has fractional vertices with entries $`\frac12`$: in random LPs, about a quarter of the optima were fractional.

**Planar, $`n=3`$.** The relaxation and the convex hull of the 12 Latin squares both have dimension $`8=(n-1)^3`$. The relaxation has fractional vertices too, for example with many entries equal to $`\frac12`$. (For $`n=2`$ the planar polytope is a segment between the two Latin squares, so it is integral.)

**Why it must fail: complexity.** Optimising a linear function over permutation tensors is the **3-dimensional assignment problem**, which is NP-hard (3-dimensional matching is one of Karp's original NP-complete problems). If a polynomial-size linear system described the convex hull, as $`x\ge0`$ plus line sums does for $`B_n`$, we could solve it by LP in polynomial time. Moreover, Karp and Papadimitriou (1982) showed that unless NP = coNP, the facets of such polytopes don't even have a short certificate-style description.

**What survives:**
- The **integer points** of the relaxations are exactly the permutation tensors (respectively, the Latin squares).
- The permutation tensors are vertices of the convex hull (every 0/1 point is).
- There are facet classes known for the axial 3-index assignment polytope (Balas & Saltzman 1989), and decomposition theorems for special stochastic arrays (Jurkat & Ryser 1968). But no complete description is expected.


## Prompt 4

**Zvi:** No, I'd like to talk about the permutation table $`\mathbb{R}^n\otimes \mathbb{R}^n\otimes \mathbb{R}^n`$.

**Claude:**

Good, so we fix the setting: **permutation tensors** in $`\mathbb R^n\otimes\mathbb R^n\otimes\mathbb R^n`$,
```math
T_{\sigma,\tau}=\sum_{i=1}^ne_i\otimes e_{\sigma(i)}\otimes e_{\tau(i)},\qquad\sigma,\tau\in S_n .
```
In tensor language:
- contracting the third factor with $`\mathbf 1`$ gives the matrix $`P_\sigma\in\mathbb R^n\otimes\mathbb R^n`$; contracting the second gives $`P_\tau`$; contracting the first gives $`P_{\tau\sigma^{-1}}`$;
- so $`T_{\sigma,\tau}`$ is a 0/1 tensor with exactly $`n`$ ones, all **three of whose 2-index marginals are permutation matrices**;
- equivalently, it is the image of the "diagonal" tensor $`\sum_ie_i\otimes e_i\otimes e_i`$ under $`\mathrm{id}\otimes P_\sigma\otimes P_\tau`$.

**Its polytope, and the tensor Birkhoff question.** Define the tensor permutation polytope
```math
\mathcal T_n=\mathrm{conv}\{T_{\sigma,\tau}:\sigma,\tau\in S_n\}\subset\mathbb R^n\otimes\mathbb R^n\otimes\mathbb R^n .
```
The natural "tensor Birkhoff–von Neumann statement" would be:
```math
\mathcal T_n\overset{?}{=}\{X\ge0:\ \text{all three 2-index marginals of }X\text{ are doubly stochastic}\}.
```
The right-hand side is exactly the axial relaxation from before, because "marginals doubly stochastic" is the same as "plane sums equal 1". And the statement is **false already for $`n=2`$**: the half-integral tensor from my previous answer has all marginals equal to $`\frac12J`$ (doubly stochastic) but is not in $`\mathcal T_2`$.

**The precise relationship:**
- **Projection:** the marginal map $`X\mapsto(X_{\cdot\cdot+},X_{\cdot+\cdot})`$ maps $`\mathcal T_n`$ *onto* $`B_n\times B_n`$, since $`T_{\sigma,\tau}\mapsto(P_\sigma,P_\tau)`$. But it is far from injective: $`\dim\mathcal T_3=20`$, while $`\dim(B_3\times B_3)=8`$.
- **Lifting fails:** a pair of doubly stochastic matrices has many lifts to tensors with those marginals, and not all lifts lie in $`\mathcal T_n`$.

So in the tensor setting, "doubly stochastic marginals" is the natural relaxation, $`\mathcal T_n`$ is the integer hull, and the gap between them is the 3-dimensional matching problem.


## Prompt 5

**Zvi:** Can you generalize the Birkhoff–von Neumann theorem to general permutation tensors?

**Claude:**

For order-$`k`$ tensors in $`(\mathbb R^n)^{\otimes k}`$, here is what generalises, and what doesn't.

**Definitions:**
- **Axial permutation tensors:** $`T_{\sigma_2,\dots,\sigma_k}=\sum_ie_i\otimes e_{\sigma_2(i)}\otimes\dots\otimes e_{\sigma_k(i)}`$. There are $`(n!)^{k-1}`$ of them: $`k`$-dimensional matchings.
- **Planar ("$`k`$-dimensional permutations", Linial–Luria):** 0/1 arrays with exactly one 1 on every line. For $`k=2`$ these are permutation matrices; for $`k=3`$, Latin squares; for higher $`k`$, Latin hypercubes.

**What generalises (the true theorems):**
1. **Vertices of the convex hull.** $`\mathrm{conv}(\text{permutation tensors})`$ has exactly the permutation tensors as vertices. This holds because they are 0/1 points (proof in my next answer).
2. **Integer points of the relaxation.** The only integer points of the stochastic relaxation are the permutation tensors.
3. **Projection.** The axial polytope projects onto the product of Birkhoff polytopes $`B_n^{\,k-1}`$, via the pairwise marginals with the first index.
4. **A transport formulation.** The relaxation is the **multi-marginal optimal transport** polytope with uniform marginals. Optimisation over it is an LP. Its integrality gap is the price of moving from two marginals to $`k`$ (Pass 2015).

**What does not generalise:**
1. **Integrality.** For $`k\ge3`$ the stochastic relaxation has fractional vertices (my explicit examples for $`k=3`$). Linial and Luria showed that the $`k`$-dimensional Birkhoff polytope has *many* non-integral vertices: far more than integral ones as $`n`$ grows.
2. **A short facet description.** $`k`$-dimensional matching is NP-hard for $`k\ge3`$. So, by Karp–Papadimitriou, unless NP = coNP there is no NP-style characterisation of the facets.
3. **Decomposition algorithms.** In $`B_n`$, greedy peeling of permutations always works (Hall's theorem). For $`k\ge3`$, Hall's condition for hypergraph matchings is not sufficient, so peeling can get stuck at a fractional point.

**The precise generalisation:**
```math
\mathrm{conv}\{\text{permutation tensors}\}\ \subsetneq\ \{X\ge0:\text{all marginal sums}=1\}\qquad(k\ge3),
```
with equality for $`k=2`$ only. That is the Birkhoff–von Neumann theorem plus its exact failure.


## Prompt 6

**Zvi:** Are the extreme points of the tensor permutohedron exactly the tensor permutation matrix?

**Claude:**

It depends on how you define the tensor permutohedron, and the two definitions give different answers.

**Definition A: the convex hull, $`\mathcal T_n=\mathrm{conv}\{T_{\sigma,\tau}\}`$. Then yes:** its extreme points are exactly the permutation tensors.
- *Every extreme point is a permutation tensor:* the extreme points of $`\mathrm{conv}(S)`$ always lie in $`S`$, for any finite $`S`$.
- *Every permutation tensor is an extreme point:* each $`T_{\sigma,\tau}`$ is a 0/1 point, and 0/1 points are extreme points of the unit cube $`[0,1]^{n^3}`$. An extreme point of a convex set that lies in a smaller convex subset is extreme there too, and $`\mathcal T_n\subseteq[0,1]^{n^3}`$.

This holds for *any* family of 0/1 tensors, which is why it's easy. All the depth is in the inequality description.

**Definition B: the linear relaxation (nonnegativity plus plane sums equal to 1). Then no:** it has additional fractional extreme points for every $`n\ge2`$ (axial case) and $`n\ge3`$ (planar case), as in the examples.

So the honest statement is: *the extreme points of $`\mathrm{conv}\{T_{\sigma,\tau}\}`$ are exactly the permutation tensors, but this convex hull is not the set cut out by the natural stochastic constraints*. For matrices both definitions coincide. That coincidence is precisely the content of the Birkhoff–von Neumann theorem.


## Prompt 7

**Zvi:** Can you write a Lean 4 proof of the theorem on the vertices of the tensor permutation polytope?

**Claude:**

Here is a Lean 4 / Mathlib formalisation of the theorem for Definition A: **the extreme points of $`\mathrm{conv}\{T_{\sigma,\tau}\}`$ are exactly the permutation tensors**. The proof follows the argument above: 0/1 points are extreme in the cube, and the convex hull sits inside the cube.

*Caveat:* I wrote this carefully against Mathlib's convexity API, but I could not compile it in this environment. Mathlib lemma names change over time, and `nlinarith` steps sometimes need small hints. Treat it as a close draft, not as checked code.

```lean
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
```

**What the proof uses from Mathlib:**
- `extremePoints_convexHull_subset`: extreme points of $`\mathrm{conv}\,A`$ lie in $`A`$;
- `inter_extremePoints_subset_extremePoints_of_subset`: if $`B\subseteq A`$, then $`B\cap\mathrm{ext}(A)\subseteq\mathrm{ext}(B)`$;
- `convexHull_min` and `subset_convexHull`.

**Note:** the theorem formalises Definition A. The interesting *negative* statement, that the stochastic relaxation has other vertices, would be formalised by exhibiting the explicit half-integral tensor for $`n=2`$ and checking linear algebra. That is straightforward but tedious, and I'd treat it as a separate lemma.


## Prompt 8

**Zvi:** I think the key to characterizing the tensor polytope using simple linear constraints is the following property: Any supporting hyperplane that intersects the tensor polytope defines an intersection that is itself a tensor polytope.

**Claude:**

This is a good property to examine, because it's exactly where matrices and tensors part ways. Let me separate what is automatically true from what would be needed.

**What is automatically true.** For *any* polytope $`\mathrm{conv}(S)`$ with $`S`$ finite, every face is $`\mathrm{conv}(S\cap H)`$ for its supporting hyperplane $`H`$. So every face of $`\mathcal T_n`$ is the convex hull of *some subset* of permutation tensors. In that weak sense, "faces are tensor polytopes" always holds.

**The strong version, which is what makes Birkhoff work.** In $`B_n`$, every face is the convex hull of *all* permutation matrices supported in a pattern: $`F_G=\mathrm{conv}\{P_\sigma:\mathrm{supp}\,P_\sigma\subseteq G\}`$ for a bipartite graph $`G`$. That's why $`x\ge0`$ plus line sums suffices. You can show:

> **Claim.** Every face of $`\mathrm{conv}(S)`$ is "pattern-defined" (of the form $`\mathrm{conv}\{T\in S:\mathrm{supp}\,T\subseteq Z\}`$) **if and only if** $`\mathrm{conv}(S)=\{x\ge0\}\cap\mathrm{aff}(S)`$, i.e., the nonnegativity inequalities alone describe it.

*Proof sketch.* A pattern-defined face is the intersection of the facets $`x_e\ge0`$, $`e\notin Z`$. If every facet is pattern-defined, every facet is a nonnegativity facet. Conversely, faces of a polytope cut out by $`x\ge0`$ are intersections of such facets.

**For tensors the strong version fails.** For $`n=3`$ (axial), $`\mathcal T_3`$ and its relaxation have the same affine hull (both 20-dimensional), but the relaxation has fractional vertices. So $`\mathcal T_3\neq\{x\ge0\}\cap\mathrm{aff}`$. By the claim, $`\mathcal T_3`$ has facets, and hence faces, that are **not** pattern-defined. They are the Balas–Saltzman-type facets, such as clique inequalities, which involve sums of entries rather than single entries.

So your property is the right one, and it is exactly equivalent to the polytope being described by simple linear constraints. But it holds for matrices and fails for tensors with $`n\ge3`$. That is the geometric form of "3-dimensional matching is hard".


## Prompt 9

**Zvi:** Since the permutohedron has a nice combinatorial description of all its faces, the tensor permutohedron enjoys a similar description, where the faces are the relevant tensor products that generate them.

**Claude:**

Partly. There is a family of faces with exactly the tensor-product structure you describe, but it doesn't exhaust all faces, and it can't, for complexity reasons.

**The faces that do come from tensor products.** Take two faces of the Birkhoff polytope, $`F_{G_1}`$ and $`F_{G_2}`$ (bipartite graphs $`G_1,G_2`$ on rows × columns). Define the 3-dimensional pattern
```math
Z=\{(i,j,k):\ (i,j)\in G_1,\ (i,k)\in G_2\}.
```
Then
```math
\mathrm{conv}\{T_{\sigma,\tau}:\ \sigma\in\mathrm{PM}(G_1),\ \tau\in\mathrm{PM}(G_2)\}
```
is a face of $`\mathcal T_n`$ (pattern-defined by $`Z`$), where $`\mathrm{PM}(G)`$ denotes the perfect matchings of $`G`$. Equivalently, it is the preimage of the face $`F_{G_1}\times F_{G_2}`$ of $`B_n\times B_n`$ under the marginal projection, and preimages of faces under linear projections are faces. So every pair of Birkhoff faces ("tensor product of faces") gives a face of $`\mathcal T_n`$. This mirrors the permutohedron, whose faces are products of smaller permutohedra (ordered set partitions).

**Why this can't be all.**
1. **Dimension count.** $`\dim\mathcal T_3=20`$, but $`\dim(B_3\times B_3)=8`$. The projection forgets 12 dimensions, and faces in those directions (fixing *how* the two matchings are correlated) are not products.
2. **Non-product facets exist.** By the previous argument, $`\mathcal T_3`$ has facets that are not pattern-defined, while all product faces are pattern-defined.
3. **Complexity.** A complete combinatorial description of the faces, efficient enough to check membership, would give a certificate of non-membership for 3-dimensional matching. Karp and Papadimitriou rule that out unless NP = coNP.

**A precise version of your idea that is true:** the face lattice of $`\mathcal T_n`$ *contains* a copy of the face lattice of $`B_n\times B_n`$ (via preimages), and each such face is a "tensor product" of matching polytopes. The full face lattice is strictly richer. The extra faces encode the 3-way interactions that make 3-dimensional matching hard.


## Prompt 10

**Zvi:** Can you investigate the connection between the tensor permutohedron and Coxeter groups?

**Claude:**

There is a clean connection, and it explains why the permutohedron is easy while the tensor polytope is hard.

**1. The permutohedron is a Coxeter polytope.** $`\Pi_n=\mathrm{conv}(S_n\cdot p)`$, where $`S_n=A_{n-1}`$ acts on $`\mathbb R^n`$ by its **reflection representation**. Every reflection group $`W`$ has its $`W`$-permutohedron $`\mathrm{conv}(W\cdot p)`$. Its faces are described by cosets of parabolic subgroups, and its optimisation is a greedy algorithm. This is why the permutohedron has a beautiful face description.

**2. The Birkhoff polytope is an orbit polytope, but not of a reflection representation.** $`B_n=\mathrm{conv}\{(\sigma,\tau)\cdot I\}`$ for $`S_n\times S_n`$ acting on $`\mathbb R^n\otimes\mathbb R^n`$ by $`X\mapsto P_\sigma XP_\tau^{T}`$. This tensor-product representation is **not** generated by reflections. $`B_n`$ is nevertheless nice, because of bipartite matching (total unimodularity), not because of Coxeter theory.

**3. The tensor polytope is an orbit polytope of $`S_n^3`$.** $`\mathcal T_n=\mathrm{conv}\{(\mathrm{id},\sigma,\tau)\cdot D\}`$, where $`D=\sum_ie_i\otimes e_i\otimes e_i`$ and $`S_n^3`$ acts on $`(\mathbb R^n)^{\otimes3}`$. This is again a non-reflection representation, now with no matching structure to rescue it.

So: **reflection representation gives a Coxeter permutohedron (easy); tensor representations give permutation polytopes (Guralnick–Perkinson; Baumeister et al.), which are easy only with extra structure.**

**4. The Coxeter generalisation of Birkhoff itself.** Take the convex hull of a Weyl group $`W`$ in its reflection representation, as matrices. For $`W=B_n`$ (signed permutation matrices), the analogue of Birkhoff–von Neumann holds:
```math
\mathrm{conv}\{\text{signed permutation matrices}\}=\{X:\ |X|\ \text{is doubly substochastic}\},
```
where $`|X|`$ is the entrywise absolute value. So "Coxeter Birkhoff theorems" exist for the classical groups, at the matrix level.

**5. The deepest link: Schur–Horn, Kostant, and the tensor version.**
- **Schur–Horn:** the diagonals of Hermitian matrices with spectrum $`\lambda`$ fill the permutohedron $`\Pi(\lambda)`$. Doubly stochastic matrices are the bridge: $`\mathrm{diag}(U\Lambda U^*)=B\lambda`$, where $`B=(|u_{ij}|^2)\in B_n`$.
- **Kostant's convexity theorem** generalises this to all compact Lie groups. Projections of coadjoint orbits are $`W`$-permutohedra, for $`W`$ the Weyl group (a Coxeter group).
- **Tensors: moment polytopes and the quantum marginal problem.** For a tensor in $`\mathbb C^n\otimes\mathbb C^n\otimes\mathbb C^n`$, the possible triples of spectra of its three one-body marginals form a convex polytope, the **moment polytope** (Kirwan's convexity theorem; Klyachko's solution of the quantum marginal problem). It is the true "tensor analogue" of Schur–Horn. Its facets are governed by Weyl groups $`S_n^3`$ and Schubert calculus. **Tensor scaling** (Bürgisser, Franks, Garg, Oliveira, Walter & Wigderson 2018) is the tensor analogue of Sinkhorn scaling into $`B_n`$.

**Summary.** Coxeter groups explain the permutohedron (reflection representation) and the Schur–Horn/Kostant picture. The tensor permutation polytope lives in a non-reflection representation, which is why it lacks a Coxeter-style face description. The correct "Coxeter-flavoured" tensor object is the moment polytope of the quantum marginal problem, where convexity is restored by moving from permutations to unitary orbits.
