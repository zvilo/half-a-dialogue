# Tic-Tac-Toe

*Graph Algorithms — Tic-Tac-Toe*

> Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. The prompts are printed in the book; the replies were generated with Claude Opus 5.5 in December 2026.


## Prompt 1

**Zvi:** Can you explain what the list data structure is, and what the difference is between a list and an array?

**Claude:**

**An array** is a block of consecutive memory cells holding elements of the same size, accessed by index: the address of `a[i]` is `start + i * size`, so access is $`O(1)`$.

**A list** usually means a **linked list**: each element (node) stores a value and a pointer to the next node (and, in a doubly linked list, to the previous one). The nodes can be anywhere in memory.

| operation | array | linked list |
|---|---|---|
| access element $`i`$ | $`O(1)`$ | $`O(i)`$ (follow pointers) |
| insert/delete at the front | $`O(n)`$ (shift elements) | $`O(1)`$ |
| insert/delete in the middle, given the position | $`O(n)`$ | $`O(1)`$ |
| append at the end | $`O(1)`$ amortized (dynamic array) | $`O(1)`$ with a tail pointer |
| memory | compact, cache-friendly | extra pointer per element, scattered |
| size | fixed, or resized by copying | grows freely |

**Rule of thumb:** arrays for random access and iteration; linked lists when you insert and delete in the middle often and have pointers to the positions.

**A naming caveat.** In some languages "list" means something else: Python's `list` is a **dynamic array** (indexing is $`O(1)`$, inserting at the front is $`O(n)`$); in Lisp and Haskell, lists are linked lists; in Mathematica, `List` is an array-like expression. The abstract data type "list" (an ordered sequence) can be implemented either way.


## Prompt 2

**Zvi:** Can you explain the rules of the Tic-Tac-Toe game?

**Claude:**

**Tic-Tac-Toe** (noughts and crosses) is played on a $`3\times3`$ grid by two players, X and O, who take turns writing their symbol in an empty cell. X goes first.

- A player who gets **three of their symbols in a row**, horizontally, vertically or diagonally, wins. There are 8 such lines.
- If the grid fills up with no line, the game is a **draw**.

**Analysis.** With perfect play the game is a draw. The center is the strongest first move (it lies on 4 lines), corners lie on 3, edges on 2. There are 255,168 possible games (765 essentially different positions up to symmetry), small enough to analyze completely by hand or computer.

**Generalizations**
- **$`m,n,k`$-games:** an $`m\times n`$ board, $`k`$ in a row to win. Gomoku is $`15\times15`$ with $`k=5`$, a first-player win (Allis, 1994).
- **$`n^d`$ games:** a $`d`$-dimensional cube of side $`n`$, a line of $`n`$ to win.
- **Strategy stealing:** in all these games the second player can't have a winning strategy. If O had one, X could play an arbitrary first move and then follow O's strategy as if X were second; an extra symbol never hurts. So the possible outcomes under perfect play are "first player wins" or "draw."


## Prompt 3

**Zvi:** Can you analyze the one-dimensional Tic-Tac-Toe game?

**Claude:**

**The game.** A row of $`n`$ cells; X and O alternately mark empty cells; the first player to get $`k`$ **consecutive** own marks wins; a full row with no such run is a draw.

**General principles**
- **$`k=1`$:** X wins with the first move.
- **$`k>n`$:** nobody can win: draw.
- **Strategy stealing:** as in 2D, the second player can never force a win, so each case is "X wins" or "draw."
- **Pairing strategies:** if the cells can be partitioned into pairs so that every winning run of $`k`$ cells contains a full pair, then the second player draws by always answering in the partner cell: X can never own a whole pair, so X never completes a run. By symmetry, X can block O in the same way.
- **Double threats:** the usual way to win is to create two threats at once (two cells, each of which would complete a run), since the opponent can block only one.

So the analysis depends on $`k`$: small $`k`$ gives X a quick double threat, and larger $`k`$ lets O pair the cells. Let's look at specific values.


## Prompt 4

