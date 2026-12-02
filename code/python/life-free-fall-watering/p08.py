# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Free Fall and Watering  [life-free-fall-watering], prompt 8
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#life-free-fall-watering-p8
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

"""A water stream from a hose: trajectory, speed, and cross-sectional area.
Ideal model: no air resistance, steady flow, thin jet (A*v = const along the jet)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

g, v0, A0 = 9.81, 10.0, 10.0          # m/s^2, m/s, cm^2

def stream(theta_deg, n=400):
    th = np.radians(theta_deg)
    T = 2 * v0 * np.sin(th) / g         # time to return to the launch height
    t = np.linspace(0, T, n)
    x = v0 * np.cos(th) * t
    y = v0 * np.sin(th) * t - 0.5 * g * t**2
    v = np.sqrt((v0*np.cos(th))**2 + (v0*np.sin(th) - g*t)**2)
    A = A0 * v0 / v                     # continuity: A v = A0 v0
    return x, y, v, A

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 7))
for th in (30, 45, 60, 75):
    x, y, v, A = stream(th)
    r = np.sqrt(A / np.pi) / 100        # radius in metres (cm^2 -> m)
    # draw the jet as a band of half-width r (exaggerated x10) around the centre line
    vx, vy = np.gradient(x), np.gradient(y)
    nx, ny = -vy / np.hypot(vx, vy), vx / np.hypot(vx, vy)
    k = 10
    ax1.fill(np.r_[x + k*r*nx, (x - k*r*nx)[::-1]], np.r_[y + k*r*ny, (y - k*r*ny)[::-1]],
             alpha=0.5, label=f"{th} deg")
    ax2.plot(x / x[-1], A, label=f"{th} deg: max {A.max():.1f} cm$^2$ (= 10/cos)")
    print(f"theta = {th}: top at x = {x[np.argmax(y)]:.2f} m, y = {y.max():.2f} m; "
          f"min speed {v.min():.2f} m/s; max area {A.max():.2f} cm^2; 10/cos = {A0/np.cos(np.radians(th)):.2f}")
ax1.set_aspect("equal"); ax1.set_xlabel("x (m)"); ax1.set_ylabel("y (m)")
ax1.set_title("Water streams (width exaggerated 10x)"); ax1.legend(fontsize=8)
ax2.set_xlabel("fraction of horizontal range"); ax2.set_ylabel("cross-section (cm$^2$)")
ax2.legend(fontsize=8); plt.tight_layout(); plt.savefig("stream.png", dpi=130)
