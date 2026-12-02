# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: When Worlds Collide  [solar-worlds-collide], prompt 10
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#solar-worlds-collide-p10
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

"""Impact points of n fragments of a broken asteroid, drawn on a latitude-longitude map.

The fragments lie on a straight segment ("train") and share one velocity vector.  Far
from the Earth each fragment moves on a straight line; near the Earth it follows a
hyperbolic Kepler orbit, and the impact point is computed analytically.  Fragments that
are further back along the direction of motion arrive later, and the Earth rotates
in between.  Gravity and rotation can be switched off to compare with the simple cases."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MU = 3.986e14          # GM of the Earth, m^3/s^2
R = 6.371e6            # Earth radius, m
OMEGA = 7.2921e-5      # Earth rotation rate, rad/s (axis = z)

def unit(x):
    return x / np.linalg.norm(x)

def impact_direction(offset, vhat, vinf, gravity=True):
    """Unit vector (inertial frame) to the impact point of a fragment whose straight
    asymptotic path is offset + s*vhat (offset perpendicular to vhat).  None = miss."""
    b = np.linalg.norm(offset)
    ehat = offset / b if b > 0 else np.zeros(3)
    if not gravity:
        if b >= R:
            return None
        delta = np.arcsin(b / R)                       # straight line hits the sphere
    elif b == 0:
        delta = 0.0                                    # head-on
    else:
        p = (b * vinf)**2 / MU                         # semi-latus rectum h^2/mu
        e = np.sqrt(1 + (b * vinf**2 / MU)**2)         # eccentricity of the hyperbola
        if p / (1 + e) >= R:
            return None                                # periapsis above the surface
        theta_inf = np.arccos(-1 / e)                  # true anomaly of incoming asymptote
        theta_R = -np.arccos(np.clip((p / R - 1) / e, -1, 1))  # first time r = R
        delta = theta_inf + theta_R                    # angle from the sub-radiant point
    # the orbit stays in the plane spanned by -vhat and ehat
    return np.cos(delta) * (-vhat) + np.sin(delta) * ehat

def simulate(n=10, vinf=20e3, spacing=20e6, tilt_deg=3.0, gravity=True, rotate=True,
             rng=None, return_inertial=False):
    """Random arrival direction; the train makes an angle tilt_deg with the velocity
    (tidally stretched trains are nearly aligned with the orbit)."""
    rng = rng or np.random.default_rng()
    vhat = unit(rng.standard_normal(3))
    w = unit(np.cross(vhat, rng.standard_normal(3)))     # a direction perpendicular to v
    line = np.cos(np.radians(tilt_deg)) * vhat + np.sin(np.radians(tilt_deg)) * w
    aim = unit(np.cross(vhat, rng.standard_normal(3)))
    centre = rng.uniform(0, 0.5) * R * aim               # where the middle of the train aims
    lonlat, inertial = [], []
    for i in range(n):
        pos = centre + (i - (n - 1) / 2) * (spacing / max(n - 1, 1)) * line
        along = pos @ vhat
        d = impact_direction(pos - along * vhat, vhat, vinf, gravity)
        if d is None:
            continue
        inertial.append(d)
        t = -along / vinf               # arrival time relative to the train's centre
        if rotate:                      # the Earth turns east by OMEGA*t, so in Earth-fixed
            c, s = np.cos(-OMEGA * t), np.sin(-OMEGA * t)   # coordinates the point moves west
            d = np.array([c * d[0] - s * d[1], s * d[0] + c * d[1], d[2]])
        lonlat.append((np.degrees(np.arctan2(d[1], d[0])), np.degrees(np.arcsin(d[2]))))
    out = np.array(lonlat)
    return (out, np.array(inertial)) if return_inertial else out

if __name__ == "__main__":
    # --- checks of the special cases --------------------------------------------
    vh = np.array([1.0, 0, 0])
    print("head-on impact point:", impact_direction(np.array([0, 1e-6, 0]), vh, 20e3))
    print("capture radius / R  :", np.sqrt(1 + 2 * MU / (R * 20e3**2)))
    # Fragments on the line y = s*R, z = 0.6R (perpendicular to v = x-axis).
    # Without gravity the impact points lie exactly on one plane (a circle on the
    # sphere); with gravity they deviate from the best-fitting plane.
    for g, v in ((False, 20e3), (True, 20e3), (True, 12e3)):
        X = [impact_direction(np.array([0, s * R, 0.6 * R]), vh, v, g)
             for s in np.linspace(-1.2, 1.2, 61)]
        X = np.array([x for x in X if x is not None])
        n = np.linalg.svd(X - X.mean(0))[2][-1]          # normal of best-fit plane
        dev = np.abs((X - X.mean(0)) @ n).max() * R / 1e3
        print(f"gravity={g!s:5} v={v/1e3:.0f} km/s: {len(X)} hits, "
              f"max distance from best-fit plane {dev:.1f} km")
    # --- the map -------------------------------------------------------------------
    rng = np.random.default_rng(7)
    plt.figure(figsize=(9, 4.5))
    for k in range(6):
        P = simulate(rng=rng)
        if len(P):
            plt.plot(P[:, 0], P[:, 1], "o-", ms=4, label=f"event {k + 1}: {len(P)} hits")
    plt.xlim(-180, 180); plt.ylim(-90, 90); plt.grid(alpha=0.3)
    plt.xlabel("longitude (deg)"); plt.ylabel("latitude (deg)")
    plt.title("Impact points of fragment trains (gravity + Earth rotation)")
    plt.legend(fontsize=7); plt.tight_layout(); plt.savefig("fragments_map.png", dpi=130)
    print("map saved to fragments_map.png")
