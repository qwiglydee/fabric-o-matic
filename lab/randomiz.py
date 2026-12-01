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


def random_spline(subdiv: int = 2, wbr: tuple[float, float] = (0.5, 0.25)):
    """Generate points for random non-twisting spline
    edge points are on circle around (0,0) with radius 1,
    wobbling is of range `wbl` from straight path

    => (subdiv+1 × 3)
    """
    ang = np.random.uniform(0, math.pi)
    dx = math.cos(ang)
    dy = math.sin(ang)
    wbl = np.array((dy * wbr[0], -dx * wbr[0], 0))  # perpendicular to line
    wup = np.array((0, 0, wbr[1]))

    n = subdiv + 1
    coords = np.column_stack((np.linspace(-dx, dx, n), np.linspace(-dy, dy, n), np.zeros(n)))
    coords[1:-1] += np.random.randn(n - 2, 1) * wbl + np.random.randn(n - 2, 1) * wup
    return coords
