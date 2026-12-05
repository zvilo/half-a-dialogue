# Why Don't Snakes Have Legs?

*Energy, Climate, and Life — Why Don't Snakes Have Legs?*

Companion dialogue for *Half a Dialogue: The Art of Learning with AI* by Zvi Lotker. Questions from the manuscript, with replies by ChatGPT.

## Prompt 1

**Zvi:** How can we model the kingdom as a grid graph? How do we represent the obstacles?

**ChatGPT:**

Draw a dot at the centre of every free square. Join two dots when their squares share a side. I'll use coordinates $(x,y)$ starting at $(1,1)$ in the lower left, with the exit at the upper right. If $B$ contains the blocked cells, our vertices are

$$
V=\{1,\ldots,n\}^2\setminus B.
$$

Two vertices are neighbours exactly when $|x-x'|+|y-y'|=1$. A blocked square has no vertex. A wall *between* two otherwise usable squares would instead remove just their common edge.

Your story gives the robot $k$ units. That detail raises a question about what a dot represents. If any one unit may set off independently and reach the exit, a dot is enough to describe its position. If the units must remain attached, two robots with their heads on the same dot can have different legal moves because their tails occupy different squares.

I'll solve the independent-start version specified in your next question. Then we can see exactly where that solution stops applying to a snake.

## Prompt 2

**Zvi:** The robot can start from any of $k$ cells. How do we find the shortest path from the robot to the exit at $(n,n)$?

**ChatGPT:**

Put **all the starting cells in the queue before moving any of them**. Mark each with distance zero. When we remove a cell from the front of the queue, assign each unseen neighbour a distance one greater, record the current cell as its parent and append the neighbour to the back.

Think of a wave spreading from every starting point at once. The first layer contains precisely the free cells one step from the starting set. If the first $j$ layers are correct, every cell at distance $j+1$ has a predecessor in layer $j$. It will be discovered from that layer, and it could not have been discovered earlier without having a shorter path. This proves that the exit's label is the minimum distance over all starts.

Follow parent pointers from the exit until you encounter a start, then reverse the list. You now know both the winning start and the route. An exit already in the starting set costs zero moves. An empty queue with the exit unseen certifies that no permitted start can reach it.

If the exit stays fixed while the candidate starts change, reverse the calculation. Run one search from the exit and keep its distance table. Each new list of $k$ starts then takes at most $k$ lookups.

## Prompt 3

**Zvi:** Why does adding a single new vertex connected to all $k$ starting cells solve the problem?

**ChatGPT:**

Call the new vertex $s$ and the exit $e$. Connect $s$ to each start by an edge of length one. The new vertex is a bookkeeping device, so the robot's clock begins after that first edge.

Suppose the best original route has length $D$. Prefixing it with the appropriate edge from $s$ gives a route of length $D+1$. Conversely, a shortest route from $s$ must leave by one of those edges and never return to $s$, since a return would introduce a removable cycle. Delete its first edge and what remains is a legal original route of length at least $D$. Together these inequalities give

$$
d(s,e)=1+\min_{a\in S}d(a,e).
$$

Why does the direct queue method give the answer without subtracting one? It starts with the queue we would have immediately after processing $s$, and labels that entire layer zero. Both algorithms make the same choices up to ties. The direct one saves us an artificial vertex and an easy off-by-one error.

## Prompt 4

**Zvi:** What is the time complexity of breadth-first search on an $n\times n$ grid?

**ChatGPT:**

An empty $n$ by $n$ board has $n^2$ vertices. Each of its $n$ rows contributes $n-1$ horizontal edges and each column contributes the same number vertically. Thus there are $2n(n-1)$ undirected edges. Removing obstacles can only reduce these counts.

Breadth-first search takes $O(|V|+|E|)$ time because a cell enters the queue once and each edge is inspected at most once from each end. The worst case is **$\Theta(n^2)$ time and $O(n^2)$ auxiliary space** for the queue and parent records. Starting at the opposite corner of an empty board forces the search to reach the last distance layer. The route has only $2n-2$ moves, yet the search explores essentially the entire board.

