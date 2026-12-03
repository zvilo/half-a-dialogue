# Tic-Tac-Toe

*Graph Algorithms — Tic-Tac-Toe*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Can you explain what the list data structure is, and what the difference is between a list and an array?

**ChatGPT:**

A list is an ordered sequence. If I give you the moves of a game as a list, you can ask which move came first, insert a move, or read the moves in order. The word “list” tells you what those operations mean. Their cost depends on how we store the sequence.

An **array** stores equal-sized slots consecutively. If the first slot starts at address $b$ and each occupies $s$ bytes, slot $i$ starts at $b+is$ with zero-based indexing. Access takes constant time. Inserting at the front of a packed array with $n$ entries requires shifting $n$ entries.

A **singly linked list** stores each entry with a link to its successor. Inserting after a node you already hold takes constant time. Finding node $i$ from the head takes $i$ link traversals. Python's built-in list uses a resizable array of references, so the name alone can be misleading.

For our game I'd store the board in an array and the history in a list of moves. Two histories may lead to exactly the same board. That distinction will save us work when we search.

## Prompt 2

**Zvi:** Can you explain the rules of the Tic-Tac-Toe game?

**ChatGPT:**

Draw a grid of nine empty squares in three rows and three columns. X goes first. Players alternate, each placing their own mark in one empty square. Marks stay put. The first player to occupy an entire row, column, or main diagonal wins immediately. There are eight winning lines. A full board with no winner is a draw.

Here's why the word “immediately” matters. Suppose X takes the upper left, O takes the center, X takes the upper right, and O takes the lower left. Both players now want the upper middle for different reasons. X can win there, and O would like to block. It is X's turn, so the game ends on move five with four squares still empty.

One useful way to describe the rules is to list the nine cells and the eight winning sets. We can now change the geometry simply by changing those two lists.

## Prompt 3

**Zvi:** Can you analyze the one-dimensional Tic-Tac-Toe game?

**ChatGPT:**

Let's number the cells $1,\ldots,n$ on an open strip. A player wins by owning $k$ consecutive cells. The ends do not meet, and a longer run contains a winning run. Assume $n,k\geq1$.

There are $\max(0,n-k+1)$ winning intervals. Cell $i$ belongs to precisely the intervals whose first cell lies between $\max(1,i-k+1)$ and $\min(i,n-k+1)$, inclusive. This explains why the middle can be more valuable than an endpoint.

The complete classification under optimal play is short. X wins for $k=1$, and for $k=2$ when $n\geq3$. All other cases are draws. For $k>n$ there is nothing to complete. The interesting transition is from two to three. With two, X can offer two threats on the very first move. With three, O can arrange in advance to interrupt every possible winning interval. Let's prove both claims.

## Prompt 4

**Zvi:** Can you analyze the case where $k$ is equal to 2?

**ChatGPT:**

Take three consecutive cells anywhere on the board. X plays the middle one. The two outer cells are now **independent winning moves**. O can take at most one, and a single O cannot already constitute a pair. X takes a free neighbor and wins on move three.

![Three cells with X in the middle, then the two possible adjacent blocks and the corresponding winning replies.](figures/strip-fork.svg)

*Figure 1. The numbers are local cell labels. If O plays outside the three cells, either highlighted reply works.*

This proof uses only three cells, so it works inside every longer strip. On a strip of length two, each player gets one cell. On a strip of length one, a pair cannot fit. Both smaller games are draws.

## Prompt 5

**Zvi:** You are wrong. For any $n>2$ the first player has a winning strategy if $k$ is equal to 2.

**ChatGPT:**

Your bound is exact. There is a stronger statement here about **which openings win**. For $n>2$, every interior opening wins immediately on X's next turn. An endpoint gives O a defense.

Suppose X opens at 1. O takes 2. For $n=3$ the remaining move produces a draw. For $n\geq4$, X must take 3 to stop O from winning there. O then takes 4 to stop X. Each new mark forces the next mark of the opposite color until the strip fills. Neither player gets a pair.

So there are exactly $n-2$ winning openings and two drawing openings for $n>2$. This gives us a useful test for a program. A solver could return the correct value for the empty board while still evaluating the two endpoints incorrectly.

