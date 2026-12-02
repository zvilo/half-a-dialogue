# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Craters, Crusts, and Volcanoes  [solar-craters-crusts-volcanoes], prompt 3
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-craters-crusts-volcanoes-p3
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

import numpy as np
G_MOON = 1.62          # m/s^2
DC = 18e3              # simple-complex transition diameter on the Moon, m
MT_TNT = 4.184e15      # J per megaton TNT

def transient_from_final(D):
    """Final rim diameter D (m) -> transient crater diameter (m)."""
    if D < DC:
        return D / 1.25                                   # simple crater
    return (D * DC**0.13 / 1.17) ** (1 / 1.13)            # complex crater (Collins et al.)

def impactor_diameter(D, v=18e3, theta=45, rho_i=2700, rho_t=2700, g=G_MOON):
    """Invert D_tc = 1.161 (rho_i/rho_t)^(1/3) L^0.78 v^0.44 g^-0.22 sin^(1/3)(theta)."""
    Dtc = transient_from_final(D)
    c = 1.161 * (rho_i / rho_t)**(1/3) * v**0.44 * g**-0.22 * np.sin(np.radians(theta))**(1/3)
    return (Dtc / c) ** (1 / 0.78)

def energy(D, v=18e3, rho_i=2700):
    L = impactor_diameter(D, v=v, rho_i=rho_i)
    return L, np.pi / 6 * rho_i * L**3 * 0.5 * v**2
