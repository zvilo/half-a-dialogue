# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: The $\mathrm{NP}$ Knowledge Boundary  [graphs-np-knowledge-boundary], prompt 10
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-np-knowledge-boundary-p10
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import random
import numpy as np

def rotations(P):
    """Distinct 90-degree rotations of a 0/1 piece matrix, trimmed to its bounding box."""
    out, seen = [], set()
    Q = np.array(P, dtype=int)
    for _ in range(4):
        r, c = np.nonzero(Q)
        T = Q[r.min():r.max()+1, c.min():c.max()+1]
        key = (T.shape, T.tobytes())
        if key not in seen:
            seen.add(key); out.append(T.copy())
        Q = np.rot90(Q)
    return out

def placements(board, piece):
    """All (rotation, x, y) where the piece's ones fall on ones of the board."""
    n, m = board.shape; res = []
    for k, R in enumerate(rotations(piece)):
        h, w = R.shape
        for x in range(n - h + 1):
            for y in range(m - w + 1):
                if np.all(board[x:x+h, y:y+w][R == 1] == 1):
                    res.append((k, x, y))
    return res

def place(board, piece, plc):
    k, x, y = plc; R = rotations(piece)[k]; h, w = R.shape
    B = board.copy(); B[x:x+h, y:y+w][R == 1] = 0
    return B

def greedy_solve(board, pieces):
    """Repeatedly place a piece that has exactly one legal placement."""
    board = board.copy(); remaining = dict(enumerate(pieces)); sol = {}
    while remaining:
        forced = None
        for i, P in remaining.items():
            pl = placements(board, P)
            if len(pl) == 0: return None, sol, "piece %d no longer fits" % i
            if len(pl) == 1: forced = (i, pl[0]); break
        if forced is None: return None, sol, "stuck: no piece has a unique placement"
        i, plc = forced
        board = place(board, remaining.pop(i), plc); sol[i] = plc
    return board, sol, "solved" if board.sum() == 0 else "pieces used, board not covered"

def random_partition(n, sizes=(4, 7), seed=0):
    """Cut an n x n board into random connected pieces (region growing)."""
    rng = random.Random(seed); label = -np.ones((n, n), dtype=int); cur = 0
    cells = [(i, j) for i in range(n) for j in range(n)]; rng.shuffle(cells)
    for c in cells:
        if label[c] >= 0: continue
        target = rng.randint(*sizes); region = [c]; label[c] = cur
        frontier = [c]
        while frontier and len(region) < target:
            i, j = frontier.pop(rng.randrange(len(frontier)))
            for a, b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0 <= a < n and 0 <= b < n and label[a, b] < 0 and len(region) < target:
                    label[a, b] = cur; region.append((a, b)); frontier.append((a, b))
            if len(region) < target and (i, j) not in frontier: pass
        cur += 1
    return label

def pieces_from_labels(label):
    pieces = []
    for v in range(label.max() + 1):
        r, c = np.nonzero(label == v)
        P = np.zeros((r.max()-r.min()+1, c.max()-c.min()+1), dtype=int)
        P[r - r.min(), c - c.min()] = 1
        pieces.append(P)
    return pieces

# Example: cut an 8x8 board into random pieces of 4-7 cells and try the greedy solver.
label = random_partition(8, sizes=(4, 7), seed=0)
pieces = pieces_from_labels(label)
board = np.ones((8, 8), dtype=int)
print(greedy_solve(board, pieces)[2])
