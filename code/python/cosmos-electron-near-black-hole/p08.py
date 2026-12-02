# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: An Electron near a Black Hole  [cosmos-electron-near-black-hole], prompt 8
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#cosmos-electron-near-black-hole-p8
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

"""Image of an opaque sphere near a Schwarzschild black hole, seen by a distant camera.
Units G = c = 1 and r_s = 2M = 1.  Every pixel's light ray is traced backwards in its
own orbital plane with   d^2u/dphi^2 = -u + (3/2) r_s u^2,  u = 1/r   (vectorised RK4).
Pixel value: >0 the ray hits the sphere (value = redshift factor sqrt(1 - r_s/r) at the
hit point), -1 the ray falls into the hole, 0 the ray escapes."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RS, R_CAM = 1.0, 60.0

def render(sphere_center, sphere_radius, n=161, fov=6.0, dphi=1e-3, max_turn=3*np.pi):
    ys, zs = np.meshgrid(np.linspace(-fov, fov, n), np.linspace(-fov, fov, n), indexing="ij")
    b = np.hypot(ys, zs) + 1e-12                          # impact parameter of each pixel
    e1 = np.array([1.0, 0.0, 0.0])                         # camera on the +x axis
    e2 = np.stack([np.zeros_like(ys), ys / b, zs / b], -1) # in-plane direction per pixel
    u = np.full(b.shape, 1 / R_CAM)
    du = np.sqrt(np.maximum(1 / b**2 - (1 - RS / R_CAM) / R_CAM**2, 0))
    phi, img = 0.0, np.zeros(b.shape)
    alive = np.ones(b.shape, bool)
    acc = lambda x: -x + 1.5 * RS * x * x
    old = np.seterr(over='ignore', invalid='ignore')     # rays that fell in may overflow; they are masked
    while phi < max_turn and alive.any():
        k1u, k1v = du, acc(u)
        k2u, k2v = du + 0.5*dphi*k1v, acc(u + 0.5*dphi*k1u)
        k3u, k3v = du + 0.5*dphi*k2v, acc(u + 0.5*dphi*k2u)
        k4u, k4v = du + dphi*k3v, acc(u + dphi*k3u)
        u = u + dphi*(k1u + 2*k2u + 2*k3u + k4u)/6
        du = du + dphi*(k1v + 2*k2v + 2*k3v + k4v)/6
        phi += dphi
        escaped = alive & (u < 1 / (2 * R_CAM))
        alive &= ~escaped
        fell = alive & (u >= 1 / RS)
        img[fell] = -1; alive &= ~fell
        r = 1 / np.maximum(u, 1e-9)
        pos = r[..., None] * (np.cos(phi) * e1 + np.sin(phi) * e2)
        hit = alive & (np.sum((pos - sphere_center)**2, -1) <= sphere_radius**2)
        img[hit] = np.sqrt(1 - RS / r[hit]); alive &= ~hit
    np.seterr(**old)
    return img

if __name__ == "__main__":
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    for ax, d in zip(axes, (4.0, 2.0, 1.2)):
        img = render(np.array([0.0, d, 0.0]), 0.4)
        ax.imshow(img.T, origin="lower", cmap="inferno", vmin=-1, vmax=1, extent=[-6, 6, -6, 6])
        ax.set_title(f"sphere (radius 0.4) at r = {d} r_s")
        print(d, "sphere pixels:", int((img > 0).sum()), "shadow pixels:", int((img < 0).sum()),
              "mean redshift factor: %.3f" % img[img > 0].mean())
    plt.tight_layout(); plt.savefig("sphere_near_horizon.png", dpi=120)