**Zvi:** Can you analyze the case where $`k`$ is equal to 2?

**Claude:**

**$`k=2`$: the first player wins for every $`n\ge3`$, in two moves.**

**Strategy.** X marks any cell that isn't at an end of the row, say cell 2. Now X threatens both neighbors, cells 1 and 3: marking either gives two consecutive X's. O can block only one, and X takes the other.

**The small cases.**
- $`n=1`$: nobody can win.
- $`n=2`$: X marks one cell, O marks the other: draw. (X has no interior cell to play.)
- $`n=3`$: X marks the middle cell and wins on the next move.

So the outcome is a draw for $`n\le2`$ and a first-player win for $`n\ge3`$. I also checked this by exhaustive search for $`n\le16`$.


## Prompt 5

**Zvi:** You are wrong. For any $`n>2`$ the first player has a winning strategy if $`k`$ is equal to 2.

**Claude:**

I agree: for every $`n>2`$ the first player wins with $`k=2`$, by marking an interior cell and creating a double threat. I believe that's also what my answer says; the only non-winning cases I mentioned are $`n=1`$ and $`n=2`$, where the row is too short for a double threat. If something in my wording suggested otherwise, your statement is the correct summary:

> For $`k=2`$, the first player wins if and only if $`n\ge3`$, in exactly two moves.


## Prompt 6

**Zvi:** What about $`k`$ equal to 3?

**Claude:**

**$`k=3`$: a draw for every $`n`$.** The second player can always prevent a run of three, by a pairing strategy.

**Pairing.** Pair the cells as $`(1,2),(3,4),(5,6),\dots`$ (if $`n`$ is odd, the last cell is left unpaired). Any three consecutive cells contain a complete pair: cells $`i,i+1,i+2`$ contain $`(i,i+1)`$ if $`i`$ is odd and $`(i+1,i+2)`$ if $`i`$ is even.

**O's strategy.** Whenever X marks a cell, O marks its partner (if X takes the unpaired cell, O plays anywhere). Then X never owns a complete pair, so X never has three in a row. X can use the same pairing to stop O. So neither player can force a win: **draw**.

**The same argument works for every $`k\ge3`$**, since any $`k\ge3`$ consecutive cells contain three consecutive cells, hence a complete pair.

**Check.** Exhaustive search for $`n=1,\dots,16`$ gives a draw for $`k=3`$ and for $`k=4`$ (tested up to $`n=14`$), as the pairing argument predicts. So the one-dimensional game is completely solved:

| $`k`$ | outcome |
|---|---|
| 1 | first player wins ($`n\ge1`$) |
| 2 | first player wins iff $`n\ge3`$ |
| $`\ge3`$ | draw for all $`n`$ |


## Prompt 7

**Zvi:** I'd like to write a dynamic programming algorithm that analyzes the game. If we analyze the game from the end to the beginning, there are $`2^n`$ possible endgames, and so, the number of starting positions is too big. Do you have any idea how to bypass this problem? In fact, most of the endgames can't be reached from the beginning if played optimally.

**Claude:**

Yes. A few ideas, from most general to most specific.

**0. A correction to the count.** Each cell is empty, X or O, so there are up to $`3^n`$ positions, not $`2^n`$. The point stands: working backward from all endgames is wasteful, because most positions can't arise in sensible play.

**1. Forward search with memoization.** Start from the empty board and explore only reachable positions, storing each solved position in a hash table (a transposition table). This is DP restricted to the reachable states, and it's exactly how the search in my previous answers works.

**2. Alpha–beta pruning and proof trees.** To prove "X wins," you need only **one** good X move at each X node and **all** O replies at O nodes. A proof tree has roughly $`b^{d/2}`$ nodes instead of $`b^d`$. Proof-number search (Allis) directs the search toward the parts of the tree that are cheapest to prove or disprove.

**3. Forced moves.** If the opponent threatens to win, the only legal-in-practice moves are blocks. If the opponent has two threats, the position is lost. Pruning these cases removes most of the tree.