## Prompt 6

**Zvi:** What about $k$ equal to 3?

**ChatGPT:**

For $k=3$, O can force at least a draw on a strip of **any** length. Pair the cells as $(1,2),(3,4),(5,6),\ldots$, leaving the final cell alone if necessary. Whenever X plays in a pair, O takes its partner if free. If the partner already belongs to O, or X played the unpaired cell, O may take any free cell.

Why can the partner never already belong to X? The first time X touched that pair, O either already owned the other cell or took it immediately. Thus X never owns a whole pair. Every triple contains a pair. A triple starting at an odd number contains its first two cells as a pair, and one starting at an even number contains its last two.

To prove a draw we also need a defense for X. X makes any opening and then applies the same response rule to O's moves. A partner already held by X is harmless. Now O cannot complete a triple either.

The same proof covers every $k\geq3$, since a longer run contains a triple. This is a rare luxury in game analysis. One fixed partition replaces a search over all board sizes.

## Prompt 7

**Zvi:** I'd like to write a dynamic programming algorithm that analyzes the game. If we analyze the game from the end to the beginning, there are $2^n$ possible endgames, and so, the number of starting positions is too big. Do you have any idea how to bypass this problem? In fact, most of the endgames can't be reached from the beginning if played optimally.

**ChatGPT:**

I'd reverse the direction in which you **discover** positions, while keeping your backward calculation of their values. Start at the empty board. Ask for a child's value only when you need it, and remember the result. This is top-down dynamic programming with memoization.

Your $2^n$ counts all full binary colorings. Alternation alone cuts that to $\binom{n}{\lceil n/2\rceil}$, and an earlier win can invalidate a history. Conversely, many genuine terminal positions still have empty cells. Starting from the root and stopping at the first win handles both problems.

Let $V(A,B)$ be the outcome for the player to move, with marks $A$ against $B$. Use $1,0,-1$ for win, draw, loss. A previous win gives $-1$, and a full board without a win gives zero. Otherwise

$$
V(A,B)=\max_{i\notin A\cup B}\bigl(-V(B,A\cup\{i\})\bigr).
$$

The minus sign accounts for switching players. Once a child gives us $+1$ after negation, we can stop. No alternative can improve it. We can also store a strip and its reversal under the same key.

Your remark about optimal play points to a subtle difficulty. To discard a move because it is inferior, we usually need a proof that it is inferior. A forced block supplies such a proof if we cannot win immediately ourselves. A guess about what a good player would do supplies only a search order. The worst-case state bound is still $3^n$, but for the strip we can bypass even that with the pairing theorem.

## Prompt 8

**Zvi:** Let's consider tic-tac-toe in three dimensions, where the board is $3\times3\times3$ and we need a straight line of three identical symbols. Can you analyze this game?

**ChatGPT:**

X can force a win by the fourth X move. Let's use coordinates $-1,0,1$ on each axis. There are 27 axis lines, 18 diagonals in coordinate planes, and four space diagonals, giving 49 lines. The center lies on 13 of them.

X opens at the center. By permuting axes and changing signs we can write O's first mark as $(1,b,c)$ with $b,c$ either zero or one. X will play in the middle plane $x=0$. In the table, each pair gives just the remaining coordinates $(y,z)$ in that plane.

| O's first mark | X's second | Forced O block | X's third | Two winning cells for X |
|---|---|---|---|---|
| $(1,0,0)$ or $(1,1,0)$ | $(-1,-1)$ | $(1,1)$ | $(1,-1)$ | $(-1,1)$ and $(0,-1)$ |
| $(1,1,1)$ | $(-1,1)$ | $(1,-1)$ | $(1,1)$ | $(-1,-1)$ and $(0,1)$ |

In each row the first block prevents a diagonal through the center. X then threatens both the other diagonal and the midpoint between its two corners. Can O win first? Its two marks have first coordinates 1 and 0, so the second mark would have to be the midpoint. Doubling that mark and subtracting the first gives a coordinate of magnitude 2 in every case. The required cell is outside the cube. O can block only one threat.

