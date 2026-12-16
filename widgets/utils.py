import numpy as np
from numpy.typing import NDArray

def denanify(arr):
    """Workaround for NaN/Inf in custom_data of k3d drawables"""
    res = arr.copy()
    res[~np.isfinite(arr)] = 987654.321
    return res