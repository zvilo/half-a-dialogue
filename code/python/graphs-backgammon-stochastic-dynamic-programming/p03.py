# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Backgammon and Stochastic Dynamic Programming  [graphs-backgammon-stochastic-dynamic-programming], prompt 3
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#graphs-backgammon-stochastic-dynamic-programming-p3
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

"""One-sided backgammon bear-off: minimize expected number of turns.
State: tuple of counts m[0..k-1], m[i] = checkers on point i+1. Standard dice rules:
must use both dice (four times for doubles) if possible; if only one die can be used, use the larger;
a die d moves a checker from point p to p-d, bears it off if p == d, and bears off from the highest
occupied point if d exceeds it."""
import itertools
from functools import lru_cache

def single_moves(m, d):
    """All results of playing one die d on state m (list of (new_state, frm, to))."""
    k = len(m); res = []
    hi = max((i for i in range(k) if m[i]), default=-1)   # index of highest occupied point
    for i in range(k):
        if m[i] == 0: continue
        p = i + 1
        if p - d >= 1:
            t = list(m); t[i] -= 1; t[p - d - 1] += 1; res.append((tuple(t), p, p - d))
        elif p - d == 0 or i == hi:
            t = list(m); t[i] -= 1; res.append((tuple(t), p, 0))
    return res

def plays(m, roll):
    """Set of reachable final states for a roll under the legality rules."""
    a, b = roll
    if a == b:
        frontier = {m}
        for _ in range(4):
            nxt = set()
            for s in frontier:
                for t, _, _ in single_moves(s, a): nxt.add(t)
            if not nxt: break
            frontier = nxt
        return frontier
    finals = set()
    for x, y in ((a, b), (b, a)):
        for s1, _, _ in single_moves(m, x):
            s2 = [t for t, _, _ in single_moves(s1, y)]
            finals.update(s2)
    if finals: return finals
    # only one die playable: must play the larger if possible
    big = [t for t, _, _ in single_moves(m, max(a, b))]
    if big: return set(big)
    return set(t for t, _, _ in single_moves(m, min(a, b))) or {m}

ROLLS = [(a, b) for a in range(1, 7) for b in range(1, 7)]   # 36 equally likely

def make_solver(k, rolls=ROLLS):
    @lru_cache(maxsize=None)
    def E(m):
        if sum(m) == 0: return 0.0
        tot = 0.0
        for r in rolls:
            tot += min(E(t) for t in plays(m, r))
        return 1.0 + tot / len(rolls)
    return E

if __name__ == "__main__":
    E = make_solver(6)
    def state(*pts):
        m = [0]*6
        for p in pts:
            if p: m[p-1] += 1
        return tuple(m)
    print("    " + "  ".join(f"{j:7d}" for j in range(7)))
    for i in range(7):
        print(f"{i:2d}  " + "  ".join(f"{E(state(i,j)):7.5f}" for j in range(7)))
