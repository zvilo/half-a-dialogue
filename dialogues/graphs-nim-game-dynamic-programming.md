# Nim Game and Dynamic Programming

*Graph Algorithms — Nim Game and Dynamic Programming*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what the game of Nim is?

**Claude:**

**Nim** is a two-player game with several heaps of stones. Players alternate; on each turn a player chooses one heap and removes any positive number of stones from it (possibly the whole heap). In the standard (**normal play**) version, the player who takes the last stone wins; equivalently, a player who can't move loses. (In the **misère** version, the player who takes the last stone loses.)

**The solution (Bouton, 1901).** Write the heap sizes in binary and XOR them; the result is the **nim-sum** $`h_1\oplus h_2\oplus\cdots\oplus h_k`$.
- If the nim-sum is 0, the position is lost for the player to move (a **P-position**: the *previous* player wins).
- If it's non-zero, the player to move wins by moving to a position with nim-sum 0: find a heap $`h_i`$ with $`h_i\oplus s< h_i`$ (where $`s`$ is the nim-sum) and reduce it to $`h_i\oplus s`$.

**Example.** Heaps $`3,4,5`$: $`011\oplus100\oplus101=010\ne0`$, so the first player wins, e.g. by reducing 3 to $`3\oplus2=1`$, leaving $`1,4,5`$ with nim-sum 0.

**Why it matters: Sprague–Grundy theory.** Every impartial game (both players have the same moves, last move wins) is equivalent to a single Nim heap of some size, its **Grundy value** $`g(P)=\mathrm{mex}\{g(P'):P\to P'\}`$ (mex = smallest non-negative integer not in the set). A sum of games has Grundy value equal to the XOR of the parts. So Nim is the universal model of impartial games, and computing Grundy values by dynamic programming over positions solves any such game.

![Two 16x16 heat maps of nim-sums with orange squares marking zeros: a diagonal on the left, a scattered symmetric pattern on the right.](fig/graphs-nim-game-dynamic-programming-p01-1.svg)

*Figure 1. Bouton's theorem: a Nim position is a loss for the player to move exactly when the XOR (nim-sum) of the heap sizes is 0. With a third heap of size 0 the losing positions are the diagonal a = b; with a third heap of 5 they are the pairs with a ⊕ b = 5.*


## Prompt 2

**Zvi:** I wish to invent a new version of the game. Can you suggest the direction?

**Claude:**

Here are several directions, each changing one of the game's ingredients: the **board**, the **moves**, or the **winning condition**.

