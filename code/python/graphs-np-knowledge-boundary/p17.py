# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: The $\mathrm{NP}$ Knowledge Boundary  [graphs-np-knowledge-boundary], prompt 17
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-np-knowledge-boundary-p17
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import itertools
A, B, C = range(0, 5), range(5, 10), range(10, 15)
removed = {(0,5),(1,6),(2,7),(3,8),(4,9),(0,10),(1,11),(2,12),(3,13)}
edges = [(u, v) for X, Y in [(A, B), (A, C), (B, C)] for u in X for v in Y
         if (u, v) not in removed]
color = {v: 0 for v in A} | {v: 1 for v in B} | {v: 2 for v in C}
print(len(edges), all(color[u] != color[v] for u, v in edges))     # 66 True
