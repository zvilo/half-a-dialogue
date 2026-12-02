# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: The $\mathrm{NP}$ Knowledge Boundary  [graphs-np-knowledge-boundary], prompt 14
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-np-knowledge-boundary-p14
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def draw_solution(board, pieces, sol, fname="jigsaw_solution.png"):
    """Color each placed piece; forbidden cells are black, uncovered free cells white."""
    B = np.asarray(board); n, m = B.shape
    canvas = np.full((n, m), -1)               # -1 forbidden, -2 free but uncovered
    canvas[B == 1] = -2
    for i, (k, x, y) in sol.items():
        R = rotations(pieces[i])[k]
        for a, b in zip(*np.nonzero(R)):
            canvas[x + a, y + b] = i
    cmap = plt.get_cmap("tab20")
    img = np.zeros((n, m, 3))
    for i in range(n):
        for j in range(m):
            v = canvas[i, j]
            img[i, j] = (0, 0, 0) if v == -1 else (1, 1, 1) if v == -2 else cmap(v % 20)[:3]
    fig, ax = plt.subplots(figsize=(m * 0.4, n * 0.4))
    ax.imshow(img)
    for i in range(n):                          # thin borders between different pieces
        for j in range(m):
            if canvas[i, j] >= 0:
                if j + 1 < m and canvas[i, j + 1] != canvas[i, j]: ax.plot([j+.5, j+.5], [i-.5, i+.5], "k", lw=1.5)
                if i + 1 < n and canvas[i + 1, j] != canvas[i, j]: ax.plot([j-.5, j+.5], [i+.5, i+.5], "k", lw=1.5)
    ax.set_xticks([]); ax.set_yticks([]); fig.savefig(fname, bbox_inches="tight"); plt.close(fig)

# Usage, with the code from the previous answer:
B, pieces, label = gadget_instance(num_pieces=7, seed=4)
residual, sol, status = greedy_solve(B, pieces)
draw_solution(B, pieces, sol)       # saves jigsaw_solution.png; use plt.show() in Colab
