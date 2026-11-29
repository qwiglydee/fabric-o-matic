import numpy as np
from numpy.typing import NDArray

dots = lambda a1, a2: (a1 * a2).sum(axis=-1)

normalize = lambda vecarr: vecarr / np.linalg.norm(vecarr, axis=-1, keepdims=True)


def combine_normaps(nmap1: NDArray, nmap2: NDArray):
    x1_ = nmap1[..., 0]
    y1_ = nmap1[..., 1]
    z1_ = nmap1[..., 2] + 1.0
    n1_ = np.dstack((x1_, y1_, z1_))
    x2_ = -nmap2[..., 0]
    y2_ = -nmap2[..., 1]
    z2_ = nmap2[..., 2]
    n2_ = np.dstack((x2_, y2_, z2_))
    cmb = n1_ * (dots(n1_, n2_) / z1_)[..., None] - n2_
    return normalize(cmb)
