# Birkhoff Polytopes

*High-Dimensional Geometry — Birkhoff Polytopes*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain what a Birkhoff polytope is?

**ChatGPT:**

Imagine a switch with $n$ inputs and $n$ outputs. During one time slot each input sends to exactly one output, and each output receives from exactly one input. A slot is a permutation matrix. Over many slots, let $x_{ij}$ be the fraction of time input $i$ uses output $j$. The resulting table belongs to the **Birkhoff polytope**

$$
B_n=\{X\in\mathbb R^{n\times n}:X\ge0,\ X\mathbf1=\mathbf1,\ X^\top\mathbf1=\mathbf1\},
$$

where the inequality is entrywise. Its dimension is $(n-1)^2$. Choose the upper-left $(n-1)\times(n-1)$ block and the sums determine the remaining entries. Near the uniform table all small changes in that block are possible.

The surprise is that every table satisfying these local conditions can actually be scheduled. Join a row to a column whenever its entry is positive. Any $k$ rows send $k$ units in total, and each neighboring column accepts at most one. Hence there are at least $k$ neighbors. Hall’s theorem gives a perfect matching. Subtract the smallest matched entry times its permutation matrix. The residual has equal row and column sums again, and at least one fewer positive entry. Repeat until nothing remains. The amounts subtracted sum to one.

That is the constructive content of Birkhoff–von Neumann. Rational fractions give a finite periodic schedule after clearing denominators. Arbitrary real coefficients give time shares or a probability distribution over slots.

## Prompt 2

**Zvi:** Suppose that I'd like to extend the concept of a Birkhoff polytope to a three-dimensional tensor table. Can you do that?

**ChatGPT:**

Yes, but we must decide what a single resource is. Put $x_{ijk}\ge0$ in an $n\times n\times n$ array. In a switch with a third resource, say a frequency, a transmission occupies a triple. Two natural rules now diverge.

**One use of each individual resource.** Fix one index and sum over the other two. Require

$$
\sum_{j,k}x_{ijk}=1,\quad
\sum_{i,k}x_{ijk}=1,\quad
\sum_{i,j}x_{ijk}=1
$$

for every value of the free index. These are plane sums. A binary schedule has $n$ occupied cells. No two occupied cells agree in any coordinate.

**One completion of every pair.** Fix two indices and sum along the remaining line. Require

$$
\sum_k x_{ijk}=1,\quad
\sum_j x_{ijk}=1,\quad
\sum_i x_{ijk}=1.
$$

Now a binary schedule has $n^2$ occupied cells. Write $k$ in square $(i,j)$ when $x_{ijk}=1$. Each symbol occurs once in each row and column, giving a Latin square.

You can distinguish the two models without inspecting any particular cell. Sum the first family of equations in each display over all its free indices. The total mass is $n$ in the first model and $n^2$ in the second. Matrices hide this choice because fixing one index also leaves just one index free.

## Prompt 3

**Zvi:** What is the analog of the Birkhoff–von Neumann theorem in the case of a three-dimensional tensor table?

**ChatGPT:**

The strongest matrix statement fails in both models. Let’s see exactly where the matching proof breaks.

For plane sums use indices $0,1$ and put weight $1/2$ at $000,011,101,110$, with zeros elsewhere. Every coordinate value occurs twice, so its total is one. A binary schedule would have to pair a triple with its bitwise complement. All four occupied triples have even parity and their complements have odd parity. There is no first schedule to subtract.

![Two slices show half weights at the four even-parity triples. Their complementary partners are all zero.](figures/birkhoff-parity.svg)

This point is even a vertex. Write its four possible weights as $a,b,c,d$ in the order above. The three planes through $000$ give $a+b=a+c=a+d=1$. The opposite first-coordinate plane gives $c+d=1$. These equations force all four weights to be $1/2$. Any convex decomposition must preserve every zero by nonnegativity, so both endpoints are forced to equal the original table.

For line sums, consider these three layers, with rows $i$, columns $j$ and layer index $k$ running from 1 to 3. Divide each displayed matrix by two.

$$
\begin{pmatrix}2&0&0\\0&1&1\\0&1&1\end{pmatrix},
\quad
\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix},
\quad
\begin{pmatrix}0&1&1\\1&1&0\\1&0&1\end{pmatrix}.
$$

Each layer has row and column sums two before division, and the layers add to the all-twos matrix. A supported Latin square must put symbol 1 at $(1,1)$ and choose either the diagonal or the antidiagonal of the lower $2\times2$ block for its other two occurrences. Choosing the diagonal leaves both off-diagonal cells there forced to symbol 2, which then has nowhere to go in row 1 except the occupied first column. Choosing the antidiagonal creates the same obstruction for symbol 3. Thus no Latin square fits. In either model the fractional constraints permit more than mixtures of legal schedules.