That last check explains the change of plan against a corner. Using the first row against $(1,1,1)$ would let O complete the line through $(0,1,1)$ at $(-1,1,1)$.

## Prompt 9

**Zvi:** Great. This is true. Now consider the $4\times4\times4$ board, where we need a row of four identical symbols.

**ChatGPT:**

This game is called **Qubic**. With free placement and all straight lines allowed, the first player has a forced win. Oren Patashnik's 1980 paper *Qubic: 4 × 4 × 4 Tic-Tac-Toe* describes the computer-assisted solution. I'm using that result here. We can check the geometry independently.

For side length $m\geq2$, choose how many coordinates vary along a line. One varying coordinate gives $3m^2$ lines. Two give $3m$ choices of plane with two diagonals each. Three give eight starting corners, counted twice because opposite corners trace the same line. Thus

$$
L(m)=3m^2+6m+4,\qquad L(4)=48+24+4=76.
$$

Why doesn't our earlier proof transfer? There is no single central cell, and after two X moves even a shared line still has two holes. O has time to build a counterthreat. A useful first reduction is to classify cells by how many coordinates are on the boundary. Reflections and permutations give four opening types, with 8, 24, 24 and 8 cells respectively. A proof of a winning opening can choose one type, but must then account for every essentially distinct reply.

## Prompt 10

**Zvi:** Now consider the $5\times5\times5$ board, where we need a row of five.

**ChatGPT:**

There are 125 cells and $75+30+4=109$ winning lines. The center is back, with 13 lines through it. Yet after taking the center, X still needs four further marks on one line. The immediate forcing mechanism on the small cube has disappeared.

Can we at least prove a draw by pairing cells as on the strip? A fixed disjoint pairing has at most 62 pairs. Two distinct cells determine at most one straight line, so each pair can protect at most one of the 109 lines. **No such pairing can cover this board.** This rules out that particular defense. A defense that changes with the moves might still succeed.

We can also rule out a forced win for O by strategy stealing. If O had a winning strategy, X could take an arbitrary extra cell and then play the supposed second-player strategy against O, ignoring the extra X mark in the imagined game. Whenever the strategy requests the extra cell, X counts it as played and takes another free cell as the new extra. Owning an extra cell cannot spoil a line. This would give both players winning strategies, a contradiction.

So the alternatives are an X win and a draw. I have established neither for this board. I also haven't verified the latest research status, so I'll keep that separate from what our argument proves.

## Prompt 11

**Zvi:** Can you write a program that finds the answer for the $5\times5\times5$ board, where we need a row of five?

**ChatGPT:**

Yes. Here is an exact Python solver with a limit on the number of distinct positions it evaluates. A completed search gives the game value. If the limit interrupts the proof, it says “undetermined.” The same code can be tested on small cubes before attempting five.

~~~python
from functools import lru_cache
from itertools import product

def lines(m):
    if m < 2:
        raise ValueError("side must be at least two")
    result = set()
    for d in product((-1, 0, 1), repeat=3):
        if d == (0, 0, 0):
            continue
        starts = [range(m) if v == 0 else (0,) if v > 0 else (m-1,)
                  for v in d]
        for p in product(*starts):
            mask = 0
            for t in range(m):
                x, y, z = (a + t*v for a, v in zip(p, d))
                mask |= 1 << (x*m*m + y*m + z)
            result.add(mask)
    return sorted(result)

def solve(m, limit=100_000):
    wins = lines(m)
    full = (1 << (m**3)) - 1
    order = [1 << i for i in range(m**3)]
    order.sort(key=lambda b: sum(bool(b & w) for w in wins),
               reverse=True)
    visited = 0

    @lru_cache(None)
    def value(a, b):
        nonlocal visited
        if visited >= limit:
            raise InterruptedError
        visited += 1
        if any(b & w == w for w in wins):
            return -1
        used = a | b
        if used == full:
            return 0
        blocks = set()
        for w in wins:
            hole = w & ~used
            if hole and hole & (hole - 1) == 0:
                if not (w & b):
                    return 1
                if not (w & a):
                    blocks.add(hole)
        if len(blocks) > 1:
            return -1
        best = -1
        for bit in blocks or order:
            if not (used & bit):
                best = max(best, -value(b, a | bit))
                if best == 1:
                    break
        return best

    try:
        answer = {1: "X wins", 0: "draw", -1: "O wins"}[value(0, 0)]
    except InterruptedError:
        answer = "undetermined"
    return answer, visited

