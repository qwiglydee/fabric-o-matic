import numpy as np
from numpy.typing import NDArray


def powers(d: int, t: float) -> NDArray:
    """Calc power basis t^0, t^1 ... t^d incuding 0
    => (d+1)
    """
    return np.power(t, np.arange(d + 1))


def powersnp(d: int, t: NDArray) -> NDArray:
    """Calc power basis t^0, t^1 ... t^d
    => (d+1×num)
    """
    return np.power(t[:, None], np.arange(d + 1))


def powers2(t: NDArray):
    """power basis [1, t, t^2]
    any shape
    => (tshape×3)
    """
    return np.stack([np.ones(np.shape(t)), t, np.square(t)], axis=-1)


def spline2(M: NDArray, t: float | NDArray):
    """Quadratic spline with precalculated power-based matrix

    (3×dim), (tshape) -> (tshape×dim)
    """
    return powers2(t) @ M  # tshape×3 @ 3×dim => tshape×dim
