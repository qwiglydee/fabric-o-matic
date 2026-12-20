import numpy as np
from numpy.typing import NDArray, ArrayLike
Vec = ArrayLike

import bpy

def numpyfy(spline: bpy.types.Spline) -> NDArray:
    """Convert blender spline into array of numpy points"""
    return np.array([p.co[:3] for p in spline.points])


def beziefy(controls: ArrayLike) -> tuple[NDArray, NDArray, NDArray]:
    """Split array of points into arays of bezier segment controls 
    Return: arrays of c1, c2, c3 for all segments

    n points -> m segments
    m = n - 2

    (n×dim) -> (m×dim),(m×dim),(m×dim)
    """
    n = len(controls)
    p1 = np.array(controls[0 : n - 2])
    p2 = np.array(controls[1 : n - 1])
    p3 = np.array(controls[2 : n - 0])
    return (p1 + p2) * 0.5, p2, (p2 + p3) * 0.5


def powers2(t: ArrayLike):
    """The power basis [t^0, t^1, t^2]
    Works for single sample or sample space
    (dim) -> (dim×3)
    () -> (×3)
    """
    return np.stack((np.ones_like(t), t, np.square(t)), axis=-1)


def basis(c1: Vec | NDArray, c2: Vec | NDArray, c3: Vec | NDArray) -> tuple[NDArray, NDArray, NDArray]:
    """Construct the parabolic basis vectors"""
    va = c3 + c1 - 2 * c2
    vt = c3 - c1
    ca = c2 + 0.25 * va
    return ca, vt, va


def matrix(c1: Vec | NDArray, c2: Vec | NDArray, c3: Vec | NDArray) -> NDArray:
    """Calculate premultiplied MC matrix for segments
    m = number of segments (size of control points arrays)
    
    (m × dim) (m × dim) (m × dim) -> 2× (m × 3 × dim)
    """
    ca, vt, va = basis(c1, c2, c3)
    return np.stack((ca, vt, va), -2)


def matrix_dt(M: NDArray):
    """Rearrange matrix for use in derivative"""
    return np.stack((M[...,1,:], 2*M[...,2,:], np.zeros((M.shape[0], 3))), axis=-2)


def spline(tspace: float | NDArray, matrices: NDArray):
    """Beziel sampler with outer broadcasting.   
    The tspace applied to all matrices in array.
    Assuming local t in [-.5, +.5]
    
    (t×) m×3×dim) -> (m×t×dim) 
    """
    return powers2(tspace) @ matrices


def batch(matrices: NDArray, tarray: NDArray):
    """Beziel sampler with batch boadcasting.
    The values from tarray applied to matrices pair-wise.
    Assuming local t in [-.5, +.5]
    
    (whatever×3×dim) (whatever×1) -> (whatever×dim)
    """
    ttt = powers2(tarray)
    return (ttt[...,None,:] @ matrices).squeeze(-2)