**4. Symmetry.** Reflection of the row halves the states (in higher dimensions, the symmetry group of the board divides much more).

**5. Decomposition.** A cell that can no longer be part of any winning run for either player is "dead," and the board splits into independent segments separated by dead regions. Each segment can be analyzed once and cached by its contents, which turns many positions into a few small ones.

**6. Strategy arguments instead of search.** For $`k\ge3`$, the pairing strategy proves the draw for all $`n`$ with no search at all. That's the ultimate bypass: a certificate (pairing, potential function, or explicit strategy) replaces the enumeration. Erdős–Selfridge's potential-function method is the general version.


## Prompt 8

**Zvi:** Let's consider tic-tac-toe in three dimensions, where the board is $`3\times3\times3`$ and we need a straight line of three identical symbols. Can you analyze this game?

**Claude:**

**$`3\times3\times3`$: the first player wins, easily.**

**The board.** 27 cells and $`\frac12\big((3+2)^3-3^3\big)=49`$ lines: 27 parallel to the axes, 18 diagonals of the planar slices, and 4 space diagonals.

**The center.** The center cell lies on 13 lines, far more than any other cell (corners lie on 7, edge-centers on 4, face-centers on 5). X takes it.

**Why X wins.** After X takes the center, every O move "uses up" only the lines through that cell, while each X move combined with the center creates a threat along the line through both. X can create double threats within a few moves. A computer search confirms a first-player win (my alpha–beta search solves it instantly, in 148 nodes).

**No draws exist.** Even with random play, the game can't end in a draw: every way of filling the board with 14 X's and 13 O's contains a monochromatic line. Three is too short a line for a three-dimensional board of side 3.

![Left: stacked bars of game counts by length, coloured by outcome. Right: bars of 49, 76, 109 and 148 winning lines.](fig/graphs-tic-tac-toe-p08-1.svg)

*Figure 1. Left: every possible game of ordinary tic-tac-toe, enumerated by depth-first search and grouped by length and outcome (a game ends at the first three-in-a-row). Right: the number of winning lines on three-dimensional n × n × n boards, 49 for 3³ and 76 for 4³ (Qubic, a first-player win).*


## Prompt 9

**Zvi:** Great. This is true. Now consider the $`4\times4\times4`$ board, where we need a row of four identical symbols.

**Claude:**

**$`4\times4\times4`$ (Qubic): the first player wins, but it's hard.**

**The board.** 64 cells and $`\frac12(6^3-4^3)=76`$ lines. Draws are possible, and the center has no single dominant cell: the 8 inner cells and the 8 corners each lie on 7 lines, the others on 4.

**Solution history**
- **Oren Patashnik (1980)** proved that the first player wins, with a computer-aided proof that combined machine search with human strategic insight: he selected the strategic moves, and the computer verified the long sequences of forcing moves that follow them.
- **Victor Allis (1994)** re-proved it fully automatically using **proof-number search** and threat-space search.

**Why it's hard.** There's no quick double threat from the start, and the winning strategy relies on long sequences of forcing threats. My simple Python alpha–beta search doesn't solve it within 2 million nodes; the successful proofs depend on threat-based search that only considers forcing moves.

**Why O can't use pairing.** A pairing strategy needs two private cells per line: $`2\times76=152>64`$ cells. So O has no simple blocking certificate, consistent with X winning.


## Prompt 10

**Zvi:** Now consider the $`5\times5\times5`$ board, where we need a row of five.

**Claude:**

