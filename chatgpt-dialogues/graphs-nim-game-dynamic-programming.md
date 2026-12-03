# Nim Game and Dynamic Programming

*Graph Algorithms — Nim Game and Dynamic Programming*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain what the game of Nim is?

**ChatGPT:**

Put three piles of stones on the table. On your turn choose one pile and remove any positive number of stones from it. You can empty the pile. We alternate, and whoever has no move loses. This is normal-play Nim.

Suppose I give you piles of sizes 3, 4 and 5. Would you take the largest pile? Try taking just **two stones from the smallest**. That leaves $(1,4,5)$. In binary the three rows are $001,100,101$. Every column now has an even number of ones.

That is the winning idea. The bitwise exclusive OR, or nim-sum, is zero exactly when every column has even parity. Changing a single pile must upset at least one column. Conversely, if the nim-sum is $s\ne0$, choose a pile $h$ carrying the highest set bit of $s$. Replace $h$ by $h\oplus s$. The highest changed bit goes from one to zero, so the new pile is smaller. The new nim-sum is $s\oplus h\oplus(h\oplus s)=0$.

Keep handing back zero. The total number of stones decreases, so eventually someone receives the empty board. Its nim-sum is zero, which tells you who that someone will be.

## Prompt 2

**Zvi:** I wish to invent a new version of the game. Can you suggest the direction?

**ChatGPT:**

I'd change what a player can reach. In ordinary Nim, arranging the piles in a line, a circle or a heap on the floor makes no difference. Let's give the arrangement a job.

Draw a finite undirected graph, put a positive number of stones at each vertex, and place a token at a designated starting vertex. On each turn remove **one** stone from the current vertex and move the token along an edge to a vertex that still has a stone. Both actions are compulsory. If the place you left is empty, delete it. If you cannot make the whole move, you lose, even if there are stones elsewhere.

I'll call this version *Topological Nim* for our discussion. The name is provisional. The rules let us vary one feature at a time. One stone per vertex gives a path that cannot revisit a vertex. Two stones allow a return. Allowing arbitrary positive removals would give a third problem.

Here's an experiment. Put one stone at each vertex of a three-vertex path. Play once from the middle and once from an end. The pile sizes are identical. The winner changes.

## Prompt 3

**Zvi:** Let's consider Topological Nim first. Can you suggest a winning criterion?

**ChatGPT:**

Start with one stone per vertex. Write $\nu(G)$ for the maximum number of pairwise vertex-disjoint edges in $G$. With the token at $s$, the first player wins exactly when

$$
\nu(G-s)<\nu(G).
$$

In words, **every maximum matching must cover the starting vertex**. A maximum matching has as many edges as possible. A perfect matching covers every vertex. The first condition can hold without a perfect matching.

Suppose a maximum matching $M$ leaves $s$ uncovered. The second player always replies along the matching edge of the vertex just reached. Why must that edge be available? If the first player reached another unmatched vertex, the path so far would alternate between edges outside and inside $M$, beginning and ending outside. Swapping membership along it would increase the matching by one. And a matched vertex cannot have lost its partner to an earlier turn, because earlier matched pairs were traversed together. Thus the second player can always reply.

Now suppose every maximum matching covers $s$. Choose one containing $st$ and move to $t$. Deleting $s$ lowers the matching number by exactly one, so removing $st$ from our matching leaves a maximum matching of $G-s$ missing $t$. We've just handed the opponent the losing case.

This proof gives a strategy as well as a test. Compute two matching sizes to decide the outcome, then keep a suitable matching to guide the moves.

## Prompt 4

**Zvi:** What happens if all nodes have two stones on them?

**ChatGPT:**

With the one-stone-per-move rule, replace each vertex $v$ by two copies $v_1,v_2$. For every original edge $uv$, join each copy of $u$ to each copy of $v$. Leave the two copies of the same vertex unconnected. Start at $s_1$.

