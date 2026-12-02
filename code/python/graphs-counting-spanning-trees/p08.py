# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Counting Spanning Trees  [graphs-counting-spanning-trees], prompt 8
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-counting-spanning-trees-p8
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import itertools, numpy as np
from fractions import Fraction

def boundary2(n, triangles):
    """Signed boundary matrix: rows = edges (i<j), columns = triangles (i<j<k)."""
    edges = list(itertools.combinations(range(n), 2))
    eidx = {e: r for r, e in enumerate(edges)}
    B = np.zeros((len(edges), len(triangles)), dtype=np.int64)
    for c, (i, j, k) in enumerate(triangles):
        B[eidx[(j, k)], c] += 1      # ∂[i,j,k] = [j,k] - [i,k] + [i,j]
        B[eidx[(i, k)], c] -= 1
        B[eidx[(i, j)], c] += 1
    return B, edges

def int_det(M):
    """Exact integer determinant by fraction-free Bareiss elimination."""
    M = [list(map(int, row)) for row in M]; n = len(M)
    if n == 0: return 1
    sign, prev = 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    M[k], M[r] = M[r], M[k]; sign = -sign; break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def weighted_count(n, table=None):
    """Sum over spanning 2-trees T of (weight of T) * |H_1(T)|^2,
    where table[i][j][k] is the weight of triangle ijk (default 1 for all).
    Uses the reduced up-Laplacian: delete the edges of the star at vertex 0."""
    tris = list(itertools.combinations(range(n), 3))
    B, edges = boundary2(n, tris)
    keep = [r for r, (i, j) in enumerate(edges) if i != 0]      # non-tree edges
    Bt = B[keep]
    w = np.array([1 if table is None else table[i][j][k] for (i, j, k) in tris], dtype=object)
    L = (Bt * w) @ Bt.T                                         # sum_t w_t * b_t b_t^T
    return int_det(L)

def brute(n):
    tris = list(itertools.combinations(range(n), 3))
    B, edges = boundary2(n, tris)
    keep = [r for r, (i, j) in enumerate(edges) if i != 0]
    Bt = B[keep]; r = len(keep)
    count = total = 0; torsion = {}
    for S in itertools.combinations(range(len(tris)), r):
        d = abs(int_det(Bt[:, S]))
        if d:
            count += 1; total += d * d; torsion[d] = torsion.get(d, 0) + 1
    return count, total, torsion


for n in [4, 5, 6]:
    print(n, "Kalai:", n ** ((n - 2) * (n - 3) // 2), " determinant:", weighted_count(n))
print(brute(5))
