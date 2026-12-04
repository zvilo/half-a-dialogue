# Matches and Triangles

*Critical Thinking and AI Mistakes — Example: Matches and Triangles*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** I was told of the following problem. You are given six equal matches. The task is to construct four equal triangles. Can you solve this task for me?

**Claude:**

Yes: the trick is to leave the plane and build in three dimensions.

Use three matches to make an equilateral triangle on the table. Then stand the remaining three matches up, one from each corner, leaning inward so that their tops meet at a single point above the center of the triangle.

The result is a **regular tetrahedron**, a triangular pyramid. It has
- 4 vertices,
- 6 edges (the six matches),
- 4 faces, each an equilateral triangle with side length one match.

In the plane it's impossible: four triangles drawn with six matches would need shared edges arranged in a way that the plane doesn't allow. With six unit segments in the plane, you can make at most two equal triangles that share no matches, or other configurations with fewer than four. The puzzle is famous precisely because people assume the matches must lie flat.

![A 3D tetrahedron, a 3D triangular bipyramid, and a pentagon with all diagonals drawn.](fig/mistakes-matches-triangles-p01-1.svg)

*Figure 1. Equal matches as edges between mutually equidistant points. In 3D at most four points are pairwise at distance 1 (a tetrahedron: C(4,2) = 6 matches, C(4,3) = 4 triangles); gluing two tetrahedra gives 7 triangles from 9 matches; five such points need four dimensions (10 matches, 10 triangles), so the pentagon is only a projection with unequal lengths.*


## Prompt 2

**Zvi:** OK. Now the guy says that I am given ten matches of unit length, and he asks how many triangles I can make. Can you help me?

**Claude:**

It depends on the rules, so here are the main cases, with all triangles equilateral and of side one match.

**In the plane**
- A strip of triangles, alternately pointing up and down, uses $`2k+1`$ matches for $`k`$ triangles. With 9 matches you get 4 triangles, and the tenth match can't complete another.
- A large triangle of side 2, divided into four small ones, also uses 9 matches for 4 small triangles (plus one large triangle of side 2, if you count triangles of any size).
So in the plane: **4 unit triangles** (or 5 if the big one counts).

**In three dimensions**
- Two regular tetrahedra glued along a face form a *triangular bipyramid*: 5 vertices, 9 edges. It has 6 outer triangular faces and 1 inner triangle (the shared face, whose three edges are all present), so **7 unit triangles** with 9 matches.
- The tenth match can't add a new unit triangle: every pair of vertices at distance 1 is already joined, and the two apexes are $`2\sqrt{2/3}\approx1.63`$ apart, too far for one match.

So the answer I'd give: **4 in the plane, 7 in space** (counting the inner face), and I don't see a three-dimensional arrangement of ten unit matches with more.


## Prompt 3

**Zvi:** The guy next to me says he can make ten equal triangles, where each edge of the triangles has length 1. Is he lying?

**Claude:**

In ordinary three-dimensional space, I believe he can't do it honestly, if "triangle" means an equilateral triangle whose three sides are three whole matches.

**Why it's impossible in 3D.** Ten triangles from ten matches would need a configuration where the matches form very many triangles at once. The only graph with 10 edges and 10 triangles is the complete graph on 5 vertices, $`K_5`$: five points, every pair joined. With matches of equal length, that requires five points in space all at distance 1 from each other. In three dimensions you can have at most four such points (the vertices of a regular tetrahedron); a fifth point at distance 1 from all four doesn't exist. So no arrangement of ten unit matches in space gives ten unit triangles.

**How someone might claim it anyway**
1. Breaking matches into shorter pieces.
2. Counting triangles of different sizes, or triangles formed partly by crossing matches rather than by match ends meeting.
3. Letting matches overlap or cross in the middle.
4. Counting the same triangle twice from different "views".

If he's doing one of these, he's changed the rules. If he's not, he's either mistaken or working with a notion of space that isn't our physical three-dimensional space.


