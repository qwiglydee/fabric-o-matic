from pathlib import Path
import numpy as np

from lab.field import Field

DATADIR = Path("../var")


def save_spline(filename, segments):
    np.save(DATADIR / f"{filename}.spl.npy", segments)


def load_spline(filename):
    return np.load(DATADIR / f"{filename}.spl.npy")
    

def save_proj(filename, prjmap, dsqmap, elvmap):
    np.savez(
        DATADIR / f"{filename}.prj",
        prj=prjmap,
        dsq=dsqmap,
        elv=elvmap
    )


def load_proj(filename):
    data = np.load(DATADIR / f"{filename}.prj.npz")
    return data['prj'], data['dsq'], data['elv']


def save_field(filename, field: Field):
    np.savez(
        DATADIR / f"{filename}.fld",
        trc=field.trc,
        sdf=field.sdf,
        lat=field.lat,
        flw=field.flw
    )


def load_field(filename):
    data = np.load(DATADIR / f"{filename}.fld.npz")
    return Field(data['trc'], data['sdf'], data['lat'], data['flw'])    