## Prompt 4

**Zvi:** No, I'd like to talk about the permutation table $\mathbb{R}^n\otimes \mathbb{R}^n\otimes \mathbb{R}^n$.

**ChatGPT:**

Let’s work directly in your tensor product. Write $e_1,\ldots,e_n$ for the standard basis of each factor. The analogue of the identity matrix is the diagonal tensor

$$
D=\sum_{i=1}^n e_i\otimes e_i\otimes e_i.
$$

Independently relabel the three copies of the basis. The first relabeling can be absorbed by changing the summation index. What remains is

$$
T_{\sigma,\tau}=\sum_{i=1}^n e_i\otimes e_{\sigma(i)}\otimes e_{\tau(i)},
\qquad \sigma,\tau\in S_n.
$$

For example, if $\sigma=(1\,2)$ and $\tau=(2\,3)$, the occupied triples are $(1,2,1),(2,1,3),(3,3,2)$. Reading the last two coordinates in order of the first recovers both permutations uniquely. There are $(n!)^2$ such tables.

This specifies the plane-sum interpretation by an actual symmetry operation. The ambient tensor product also contains the Latin-square arrays, but relabeling $D$ preserves its number of occupied cells. For $n>1$ that rules out reaching a Latin square this way. I’ll use the orbit of $D$ as the generator set from now on.

## Prompt 5

**Zvi:** Can you generalize the Birkhoff–von Neumann theorem to general permutation tensors?

**ChatGPT:**

For $r\ge2$ factors form the tensors

$$
T_{\boldsymbol\sigma}=\sum_{i=1}^n e_i\otimes e_{\sigma_2(i)}
\otimes\cdots\otimes e_{\sigma_r(i)}
$$

and call their convex hull $P_{n,r}$. There are $(n!)^{r-1}$ distinct generators. Here is an exact analogue with a useful membership test. A real tensor $X$ belongs to this hull if and only if **for every real cost tensor** $C$,

$$
\langle C,X\rangle\le
\max_{\boldsymbol\sigma}\sum_{i=1}^n C_{i,\sigma_2(i),\ldots,\sigma_r(i)}.
$$

One direction follows by averaging the costs of schedules. For the converse, if $X$ lies outside the compact hull, let $Y$ be the nearest point in it. Differentiating squared distance along segments from $Y$ to any $Z$ in the hull gives $\langle X-Y,Z-Y\rangle\le0$. Taking $C=X-Y$ separates $X$ from every schedule by at least $\|X-Y\|^2$.

For the parity example take $C$ equal to one on the four even cells and zero elsewhere. Every complementary pair costs exactly one, but the fractional table scores two. A single inequality exposes the failure.

This characterization is exact but potentially expensive. With an explicit list of generators we can instead solve for nonnegative coefficients summing to one and reproducing every entry. Carathéodory bounds the number needed by $\dim P_{n,r}+1$. The difficult part of the original matrix theorem was replacing the entire family of cost tests by the simple marginal conditions. That part fails already at $n=2,r=3$.

## Prompt 6

**Zvi:** Are the extreme points of the tensor permutohedron exactly the tensor permutation matrix?

**ChatGPT:**

Yes, if by tensor permutohedron you mean $P_{n,r}$. In fact the result holds for the convex hull of **any finite collection of distinct binary arrays**.

Choose one generator $T$. Give cost $+1$ to its occupied cells and $-1$ to its empty cells. Call this cost array $C_T$. For every other binary generator $S$,

$$
\langle C_T,T\rangle-\langle C_T,S\rangle
=\#\{a:T_a\ne S_a\}.
$$

Every disagreement costs exactly one, whether a one disappeared or a zero became one. Thus $T$ uniquely maximizes a linear functional over the generators and hence over their hull. A unique maximizer cannot lie strictly between two different feasible points.

Conversely, express a point of the hull as a convex combination of generators. If it is not itself a generator, isolate one positive term and normalize the rest. This writes the point strictly between that generator and another point of the hull, contradicting extremality.

So the vertex count is exactly $(n!)^{r-1}$. The earlier half-weight vertex belongs to the larger marginal polytope. It fails a valid inequality of this hull. Keeping those two polytopes separate resolves the apparent contradiction.

## Prompt 7

**Zvi:** Can you write a Lean 4 proof of the theorem on the vertices of the tensor permutation polytope?

**ChatGPT:**

Here is a Lean 4 proof using Mathlib. I use an inductive definition of the hull so that the last step of a convex construction is visible. A point is either a generator or a strict mixture of two earlier points. This gives the ordinary convex hull because coefficients zero and one simply return an endpoint, and every convex superset is closed under the two constructors.

For the forward direction of the binary argument, each coordinate lies in $[0,1]$. A strict average can equal an endpoint of that interval only when both inputs equal that endpoint. The code proves this one coordinate at a time.

