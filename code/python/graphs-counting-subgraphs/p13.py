# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Counting Subgraphs  [graphs-counting-subgraphs], prompt 13
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-counting-subgraphs-p13
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

# Counting cycles with matrices — run in Google Colab
import numpy as np
import networkx as nx

def circ(X, Y):
    """Your operation: X∘Y = XY with the diagonal removed."""
    Z = X @ Y
    return Z - np.diag(np.diag(Z))

def count_triangles(A):
    A = np.asarray(A, dtype=np.int64)
    return int(np.trace(A @ A @ A)) // 6

def count_c4(A):
    """4-cycles in any simple graph."""
    A = np.asarray(A, dtype=np.int64)
    d = A.sum(1); m = d.sum() // 2
    A2 = A @ A
    return int(np.trace(A2 @ A2) - 2 * (d ** 2).sum() + 2 * m) // 8

def nonbacktracking_powers(A, k):
    """A_t[i,j] = number of non-backtracking walks of length t from i to j, t = 0..k."""
    A = np.asarray(A, dtype=np.int64); n = len(A)
    D = np.diag(A.sum(1)); I = np.eye(n, dtype=np.int64)
    P = [I, A.copy()]
    if k >= 2:
        P.append(A @ A - D)                 # = circ(A, A)
    for t in range(2, k):
        P.append(P[t] @ A - P[t - 1] @ (D - I))
    return P

def count_ck_girth(A, k):
    """k-cycles, valid if there are no cycles shorter than k."""
    return int(np.trace(nonbacktracking_powers(A, k)[k])) // (2 * k)

def hashimoto(A):
    """Non-backtracking matrix B = M - J on directed edges."""
    A = np.asarray(A); n = len(A)
    E = [(u, v) for u in range(n) for v in range(n) if A[u, v]]
    idx = {e: i for i, e in enumerate(E)}
    B = np.zeros((len(E), len(E)), dtype=np.int64)
    for (u, v) in E:
        for w in range(n):
            if A[v, w] and w != u:
                B[idx[(u, v)], idx[(v, w)]] = 1
    return B

def count_ck_hashimoto(A, k):
    """k-cycles, valid if girth <= k < 2 * girth."""
    B = hashimoto(A)
    return int(np.trace(np.linalg.matrix_power(B, k))) // (2 * k)

def first_return_count(A, k):
    """Your ∘-iteration: closed walks whose first return is at step k, divided by 2k.
    Exact for k = 3; overcounts tree-like walks for k >= 4."""
    A = np.asarray(A, dtype=np.int64); W = A.copy()
    for _ in range(k - 2):
        W = circ(W, A)
    return np.trace(W @ A) / (2 * k)

def count_cycles_bruteforce(A, k):
    """Exact count by depth-first search over simple paths (exponential in k)."""
    A = np.asarray(A); n = len(A); nbr = [np.flatnonzero(A[v]) for v in range(n)]
    total = 0
    def dfs(start, v, depth, seen):
        nonlocal total
        if depth == k:
            total += int(A[v, start]); return
        for w in nbr[v]:
            if w > start and w not in seen:
                seen.add(w); dfs(start, w, depth + 1, seen); seen.remove(w)
    for s in range(n):
        dfs(s, s, 1, {s})
    return total // 2

# --- demo: the Petersen graph (girth 5) ---
A = nx.to_numpy_array(nx.petersen_graph(), dtype=int)
for k in [5, 6, 8, 9]:
    print(k, count_cycles_bruteforce(A, k), count_ck_girth(A, k),
          count_ck_hashimoto(A, k), first_return_count(A, k))
