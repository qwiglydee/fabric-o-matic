import numpy as np
from numpy.typing import NDArray


def gridspace(xmin: float, xmax: float, xres: int, ymin: float, ymax: float, yres: int):
    """Construc arrays of coords of pixel/cell centers
    within given bounds with given resilution

    (xspace(xres), yspace(xres), gspace(yres×xres×2))
    """
    xrng, yrng = xmax - xmin, ymax - ymin
    xspc, yspc = xrng / xres, yrng / yres

    xspace = np.linspace(xmin, xmax, xres, endpoint=False) + 0.5 * xspc
    yspace = np.linspace(ymin, ymax, yres, endpoint=False) + 0.5 * yspc
    gspace = np.dstack(np.meshgrid(xspace, yspace, indexing="xy"))  # (h×w×2)
    return xspace, yspace, gspace


def linspace_spacing(lspace: NDArray):
    """Reconstructing bounds and spacing from coords
    (lbot, ltop, cnt, spacing)
    """
    lmin = np.min(lspace)
    lmax = np.max(lspace)
    cnt = len(lspace)
    lspc = (lmax - lmin) / (cnt - 1)
    return lmin - 0.5 * lspc, lmax + 0.5 * lspc, cnt, lspc


dot2 = lambda v: (v * v).sum(axis=-1)


def lattice_snap(lattice: NDArray, pick: NDArray):
    """Find closets point on lattice, of any shape and dimension
    (lshape×dim), (dim) => (lshape), (dim)
    """

    dim = min(lattice.shape[-1], pick.shape[-1])
    lattice = lattice[..., :dim]
    pick = pick[..., :dim]

    idx = np.argmin(dot2(lattice - pick))
    idx = np.unravel_index(idx, lattice.shape[:-1])
    return idx, lattice[idx]


def squeeze(gspace: NDArray):
    return gspace.reshape(-1, gspace.shape[-1])
