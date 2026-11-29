import math

import numpy as np

vec = lambda *args: np.array(args)

FIX00 = vec(0.0, 0.0)
FIX11 = vec(1.0, 1.0)


def random_points2d(num: int, beg=FIX00, end=FIX11):
    """Geneates control points from fixed corners (1, 0) (0, 1) and distorted midpoints"""
    xx = np.linspace(beg[0], end[0], num)
    yy = np.linspace(beg[1], end[1], num)

    j = 1.0 / num
    coords = np.stack((xx, yy)).T
    coords[1:-1] += np.random.randn(num - 2, 2) * j
    return coords


def random_points3d(num: int, beg=FIX00, end=FIX11):
    """Geneates control points from fixed corners (1, 0, 0) (0, 1, 0) and distorted midpoints"""
    xx = np.linspace(beg[0], end[0], num)
    yy = np.linspace(beg[1], end[1], num)
    zz = np.zeros(num)

    j = 1.0 / num
    coords = np.stack((xx, yy, zz)).T
    coords[1:-1] += np.random.randn(num - 2, 3) * j
    return coords


def random_spline(subdiv: int = 3, wobble: tuple[float, float, float] = (0.25, 0.25, 0.25), r: float = 1.0):
    """create points for a random wobbling curve
    edge points are on circle around (0,0) with radius `r`,
    wobbling is of range `wobble` from straight path

    => (subdiv×3)
    """
    ang = np.random.uniform(0, math.pi)
    x0 = math.cos(ang) * r
    y0 = math.sin(ang) * r

    xx = np.linspace(x0, -x0, subdiv)
    yy = np.linspace(y0, -y0, subdiv)
    zz = np.zeros(subdiv)
    coords = np.stack((xx, yy, zz)).T
    coords[1:-1] += np.random.randn(subdiv - 2, 3) * wobble
    return coords
