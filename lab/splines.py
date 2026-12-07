# bezier localized splines utils
# from lab/splines.ipynb
import numpy as np
from numpy.typing import ArrayLike, NDArray

Vec = NDArray


def powers2(t: ArrayLike):
    """The power basis [t^0, t^1, t^2]
    Works for single sample or sample space
    (dim) -> (dim×3)
    () -> (×3)
    """
    return np.stack((np.ones_like(t), t, np.square(t)), axis=-1)


def beziel_basis(c1: Vec | NDArray, c2: Vec | NDArray, c3: Vec | NDArray) -> tuple[NDArray, NDArray, NDArray]:
    """Construct the parabolic basis vectors"""
    va = c3 + c1 - 2 * c2
    vt = c3 - c1
    ca = c2 + 0.25 * va
    return ca, vt, va


def beziel_matrix(c1: Vec | NDArray, c2: Vec | NDArray, c3: Vec | NDArray) -> NDArray:
    """Calculate premultiplied MC matrix for segments
    m = number of segments (size of control points arrays)
    
    (m × dim) (m × dim) (m × dim) -> 2× (m × 3 × dim)
    """
    ca, vt, va = beziel_basis(c1, c2, c3)
    return np.stack((ca, vt, va), -2)


def beziel_dt(M: NDArray):
    """Rearrange matrix for use in derivative"""
    return np.stack((M[...,1,:], 2*M[...,2,:], np.zeros((M.shape[0], 3))), axis=-2)


def spline2(M: NDArray, t: float | NDArray):
    """Generic spline degree 2 t-sampler
    (some×3×dim) (some×1) -> (some×dim) 
    """
    return powers2(t) @ M


def beziel2(M: NDArray, t: float | NDArray):
    """Generic beziel degree 2 t-sampler with t fix
    (some×3×dim) (some×1) -> (some×dim) 
    """
    return powers2(t - 0.5) @ M   


def beziefy_spline(controls: NDArray) -> tuple[NDArray, NDArray, NDArray]:
    """Split array of points into arays of bezier segment controls 
    Return: arrays of c1, c2, c3 for all segments

    n points -> m segments
    m = n - 2

    (n×dim) -> (m×dim),(m×dim),(m×dim)
    """
    n = controls.shape[0]
    p1 = controls[0 : n - 2]
    p2 = controls[1 : n - 1]
    p3 = controls[2 : n - 0]
    return (p1 + p2) * 0.5, p2, (p2 + p3) * 0.5