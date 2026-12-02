# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: How a Ring Becomes a Moon  [solar-saturn-rings], prompt 2
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-saturn-rings-p2
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np

TWO_PI = 2 * np.pi

def wrap(d):
    """Angle difference in [-pi, pi)."""
    return (d + np.pi) % TWO_PI - np.pi

def simulate(N=600, gap=0.3, T=10.0, dt=1e-3, soft_frac=0.5, merge_frac=0.2,
             G=1.0, M=1.0, record_every=10):
    h = TWO_PI / N
    theta = -np.pi + h * (np.arange(N) + 0.5)        # evenly spaced bodies
    if gap > 0:
        theta = theta[np.abs(theta) > gap / 2]       # the gap, centred at angle 0
    m = np.full(theta.size, M / N)
    v = np.zeros(theta.size)
    ids = np.arange(theta.size)
    s, delta = soft_frac * h, merge_frac * h

    def accel(th, m):
        d = wrap(th[None, :] - th[:, None])          # arc from body i to body j
        sgn = np.sign(d) * (np.abs(d) < np.pi - 1e-9)  # an antipodal body exerts no force
        return G * np.sum(m[None, :] * sgn / (d * d + s * s), axis=1)

    a = accel(theta, m)
    times, snaps = [], []
    for k in range(int(round(T / dt)) + 1):
        if k % record_every == 0:
            times.append(k * dt); snaps.append((ids.copy(), theta.copy(), m.copy(), v.copy()))
        v += 0.5 * dt * a                             # half kick
        order = np.argsort(theta)
        theta, v, m, ids = theta[order], v[order], m[order], ids[order]
        while theta.size > 1:                         # collisions merge neighbours
            g = (np.roll(theta, -1) - theta) % TWO_PI
            g_next = g + dt * (np.roll(v, -1) - v)
            hit = np.where(g_next < delta)[0]
            if theta.size == 2: hit = hit[:1]
            if hit.size == 0: break
            i = hit[np.argmin(g_next[hit])]; j = (i + 1) % theta.size
            mt = m[i] + m[j]
            theta[i] = wrap(theta[i] + m[j] / mt * g[i])          # centre of mass
            v[i] = (m[i] * v[i] + m[j] * v[j]) / mt               # momentum conserved
            ids[i] = ids[i] if m[i] >= m[j] else ids[j]; m[i] = mt
            theta, v, m, ids = (np.delete(x, j) for x in (theta, v, m, ids))
            order = np.argsort(theta)
            theta, v, m, ids = theta[order], v[order], m[order], ids[order]
        theta = wrap(theta + dt * v)                  # drift
        a = accel(theta, m)
        v += 0.5 * dt * a                             # half kick
    return np.array(times), snaps

times, snaps = simulate()