~~~lean
import Mathlib

namespace BinaryPolytope

variable {A : Type*}

def mix (t : ℝ) (x y : A → ℝ) : A → ℝ :=
  fun a => t * x a + (1 - t) * y a

inductive Hull (S : Set (A → ℝ)) : (A → ℝ) → Prop where
  | gen {x} : x ∈ S → Hull S x
  | step {x y} (t : ℝ) : 0 < t → t < 1 →
      Hull S x → Hull S y → Hull S (mix t x y)

def Vertex (S : Set (A → ℝ)) (z : A → ℝ) : Prop :=
  Hull S z ∧ ∀ (t : ℝ) (x y : A → ℝ),
    0 < t → t < 1 → Hull S x → Hull S y →
    z = mix t x y → x = z ∧ y = z

variable {S : Set (A → ℝ)}
variable (bits : ∀ x ∈ S, ∀ a, x a = 0 ∨ x a = 1)

include bits in
lemma bounds {x : A → ℝ} (h : Hull S x) (a : A) :
    0 ≤ x a ∧ x a ≤ 1 := by
  induction h with
  | gen hx =>
    rcases bits _ hx a with e | e <;> rw [e] <;> norm_num
  | step t ht hu _ _ ihx ihy =>
    unfold mix
    constructor
    · exact add_nonneg (mul_nonneg ht.le ihx.1)
        (mul_nonneg (sub_nonneg.mpr hu.le) ihy.1)
    · nlinarith [mul_nonneg ht.le (sub_nonneg.mpr ihx.2),
        mul_nonneg (sub_nonneg.mpr hu.le) (sub_nonneg.mpr ihy.2)]

lemma zeroMix {t a b : ℝ} (ht : 0 < t) (hu : t < 1)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : t * a + (1 - t) * b = 0) : a = 0 ∧ b = 0 := by
  have u : 0 < 1 - t := by linarith
  constructor
  · by_contra ne
    have pa := lt_of_le_of_ne ha (Ne.symm ne)
    linarith [mul_pos ht pa, mul_nonneg u.le hb]
  · by_contra ne
    have pb := lt_of_le_of_ne hb (Ne.symm ne)
    linarith [mul_pos u pb, mul_nonneg ht.le ha]

include bits in
theorem vertices (z : A → ℝ) : Vertex S z ↔ z ∈ S := by
  constructor
  · intro hz
    have h := hz.1
    induction h with
    | gen hgen => exact hgen
    | step t ht hu hx hy ix iy =>
      have e := (hz.2 t _ _ ht hu hx hy rfl).1
      have hleft := ix (by rw [e]; exact hz)
      exact e ▸ hleft
  · intro hz
    refine ⟨Hull.gen hz, ?_⟩
    intro t x y ht hu hx hy e
    have eqs : ∀ a, x a = z a ∧ y a = z a := by
      intro a
      obtain ⟨x0, x1⟩ := bounds bits hx a
      obtain ⟨y0, y1⟩ := bounds bits hy a
      have h := congrFun e a
      change z a = t * x a + (1 - t) * y a at h
      rcases bits z hz a with b | b
      · rw [b]
        exact zeroMix ht hu x0 y0 (by linarith)
      · have q := zeroMix ht hu (sub_nonneg.mpr x1)
          (sub_nonneg.mpr y1) (by linarith)
        constructor <;> linarith [q.1, q.2]
    exact ⟨funext (fun a => (eqs a).1), funext (fun a => (eqs a).2)⟩

end BinaryPolytope
~~~

Use the coordinate type $A=(\mathrm{Fin}\ r\to\mathrm{Fin}\ n)$ and take $S$ to be the indicator functions of permutation supports. The binary hypothesis follows by splitting on membership in the support. This theorem is independent of how those supports are enumerated. I could not run Lean in this environment, so the listing is an uncompiled proof draft.

## Prompt 8

**Zvi:** I think the key to characterizing the tensor polytope using simple linear constraints is the following property: Any supporting hyperplane that intersects the tensor polytope defines an intersection that is itself a tensor polytope.

**ChatGPT:**

Your observation gives a precise recursive description once we specify what counts as a tensor polytope. Let $\mathcal T$ be the permutation tensors and let $h$ be the maximum of $\langle C,T\rangle$ over $\mathcal T$. The exposed face is

$$
F_C=\mathrm{conv}\{T\in\mathcal T:\langle C,T\rangle=h\}.
$$

Indeed, in an average attaining $h$, every positive-weight term must attain $h$. This proves closure under passing to faces if we allow arbitrary subfamilies of schedules.

A stronger interpretation would say that every face comes from **forbidding individual cells**. That is true for the classical Birkhoff polytope because its only inequalities in the marginal affine space are coordinate nonnegativities. Here is why that approach encounters a new obstacle in three factors.

