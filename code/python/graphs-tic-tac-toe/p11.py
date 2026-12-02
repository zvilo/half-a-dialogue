# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Tic-Tac-Toe  [graphs-tic-tac-toe], prompt 11
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-tic-tac-toe-p11
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

"""Exact solver for n^d tic-tac-toe (a line of n cells wins).
Values: +1 = player to move wins, 0 = draw, -1 = player to move loses."""
import itertools, time

def lines_nd(n, d):
    cells = list(itertools.product(range(n), repeat=d))
    index = {c: i for i, c in enumerate(cells)}
    dirs = [v for v in itertools.product((-1, 0, 1), repeat=d) if any(v)]
    L = set()
    for c in cells:
        for v in dirs:
            pts = [tuple(c[k] + t * v[k] for k in range(d)) for t in range(n)]
            if all(0 <= x < n for p in pts for x in p):
                L.add(frozenset(index[p] for p in pts))
    return [sum(1 << i for i in l) for l in L], len(cells)

EXACT, LOWER, UPPER = 0, 1, 2

def solve(n, d, node_limit=None):
    masks, N = lines_nd(n, d)
    full = (1 << N) - 1
    cell_lines = [[m for m in masks if m >> i & 1] for i in range(N)]
    tt, nodes = {}, 0

    def completes(b, i):
        nb = b | (1 << i)
        return any(nb & m == m for m in cell_lines[i])

    def negamax(me, op, alpha, beta):
        nonlocal nodes
        nodes += 1
        if node_limit and nodes > node_limit:
            raise TimeoutError
        a0 = alpha
        hit = tt.get((me, op))
        if hit:
            val, flag = hit
            if flag == EXACT: return val
            if flag == LOWER: alpha = max(alpha, val)
            else: beta = min(beta, val)
            if alpha >= beta: return val
        empty = full & ~(me | op)
        if not empty: return 0
        moves = [i for i in range(N) if empty >> i & 1]
        if any(completes(me, i) for i in moves): return 1      # win now
        threats = [i for i in moves if completes(op, i)]
        if len(threats) >= 2: return -1                        # cannot block both
        if threats: moves = threats                            # forced block
        moves.sort(key=lambda i: -sum(1 for m in cell_lines[i] if not m & op))
        best = -2
        for i in moves:
            v = -negamax(op, me | (1 << i), -beta, -alpha)
            best = max(best, v); alpha = max(alpha, v)
            if alpha >= beta: break
        flag = EXACT if a0 < best < beta else (LOWER if best >= beta else UPPER)
        tt[(me, op)] = (best, flag)
        return best

    t0 = time.time()
    value = negamax(0, 0, -1, 1)
    return value, nodes, len(masks), time.time() - t0

for n, d in [(3, 2), (4, 2), (3, 3)]:
    print(n, d, solve(n, d))
# solve(5, 3) is the question; expect it not to finish.
