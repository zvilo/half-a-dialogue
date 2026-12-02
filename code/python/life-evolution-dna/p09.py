# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Evolution and DNA  [life-evolution-dna], prompt 9
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#life-evolution-dna-p9
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

"""Wright-Fisher simulation of a new beneficial mutation (haploid population of size N,
selection coefficient s).  Each generation: p' = p(1+s)/(1+ps); next count ~ Binomial(N, p').
Compares the fixation probability and the mean time to fixation with diffusion theory:
  P_fix = (1 - exp(-2s)) / (1 - exp(-2Ns))   (Kimura; ~2s when Ns >> 1)
  T_fix ~ (2/s) (ln(2Ns) + 0.577)  generations, conditional on fixation (Ns >> 1).
Also the exact survival probability of a Poisson(1+s) branching process, which the
diffusion formula approximates for small s."""
import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def run(N, s, rng, record=False):
    k, t, traj = 1, 0, [1 / N]
    while 0 < k < N:
        p = k / N
        k = rng.binomial(N, p * (1 + s) / (1 + p * s))
        t += 1
        if record:
            traj.append(k / N)
    return k == N, t, traj

def experiment(N, s, reps, seed=0):
    rng = np.random.default_rng(seed)
    fixed, times = 0, []
    for _ in range(reps):
        f, t, _ = run(N, s, rng)
        if f:
            fixed += 1; times.append(t)
    return fixed / reps, (np.mean(times) if times else np.nan)

if __name__ == "__main__":
    N = 1000
    print(f"N = {N}")
    print("   s    P_fix(sim)  diffusion  branching   T_fix(sim)  theory")
    for s in (0.0, 0.01, 0.02, 0.05, 0.1):
        reps = 40000 if s > 0 else 20000
        P, T = experiment(N, s, reps)
        Pth = 1 / N if s == 0 else (1 - np.exp(-2*s)) / (1 - np.exp(-2*N*s))
        Tth = 2 * N if s == 0 else 2 / s * (np.log(2 * N * s) + 0.5772)   # neutral: ~2N
        Pbr = 0.0 if s == 0 else brentq(lambda x: 1 - x - np.exp(-(1 + s) * x), 1e-9, 1)
        print(f"{s:5.2f}   {P:8.4f}   {Pth:8.4f}   {Pbr:8.4f}   {T:9.0f}   {Tth:6.0f}")
    # plot a few trajectories that reach fixation
    rng = np.random.default_rng(3)
    plt.figure(figsize=(7, 3.5))
    shown = 0
    while shown < 8:
        f, t, traj = run(N, 0.05, rng, record=True)
        if f:
            plt.plot(traj, lw=1); shown += 1
    plt.xlabel("generation"); plt.ylabel("frequency of the mutation")
    plt.title("Beneficial mutation (s = 0.05, N = 1000): runs that reach fixation")
    plt.tight_layout(); plt.savefig("wf_trajectories.png", dpi=130)
