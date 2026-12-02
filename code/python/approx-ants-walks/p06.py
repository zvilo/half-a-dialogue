# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Ants' Walks  [approx-ants-walks], prompt 6
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#approx-ants-walks-p6
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np

def trail_evolution(f, generations=300, m=60, step=0.25, seed=0):
    """Ant trails on terrain z = f(x, y) over [0,1]^2, from (0,0) to (1,1).
    Generation 0 is a random wiggly trail; each generation shortcuts the previous one."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, m)
    P = np.stack([t, t], 1)
    P[1:-1] += 0.15 * rng.standard_normal((m - 2, 2)).cumsum(0) / np.sqrt(m)
    P = np.clip(P, 0, 1)

    def length(P):
        Z = f(P[:, 0], P[:, 1])
        return np.sum(np.sqrt(np.sum(np.diff(P, axis=0)**2, 1) + np.diff(Z)**2))

    history, trails, eps = [length(P)], [P.copy()], 1e-5
    for g in range(generations):
        Z = f(P[:, 0], P[:, 1])
        G = np.zeros_like(P)
        seg, segz = np.diff(P, axis=0), np.diff(Z)
        L = np.sqrt(np.sum(seg**2, 1) + segz**2)
        for k in (0, 1):                                  # gradient of 3D length
            d = np.zeros(2); d[k] = eps
            dz = (f(P[:, 0] + d[0], P[:, 1] + d[1]) - Z) / eps
            a = (seg[:, k] + segz * dz[1:]) / L
            b = (seg[:, k] + segz * dz[:-1]) / L
            G[1:-1, k] = a[:-1] - b[1:]
        spacing = np.mean(np.linalg.norm(seg, axis=1))
        P[1:-1] -= step * spacing * G[1:-1]               # shortcut a little
        P = np.clip(P, 0, 1)
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        u = np.linspace(0, s[-1], m)                      # constant walking speed
        P = np.stack([np.interp(u, s, P[:, 0]), np.interp(u, s, P[:, 1])], 1)
        history.append(length(P)); trails.append(P.copy())
    return trails, history

hill = lambda x, y: 0.4 * np.exp(-((x - 0.5)**2 + (y - 0.5)**2) / 0.02)
trails, history = trail_evolution(hill)
print(history[0], history[50], history[-1])
