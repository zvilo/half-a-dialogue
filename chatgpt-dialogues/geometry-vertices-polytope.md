# Vertices of a Polytope

*High-Dimensional Geometry — Vertices of a Polytope*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** I'd like to talk about Euler's formula for planar graphs.

**ChatGPT:**

Draw a square, then draw one diagonal. You have four vertices, five edges and three regions, counting the unbounded region. So $4-5+3=2$. Erase the diagonal. You lose one edge and one region, and the answer stays two.

That observation proves Euler’s formula for a finite connected plane graph. Keep a spanning tree and delete the other edges one at a time. Each deleted edge still lies on a cycle because its endpoints remain connected by the tree. Its two sides belong to different regions, which merge on deletion. At the end the tree has $V-1$ edges and just one region. Thus

$$
V-E+F=V-(V-1)+1=2.
$$

A bridge behaves differently. Cutting it disconnects the graph without merging regions. For $c$ connected components the formula becomes $V-E+F=1+c$, as you can see by adding $c-1$ connecting edges through faces. Keep track of what you count as a face. The outside region will matter when we move from the drawing to a surface.

## Prompt 2

**Zvi:** Is there an Euler formula for general $d$-dimensional convex polytopes?

**ChatGPT:**

Yes. Let $P$ be a convex polytope of dimension $d\ge1$, and let $f_j$ count its $j$-dimensional faces. There are two natural objects on the table.

| Object | Cells included | Euler characteristic |
|---|---|---|
| Boundary $\partial P$ | All nonempty proper faces | $1+(-1)^{d-1}$ |
| Filled polytope $P$ | Those faces plus one $d$-cell | $1$ |

To see the first row, choose an interior point in the affine span. Every ray from it hits the boundary exactly once. Radial projection identifies the boundary with $S^{d-1}$. For the second row, shrink the whole polytope to that same point along straight segments.

A cube gives $8-12+6=2$ on its surface and $8-12+6-1=1$ with the interior included. In four dimensions the boundary sum is zero. The tesseract gives $16-32+24-8=0$, and adding its single four-dimensional cell restores one. I’ll omit the empty face throughout.

## Prompt 3

**Zvi:** Is the Euler–Poincaré formula related to the binomial formula?

**ChatGPT:**

A simplex makes the connection almost literal. Every choice of $j+1$ vertices among its $d+1$ vertices gives one $j$-face. Include the solid and shift the index by one. Then

$$
\sum_{j=0}^{d}(-1)^j\binom{d+1}{j+1}
=1-(1-1)^{d+1}=1.
$$

The isolated one on the right comes from the empty subset. Removing the term for the whole simplex gives $1-(-1)^d$.

A cube gives a different binomial expansion. To describe a $j$-face of $[0,1]^d$, choose $j$ coordinates to vary and fix each of the others at either zero or one. Hence

$$
\sum_{j=0}^{d}(-1)^j 2^{d-j}\binom dj=(2-1)^d=1.
$$

There is a combinatorial reason for cancellation in the simplex. Pick a distinguished vertex and pair each subset that omits it with the subset obtained by inserting it. The two sizes have opposite parity. Once we exclude the empty subset, its partner survives alone. That surviving vertex is an early glimpse of the homological argument.

## Prompt 4

**Zvi:** Does the Euler–Poincaré formula suggest that $f_i$ can be exponential for any $i$?

**ChatGPT:**

Yes, exponential face counts are possible, but the alternating sum only tells us how the counts balance. We have to specify what is growing.

For fixed $j$ and growing $d$, the cube has $f_j=2^{d-j}\binom dj$, exponential in $d$. Near the other end the same cube has only $2d$ facets. Its polar, the cross-polytope with vertices $\pm e_1,\ldots,\pm e_d$, has $2^d$ facets. Each facet chooses one sign on each axis. More generally, its proper $j$-faces choose $j+1$ distinct axes and a sign on each, giving $2^{j+1}\binom d{j+1}$.