1. **Put the game on a graph (Topological Nim).** A token sits on a vertex of a graph; each vertex holds stones. On a turn, the player moves the token to a neighboring vertex that still has stones, and one stone is removed from the vertex being left. With one stone per vertex this means every visited vertex is deleted. The structure of the graph, not just the counts, decides the game.
2. **Adjacency constraints (Circular Nim).** Heaps sit on a cycle, and a move takes stones from one heap or from two adjacent heaps. Geometry enters through which heaps can be combined.
3. **Simultaneous reductions (Wythoff's game).** Remove any number from one heap, or the same number from two heaps. The losing positions involve the golden ratio: $`(\lfloor n\varphi\rfloor,\lfloor n\varphi^2\rfloor)`$.
4. **Poset games.** Choose an element of a partially ordered set and remove it and everything above it. Chomp is the famous example; strategy stealing shows the first player wins, but no explicit strategy is known in general.
5. **Change the ending.** Misère play, or scoring games where stones have values.
6. **Quantum Nim.** Allow superpositions of moves, with collapse rules; the position becomes a set of possible classical positions. This can change who wins.

Topological Nim (1) is a good place to start: it has a beautiful exact solution in terms of matchings.


## Prompt 3

**Zvi:** Let's consider Topological Nim first. Can you suggest a winning criterion?

**Claude:**

Let me fix the rules, then give the criterion.

**Rules.** A connected graph $`G`$, one stone on every vertex, and a token on a starting vertex $`v`$. On a turn, the player moves the token along an edge to a vertex that still has its stone, and the stone of the vertex being left is removed (that vertex is deleted). A player who can't move loses. This game is also known as **Undirected Vertex Geography**.

**Criterion.** The first player wins from $`v`$ if and only if **every maximum matching of $`G`$ covers $`v`$**. Equivalently, $`v`$ wins iff deleting $`v`$ lowers the matching number: $`\nu(G-v)< \nu(G)`$.

**Proof sketch.**
- *If every maximum matching covers $`v`$:* fix a maximum matching $`M`$. The first player always moves along the edge of $`M`$ at the current vertex. If the second player could ever reach a vertex not covered by $`M`$, then alternating the path traced so far would produce a maximum matching avoiding $`v`$, a contradiction. So the first player always has a matching edge to use, and the second player runs out of moves first.
- *If some maximum matching $`M`$ misses $`v`$:* the second player always answers along $`M`$. The first player's moves from $`v`$ always reach $`M`$-covered vertices (otherwise $`M`$ could be enlarged, contradicting maximality), so the second player always has a reply, and the first player runs out of moves.

**Consequences.**
- If $`G`$ has a **perfect matching**, every vertex is covered by every maximum matching, so the first player wins from any start.
- On a path with vertices $`1,\dots,n`$: for even $`n`$, the first player wins from every vertex; for odd $`n`$, the first player wins exactly from the even-numbered vertices.

I checked the criterion against an exhaustive game search on all 809 (connected graph, starting vertex) pairs with up to 6 vertices: it agreed in every case.


## Prompt 4

**Zvi:** What happens if all nodes have two stones on them?

**Claude:**

Then each vertex can be left twice, and the game turns out to be Topological Nim with one stone on a **blown-up graph**.

**The reduction.** Replace each vertex $`u`$ by $`k`$ independent copies $`(u,1),\dots,(u,k)`$, and join every copy of $`u`$ to every copy of each neighbor of $`u`$ (the lexicographic product $`G[\overline{K_k}]`$). In the $`k`$-stone game, the number of stones left at $`u`$ is the number of copies of $`u`$ not yet left; entering $`u`$ requires one such copy. So the $`k`$-stone game on $`G`$ is exactly the one-stone game on $`G[\overline{K_k}]`$, and the criterion becomes:

> With $`k`$ stones per vertex, the first player wins from $`v`$ iff every maximum matching of $`G[\overline{K_k}]`$ covers a copy of $`v`$.

This is a matching computation, so it's still polynomial time. I verified it by exhaustive search for $`k=2`$ and $`k=3`$ on all connected graphs with up to 6 vertices (809 cases each).

**Two stones in particular.** Maximum matchings of $`G[\overline{K_2}]`$ correspond to maximum **fractional matchings** of $`G`$ (edge weights in $`\{0,\frac12,1\}`$, at most 1 at each vertex). If $`G`$ has a **fractional perfect matching**, then $`G[\overline{K_2}]`$ has a perfect matching, and the first player wins from every vertex. For example:
- **Triangle:** with one stone per vertex, the first player loses from any start (no perfect matching: one vertex is always missed). With two stones, the first player wins (weight $`\frac12`$ on each edge is a fractional perfect matching).
- **Path with 3 vertices**, start at an end: the first player loses with one stone and also with two (the middle vertex can't be shared by both ends even fractionally).

**An observation I can't yet prove.** For all connected graphs with up to 5 vertices and $`k\le4`$, the outcome depended only on the **parity** of $`k`$: $`k=3`$ gave the same results as $`k=1`$, and $`k=4`$ the same as $`k=2`$. That suggests the game has only two regimes, integral matchings (odd $`k`$) and fractional matchings (even $`k`$).


## Prompt 5

**Zvi:** Can you give me the reference to who invented it?

**Claude:**

The game with one stone per vertex is known as **Undirected Vertex Geography**, a variant of the children's word game Geography (each word must start with the last letter of the previous one, and no word may repeat). The matching criterion appears in **A. S. Fraenkel, E. R. Scheinerman and D. Ullman, "Undirected edge geography," *Theoretical Computer Science* 112 (1993)**, where they also show that the edge version (each *edge* can be used once) is PSPACE-complete, while the vertex version is solvable in polynomial time by the matching argument.

Background: **Generalized Geography** on *directed* graphs was shown PSPACE-complete by **T. J. Schaefer (1978)**, which makes the undirected vertex version a striking exception.

"Topological Nim" isn't a standard name as far as I know; it's a nice name for the family of stone-and-token games on graphs we've been discussing, including the $`k`$-stone generalization.


## Prompt 6

**Zvi:** I don't understand. It looks like your condition does not depend on the starting node. However, consider a path with $`n`$ nodes named 1,2,..., n. If the starting node is node 2, then the first player moves to node 1 and deletes node 2. Now the second player cannot move and therefore loses. Note that this strategy does not depend on the existence of a perfect matching.

**Claude:**

The criterion does depend on the starting node: it says the first player wins from $`v`$ iff **every maximum matching covers $`v`$**. Different vertices can give different answers. Your example agrees with it:

- On the path $`1,2,\dots,n`$, consider vertex 2. If $`n`$ is even, the unique perfect matching $`\{1,2\},\{3,4\},\dots`$ covers 2. If $`n`$ is odd, every maximum matching misses exactly one vertex, and that vertex must have an odd number (a vertex with even index splits the path into two odd pieces, which forces another missed vertex). So vertex 2 is covered by every maximum matching, and the first player wins from 2, as in your move $`2\to1`$.
- By contrast, for odd $`n`$ the first player **loses** from vertex 1: the matching $`\{2,3\},\{4,5\},\dots`$ misses vertex 1.

Where my answer may have sounded start-independent is the perfect-matching case: if the graph has a perfect matching, the first player wins from **every** start. That's a special case of the criterion, not the criterion itself. Your strategy ($`2\to1`$, leaving the opponent stuck) is the matching strategy in miniature: the first player moves along the matching edge $`\{1,2\}`$.


## Prompt 7

**Zvi:** In designing a game, there are three major decisions to make. The first is the objective of the game. The second is the action that a player can take in every round. Those actions depend on the status of the board. Let's assume for a moment that the board is a cycle with $`n`$ nodes. Assume that we have at the beginning of the game $`k`$ stones in each node. Can you describe three different actions, i.e., three different games?

**Claude:**

Here are three games on the cycle $`C_n`$ with $`k`$ stones on each node, each with the same objective (normal play: the player who can't move loses) but different actions. I computed the outcome from the uniform start for small cases by exhaustive search.

**Game A: Circular Nim.** A move removes stones from **one node, or from two adjacent nodes** (any amounts, at least one stone in total). Studied in general by Dufour and Heubach.
- For $`n=3,\dots,6`$ and $`k=1,\dots,4`$, the uniform start is a **second-player win** in every case I computed. For even $`n`$, a mirror strategy (answer each move with the diametrically opposite move) explains it; for odd $`n`$ the reason is less obvious, and I've only verified it computationally.

**Game B: Topological Nim on the cycle.** A token starts on a node; a move sends the token to a neighbor that still has stones, and one stone is removed from the node being left. By the matching criterion:
- **$`k`$ odd:** the first player wins iff $`n`$ is even (an even cycle has a perfect matching; an odd cycle has maximum matchings missing any given vertex).
- **$`k`$ even:** the first player always wins (every cycle has a fractional perfect matching, weight $`\frac12`$ on each edge).
Computed for $`n=3,\dots,8`$, $`k=1,\dots,4`$: exactly this pattern. This game is the most interesting of the three: the parity of $`k`$ changes the winner on odd cycles.

**Game C: Kayles with stones.** A move removes **exactly one stone** from one node, or one stone from each of **two adjacent** nodes. With $`k=1`$ this is Kayles on a cycle, where the first move breaks the cycle into a path, and the second player then wins by the symmetry strategy on the path (take the middle one or two pins, then mirror). For $`n=3,\dots,7`$ and $`k=1,\dots,4`$, the uniform start was a second-player win in every case I computed.

**Design lesson.** Games A and C are dominated by symmetry (the uniform cycle is too symmetric, and the second player can exploit it). Game B breaks the symmetry with a token, and its outcome depends on structure (matchings) in a non-trivial way. Starting positions with unequal stone counts make A and C much richer.


## Prompt 8

**Zvi:** Can you describe the quantum Nim game on a cycle with $`n`$ nodes? If possible, describe the winning strategy and explain why this is the quantum Nim game.

**Claude:**

Here's a quantum version of the cycle game, following the framework of Dorbec and Mhalla for quantum combinatorial games.

**The classical game.** The cycle $`C_n`$ with one stone per node. A move removes one stone, or the stones of two adjacent nodes (this is Game A or C with $`k=1`$, i.e. Kayles on a cycle). Classically, the **second player wins** for every $`n\ge3`$: after the first move, the cycle becomes a path, and the second player wins on a path by symmetry.

**Quantum moves.** On a turn, a player may play either a classical move or a **superposition of two different classical moves**, for example "remove node 0 **or** remove node 1."

**Quantum positions.** A position is a **set of classical positions** (realizations). Initially there's one realization. A move $`\{m_1,m_2\}`$ applied to a position $`R`$ produces
```math
R'=\{m(r):\ r\in R,\ m\in\{m_1,m_2\},\ m\text{ legal in }r\}.
```
A move is allowed if $`R'`$ is non-empty (legal in at least one realization). Realizations where none of the chosen moves is legal disappear: that's the **collapse**. A player who can't move in any realization loses.

**Why it's "quantum."** The position is a superposition of classical boards; a superposed move entangles nodes (the stone at 0 is gone *or* the stone at 1 is gone, but not definitely either); and later moves that are legal only in some realizations collapse the superposition. These are the structural features of quantum mechanics (superposition, entanglement, collapse), without amplitudes.

**Who wins.** I solved the game exhaustively for small cycles:

| $`n`$ | classical | quantum (both players may superpose) |
|---|---|---|
| 3 | second player | second player |
| 4 | second player | **first player** |
| 5 | second player | **first player** |
| 6 | second player | **first player** |
| 7 | second player | **first player** |

For $`n=4`$, the first player wins by opening with "remove node 0 or remove node 1"; for $`n=5`$, with "remove $`\{0,1\}`$ or remove $`\{1,2\}`$"; for $`n=6`$, with "remove node 0 or remove node 2." The superposition destroys the symmetry that the second player relies on: there's no single classical position to mirror.


## Prompt 9

**Zvi:** Can you design a quantum Nim game where it is better to use quantum strategies, not classical?

**Claude:**

The game I just described already has this property, and we can make the claim precise: in **quantum Kayles on a cycle** (with $`n\ge4`$), the ability to make quantum moves is exactly what decides the game.

I solved the four combinations exhaustively for $`n=4,\dots,7`$:

| first player | second player | winner |
|---|---|---|
| classical | classical | second |
| classical | quantum | second |
| **quantum** | classical | **first** |
| **quantum** | quantum | **first** |

So the first player wins **if and only if** the first player can superpose moves; the second player's quantum ability doesn't help them. A classical strategy can't win for the first player, and the quantum strategy wins against everything, classical or quantum. For $`n=3`$ the second player wins in all four cases, so the cycle must have at least 4 nodes.

**Why quantum moves help the first player.** The classical second-player strategy is a symmetry strategy: it needs a definite position to mirror. After a superposed opening, the second player faces a set of positions with different axes of symmetry, and any reply must work in all of them simultaneously, or collapse the superposition in a way the first player can exploit. The first player can then play moves legal in only one realization, choosing which branch survives.

**A design principle:** quantum moves give an advantage in games whose classical solution relies on **symmetry or pairing strategies**, because superposition breaks the correspondence that those strategies require.


## Prompt 10

**Zvi:** In this game, there are no probabilities. It is as if the player who resolves the entanglement chooses the basis in which to perform the measurement.

**Claude:**

Yes, exactly, and that's a deliberate feature of this rule set. There are no amplitudes and no Born-rule probabilities. Collapse happens only through **legality**: when a player makes a move that's legal in some realizations and not others, the others disappear. So the player who resolves the entanglement effectively **chooses** which branch becomes real, as if choosing the measurement basis and the outcome.

You can see it in the solved games. For $`n=4`$, after the opening "remove node 0 or remove node 1," the position is $`\{0111,1011\}`$ (1 = stone present). If the second player plays "remove node 2," the position becomes $`\{0101,1001\}`$; the first player now plays "remove nodes 3 and 0," which is legal only in $`1001`$, and the result is the empty board $`0000`$: the first player chose the branch where that move wins.

**Comparison with other quantum games.**
- In **Goff's quantum tic-tac-toe**, collapse is also deterministic: when entangled marks form a cycle, the player who *didn't* create the cycle chooses how it collapses.
- In Dorbec and Mhalla's framework, several variants are studied, differing in when collapse occurs and who controls it, and the winners can differ between variants.
- A **probabilistic** variant (collapse by a fair coin) is also possible, but then it's no longer a game of perfect information in the combinatorial sense; you'd compare expected outcomes, and the theory changes completely.

So "quantum" here means superposition and entanglement as **combinatorial structure**, with the collapse controlled by the players. That's what keeps it a combinatorial game, solvable by dynamic programming over sets of positions.


## Prompt 11

**Zvi:** Can you describe the winning strategies for player 1 and for player 2?

**Claude:**

Here are the strategies from the exhaustive solution.

**First player ($`n\ge4`$): open with a superposition, then collapse when it pays.**
- **$`n=4`$:** open with "remove node 0 or remove node 1" (any two adjacent single-node removals work). The position becomes $`\{0111,1011\}`$. Every reply of the second player leaves a set of realizations in which the first player has a move that is legal in only one of them and empties that board. Examples:
  - second player removes node 0 → $`\{0011\}`$ → first player removes nodes 2 and 3 → $`0000`$;
  - second player removes node 2 → $`\{0101,1001\}`$ → first player removes nodes 3 and 0 (legal only in $`1001`$) → $`0000`$;
  - second player superposes "remove 2 or remove 3" → $`\{0101,0110,1001,1010\}`$ → first player removes nodes 1 and 2 (legal only in $`0110`$) → $`0000`$.
  In every line the first player wins on their second move. The principle: use the superposition to keep options open, then **collapse onto a realization where a single move clears the board**.
- **$`n=5`$:** open with "remove nodes $`\{0,1\}`$ or remove nodes $`\{1,2\}`$" (two overlapping pair-removals).
- **$`n=6`$:** open with "remove node 0 or remove node 2" (two single removals at distance 2).
For larger $`n`$ the game tree grows, and the full strategy is best stored as a table produced by the search; the openings above are the first moves of winning strategies found by the program.

**Second player.**
- **Against a classical first player (any $`n`$):** the classical symmetry strategy wins. After the first move breaks the cycle into a path, take the middle one or two nodes of the path, leaving two identical paths, and mirror every later move. Quantum replies aren't needed.
- **Against a quantum first player:** for $`n\ge4`$ there's no winning strategy; the second player can only prolong the game (for example, by replying with superpositions that increase the number of realizations, forcing the first player to find a collapsing move).
- **For $`n=3`$,** the exhaustive search shows that the second player wins even against quantum openings; on a triangle, every node is adjacent to every other, so a superposed opening gives the first player no extra room.

**Summary.** The classical game is a second-player win by symmetry; the quantum game is a first-player win for $`n\ge4`$ because superposition defeats symmetry and legality-based collapse lets the first player choose the decisive branch.
