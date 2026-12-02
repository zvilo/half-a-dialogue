# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: The $\mathrm{NP}$ Knowledge Boundary  [graphs-np-knowledge-boundary], prompt 13
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-np-knowledge-boundary-p13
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

def gadget_instance(num_pieces=6, h=2, wmin=3, wmax=5, seed=0):
    """A board made of an h x W strip plus 'teeth' above it. Piece i is the h x w_i block of the
    strip under its tooth plus a vertical tab (its gadget) of unique length l_i.
    Greedy order: the piece with the longest remaining tab is always forced."""
    rng = random.Random(seed)
    widths = [rng.randint(wmin, wmax) for _ in range(num_pieces)]
    lengths = rng.sample(range(2, 2 + 2*num_pieces), num_pieces)      # distinct tab lengths
    W = sum(widths); top = max(lengths)
    B = np.zeros((top + h, W), dtype=int); B[top:, :] = 1
    pieces, label, x0 = [], -np.ones(B.shape, dtype=int), 0
    for i, (w, l) in enumerate(zip(widths, lengths)):
        off = rng.randrange(1, w - 1)                # tab column, never at the block edge
        P = np.zeros((l + h, w), dtype=int); P[l:, :] = 1; P[:l, off] = 1
        B[top - l:top, x0 + off] = 1                 # the tooth in the board
        label[top:, x0:x0 + w] = i; label[top - l:top, x0 + off] = i
        pieces.append(P); x0 += w
    perm = list(range(num_pieces)); rng.shuffle(perm)  # hand the pieces out in random order
    return B, [pieces[p] for p in perm], label

# Example: 7 pieces handed out in random order; greedy finds the forced order.
B, pieces, label = gadget_instance(num_pieces=7, seed=4)
residual, sol, status = greedy_solve(B, pieces)
print(status)                 # "solved"
print(list(sol.keys()))       # the order in which pieces were forced, e.g. [0, 2, 3, 1, 5, 6, 4]
print(B)                      # the comb board
