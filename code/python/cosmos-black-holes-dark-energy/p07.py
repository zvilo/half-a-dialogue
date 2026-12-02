# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Black Holes and Dark Energy  [cosmos-black-holes-dark-energy], prompt 7
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#cosmos-black-holes-dark-energy-p7
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

"""Schwarzschild-de Sitter metric function f(r) = 1 - a/r - b r^2
(a = r_s = 2GM/c^2, b = Lambda/3).  Plots f and finds the horizons f(r)=0,
i.e. the roots of  b r^3 - r + a = 0."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def f(r, a, b):
    return 1 - a / r - b * r**2

def horizons(a, b):
    roots = np.roots([b, 0.0, -1.0, a])                   # b r^3 - r + a = 0
    real = sorted(x.real for x in roots if abs(x.imag) < 1e-9 and x.real > 0)
    return real

if __name__ == "__main__":
    a = 1.0                                                # units: r_s = 1
    b_crit = 4 / (27 * a**2)                               # merger (Nariai): 9 Lambda M^2 = 1
    r = np.linspace(0.3, 6, 2000)
    plt.figure(figsize=(7, 4.5))
    for b in (0.0, 0.02, 0.05, 0.1, b_crit, 0.2):
        hs = horizons(a, b) if b > 0 else [a]
        lab = f"b={b:.4f}  horizons: " + (", ".join(f"{h:.3f}" for h in hs) if hs else "none")
        plt.plot(r, f(r, a, b), label=lab)
        print(lab)
    plt.axhline(0, color="k", lw=0.8)
    plt.ylim(-2, 1.2); plt.xlabel("r / r_s"); plt.ylabel("f(r)")
    plt.title("Schwarzschild-de Sitter: f(r) = 1 - a/r - b r^2  (a = r_s = 1)")
    plt.legend(fontsize=7); plt.tight_layout(); plt.savefig("sds_f.png", dpi=130)
    print("critical b =", b_crit, " double root at r =", 1.5 * a)
