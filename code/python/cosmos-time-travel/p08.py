# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Time Travel  [cosmos-time-travel], prompt 8
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#cosmos-time-travel-p8
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

"""Self-consistent histories of a 1D cellular automaton with a time loop.

Space: N cells in a ring.  Time: steps 0..T.  A 'time machine' takes the value of
cell q at time T and sends it back to cell p at time 0 (overwriting it).
A history is self-consistent if the bit that arrives at time 0 equals the bit that
cell q actually has at time T.  For every choice of the other N-1 initial cells
(the 'free past'), we find all consistent values of the portal bit.
"""
import itertools

def step(state, rule):
    N = len(state)
    return tuple((rule >> (4*state[(i-1) % N] + 2*state[i] + state[(i+1) % N])) & 1
                 for i in range(N))

def evolve(state, rule, T):
    for _ in range(T):
        state = step(state, rule)
    return state

def consistent_histories(N, T, rule, p, q):
    table = {}
    for free in itertools.product((0, 1), repeat=N-1):
        sols = []
        for b in (0, 1):                      # bit arriving from the future at cell p
            init = free[:p] + (b,) + free[p:]
            if evolve(init, rule, T)[q] == b: # it must equal the bit sent back
                sols.append(init)
        table[free] = sols
    return table

if __name__ == "__main__":
    N, T, p, q = 8, 5, 0, 3
    for rule in (30, 90, 110, 184):
        t = consistent_histories(N, T, rule, p, q)
        counts = [len(v) for v in t.values()]
        print(f"rule {rule:3d}: pasts with 0 consistent histories (paradox) = {counts.count(0):3d}, "
              f"exactly 1 = {counts.count(1):3d}, 2 (underdetermined) = {counts.count(2):3d}  "
              f"of {len(counts)}")