An unused copy represents one remaining stone. Leaving a copy deletes it, and choosing which copy to enter has no strategic effect because the copies have identical neighbors. So the one-stone theorem applies to the expanded graph.

Take a three-vertex path $A,B,C$. Its expansion is $K_{2,4}$, with the two copies of $B$ on the smaller side. Every maximum matching covers both copies of $B$ and can omit any particular endpoint copy. The first player wins from the middle and loses from an end.

You can check the middle directly. Move from $B$ to $A$. The opponent must return to $B$. Spend its last stone and move back to $A$, which still has one stone. The opponent is stranded. Two stones remain untouched at $C$.

On a triangle the doubled graph has a perfect matching, for instance $A_1B_1,B_2C_1,C_2A_2$. Every start wins. Equal piles alone cannot settle the game.

## Prompt 5

**Zvi:** Can you give me the reference to who invented it?

**ChatGPT:**

For ordinary Nim, the classic mathematical reference is Charles L. Bouton, *Nim, a Game with a Complete Mathematical Theory*, **Annals of Mathematics** 3 (1901–02), 35–39. Bouton supplied the binary solution. That establishes credit for the analysis without claiming he invented every earlier form of the game.

Our one-stone rule is usually called **Undirected Vertex Geography**. A relevant reference in your bibliography is Aviezri S. Fraenkel, Edward R. Scheinerman and Daniel Ullman, *Undirected Edge Geography*, **Theoretical Computer Science** 112 (1993). The word “Edge” in the title matters. Deleting a traversed edge allows a later visit to the same vertex, whereas your example deletes the vertex itself. Look for the discussion of the vertex version when following the matching argument.

I can't establish a first inventor for the exact multiple-stone rules we chose. I introduced the name *Topological Nim* here as a working label. The reduction to copies proves the result independently of any priority claim.

## Prompt 6

**Zvi:** I don't understand. It looks like your condition does not depend on the starting node. However, consider a path with $n$ nodes named 1,2,..., n. If the starting node is node 2, then the first player moves to node 1 and deletes node 2. Now the second player cannot move and therefore loses. Note that this strategy does not depend on the existence of a perfect matching.

**ChatGPT:**

Your move wins for every $n\ge2$. Once you leave 2 for 1, deleting 2 cuts off the only exit from 1. The rest of the path could contain a million stones and the opponent still couldn't move.

Let's see where the starting vertex enters the formula. Deleting vertex $s$ leaves paths of lengths $s-1$ and $n-s$, measured in vertices. Pairing consecutive vertices is optimal on each path. Hence

$$
\nu(P_n-s)=\left\lfloor\frac{s-1}{2}\right\rfloor+
\left\lfloor\frac{n-s}{2}\right\rfloor,
\qquad \nu(P_n)=\left\lfloor\frac n2\right\rfloor.
$$

For even $n$ every start wins. For odd $n$ precisely the even-numbered starts win. There is also a proof with no matchings. Once you choose a direction the rest of the play is forced, so you want an odd distance to an endpoint. At vertex 2 that distance is one.

![On a five-vertex path a start at 2 allows a one-step win, while a start at 3 forces two moves in either direction.](figures/nim-path.svg)

*Both boards have maximum matching size two and neither has a perfect matching. Deleting 2 leaves matching size one. Deleting 3 leaves matching size two.*

So a perfect matching is a sufficient global guarantee. Your example pinpoints exactly why it is too strong as a necessary condition.

## Prompt 7

**Zvi:** In designing a game, there are three major decisions to make. The first is the objective of the game. The second is the action that a player can take in every round. Those actions depend on the status of the board. Let's assume for a moment that the board is a cycle with $n$ nodes. Assume that we have at the beginning of the game $k$ stones in each node. Can you describe three different actions, i.e., three different games?

**ChatGPT:**

Let's keep the same initial board $C_n$ with $n\ge3$ and $k\ge1$, and keep the rule that the player unable to move loses. Change only the action.

