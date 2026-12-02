# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: The $\mathrm{NP}$ Knowledge Boundary  [graphs-np-knowledge-boundary], prompt 7
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-np-knowledge-boundary-p7
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np, networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def domino_tiling(board):
    """board: 0/1 matrix. Returns a list of dominoes ((i,j),(k,l)) covering all ones, or None."""
    B = np.asarray(board); n, m = B.shape
    G = nx.Graph()
    black = [(i, j) for i in range(n) for j in range(m) if B[i, j] and (i + j) % 2 == 0]
    white = [(i, j) for i in range(n) for j in range(m) if B[i, j] and (i + j) % 2 == 1]
    G.add_nodes_from(black, bipartite=0); G.add_nodes_from(white, bipartite=1)
    for (i, j) in black:
        for a, b in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
            if 0 <= a < n and 0 <= b < m and B[a, b]:
                G.add_edge((i, j), (a, b))
    if len(black) != len(white): return None
    M = nx.bipartite.hopcroft_karp_matching(G, top_nodes=black)
    if len(M) // 2 < len(black): return None          # M stores both directions
    return [(u, M[u]) for u in black]

def draw_dominoes(board, tiling, fname="dominoes.png"):
    B = np.asarray(board); n, m = B.shape
    fig, ax = plt.subplots(figsize=(m * 0.5, n * 0.5))
    ax.imshow(1 - B, cmap="gray", vmin=0, vmax=1.5)
    for (i, j), (k, l) in tiling:
        x0, y0 = min(j, l) - 0.4, min(i, k) - 0.4
        ax.add_patch(plt.Rectangle((x0, y0), abs(l - j) + 0.8, abs(k - i) + 0.8,
                                   facecolor="tab:orange", edgecolor="black"))
    ax.set_xticks([]); ax.set_yticks([]); fig.savefig(fname, bbox_inches="tight"); plt.close(fig)

# Example 1: the mutilated chessboard (two opposite corners removed): no tiling exists,
# because the two removed corners have the same color.
board = np.ones((8, 8), dtype=int); board[0, 0] = board[7, 7] = 0
print(domino_tiling(board) is not None)          # False

# Example 2: two domino-shaped holes: tileable.
board = np.ones((8, 8), dtype=int)
board[0, 0] = board[0, 1] = 0
board[3, 4] = board[4, 4] = 0
T = domino_tiling(board)
print(len(T))                                     # 30 dominoes
draw_dominoes(board, T)                           # saves dominoes.png; in Colab use plt.show()
