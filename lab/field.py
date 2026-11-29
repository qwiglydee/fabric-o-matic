from typing import NamedTuple

import numpy as np
from numpy.typing import NDArray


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


def save_field(fld: Field, filename: str):
    np.savez(filename, smp=fld.smp, trc=fld.trc, pnt=fld.pnt, dsq=fld.dsq, flw=fld.flw, sgn=fld.sgn)


def load_field(filename: str):
    data = np.load(filename)
    return Field(smp=data["smp"], trc=data["trc"], pnt=data["pnt"], dsq=data["dsq"], flw=data["flw"], sgn=data["sgn"])
