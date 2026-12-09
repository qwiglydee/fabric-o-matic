from typing import NamedTuple

import numpy as np
from numpy.typing import NDArray


normalize = lambda v: v / np.linalg.norm(v, keepdims=True)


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

    @property
    def elv(self):
        """elevation of curve over the tangent plane"""
        return -self.lat[..., 2]

    @property
    def tng3(self):
        """normalized tangent vector"""
        return normalize(self.flw)

    @property
    def tng2(self):
        """normalized tangent planar vector"""
        return normalize(self.flw[..., :2])

    @property
    def blt3(self):
        """normalized bilateral vector"""
        return normalize(self.lat)

    @property
    def blt2(self):
        """normalized bilateral planar vector"""
        return normalize(self.lat[..., :2])


def full_field(fld, val):
    return np.full(fld.shape + np.shape(val), val)


def save_field(filename, fld):
    with open(filename, "bw") as f:
        np.savez(f, trc=fld.trc, sdf=fld.sdf, lat=fld.lat, flw=fld.flw)


def load_field(filename):
    with open(filename, "br") as f:
        data = np.load(f)
        return Field(trc=data["trc"], sdf=data["sdf"], lat=data["lat"], flw=data["flw"])

def mask_thickness(fld: Field, r: float) -> NDArray[np.bool]:
    """Select only points in proximity of axis"""
    return (np.abs(fld.sdf) < r)[..., -1]