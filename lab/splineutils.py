import math

import numpy as np
from numpy.typing import NDArray
from numpy.random import rand as ndrand

Vec = NDArray
vec = lambda *args: np.array(args)
normalize = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)


def random_radial(subdiv: int = 2, ang: float = None):
    """Generate diametrally placed 3d points with r=1 z=0 and random angle
    order is approx Y-forward
    n = subdiv + 1 points
    
    -> (n × 3)
    """
    if ang is None:
        ang = np.random.uniform(0, math.pi)
    dx = math.cos(ang)
    dy = math.sin(ang)
    n = subdiv + 1
    return np.column_stack((np.linspace(-dx, dx, n), np.linspace(-dy, dy, n), np.zeros(n)))


def subdivide_points(edge1: Vec, edge2: Vec, subdiv: int=2):
    n = subdiv + 1
    return np.column_stack((np.linspace(edge1[0], edge2[0], n), np.linspace(edge1[1], edge2[1], n), np.zeros(n)))    


def wobble_points(points: NDArray, wobblat: float, wobblup: float, wobdiff: float):
    """Distort inbound points by random offset
    wobblat: max of lateral offset
    wobblup: max of vertical offset
    wobdiff: max amount of rendomdirectional offset (incr risk of tangling)
    """
    dir = normalize(points[-1, :2] - points[0, :2])
    lat = vec(dir[1], -dir[0] , 0) * wobblat
    vup = vec(0, 0, 1) * wobblup
    vbr = vec(1, 1, 0) * wobdiff

    m = points.shape[0] - 2

    rnd = lambda *dims: ndrand(*dims) * 2 - 1
    
    return points + np.concat((
        [np.zeros(3)],
        lat * rnd(m, 1) + vup * rnd(m, 1) + vbr * rnd(m, 3),
        [np.zeros(3)],
    ))

def random_spline(subdiv: int, wobblat: float = .5, wobblup: float = .25, wobdiff: float = 0.0, ang: float=None):
    """Generate random diameter-placed wobbly spline points without entangling"""
    return wobble_points(random_radial(subdiv, ang), wobblat, wobblup, wobdiff)
