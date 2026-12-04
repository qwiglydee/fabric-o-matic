import math

import numpy as np
from numpy.typing import NDArray

vec = lambda *args: np.array(args)
normalize = lambda v: v / np.sqrt(np.sum(v * v, axis=-1))


def random_radial(subdiv: int = 2):
    """Generate random radially placed points with r=1 z=0
    The order is approximately Y-forward
    -> (subdiv+1 × 3)
    """
    ang = np.random.uniform(0, math.pi)
    dx = math.cos(ang)
    dy = math.sin(ang)
    n = subdiv + 1
    return np.column_stack((np.linspace(-dx, dx, n), np.linspace(-dy, dy, n), np.zeros(n)))


def wobble_points(points: NDArray, wlat: float = 1.0, wz: float = 1.0):
    """Distort middle points by random lateral and z-vertical offset"""
    dir = normalize(points[-1] - points[0])
    lat = vec(dir[1] * wlat, -dir[0] * wlat, 0)
    vup = vec(0, 0, wz)

    m = points.shape[0] - 2

    rnd = np.random.rand(m, 2) * 2 - 1.0

    off = np.concat((
        [np.zeros(3)],
        rnd[:, 0, None] * lat + rnd[:, 1, None] * vup,
        [np.zeros(3)],
    ))

    return points + off


def random_spline(subdiv: int, wlat: float = 0.5, wz: float = 0.25):
    return wobble_points(random_radial(subdiv), wlat, wz)
