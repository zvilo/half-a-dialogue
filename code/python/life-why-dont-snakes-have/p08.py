# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Why Don't Snakes Have Legs?  [life-why-dont-snakes-have], prompt 8
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#life-why-dont-snakes-have-p8
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

"""Shortest path from a k-cell robot to the exit (n-1, n-1) on an n x n grid with
obstacles, by multi-source breadth-first search (equivalent to adding a super-source
joined to all k robot cells).  Draws the grid, the robot, and one shortest path."""
from collections import deque
import random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MOVES = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def bfs_multi(grid, sources, target):
    n = len(grid)
    dist = {s: 0 for s in sources}
    parent = {s: None for s in sources}
    q = deque(sources)
    while q:
        u = q.popleft()
        if u == target:
            break
        for dx, dy in MOVES:
            v = (u[0] + dx, u[1] + dy)
            if 0 <= v[0] < n and 0 <= v[1] < n and not grid[v[0]][v[1]] and v not in dist:
                dist[v] = dist[u] + 1
                parent[v] = u
                q.append(v)
    if target not in dist:
        return None, None
    path, u = [], target
    while u is not None:
        path.append(u); u = parent[u]
    return dist[target], path[::-1]

def random_instance(n=12, k=9, density=0.25, seed=4):
    rng = random.Random(seed)
    grid = [[rng.random() < density for _ in range(n)] for _ in range(n)]
    grid[n-1][n-1] = False
    # the robot: a 3x3 block of k = 9 cells near the top-left corner
    robot = [(i, j) for i in range(1, 4) for j in range(1, 4)][:k]
    for i, j in robot:
        grid[i][j] = False
    return grid, robot

if __name__ == "__main__":
    grid, robot = random_instance()
    n = len(grid)
    d, path = bfs_multi(grid, robot, (n - 1, n - 1))
    print("shortest distance from the robot to the exit:", d)
    # check: the super-source answer equals the minimum over single-source BFS runs
    single = [bfs_multi(grid, [s], (n - 1, n - 1))[0] for s in robot]
    print("min over the k single-source searches:", min(x for x in single if x is not None))
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.imshow([[1 if c else 0 for c in row] for row in grid], cmap="Greys", origin="upper")
    ax.scatter([j for i, j in robot], [i for i, j in robot], s=120, c="tab:blue", label="robot")
    ax.plot([j for i, j in path], [i for i, j in path], "-o", c="tab:red", ms=4, label=f"path ({d} steps)")
    ax.scatter([n - 1], [n - 1], marker="*", s=300, c="gold", edgecolors="k", label="exit")
    ax.legend(loc="upper right", fontsize=8); ax.set_xticks([]); ax.set_yticks([])
    plt.tight_layout(); plt.savefig("snake_path.png", dpi=130)
