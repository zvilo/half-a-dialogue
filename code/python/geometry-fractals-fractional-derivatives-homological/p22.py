# Half a Dialogue: The Art of Learning with AI (Zvi Lotker)
# Dialogue: Fractals, Fractional Derivatives, and Homological Theory  [geometry-fractals-fractional-derivatives-homological], prompt 22
# Full dialogue: https://claude.ai/artifact/Sqyjsvh652rtbC8rc1DyRH#geometry-fractals-fractional-derivatives-homological-p22
# Status: Run in Python 3 (numpy/scipy/matplotlib/networkx); output shown in the dialogue.
# Code as printed in the dialogue; some snippets continue a program shown earlier in the same dialogue.

# requires: numpy, scipy, astropy  (pip install astropy)
import numpy as np, glob
from astropy.io import fits
from scipy import ndimage

def load_br(path):
    with fits.open(path) as h:
        data = h[1].data if h[0].data is None else h[0].data
    return np.nan_to_num(data.astype(float))   # HMI synoptic maps are already in sine-latitude

def boxdim(mask, sizes=(2, 4, 8, 16, 32)):
    H, W = mask.shape
    counts = []
    for s in sizes:
        h, w = H // s * s, W // s * s
        m = mask[:h, :w].reshape(h // s, s, w // s, s).any(axis=(1, 3))
        counts.append(m.sum())
    slope = np.polyfit(np.log(sizes), np.log(counts), 1)[0]
    return -slope

def analyse(path, b0=50, smooth=2, lat_cut=0.966):         # sin(75 deg) ~ 0.966
    B = ndimage.gaussian_filter(load_br(path), smooth)
    mu = np.linspace(-1, 1, B.shape[0])
    B = B[np.abs(mu) < lat_cut]
    S = B > 0
    pil = (S != np.roll(S, 1, 0)) | (S != np.roll(S, 1, 1))
    strong = np.abs(B) > b0
    npos = ndimage.label(S)[1]; nneg = ndimage.label(~S)[1]
    return dict(dim_pil=boxdim(pil), dim_strong=boxdim(strong),
                frac_strong=strong.mean(), n_pos=npos, n_neg=nneg)

for f in sorted(glob.glob("hmi.Synoptic_Mr_720s.*.fits")):
    print(f, analyse(f))
