# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Ants' Walks  [approx-ants-walks], prompt 7
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#approx-ants-walks-p7
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import heapq, math
import numpy as np

def best_path(s, n=101, lam=0.1, radius=2):
    """Minimize the integral of (lam + s(x,y)) ds from (0,0) to (1,1).
    s: vectorized function on [0,1]^2 with values in [0,1].
    radius=2 gives 16 directions (radius=1 gives 8)."""
    h = 1.0 / (n - 1)
    moves = [(di, dj) for di in range(-radius, radius + 1)
             for dj in range(-radius, radius + 1)
             if (di, dj) != (0, 0) and math.gcd(abs(di), abs(dj)) == 1]
    ts = np.linspace(0, 1, 5)
    dist = np.full((n, n), np.inf); dist[0, 0] = 0.0
    prev, pq = {}, [(0.0, 0, 0)]
    while pq:
        d, i, j = heapq.heappop(pq)
        if d > dist[i, j]:
            continue
        if (i, j) == (n - 1, n - 1):
            break
        for di, dj in moves:
            a, b = i + di, j + dj
            if 0 <= a < n and 0 <= b < n:
                w = lam + s((i + ts * di) * h, (j + ts * dj) * h)   # weight along edge
                c = h * math.hypot(di, dj) * (w[0] / 2 + w[1:-1].sum() + w[-1] / 2) / 4
                if d + c < dist[a, b]:
                    dist[a, b] = d + c
                    prev[(a, b)] = (i, j)
                    heapq.heappush(pq, (d + c, a, b))
    path = [(n - 1, n - 1)]
    while path[-1] != (0, 0):
        path.append(prev[path[-1]])
    return dist[n - 1, n - 1], [(i * h, j * h) for i, j in reversed(path)]

def shade(x, y):          # example: three trees with round shadows
    r = 1.0
    for cx, cy, rad in [(0.3, 0.6, 0.18), (0.7, 0.35, 0.2), (0.75, 0.8, 0.12)]:
        r = r * (1 - np.exp(-((x - cx)**2 + (y - cy)**2) / (2 * (rad / 2)**2)))
    return r

cost, path = best_path(shade, n=81, lam=0.1)
print(cost, path[::8])
