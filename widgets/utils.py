import numpy as np
from numpy.typing import NDArray


def wrap_tspace(tspace, m: int):
    """Repeat local tspace from [0, 1] to [0, n]
    Return:
        tcycled just repeated tspace
        tglobal adjusted with j augend
        jj integers of indicating cycle

    (×l) -> (×(l*n))
    """
    tcycled = np.tile(tspace, m)
    jj = np.repeat(np.arange(m), len(tspace))  # ids of segments
    tglobal = tcycled + jj
    return tcycled, jj, tglobal


def wrap_cmap(cmap, m: int):
    """Mangle k3d colormap to repeatedly cover spans of [0, 1] of attribute in range [0, m]"""
    cmap = np.array(cmap).reshape(-1, 4)
    cmin, cmax = np.min(cmap[:, 0]), np.max(cmap[:, 0])
    crng = cmax - cmin
    clen = len(cmap)
    cmap = np.column_stack(((cmap[:, 0] - cmin) / crng, cmap[:, 1], cmap[:, 2], cmap[:, 3]))  # range to [0, 1]
    wrapped = np.tile(cmap[:-1, :], (m, 1))
    wrapped[:, 0] += np.repeat(np.arange(m), clen - 1)

    return wrapped, (0, m)


def denanify(arr):
    """Workaround for NaN/Inf in custom_data of k3d drawables"""
    res = arr.copy()
    res[~np.isfinite(arr)] = 987654.321
    return res


def encode_colors(rgb):
    return (np.where(np.isfinite(rgb), rgb, 0) * 255).astype(np.uint32)

    
def pack_colors(rgb: NDArray[np.uint32]):
    return (rgb[:,0]<<16) | (rgb[:,1]<<8) | (rgb[:,2])