**$`5\times5\times5`$ with five in a row: this is an open problem.** As far as I know, nobody has determined whether the first player can force a win or the game is a draw. (By strategy stealing, the second player can't win.)

**The board.** 125 cells and $`\frac12(7^3-5^3)=109`$ lines.

**Why the standard tools don't settle it**
- **Pairing strategy for O:** needs $`2\times109=218`$ cells, but there are only 125. Not possible.
- **Erdős–Selfridge criterion:** O can force a draw if $`\sum_{\text{lines}}2^{-|\text{line}|}< \frac12`$. Here $`109\cdot2^{-5}\approx3.4`$, far above $`\frac12`$. Not applicable.
- **Hales–Jewett theorem:** for each $`n`$, in high enough dimension the first player wins (draws become impossible). But that threshold is far above 3 for $`n=5`$.
- **Search:** the state space is up to $`3^{125}\approx10^{60}`$ positions, and the forcing-threat methods that solved $`4^3`$ haven't been reported to solve $`5^3`$.

**Heuristically,** longer lines favor the defender: in two dimensions, $`3^2`$ and $`4^2`$ are draws, and in three dimensions $`3^3`$ and $`4^3`$ are wins, so $`5^3`$ is plausibly the borderline where the defender's resources start to suffice. But that's a guess, not a theorem.


## Prompt 11

**Zvi:** Can you write a program that finds the answer for the $`5\times5\times5`$ board, where we need a row of five?

**Claude:**

Yes. Here's an exact solver for any $`n^d`$ game (line of $`n`$): negamax with alpha–beta pruning, a transposition table, forced-move detection and move ordering. It works on small boards; for $`5^3`$ it's correct in principle but won't finish (see the next answer).

```python
"""Exact solver for n^d tic-tac-toe (a line of n cells wins).
Values: +1 = player to move wins, 0 = draw, -1 = player to move loses."""
import itertools, time

def lines_nd(n, d):
    cells = list(itertools.product(range(n), repeat=d))
    index = {c: i for i, c in enumerate(cells)}
    dirs = [v for v in itertools.product((-1, 0, 1), repeat=d) if any(v)]
    L = set()
    for c in cells:
        for v in dirs:
            pts = [tuple(c[k] + t * v[k] for k in range(d)) for t in range(n)]
            if all(0 <= x < n for p in pts for x in p):
                L.add(frozenset(index[p] for p in pts))
    return [sum(1 << i for i in l) for l in L], len(cells)

EXACT, LOWER, UPPER = 0, 1, 2

def solve(n, d, node_limit=None):
    masks, N = lines_nd(n, d)
    full = (1 << N) - 1
    cell_lines = [[m for m in masks if m >> i & 1] for i in range(N)]
    tt, nodes = {}, 0

    def completes(b, i):
        nb = b | (1 << i)
        return any(nb & m == m for m in cell_lines[i])

    def negamax(me, op, alpha, beta):
        nonlocal nodes
        nodes += 1
        if node_limit and nodes > node_limit:
            raise TimeoutError
        a0 = alpha
        hit = tt.get((me, op))
        if hit:
            val, flag = hit
            if flag == EXACT: return val
            if flag == LOWER: alpha = max(alpha, val)
            else: beta = min(beta, val)
            if alpha >= beta: return val
        empty = full & ~(me | op)
        if not empty: return 0
        moves = [i for i in range(N) if empty >> i & 1]
        if any(completes(me, i) for i in moves): return 1      # win now
        threats = [i for i in moves if completes(op, i)]
        if len(threats) >= 2: return -1                        # cannot block both
        if threats: moves = threats                            # forced block
        moves.sort(key=lambda i: -sum(1 for m in cell_lines[i] if not m & op))
        best = -2
        for i in moves:
            v = -negamax(op, me | (1 << i), -beta, -alpha)
            best = max(best, v); alpha = max(alpha, v)
            if alpha >= beta: break
        flag = EXACT if a0 < best < beta else (LOWER if best >= beta else UPPER)
        tt[(me, op)] = (best, flag)
        return best

    t0 = time.time()
    value = negamax(0, 0, -1, 1)
    return value, nodes, len(masks), time.time() - t0

for n, d in [(3, 2), (4, 2), (3, 3)]:
    print(n, d, solve(n, d))
# solve(5, 3) is the question; expect it not to finish.
```

**Tested results:** $`3^2`$: draw (440 nodes); $`4^2`$: draw (about 373,000 nodes, 2 seconds); $`3^3`$: first-player win (148 nodes). For $`4^3`$ and $`5^3`$ it didn't finish within 2 million nodes.

**To have any chance on $`5^3`$,** you'd add: symmetry reduction (the cube's 48 symmetries), threat-space search (only consider moves that create threats, as Allis did), proof-number search instead of alpha–beta, and a compiled language with bitboards. Even then, success isn't guaranteed.