print(solve(5))
~~~

Each bit represents one cell. A line with exactly one empty cell has a nonzero hole mask with a single set bit. We check for our own immediate win before acting on opposing threats. Two threats with the same hole require only one block, which is why the code uses a set.

The cache key puts the player to move first. Every recursive call fills one cell and swaps the roles. That proves termination with enough resources, and induction on the empty cells proves the recurrence. This is a reference implementation. Its unbounded cache can exhaust memory if you raise the limit too far.

## Prompt 12

**Zvi:** How long will it take for the $5\times5\times5$ case, where we need a row of five?

**ChatGPT:**

Let's measure one thing we can reproduce. The program above counts cache misses. Time a bounded run on the intended machine with Python's monotonic performance counter.

~~~python
from time import perf_counter
start = perf_counter()
answer, count = solve(5, 100_000)
seconds = perf_counter() - start
print(answer, count, seconds, count / seconds)
~~~

Two timed runs here reached 100,000 positions in 1.97 and 2.30 seconds. Both returned “undetermined.” If a machine processes 50,000 new states per second, a million states take 20 seconds, a billion take about 5.6 hours, and a trillion take about 231 days at that sustained rate. Those are conditional estimates. The missing quantity is the number of states needed to prove the root value.

Even before X's earliest possible win on move nine, the number of distinct positions after eight moves is $\binom{125}{4}\binom{121}{4}$. Every one is legal, since neither side has five marks. Yet a proof can skip entire branches. Dividing that count by a benchmark rate would estimate the cost of enumerating a layer, not the time to solve the game. I'd report the measured rate, memory use and search limit alongside any unfinished result.

## Prompt 13

**Zvi:** This is not a winning strategy. We do not know if the first player has a winning strategy or not.

**ChatGPT:**

Correct. A search procedure tells us how to look for a strategy. To give you a winning strategy I would need to show you what X plays **after every possible defense**.

Imagine I hand you a file of positions starting with X at the center. At an X position it may specify one move. At an O position it must list every legal reply, or give a checkable reason why omitted replies are equivalent or lose. Every leaf must certify an X win. A verifier can replay each edge, check that no move follows a terminal position, and check that each claimed symmetry preserves the current marks. Shared positions need to be checked only once.

A single winning game fails this test at the very first O move if the other replies are missing. Likewise, a bounded run that ends without finding a win gives no drawing strategy. Our five-cube result remains partial. We ruled out a fixed pairing defense and a forced O win, and the key question you asked survives both arguments.

## Prompt 14

**Zvi:** What about the three-dimensional Tic-Tac-Toe, where in order to win, you need an area, i.e., a facet of the cube. Let's first consider the $2\times2\times2$ board, where we need a $2\times2$ square.

**ChatGPT:**

Take the eight vertices of a cube. A winning set consists of the four vertices with one coordinate fixed to 0 or 1. There are six such faces. Under that rule **the game is a draw with best play**.

Here is a defense either player can use. Watch the opponent's first two vertices. Any face they can eventually own must contain both, because they will get only four moves in the entire game.

| Relation between their first two vertices | Faces still possible |
|---|---:|
| Ends of an edge | 2 |
| Opposite corners of a face | 1 |
| Opposite corners of the cube | 0 |

After their second move, take a free vertex in one candidate face that you haven't already blocked. After their third move, block the remaining candidate if it is still alive. There is always a free vertex in an unblocked candidate at that point, because the opponent has at most three marks. Even the second player gets both defensive turns before the first player's fourth move.

For example, if X starts with $000$ and $001$, the only candidates are $x=0$ and $y=0$. O can block them with $010$ and $100$ if available, choosing another vertex on the relevant face if needed. The decisive change is that the first two marks now narrow the target enough for the defender to cover every possibility.

[Dialogue index](README.md)