Use indices 1 through 4 and write triples without commas. The four cells $111,122,212,221$ are pairwise incompatible. Any two share a coordinate in the same position. Their total weight is therefore at most one in every mixture of schedules. This is a supporting inequality since the diagonal schedule attains one.

The equality face contains all schedules using one of these cells. Now look at the legal schedule $\{113,232,321,444\}$. It scores zero, yet every one of its cells occurs somewhere on the equality face. Pair $113$ with $221$, $232$ with $111$, $321$ with $212$, and $444$ with $111$. In each case the two triples are disjoint in every coordinate and can be completed by matching the unused indices in each part.

Any cell ban preserving the whole face must allow all four cells of that excluded schedule. So a face really can impose a collective condition that no list of forbidden cells expresses.

## Prompt 9

**Zvi:** Since the permutohedron has a nice combinatorial description of all its faces, the tensor permutohedron enjoys a similar description, where the faces are the relevant tensor products that generate them.

**ChatGPT:**

There is a combinatorial description, provided the data remember **which complete schedules are optimal together**. A union of their occupied cells loses information, as our four-cell inequality shows.

For a proposed nonempty family $\mathcal A\subseteq\mathcal T$, introduce unknown costs $C$ and a number $h$. Solve the following linear feasibility problem.

$$
\begin{aligned}
\langle C,T\rangle&=h &&(T\in\mathcal A),\\
\langle C,S\rangle&\le h-1 &&(S\in\mathcal T\setminus\mathcal A).
\end{aligned}
$$

Feasibility means exactly that $\mathcal A$ is the vertex set of a face. The unit gap is harmless because finitely many excluded vertices have a positive minimum gap, and we can rescale the cost. The full family works with zero costs. Inclusion of these families gives the face order, intersection gives the meet, and the join is the smallest facial family containing the union. Add the empty face separately.

Try $n=2,r=3$. The eight triples split into four complementary pairs. Their four indicator tensors have disjoint supports, hence are linearly independent. The hull is a tetrahedron. Every nonempty subset of its four vertices is facial, so it has four vertices, six edges, four triangular facets and one solid. An ordinary permutohedron on three letters has six vertices arranged in a hexagon. Its ordered-partition description cannot simply be imported.

One last distinction matters for the word “products.” Each occupied cell is a pure basis tensor. Each schedule is a **sum** of $n$ such tensors. For $n>1$, flattening it across the first index gives $n$ independent rows, while a nonzero pure tensor has flattening rank one. Faces select sums that can coexist as optimizers.

## Prompt 10

**Zvi:** Can you investigate the connection between the tensor permutohedron and Coxeter groups?

**ChatGPT:**

There is a direct Coxeter-group construction. Let $G=(S_n)^r$ act by independently permuting the basis in each factor. In each copy the adjacent transpositions $s_i$ satisfy

$$
s_i^2=1,\qquad (s_i s_{i+1})^3=1,\qquad
s_i s_j=s_j s_i\quad(|i-j|>1).
$$

Generators from different copies commute. This is a product of $r$ Coxeter groups of type $A_{n-1}$. Our tensor polytope is the convex hull of the orbit $G D$. An element fixes the diagonal support precisely when all its permutations agree, so the stabilizer is the diagonal subgroup $\Delta S_n$. The vertices are indexed by cosets $G/\Delta S_n$, recovering $(n!)^{r-1}$ by orbit–stabilizer.

What does that buy us geometrically? Every group element permutes the vertices and preserves adjacency. We can study the neighbors of $D$ once and transport the answer to any vertex. But the group’s standard generators need not describe all edges. Here is a concrete test.

In the tetrahedron for $n=2,r=3$, flipping one of the three coordinates gives the three neighbors of $D$. Now increase to $r=4$ with $n=2$. There are eight disjoint complementary pairs, so we get a seven-dimensional simplex. Each vertex has seven neighbors, while there are only four single-coordinate flips. A simultaneous flip of two coordinates gives an edge missed by that generator list.

The reason is visible in the linear action. Swapping two basis labels in one factor exchanges $n^{r-1}$ pairs of basis tensors. Its fixed space in the full tensor space has codimension $n^{r-1}$, whereas a reflection fixes a hyperplane. The abstract Coxeter relations survive in this representation, but its geometry differs from the usual reflection representation.

For a next step, classify candidate neighbors of $D$ up to its stabilizer. On the tuple $(\sigma_2,\ldots,\sigma_r)$ the stabilizer acts by simultaneous conjugation. Test one representative of each class using the previous feasibility system with exactly two proposed maximizers. That gives a finite symmetry-based algorithm for the edge graph without assuming that Coxeter length equals graph distance.

[Dialogue index](README.md)