| Game | One legal turn | Result from equal piles |
|---|---|---|
| Free choice | Reduce any one pile by any positive amount | First wins exactly for odd $n$ |
| Neighbor pair | Remove one stone from each endpoint of a chosen edge | For $k=1$, the first player wins on $C_3$ and loses on $C_4$ |
| Walking token | Spend one stone where the token stands and step to an occupied neighbor | First wins exactly for even $nk$ |

The first row follows by canceling equal pairs in XOR. The second row uses the cycle directly. On a triangle one move leaves a lone stone. On a square the other player takes the opposite edge. For general heights $h$, compute $W(h)$ by trying every edge $ij$ with positive endpoints. A state wins if some $W(h-e_i-e_j)$ is false. Initialize positions with no available edge as losses. Memoization visits at most $(k+1)^n$ states, with $n$ edge tests each.

For the last row, expand every pile into $k$ copies. If $n$ is even, match consecutive pairs of piles copy by copy. If $k$ is even, match half of each pile forward to the next pile's other half. Either construction is perfect. If $nk$ is odd, some vertex is uncovered by a maximum matching. Rotations and permutations within piles can move that uncovered vertex to any desired start. The matching criterion now gives the result.

Try three piles of one stone. Free choice and neighbor pair both favor the first player. Walking favors the second. That is how much a single change of action can do.

## Prompt 8

**Zvi:** Can you describe the quantum Nim game on a cycle with $n$ nodes? If possible, describe the winning strategy and explain why this is the quantum Nim game.

**ChatGPT:**

I'll give you a precise quantum variant. The word “quantum” alone leaves the legal operations unspecified. Let's use a cycle of equal piles and a two-state register controlling the size of the **first** removal. After that opening we play ordinary Nim.

Take odd $n$ and $k\ge2$. The register starts in $|0\rangle$. After a preparation move by player 1, a response by player 2 and a final operation by player 1, measure it. Outcome zero means empty pile 0. Outcome one means leave one stone there. Both are legal reductions. Player 2 now takes the next ordinary Nim turn.

The other $n-1$ piles cancel in pairs, so player 1 wants outcome zero. Allow player 1 to apply a Hadamard gate $H$ on both turns and player 2 to choose identity $I$ or bit flip $X$. The first gate prepares $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. Both responses preserve it, and the last gate returns it to $|0\rangle$. Player 1 empties the pile and wins by restoring zero XOR thereafter.

The quantum ingredient is coherent preparation and recombination. The cycle currently just labels the piles. This is a quantum opening attached to Nim, with deliberately restricted moves. For even $n$ the remaining piles have XOR $k$, so neither allowed reduction can give zero. That limitation suggests a more interesting design.

## Prompt 9

**Zvi:** Can you design a quantum Nim game where it is better to use quantum strategies, not classical?

**ChatGPT:**

To compare strategies fairly we must prevent player 1 from simply observing and undoing player 2's move. Seal the register during the three operations. Player 1 commits to both gates without learning the middle choice. Player 2 knows the rules but cannot inspect the private preparation. Use the odd cycle and two opening outcomes above.

In the classical version each allowed gate is a reversible operation on one bit, hence either identity or flip. If the three choices are bits $a,b,c$, the final bit is $a\oplus b\oplus c$. Against any fixed pair $a,c$, player 2 has a choice making the output one. A fair random middle bit limits every classical strategy to success probability one half. Player 1 can attain one half by privately randomizing the first bit.

The quantum pair $H,H$ succeeds with certainty against either middle choice. It exploits a state fixed by the flip. No classical bit is fixed by a flip. The comparison is between reversible classical control and coherent quantum control against the same two responses. A classical reset to zero, observation of the middle move, or an unrestricted quantum opponent would change the conclusion.

This is an advantage in the opening protocol. The subsequent XOR calculation is exactly the same for both players.

## Prompt 10

**Zvi:** In this game, there are no probabilities. It is as if the player who resolves the entanglement chooses the basis in which to perform the measurement.

