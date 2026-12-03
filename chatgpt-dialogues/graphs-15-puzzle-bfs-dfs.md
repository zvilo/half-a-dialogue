# The 15-Puzzle, BFS, and DFS

*Graph Algorithms — The 15-Puzzle, BFS, and DFS*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** Who invented the “15 Puzzle”?

**ChatGPT:**

Noyes Palmer Chapman, a postmaster in Canastota, New York, is generally credited with the invention. Sam Loyd is the name many people remember. The distinction matters here because the sliding puzzle and the challenge of exchanging just 14 and 15 are two different ideas.

There is a useful way to check the chronology. William Woolsey Johnson and William E. Story published *Notes on the “15” Puzzle* in the *American Journal of Mathematics* in 1879. By then mathematicians were already asking which arrangements were possible. That paper gives us a date by which the puzzle existed. Establishing who made it first takes different evidence. The historical account cited in your manuscript is Jerry Slocum and Dic Sonneveld's *The 15 Puzzle: How It Drove the World Crazy* (2006).

I'd give Chapman the invention credit and introduce Loyd when we get to the impossible challenge. That leaves room to ask an interesting question about what someone invents when the apparatus stays the same and only the task changes.

## Prompt 2

**Zvi:** Can you describe the rules of the puzzle?

**ChatGPT:**

Place fifteen numbered tiles in a four-by-four tray. One square stays empty. A move slides a single tile horizontally or vertically into the empty square. You cannot lift a tile, move diagonally, or wrap around an edge. The usual goal, read across each row from the top, is 1 through 15 followed by the empty square.

Try leaving the first three rows in order and putting $13,\square,14,15$ in the last row. Slide 14 left, then 15 left. The blank travels right twice. Two moves are optimal because the blank must travel two columns and each move changes its column by at most one.

Now put $13,15,14,\square$ there instead. The blank is already home and just two tiles are wrong. It looks easier. In fact, no sequence of legal slides solves it. Counting misplaced tiles has missed something fundamental about the rules.

## Prompt 3

**Zvi:** Can you explain why it was impossible to write a patent for this game?

**ChatGPT:**

The impossibility we can prove concerns the promised solution. I couldn't verify a patent-office decision attributing a rejection to that impossibility. I would keep the anecdote separate from the proof.

Imagine coloring the tray like a chessboard and treating the blank as a sixteenth tile. Every slide does two things at once. It exchanges two objects, reversing the sign of the permutation, and it moves the blank to the opposite color. If the blank returns to its original square, it has made an even number of moves. The resulting permutation must therefore be even.

Exchanging just 14 and 15 while leaving the blank in its corner is one transposition. It is odd. A description promising to perform that exchange using only ordinary slides could never supply a correct working sequence.

There is still a perfectly good physical tray, and the very same tray solved our previous two-move example. A claim about what a mechanism does and a claim about what a player can achieve with it need separate scrutiny.

## Prompt 4

**Zvi:** Don't you find it a little funny that Sam Loyd could not write a patent for his 14-15 Puzzle? Can you suggest a way to write a patent on it anyway?

**ChatGPT:**

There is a nice joke here. The inventor could offer a prize for solving the puzzle and then win it himself by explaining why nobody could collect it.

I'd turn the obstruction into a feature of the apparatus. Imagine a tray with a removable insert beneath the last two numbered positions. In ordinary play the insert is locked. When the blank is in its home corner, a latch lets the player rotate the insert through half a turn, exchanging the two tiles as a pair. The tiles could carry freely rotating labels so the numbers stay upright.

A draft description might read, “A sliding-tile tray includes a two-tile carrier and a movable stop coupled to the home recess. The stop permits a half-turn of the carrier only when the home recess is vacant. A detent returns the carrier to alignment with the sliding tracks.”

Now the demonstration takes one turn of the carrier. It changes permutation parity while leaving the blank fixed. Lock the carrier again and ask the player to explain why ordinary slides cannot undo what just happened. This is a design exercise. I haven't established novelty, patentability, or that Loyd actually filed the application in the story.

## Prompt 5

**Zvi:** I'd like to invent a puzzle in the spirit of the 15-Puzzle. There are several degrees of freedom. The first is the board itself: we can change the grid into a subgraph of the grid by deleting some vertices, or we can imagine that the board is a general graph. Second, we can change the rules by allowing repeated numbers, which makes the game easier. I would like you to solve the game using the Breadth-first search (BFS) strategy. A complete example should be rather small since the graph of all possibilities tends to be exponentially big.

**ChatGPT:**

Let's make a puzzle you can solve completely on paper. Use a square with vertices numbered clockwise from the upper left. Only the four sides are edges. Give two tiles the same label 1, give the third label 2, and write 0 for the blank. A string such as **1120** records the vertices in clockwise order, so its last digit is the lower left.

Our goal is **2011**. There are four choices for the blank and three remaining choices for the 2. The two 1s fill the rest. We have only twelve possible states.

Breadth-first search puts the start in a queue. Each time we remove a state, we slide each possible neighbor into its blank and enqueue every previously unseen result. Here is the entire search, grouped by the first distance at which a state appears.

| Slides | New states |
|---:|---|
| 0 | 1120 |
| 1 | 0121, 1102 |
| 2 | 1021, 1012 |
| 3 | 1201, 0112 |
| 4 | 1210, 2110 |
| 5 | 0211, 2101 |
| 6 | 2011 |

One shortest solution follows the first column of states down the table. The blank goes clockwise six times by one edge. The other route is equally short. We know six is necessary because every path of length at most five ends in one of the earlier layers.