We can generate four neighbours as needed, saving the cost of storing an explicit graph. The same bound need not hold for an articulated robot. Even for a two-cell rigid domino, knowing its position requires knowing its orientation. With many joints, the number of possible body configurations can grow very rapidly.

## Prompt 5

**Zvi:** What changes if moving in different directions has different costs?

**ChatGPT:**

Suppose an eastward step costs three seconds and a westward step costs one. The physical passage is open in both directions, but it now corresponds to two directed edges with different weights. For nonnegative travel times, Dijkstra's algorithm works with every start initially at cost zero. The exit's distance becomes final when it is removed as the minimum unsettled entry. Its first discovery can be premature.

There is a useful special case. For fixed endpoints, if a route goes only east and north, its numbers of east and north steps are fixed. Changing the prices of those directions cannot distinguish two such routes. Obstacles that require backtracking, or a choice of starting cell, make the prices consequential.

For instance, on an open board with exit $(7,7)$, start A at $(5,7)$ needs two east steps. Start B at $(7,4)$ needs three north steps. At three seconds east and one second north, A takes six seconds and B takes three. Breadth-first search would choose A.

If turning itself costs time, record the incoming direction as part of the state. Two arrivals at the same square may now have different costs for their next move.

## Prompt 6

**Zvi:** Why is the shortest path shaped like a broken line?

**ChatGPT:**

Because we chose a ruler that allows only horizontal and vertical steps. Join the centres of successive squares and merge consecutive steps in the same direction. What remains is a polygonal line with a corner at each turn. A route along one row is the limiting case with no corners.

There's a catch. The shortest path can be much more crooked than necessary. From $(1,1)$ to $(4,4)$ on an empty grid, every ordering of three east and three north moves is optimal. There are $\binom{6}{3}=20$ such paths. One turns just once. Alternating directions turns five times. Both cost six steps.

If you want the fewest bends among shortest routes, first keep only edges that advance one distance layer along a shortest route to the exit. On this acyclic graph, store the minimum turn count for each arrival direction, adding one whenever the direction changes. The destination then supplies a precise answer to a second optimization problem.

A snake has yet another constraint. Even the one-turn solution demands an instantaneous right angle at a point. A body with finite thickness and limited curvature needs room to round that corner.

## Prompt 7

**Zvi:** How do real snakes move? Why did snakes lose their legs during evolution?

**ChatGPT:**

A snake can push against its surroundings along much of its body. Watch a bend pass down a snake moving among stones. As the body presses sideways and backward against a stone, the reaction force can have a forward component. On flatter surfaces, differences in how readily the belly slides in different directions can help convert a travelling wave into forward motion.

| Mode | What to watch for |
|---|---|
| Lateral undulation | Bends travel along the body as it pushes against its surroundings. |
| Concertina movement | One region braces while another extends, particularly in confined spaces. |
| Sidewinding | Some sections lift while others remain almost stationary against the ground, leaving separate tracks. |
| Rectilinear movement | Muscles move the belly skin relative to the skeleton, allowing progress with little sideways bending. |

The last example is particularly revealing for our puzzle. A straight track can be made by a legless animal. A zigzag track can be made by a wheeled robot. The track alone cannot tell us how propulsion works.

As for evolution, snakes descend from limbed ancestors. The fossil *Najash* retained hindlimbs, and living boas and pythons retain pelvic remnants and small external spurs. These are clues to a gradual history of reduction. Developmental studies, including the work of Kvon and colleagues cited in the manuscript, implicate changes in a regulatory region that helps sustain signalling during limb formation.

Why would reduction persist? A long, slender body with fewer projections can move through narrow passages and loose material. Burrowing is one plausible part of the history. The exact mix of ancestral environments and selective pressures remains uncertain. Evidence for how limb development changed cannot by itself tell us which habitat favoured each change. Our shortest-path proof settles neither question.

## Prompt 8

**Zvi:** Write a Python program that finds the shortest path with breadth-first search and draws it on the grid.

**ChatGPT:**