**ChatGPT:**

I see the distinction you want. In the previous protocol the winning outcome was certain, but it was still a measurement protocol. Let's make resolution itself a strategic choice and remove chance from the rules.

Here is a deterministic version. Start with one stone per vertex. Each player has one opportunity to announce two alternative removals at adjacent occupied vertices. The opponent chooses which alternative becomes real. **Resolution consumes the opponent's turn.** Play then returns to the proposer. A player may instead take one ordinary stone and pass the turn normally. An empty resolved board loses for the player next to act.

For example, with two neighboring stones left I can offer either one. You choose which disappears. I take the last one. With two separated stones I have no such offer and must leave you the last stone. Now adjacency matters.

This is a game of choices inspired by superposition. No physical entanglement is required. Choosing a measurement basis in quantum mechanics generally does not allow a player to select the outcome. Our resolver has that extra power by definition. Charging a turn for resolution is also a design choice. If resolution were free and the opponent then moved normally, offering two alternatives could never beat choosing the better single move yourself.

## Prompt 11

**Zvi:** Can you describe the winning strategies for player 1 and for player 2?

**ChatGPT:**

For the deterministic rules we just chose, I can give both players an exact strategy for any finite board. Let $W(S,a,b)$ mean that the player about to act can force a win. The set $S$ records occupied vertices. The bits $a,b$ record whether the current player and the opponent still have their offers.

An ordinary removal of $i$ wins if $W(S\setminus\{i\},b,a)$ is false. An offer on edge $ij$ wins if $a=1$ and **both** $W(S\setminus\{i\},0,b)$ and $W(S\setminus\{j\},0,b)$ are true. The order of the bits stays the same in the second test because the proposer moves again. Set $W(\varnothing,a,b)$ to false. Each recursive call removes a stone, proving the rule by induction.

~~~python
from functools import lru_cache

def strategy(n):
    if n < 3:
        raise ValueError("A cycle needs at least three vertices")

    @lru_cache(None)
    def move(S, a, b):
        for i in range(n):
            if S >> i & 1 and move(S ^ (1 << i), b, a) is None:
                return ("take", i)
        if a:
            for i in range(n):
                j = (i + 1) % n
                if S >> i & 1 and S >> j & 1:
                    if all(move(S ^ (1 << v), 0, b) is not None
                           for v in (i, j)):
                        return ("offer", i, j)
        return None

    def resolve(S, i, j, responder_has_offer):
        for v in (i, j):
            if move(S ^ (1 << v), 0, responder_has_offer) is None:
                return v
        return i  # both replies lose against perfect play

    return move, resolve

for n in range(3, 15):
    move, resolve = strategy(n)
    print(n, move((1 << n) - 1, 1, 1))
~~~

A result of None means no forced win. It does not mean that every move is illegal. Either player can use the same functions when it is their turn to act or resolve. The table needs at most $4\cdot2^n$ states, each testing at most $n$ vertices and $n$ edges.

| Cycle size tested | Winner | Opening or response |
|---|---|---|
| 3, 5, 7, 9, 11, 13 | Player 2 | After a single removal use the winning move on the remaining path. Against an opening offer either resolution works by reflection. |
| 4 | Player 1 | Offer either endpoint of an edge. |
| 6, 8, 10, 12, 14 | Player 1 | Take any one stone and save the offer. |

The square explains why it pays to look beyond parity. After your opening offer I leave you three vertices in a path. Take its middle. The two surviving stones are separated, so I cannot use my offer. I take one and you take the last. On the triangle, by contrast, if you open normally I offer the two remaining neighbors and then take the last stone. If you open with an offer, I resolve it, you take one of the remaining two, and I take the last.

The alternating pattern in the table suggests a conjecture for all cycles. The recursion proves the reported finite cases and supplies a strategy for any specified size given enough memory. A general parity theorem would need a further argument about the paths left after play breaks the cycle.

[Dialogue index](README.md)
