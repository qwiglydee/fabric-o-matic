from typing import NamedTuple

import numpy as np
from numpy.typing import NDArray, ArrayLike


class Field(NamedTuple):
    """Struct to hold all the field data
    Dimensions are (H×W×) preserving structure of original sampling lattice
    """

    smp: NDArray  # (H×W×2) original sample points in UV
    trc: NDArray  # (H×W×1) path along curve, =t (num×1), ~= arc length distorted
    pnt: NDArray  # (H×W×dim) or projection closest point
    dsq: NDArray  # (H×W×1) disquance
    flw: NDArray  # (H×W×dim) tangential flow ~ tangent
    sgn: NDArray  # (H×W×1) = ±1 orientation (sign of the distance)

    @property
    def sdist(self) -> NDArray:
        return self.sgn * np.sqrt(self.dsq)

    @property
    def shape(self):
        return self.smp.shape[:-1]

    def __getitem___(self, slice):
        return Field(self.smp[slice], self.trc[slice], self.pnt[slice], self.dsq[slice], self.flw[slice], self.sgn[slice])

    def isfinite(self) -> NDArray[np.bool]:
        """Mask of valid values
        -> (H×W)
        """
        return np.isfinite(self.trc)[..., -1]


def save_field(fld: Field, filename: str):
    np.savez(filename, smp=fld.smp, trc=fld.trc, pnt=fld.pnt, dsq=fld.dsq, flw=fld.flw, sgn=fld.sgn)


def load_field(filename: str):
    data = np.load(filename)
    return Field(smp=data["smp"], trc=data["trc"], pnt=data["pnt"], dsq=data["dsq"], flw=data["flw"], sgn=data["sgn"])


def field_bounds(field: Field, fldmsk: NDArray = None):
    """Reconstructing bounds of a field
    considering cell sizing and missing values
    """
    if fldmsk is None:
        fldmsk = field.isfinite()

    smp = field.smp[fldmsk]
    xx = np.unique(smp[:, 0])
    yy = np.unique(smp[:, 1])
    zz = field.pnt[fldmsk][:, 2]

    xmin, xmax = xx[0], xx[-1]
    xspc = (xmax - xmin) / (field.shape[1] - 1)
    ymin, ymax = yy[0], yy[-1]
    yspc = (ymax - ymin) / (field.shape[0] - 1)
    zmin, zmax = np.min(zz), np.max(zz)

    return xmin - xspc * 0.5, xmax + xspc * 0.5, ymin - yspc * 0.5, ymax + yspc * 0.5, zmin, zmax


def full_field(fld: Field, val: ArrayLike):
    return np.full((*fld.shape, *np.shape(val)), val)


def thickness_mask(fld: Field, r: float) -> NDArray[np.bool]:
    """Select only points close enough to the yarn axis"""
    return (np.isfinite(fld.trc) & (fld.dsq < r * r))[..., -1]
