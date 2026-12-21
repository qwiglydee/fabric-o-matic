from typing import NamedTuple

import numpy as np
from numpy.typing import NDArray


normalize = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)


class Field(NamedTuple):
    """All relevant projection data
    Relative to closest projection point on curve.

    Doesn't contain any original coords.
    Should maintain shape of the sampling grid.

    Scalar values should be explicitely of (×1)
    Singular fields should beexplicedely of (1×)
    """

    trc: NDArray
    """(×1) parametric arc distance along the curve"""

    sdf: NDArray
    """(×1) signed distance along lateral direction"""

    lat: NDArray
    """(×3) (unnormalized) lateral vector from curve to sample"""

    flw: NDArray
    """(×3) (unnormalized) tangential vector forward of curve"""

    @property
    def shape(self):
        return self.trc.shape[:-1]

    def isfinite(self):
        """HxW mask"""
        return np.isfinite(self.trc)[...,-1]


def full_field(fld, val):
    return np.full(fld.shape + np.shape(val), val)


def mask_thickness(fld: Field, r: float) -> NDArray[np.bool]:
    """Select only points in proximity of axis"""
    return (np.abs(fld.sdf) < r)[..., -1]