## Prompt 12

**Zvi:** How long will it take for the $`5\times5\times5`$ case, where we need a row of five?

**Claude:**

Realistically: far too long for this program, and nobody knows whether *any* method will finish.

**Measurements.** My Python solver processes about 200,000 nodes per second. $`4^2`$ needed about 373,000 nodes; $`4^3`$ and $`5^3`$ didn't finish within 2 million.

**Rough size estimates for $`5^3`$**
- Positions: at most $`3^{125}\approx10^{60}`$ (far fewer are legal and reachable, but still astronomically many).
- Game tree: up to $`125!\approx10^{209}`$ move sequences. Perfect alpha–beta ordering reduces this to roughly the square root, about $`10^{104}`$ nodes, still hopeless.
- At $`10^9`$ nodes per second (a fast compiled engine), $`10^{30}`$ nodes would take about $`3\times10^{13}`$ years.

**What could change this:** if X has a win, a proof might be short: forcing-threat search found the $`4^3`$ win, because threats drastically limit O's options. If the game is a draw, proving it by search requires refuting every X plan, which is typically much harder; a draw would more likely be proved by a clever strategy argument (a generalized pairing or potential function) than by brute force. So "how long" really depends on the unknown answer.


## Prompt 13

**Zvi:** This is not a winning strategy. We do not know if the first player has a winning strategy or not.

**Claude:**

You're right, and I should be clear about it: nothing I've written is a winning strategy for $`5^3`$, and **it's not known** whether the first player has one.

What is known:
- **The second player can't win** (strategy stealing), so the outcome is either a first-player win or a draw.
- **Neither has been proved.** The standard drawing certificates (pairing, Erdős–Selfridge) fail, and no search has settled it.

The program I gave is a search procedure that would determine the answer if it finished; it isn't itself a strategy, and its move ordering (prefer cells on many open lines) is only a heuristic. Good heuristic play shouldn't be mistaken for a proof that the first player wins.


## Prompt 14

**Zvi:** What about the three-dimensional Tic-Tac-Toe, where in order to win, you need an area, i.e., a facet of the cube. Let's first consider the $`2\times2\times2`$ board, where we need a $`2\times2`$ square.

**Claude:**

**The $`2\times2\times2`$ board with $`2\times2`$ squares: a draw.**

**The winning sets.** The 6 faces of the cube, each a $`2\times2`$ square of 4 cells.

**Why X can't win: a pairing strategy for O.** Write cells as $`(x,y,z)\in\{0,1\}^3`$ and pair them along four edges of the cube:
```math
\{000,001\},\quad\{010,011\},\quad\{100,110\},\quad\{101,111\}.
```
Each face contains one of these pairs completely: $`x=0`$ contains the first two, $`y=0`$ the first, $`y=1`$ the second, $`x=1`$ the last two, $`z=0`$ the third, $`z=1`$ the fourth. Whenever X marks a cell, O marks its partner. Then every face contains an O, so X never completes a face. X can block O the same way. So the game is a **draw**. (There are 44 different pairings with this property.)

**Counting confirms it's tight.** Each player has at most 4 cells, and a face needs exactly 4, so X would need all four of X's cells to form a face, with the fourth on move 7. O has three moves before that to block.

**Variant.** If the 6 "diagonal" planes are also winning sets (like $`\{000,110,001,111\}`$, which are $`1\times\sqrt2`$ rectangles rather than squares), exhaustive search shows the game is still a draw.

**Next sizes.** For $`3\times3\times3`$ with $`3\times3`$ planar squares as winning sets, the board has 27 cells and each player gets 13 or 14; a winning set needs 9 cells of one color in a plane. That game is likely a draw as well, but I haven't checked it; it's a good candidate for the search program, which can handle 27 cells.
