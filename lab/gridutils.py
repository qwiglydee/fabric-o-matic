import numpy as np
from numpy.typing import NDArray


def gridspace(res: int, low:float=0.0, high: float=1.0):
    """Square array of (res×res×2) with coords of spaced points"""
    xspace = np.linspace(low, high, res, endpoint=True)
    yspace = np.linspace(low, high, res, endpoint=True)
    return np.dstack(np.meshgrid(xspace, yspace, indexing="xy"))  # (h×w×2)
    
def gridlattice(res: int, low:float=0.0, high: float=1.0):
    """Square array of (res×res×2) with coords of cell centers"""
    mrg = 0.5 * (high - low) / res
    xspace = np.linspace(low, high, res, endpoint=False) + mrg
    yspace = np.linspace(low, high, res, endpoint=False) + mrg
    return np.dstack(np.meshgrid(xspace, yspace, indexing="xy"))  # (h×w×2)