So for every proper face dimension $0\le j<d$, one of those two examples gives at least $2^{d/2}$ faces, since at least one of $d-j$ and $j+1$ is at least $d/2$. The full-dimensional count is always one for a single polytope.

If instead the input size is the number $n$ of vertices and $j$ is fixed, then $f_j\le\binom n{j+1}$. Choose affinely independent vertices spanning each face. Their affine span intersects the polytope in precisely that face, so the same choice cannot represent two faces. That distinction becomes important when you restrict the vertex budget.

## Prompt 5

**Zvi:** Does the Euler–Poincaré formula also hold in $d$-hyperbolic geometry and spherical geometry?

**ChatGPT:**

Yes, provided we keep track of the space being decomposed. A compact full-dimensional geodesically convex polytope in hyperbolic space has the same boundary formula as its Euclidean counterpart. In the Klein ball model, geodesic segments are ordinary chords. The compact polytope becomes an ordinary convex polytope inside the ball, with incidences preserved.

For a spherical polytope contained in an open hemisphere, project from the sphere’s center onto the tangent plane at the hemisphere’s pole. Short great-circle arcs become straight segments. This again preserves the face counts.

Try a triangle in each geometry. Its angle sum can be less than, equal to, or greater than $\pi$. Yet the boundary always has three vertices and three edges, and filling it contributes one face. The angles detect curvature. The cell count detects topology.

There are genuine qualifications. A tessellation of the entire sphere counts a different space from a single filled triangle. And an ideal vertex at infinity needs an explicit convention about whether it belongs to the space we count.

## Prompt 6

**Zvi:** But the polytopes in hyperbolic geometry are a big sphere, and so the number of intersections can change?

**ChatGPT:**

Yes, intersection patterns can change. The sphere you have in mind may be the sphere **at infinity** in the ball model. It is the boundary of the model and lies infinitely far away in the hyperbolic metric.

In the Klein disk, consider the chords cut out by $y=0$ and $y=(x-2)/4$. Their supporting Euclidean lines meet at $(2,0)$, outside the unit disk. The hyperbolic lines therefore have no intersection. Replacing 2 by 1 moves the meeting point to the ideal boundary. Replacing it by $1/2$ gives an ordinary intersection inside the disk.

Now watch the bookkeeping for a compact polygon. Clip off one corner by drawing a line across the two adjacent sides close to the vertex. One vertex disappears and two appear. The two old sides shorten and one new side appears. Thus $\Delta V=1$ and $\Delta E=1$. You changed the intersection pattern while preserving $V-E$.

If a vertex escapes to infinity, the compactness assumption itself can fail. A triangle with three ideal vertices included in its closed model and a triangle with those vertices deleted are different spaces. You cannot simply delete three terms from a compact cell count and assume it still computes ordinary Euler characteristic.

## Prompt 7

**Zvi:** I am confused. Bounded sets in $\mathbb{R}^d$ with many holes have an underlying hyperbolic geometry. And so, polytopes on those spaces can have holes in them. This does not affect the Euler–Poincaré formula?

**ChatGPT:**

It does affect the answer. Your example brings in a new object, a region assembled from convex pieces. Each piece can be contractible while the union contains holes.

Take a $3\times3$ square grid and remove the open central square, keeping its four edges. There are still 16 vertices and 24 edges, but only eight filled squares. We get

$$
16-24+8=0.
$$

The frame retracts to a loop. Replacing the central square kills that loop and raises the answer to one. Removing two disjoint interior disks from a larger disk gives two independent loops and Euler characteristic $-1$.

We can do the entire calculation using the Euclidean metric inherited from the plane. The existence of holes alone does not force that metric to have negative curvature. One can equip many such domains with a different, hyperbolic metric, and then shortest paths may behave quite differently. The Euler characteristic of the same underlying space stays fixed.

The key step in the earlier proof was contracting every point to a common center along segments inside the region. In the frame, some of those segments would pass right through the missing square.

## Prompt 8

**Zvi:** Let's imagine that our surface is a gluing of two tori. In this case, the curvature is negative and, therefore, considered hyperbolic. But clearly, the Euler–Poincaré formula needs to take into account the number of holes in our surface.

