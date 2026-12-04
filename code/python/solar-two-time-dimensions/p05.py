# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Two Time Dimensions  [solar-two-time-dimensions], prompt 5
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-two-time-dimensions-p5
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np

KAPPA = 1.0   # orbital (epicyclic) frequency

def evolve_two_time(u0, t1):
    """Exact solution of u_t1t1 + u_t2t2 = -KAPPA^2 u with u(0,t2) = u0 and u_t1(0,t2) = 0.
    u0 holds the data at N equally spaced points of a period 2*pi in t2."""
    N = u0.size
    k = np.fft.fftfreq(N, d=1.0 / N)            # integer wavenumbers in t2
    lam2 = k**2 - KAPPA**2
    growth = np.where(lam2 > 0, np.cosh(np.sqrt(np.abs(lam2)) * t1),
             np.where(lam2 < 0, np.cos(np.sqrt(np.abs(lam2)) * t1), 1.0))
    return np.real(np.fft.ifft(np.fft.fft(u0) * growth))

A, eps, threshold = 1e-3, 1e-10, 1e-3          # perturbation, measurement error, failure
rng = np.random.default_rng(1)
ts = np.linspace(0, 1.0, 2001)
for N in (64, 256, 1024, 4096):
    clean = A * np.ones(N)
    noisy = clean + eps * rng.standard_normal(N)
    err = np.array([np.max(np.abs(evolve_two_time(noisy, t) - evolve_two_time(clean, t)))
                    for t in ts])
    horizon = ts[np.argmax(err > threshold)]
    print(f"N={N:5d}: the error reaches 1e-3 at t1 = {horizon:.4f} "
          f"({horizon / (2 * np.pi):.2%} of an orbit)")