Let's give the geometrically closest start a disadvantage. On this seven-by-seven board the wall at $x=5$ ends just above the bottom row. A robot that starts high on the left must first travel away from the exit.

~~~python
from collections import deque
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

def shortest(n, starts, blocked):
    goal = (n, n)
    def free(p):
        x, y = p
        return 1 <= x <= n and 1 <= y <= n and p not in blocked

    parent = {p: None for p in starts if free(p)}
    queue = deque(parent)
    while queue:
        p = queue.popleft()
        if p == goal:
            path = []
            while p is not None:
                path.append(p)
                p = parent[p]
            return path[::-1]
        x, y = p
        for q in ((x+1, y), (x, y+1), (x-1, y), (x, y-1)):
            if free(q) and q not in parent:
                parent[q] = p
                queue.append(q)
    return []

n = 7
starts = [(4, 6), (2, 2), (1, 4)]
blocked = {(5, y) for y in range(2, n+1)}
path = shortest(n, starts, blocked)
fig, ax = plt.subplots(figsize=(6, 6), layout="constrained")
for x in range(1, n+1):
    for y in range(1, n+1):
        color = "#374151" if (x, y) in blocked else "white"
        ax.add_patch(Rectangle((x-.5, y-.5), 1, 1,
                               fc=color, ec="#bac6cf"))
if path:
    ax.plot(*zip(*path), color="#006e72", lw=4)
    print("Start", path[0], "Moves", len(path)-1)
else:
    print("No path")
ax.scatter(*zip(*starts), s=150, c="#943b12", zorder=3)
ax.scatter(n, n, marker="*", s=550, color="gold",
           edgecolors="#473900", zorder=4)
ax.set(xlim=(.5, n+.5), ylim=(.5, n+.5), aspect="equal",
       xticks=range(1, n+1), yticks=range(1, n+1),
       xlabel="Column x", ylabel="Row y")
fig.savefig("kingdom-route.svg")
plt.show()
~~~

![Three candidate starts are marked in brown. The teal route from (2,2) descends to the gap at (5,1) and reaches the star at (7,7) in twelve moves.](figures/kingdom-route.svg)

We can verify the output without trusting the code. Every route must pass through $(5,1)$. The three starting distances to that gap are 6, 4 and 7. From there the exit takes 8 more steps. All these bounds are attainable, so the totals are 14, 12 and 15. The winning path contains 13 cells, including its starting square.

Try blocking $(5,1)$ too. The program returns an empty list. It gives a one-element list if the exit itself is an allowed start. Those two cases distinguish an impossible journey from a journey requiring no movement.

## Prompt 9

**Zvi:** Can you analyze the dialogue using the simplex model of learning $(\mathcal{L},\mathcal{U},\mathcal{D})$?

**ChatGPT:**

I'd begin with a tension in the story. The introduction gives us one robot occupying $k$ cells. The second question gives us a choice among $k$ starting cells. The same drawing can represent either situation. The difference becomes visible only when we ask what the robot may do next.

**Learner $\mathcal L$.** The questions move from finding a route to examining the assumptions that make the route optimal. Asking why the line bends exposes an unspoken choice of allowed moves. Asking about snakes exposes another choice, the treatment of the robot as a point.

**Universe $\mathcal U$.** First a state is a square. With a turn penalty it becomes a square and a heading. For a connected chain it may be an ordered list of occupied squares with constraints on how they can move together. Breadth-first search remains valid on any of these state graphs if every legal transition takes one time unit. The number of states changes dramatically.

**Discourse $\mathcal D$.** The proof about the extra vertex and the drawing of the wall check different things. The proof establishes that the algorithm minimizes over starts. The drawing lets us count the steps independently. The biological question then tests whether the quantity we minimized explains the phenomenon that inspired the puzzle.

For assessment I'd ask a student to keep the same board and change just one sentence. “The last unit must also leave the kingdom.” A student who asks whether units can detach, whether they may share a square and what constitutes one simultaneous move has identified exactly why the earlier proof no longer settles the problem.

[Dialogue index](README.md)