**ChatGPT:**

Interpret the gluing as a **connected sum**. Remove an open disk from each torus and identify the two boundary circles. A torus has Euler characteristic zero. Each puncture lowers it by one, and identifying the circles subtracts $\chi(S^1)=0$. Hence

$$
\chi(T^2\#T^2)=(-1)+(-1)-0=-2.
$$

Here is the same calculation using just one polygon.

![An octagon with oriented edge pairs a, b, c and d. All eight corners become one vertex after gluing.](figures/genus-two-octagon.svg)

Read the sides clockwise. The word is $aba^{-1}b^{-1}cdc^{-1}d^{-1}$. Glue matching letters with arrowheads meeting arrowheads. All eight corners become a single vertex, eight sides give four edges, and the interior supplies one face. Thus $1-4+1=-2$. The drawing indicates identifications. A regular hyperbolic octagon for a smooth metric has interior angles $\pi/4$, so its eight angles total $2\pi$ at the glued vertex.

Your curvature intuition has a precise form. Gauss–Bonnet gives $\int K\,dA=2\pi\chi=-4\pi$ for any smooth metric here. This fixes total curvature. It allows patches of positive curvature. If we choose constant $K=-1$, the area must be $4\pi$.

## Prompt 9

**Zvi:** But you wrote the Euler–Poincaré formula as

$$

        \sum_{i=0}^d (-1)^i f_i=1-(-1)^d.
    
$$

There was not $\chi$. Moreover, in a general space, there could be many holes with different dimensions. Can you fix the Euler–Poincaré formula so that it allows holes in any dimension?

**ChatGPT:**

The upper limit in the quoted formula was wrong for the right-hand side shown. It should have stopped at $d-1$ for the boundary. Including $f_d=1$ gives one for a filled convex polytope. For a finite cell complex $X$ of dimension $d$, the general statement is

$$
\boxed{\chi(X)=\sum_{j=0}^{d}(-1)^j f_j
=\sum_{j=0}^{d}(-1)^j b_j(X;\mathbb F).}
$$

Here $f_j$ counts open cells once each, and $b_j$ is the dimension of homology over a fixed field $\mathbb F$. The first three Betti numbers count independent components, one-dimensional cycles modulo fillings, and two-dimensional cycles modulo fillings. Higher degrees follow the same rule.

You can see why it works with one rank calculation. Let $r_j$ be the rank of the boundary map from degree $j$ to degree $j-1$, with $r_0=r_{d+1}=0$. Rank–nullity and the definition of homology give

$$
b_j=(f_j-r_j)-r_{j+1}.
$$

Every rank appears twice in adjacent degrees and cancels in the alternating sum. For your genus-two surface, the single vertex makes the edge boundary map zero. Each letter in the face word occurs once in each direction, so the face boundary map is zero too. Thus $(b_0,b_1,b_2)=(1,4,1)$.

Euler characteristic compresses the list. A point and a circle joined to a sphere at one point both have characteristic one, since the latter has $1-1+1=1$. If you want the dimensions of the holes, keep the list itself.

## Prompt 10

**Zvi:** I am interested in the case where the number of vertices is $d+1+c$ for $c=1,2,3$.

**ChatGPT:**

Let $n=d+1+c$ and assume a full-dimensional convex polytope. Your $c$ has a direct linear-algebra meaning. Put the columns $(v_i,1)$ into a matrix. Its rank is $d+1$, so the space of affine dependencies has dimension exactly $c$. A basis of this kernel, written as columns of an $n\times c$ matrix, gives a Gale transform by reading the rows. Thus your three cases reduce dependency data to a line, a plane and three-space.

Here is a calculation that requires no classification. Start with a polygon on $c+3$ vertices and form a pyramid $d-2$ times for $d\ge2$. Each step adds one vertex and one dimension, keeping $c$ fixed. If $F(t)=\sum f_jt^j$ includes the solid, a pyramid has polynomial $(1+t)F(t)+1$. Each old face survives and contributes a cone one degree higher, and the apex is new.

| $c$ | Starting polygon | Three-dimensional example | $(V,E,F)$ |
|---|---|---|---|
| 1 | Square | Square pyramid | $(5,8,5)$ |
| 2 | Pentagon | Pentagonal pyramid | $(6,10,6)$ |
| 3 | Hexagon | Hexagonal pyramid | $(7,12,7)$ |

The vertex count alone does not determine the other entries. A triangular bipyramid also has five vertices but gives $(5,9,6)$. In the $c=1$ case you can already see the difference in the unique affine dependence. The square base has equal diagonal midpoints, leaving the apex coefficient zero. For a symmetric triangular bipyramid the midpoint of the apices equals the base centroid, using all five vertices.

Finally, even with this small surplus, some middle face count must be large. At any vertex of a $d$-polytope there are at least $\binom dj$ incident $j$-faces. To see the bound, use the vertex figure and the fact that a $k$-polytope has at least $\binom{k+1}{i+1}$ faces of dimension $i$. The latter follows inductively by counting the $i$-faces in a facet and, separately, those through a vertex outside it via its vertex figure, then applying Pascal’s identity. The middle binomial coefficient grows exponentially even for $c=0$.

## Prompt 11

**Zvi:** The Euler–Poincaré formula can be used to prove that some graphs are non-planar. We can extend this result to $d$-dimensional complexes (hypergraphs) for fixed $d$. For example, consider a 3-dimensional hypergraph that is a gluing of several 3-dimensional convex polytopes. Can you rewrite the Euler–Poincaré formula for 3-dimensional hypergraphs and then generalize it to $d$-dimensional hypergraphs?

**ChatGPT:**

First specify the gluing. A hyperedge listing eight vertices does not tell us which pairs are edges of a cube or how neighboring cubes share a square. I’ll assume a finite polyhedral complex with compatible face identifications. If necessary subdivide first. Count every shared cell once.

For vertices, edges, polygonal faces and solid cells, the formula is

$$
V-E+F-C=b_0-b_1+b_2-b_3.
$$

Two cubes sharing a square give $V=16-4=12$, $E=24-4=20$, $F=12-1=11$ and $C=2$. Thus $12-20+11-2=1$. The common square is internal but still belongs to the cell decomposition. Counting only the boundary instead gives $12-20+10=2$.

In dimension $d$, orient each cell and assemble signed incidence matrices $D_j$ for its boundary. Check $D_jD_{j+1}=0$, compute ranks over a field, and use $b_j=f_j-\mathrm{rank}\,D_j-\mathrm{rank}\,D_{j+1}$. If the hyperedges are intended as maximal simplices, taking every subset as a face specifies a complex, but filling an eight-element hyperedge this way gives a seven-simplex.

**What can this obstruct?** A finite three-dimensional complex with $b_3>0$ cannot embed piecewise linearly in $\mathbb R^3$. After compatible triangulation a nonzero finite top cycle would need cancellation across every triangle. Starting inside a tetrahedron with nonzero coefficient, follow a generic ray out of the finite support. At the last exit a face has no nonzero tetrahedron on the other side, contradicting cancellation. The same proof works in dimension $d$ for embedding in $\mathbb R^d$.

For embeddings into higher dimensions one needs additional tests. Even in the plane, the familiar $E\le3V-6$ for simple connected planar graphs with $V\ge3$ uses the incidence inequality $3F\le2E$ as well as Euler’s identity. The identity alone holds for every abstract graph viewed as a one-dimensional complex.

## Prompt 12

**Zvi:** Can you suggest the mathematical environment, for all $j\in \{0,1,..,d\}$, where $\sqrt{-1}^j$ replaces $(-1)^j$ in the Euler–Poincaré formula?

**ChatGPT:**

Use a graded vector space and let the grading act by a quarter-turn. Write $\mathrm i=\sqrt{-1}$ and introduce two polynomials, one for the cells and one for homology,

$$
C(t)=\sum_j f_jt^j,\qquad P(t)=\sum_j b_jt^j.
$$

Our rank calculation gives the exact correction

$$
C(t)-P(t)=(1+t)\sum_{j\ge1}r_jt^{j-1}.
$$

At $t=-1$ all boundary ranks disappear. At $t=\mathrm i$ they remain. For a segment, $C(\mathrm i)=2+\mathrm i$. Subdivide once and you get $3+2\mathrm i$. The underlying space has not changed. Both have $P(\mathrm i)=1$.

So if the goal is a topological invariant, evaluate the **Poincaré polynomial** of homology. Let $B_k$ sum the Betti numbers in degrees congruent to $k$ modulo four. Then

$$
P(\mathrm i)=(B_0-B_2)+\mathrm i(B_1-B_3).
$$

On complex homology this is the trace of the operator acting as $\mathrm i^j I$ in degree $j$. Your genus-two surface gives $1+4\mathrm i-1=4\mathrm i$. The ordinary Euler characteristic was $-2$. We now have two different measurements of the same graded object.

## Prompt 13

**Zvi:** So if we have an infinite dimension, is the sum transformed to an integral?

**ChatGPT:**

Infinite dimension alone still leaves the degrees $0,1,2,\ldots$ discrete. An instructive example is infinite complex projective space. It has one cell in each even real dimension and none in odd dimensions, so all cellular boundary maps vanish. For $|t|<1$,

$$
P(t)=1+t^2+t^4+\cdots=\frac1{1-t^2}.
$$

At $t=\mathrm i$ the original partial sums oscillate between one and zero. If we approach radially, $P(r\mathrm i)=1/(1+r^2)\to1/2$. That is an Abel value. The ordinary series still diverges. At $t=-1$ even the radial limit diverges.

An integral becomes natural once you specify a measure. Put mass $b_j$ at each integer $j$, giving $\mu=\sum_j b_j\delta_j$. Then for $s>0$ wherever the sum converges,

$$
P(e^{-s})=\int_0^\infty e^{-sx}\,d\mu(x).
$$

This is the same discrete sum written as a Laplace transform. A continuous density would require an additional limiting argument, for instance rescaling a sequence of such measures and proving convergence. The distinction is important because a smooth approximation can erase the very residue classes that your quarter-turn detects.

## Prompt 14

**Zvi:** What is the connection to Quantum theory?

**ChatGPT:**

The cancellation in Euler’s formula has a quantum counterpart in a finite supersymmetric system. Give the chain spaces Hermitian inner products and make their direct sum the state space. Use the boundary operator $Q=\partial$, so $Q^2=0$, and define

$$
H=QQ^\dagger+Q^\dagger Q,\qquad N|_{C_j}=jI.
$$

The energy expectation in a state $v$ is $\|Qv\|^2+\|Q^\dagger v\|^2$. Zero-energy states therefore lie in both kernels. They are cycles orthogonal to boundaries, giving exactly one harmonic representative per homology class.

For an energy $E>0$, the operator $(Q+Q^\dagger)/\sqrt E$ squares to the identity on that eigenspace and interchanges even and odd degrees. Their contributions cancel in the Witten index

$$
\mathrm{Tr}\bigl((-1)^N e^{-\beta H}\bigr)=\chi(X).
$$

Try your quarter-turn on the interval. With orthonormal cells the boundary column is $(-1,1)^\top$. The two vertex modes have energies zero and two, and the edge mode has energy two. Hence the new trace is $1+(1+\mathrm i)e^{-2\beta}$. The excited pair is visible at finite temperature. In the limit $\beta\to\infty$ only the ground states survive, giving $P(\mathrm i)=1$. This little system shows exactly what the extra phase measures and why the temperature independence disappears.

## Prompt 15

**Zvi:** Does moving from $\mathbb{R}^d$ to $\mathbb{C}^d$ change the Euler–Poincaré formula?

**ChatGPT:**

There are two ways to make that move, and they answer different questions.

**Change coefficients.** Keep the same real cell complex and allow complex chains. A real boundary matrix has the same rank over $\mathbb R$ and $\mathbb C$, since its nonzero minors remain nonzero. Every Betti number stays the same. The Euler formula keeps its signs.

**Change the space.** A complex coordinate supplies two real coordinates. The closed unit ball in $\mathbb C^d$ is a real $2d$-ball with Euler characteristic one. Its boundary is $S^{2d-1}$ with characteristic zero. For instance, going from the interval in $\mathbb R$ to the disk in $\mathbb C$ changes the boundary from two points to a circle.

Complex projective space gives another useful check. Filter $\mathbb{CP}^d$ by coordinate projective subspaces. The new part at stage $j$ is an affine chart $\mathbb C^j$, hence one real $2j$-cell. Thus $\chi(\mathbb{CP}^d)=d+1$. Every term is positive because $(-1)^{2j}=1$. Complex coordinates by themselves give no reason to replace the Euler signs with imaginary phases.

## Prompt 16

**Zvi:** So why do we need to use $\sqrt{-1}^j$?

**ChatGPT:**

You need $\mathrm i^j$ if your question distinguishes degrees two apart that ordinary parity treats as identical. Compare a circle and a three-sphere. Both have Euler characteristic zero, but

$$
P_{S^1}(\mathrm i)=1+\mathrm i,\qquad
P_{S^3}(\mathrm i)=1-\mathrm i.
$$

The sign of the imaginary part tells us which odd residue class carries the extra cycle. A circle and a five-sphere still give the same answer. So this measurement has a specific resolution.

In fact you can recover all four residue totals from the four evaluations by a discrete Fourier transform,

$$
B_k=\frac14\sum_{m=0}^3 \mathrm i^{-km}P(\mathrm i^m).
$$

Expand the right-hand side. A degree $j$ contributes the average of four powers of $\mathrm i^{j-k}$, equal to one when $j\equiv k\pmod4$ and zero otherwise. For the genus-two surface, $P(1)=6$, $P(-1)=-2$ and $P(\pm\mathrm i)=\pm4\mathrm i$, recovering $(1,4,1,0)$.

If you insist on cancellation of every adjacent boundary pair directly from cell counts, a weight $w_j$ must satisfy $w_j+w_{j+1}=0$. Starting at one forces the Euler signs. The quarter-turn is useful precisely when you want different information.

## Prompt 17

**Zvi:** What about moving from $\sqrt{-1}^j$ to quaternions?

**ChatGPT:**

Start with one unit imaginary quaternion $u$, so $u^2=-1$. Its powers are $1,u,-1,-u$ and repeat. Consequently

$$
P(u)=(B_0-B_2)+u(B_1-B_3).
$$

All those values lie in the commutative plane $\{a+bu:a,b\in\mathbb R\}$. Choosing a different axis rotates that plane. The information is exactly the same as before.

There are two genuinely different extensions worth separating. First, we can **store** all four totals in $B_0+B_1\mathbf i+B_2\mathbf j+B_3\mathbf k$. This is lossless as a vector. But the multiplication is wrong for adding degrees. The product of two degree-one generators should have degree two, whereas $\mathbf i^2=-1$ rather than $\mathbf j$. For a product of two circles, $(1+\mathbf i)^2=2\mathbf i$ loses the degree-zero and degree-two entries that the torus should have. The natural algebra for that bookkeeping is $\mathbb R[t]/(t^4-1)$.

Second, we can let **paths** carry quaternionic transformations. On a bouquet of two circles assign the two oriented loops unit quaternions $\mathbf i$ and $\mathbf j$, with inverses on reverse paths. Using left-to-right word multiplication, $ab$ gives $\mathbf k$ and $ba$ gives $-\mathbf k$. Their commutator has holonomy $-1$. Attaching a disk along that commutator to make a torus would require holonomy $1$, so this assignment cannot extend as a flat system on the torus.

That obstruction brings us back to your gluing question. The number of cells tells us the Euler characteristic. The order in which the boundary of a face traverses the edges tells us which noncommuting transports are possible.

[Dialogue index](README.md)
