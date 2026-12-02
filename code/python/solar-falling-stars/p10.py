# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Falling Stars  [solar-falling-stars], prompt 10
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-falling-stars-p10
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
rng = np.random.default_rng(0)
lam = 1/1600                      # per year
T, window = 10_000_000, 100_000   # 10 Myr record, counted in 100-kyr windows
nwin = T // window
counts_p = rng.poisson(lam * window, nwin)            # homogeneous Poisson
shower = rng.random(nwin) < 0.10                      # showers cover 10% of the time
rate = np.where(shower, 4*lam, lam*(1 - 0.10*4)/0.90) # same long-run mean
counts_c = rng.poisson(rate * window)
for name, c in (("Poisson", counts_p), ("Cox/shower", counts_c)):
    print(f"{name:11s} mean {c.mean():6.1f}  variance {c.var():7.1f}  "
          f"dispersion index {c.var()/c.mean():5.2f}")