Here is the same search for any finite board given by adjacency lists. A tuple records labels in vertex order. The parent dictionary doubles as the visited set.

~~~python
from collections import deque

def solve(adj, start, goal):
    start, goal = tuple(start), tuple(goal)
    parent = {start: None}
    queue = deque([start])
    while queue:
        s = queue.popleft()
        if s == goal:
            path = []
            while s is not None:
                path.append(s)
                s = parent[s]
            return path[::-1]
        for i, label in enumerate(s):
            if label != 0:
                continue
            for j in adj[i]:
                if s[j] == 0:
                    continue
                a = list(s)
                a[i], a[j] = a[j], a[i]
                t = tuple(a)
                if t not in parent:
                    parent[t] = s
                    queue.append(t)
    return None

square = [(1, 3), (0, 2), (1, 3), (0, 2)]
path = solve(square, (1, 1, 2, 0), (2, 0, 1, 1))
print(len(path) - 1)
~~~

There are two graphs here. The board has four vertices. The graph we searched has twelve vertices, each with two neighbors. Since we reached all twelve, it is a single cycle. Depth-first search could follow one direction around that cycle and reach a nearby target the long way. For example, it could take eleven moves to reach **1102** when one would do.

## Prompt 6

**Zvi:** In the original puzzle, there is only one empty space. I would like to have several empty spaces. For example, if we have two empty spaces, then the original 14-15 Puzzle becomes 13-14 puzzle, which is solvable. I'd like you to give an example where there are two empty spaces, but a game is still unsolvable.

**ChatGPT:**

Use a corridor with four cells. Start with $A,B,0,0$ and ask for $B,A,0,0$. Remove the zeros mentally after every move. You will always read $A,B$. A slide exchanges a tile with a vacancy, so no tile can pass another. The puzzle stays impossible even if you lengthen the corridor and add a hundred more vacancies.

Your proposed exchange on the ordinary grid works because the tiles have room to pass. Here is a local demonstration. The drawing uses the two bottom rows of a two-column region, with A and B above the vacancies.

![Five square boards showing B sliding down, A right, B left and B up to exchange the top two tiles.](figures/puzzle-pass.svg)

*Four slides exchange the two tiles and restore both vacancies. Read the boards from left to right.*

For your exact last row $14,13,0,0$, we can even leave the first two rows untouched. To bring the vacancies into useful positions we can let the program search the bottom two rows, requiring every displaced tile to return home.

~~~python
board = [[j for j in range(8)
          if abs(i//4 - j//4) + abs(i%4 - j%4) == 1]
         for i in range(8)]
p = solve(board, (9,10,11,12,14,13,0,0),
                 (9,10,11,12,13,14,0,0))
print(len(p)-1, [next(a for a,b in zip(s,t) if a and not b)
                 for s,t in zip(p,p[1:])])
~~~

The search found a shortest solution on this two-row board in 12 slides. Move tiles 11, 10, 13, 14, 11, 14, 13, 10, 13, 14, 11, 11 in order. If a tile borders both holes, use the successive boards in the returned path to identify its destination.

The difference between the corridor and the square is already visible with four cells. The number of vacancies alone cannot decide reachability.

## Prompt 7

**Zvi:** Can you write a simple criterion that determines if you can solve the puzzle with a single space on general graphs? If so, what about two empty spaces on a general graph, and so on?

**ChatGPT:**

Yes. Here is a single exact criterion for every number of blanks. It separates the motion of the **holes** from the permutation of the **tiles**. The distinction pays off when there are only one or two holes.

First work component by component. Each connected component must have the same inventory at the start and finish. A component with no holes is frozen. In a component with $n$ vertices and $h$ holes, build a graph whose vertices are the $h$-element sets of vacant positions. An edge moves one vacancy across a board edge into an occupied position. There are at most $\binom{n}{h}$ vertices. For one hole this is just the original board.

1. Root a spanning tree of the reachable vacancy sets at the starting set. If the target vacancy set is missing, stop. Otherwise slide along the tree path **backward from the goal**, carrying the goal tiles with you. This gives an adjusted goal with the same holes as the start.
2. For each edge outside the tree, walk from the root along the tree to one endpoint, cross that edge, and return along the tree from the other endpoint. Track the permutation of the occupied positions produced by those slides. The holes return to their starting set.
3. Let $H$ be the group generated by these permutations. With distinct tiles the puzzle is solvable exactly when the permutation taking the start to the adjusted goal belongs to $H$. With repeated labels, ask whether **some** matching of equal labels gives a permutation in $H$.

Why is the list of loops enough? Insert a trip back to the root and its exact reverse between successive steps of any closed walk. These trips cancel. What remains is a product of the loops above, their reverses, and tree excursions that undo themselves. Conversely, every product of generators can be played on the board. Finally reverse the goal adjustment to put the holes where they belong.

On a tree with one hole there are no extra edges. The group is trivial. On our square with one hole a circuit cycles the other three tiles, giving three possible arrangements at a fixed blank position. With two holes even a square has six possible vacancy sets, and the four slides in the figure generate a transposition.

For small examples you can enumerate the group by starting with the identity and repeatedly composing with each generator until nothing new appears. For large instances this can be expensive. The criterion is exact, but its cost depends on both the vacancy graph and the group calculation. That is why I'd use ordinary BFS for a shortest demonstration and the loop criterion to explain **why** a proposed rearrangement is possible.

[Dialogue index](README.md)