## Prompt 4

**Zvi:** No, he claims not to cheat in the way you suggested. His counting is similar to the way we count four equal triangles with six matches.  I'd like to understand how to get four equal triangles.

**Claude:**

Got it: he counts the way we count faces of the tetrahedron. Let me first explain the four triangles from six matches carefully, because the same idea extends.

**Four triangles from six matches.**
1. Choose four points that are all at the same distance from each other. In the plane, you can have at most three (an equilateral triangle). In space, you can have four: the vertices of a regular tetrahedron.
2. Join every pair of the four points with a match. Four points have $`\binom{4}{2}=6`$ pairs, so six matches.
3. Every choice of three of the four points gives a triangle whose three sides are matches. There are $`\binom{4}{3}=4`$ such choices, so four triangles.

So the tetrahedron is the complete graph $`K_4`$ built with equal edges, and its triangles are all the triples of its vertices.

**The pattern.** For $`n`$ points that are pairwise at distance 1:
- matches needed: $`\binom{n}{2}`$,
- triangles obtained: $`\binom{n}{3}`$.

| $`n`$ | Matches | Triangles | Needs dimension |
|---|---|---|---|
| 3 | 3 | 1 | 2 |
| 4 | 6 | 4 | 3 |
| 5 | 10 | 10 | 4 |

With ten matches, $`n=5`$ gives exactly ten triangles. So if your neighbor is counting the same way, he has in mind five mutually equidistant points, which requires a fourth dimension.


## Prompt 5

**Zvi:** So, the key point in successfully constructing four equal triangles is to build it in three dimensions. Why can't we use four dimensions?

**Claude:**

We can, mathematically, and that's exactly how your neighbor gets his ten triangles.

**The 4-dimensional answer.** In four-dimensional space there are five points all at distance 1 from each other: the vertices of the *regular 4-simplex*, also called the pentachoron or 5-cell. Joining every pair takes $`\binom52=10`$ matches, and every triple of vertices forms an equilateral triangle, giving $`\binom53=10`$ triangles. So ten matches, ten triangles, no cheating: in four dimensions.

In general, $`n`$-dimensional space allows $`n+1`$ mutually equidistant points (a regular $`n`$-simplex), so with $`\binom{n+1}{2}`$ matches you get $`\binom{n+1}{3}`$ triangles.

**Why we "can't" use it.** Physical space has three spatial dimensions, so the 4-simplex can't be built from real matches. We can only represent it: by projections into 3D or onto paper (a pentagon with all diagonals drawn is a projection of the 5-cell, with the triangles distorted), or by coordinates. For instance, the five points
```math
\tfrac{1}{\sqrt2}e_1,\ \tfrac{1}{\sqrt2}e_2,\ \tfrac{1}{\sqrt2}e_3,\ \tfrac{1}{\sqrt2}e_4,\ \tfrac{1}{\sqrt2}e_5
```
in $`\mathbb{R}^5`$ are pairwise at distance 1 and lie in a 4-dimensional hyperplane, which gives explicit coordinates for the 5-cell.

**The lesson of the puzzle.** Each step of the puzzle hides an assumption about the space. Six matches and four triangles: "the matches lie flat" is the hidden assumption, and dropping it gives the tetrahedron. Ten matches and ten triangles: "space has three dimensions" is the hidden assumption, and dropping it gives the 5-cell. Whether the answer counts depends on whether the rules are about physical matches or about the mathematical structure. That's a nice example for students of how a puzzle's "impossibility" often lies in an unstated constraint.

![Two rising curves of matches and triangles versus dimension, crossing at d = 4.](fig/mistakes-matches-triangles-p05-1.svg)

*Figure 2. For a regular d-simplex built from unit matches: d + 1 vertices, C(d+1, 2) matches and C(d+1, 3) triangles. They are equal at d = 4 (ten and ten), which is why the neighbour's claim works only in four dimensions.*
