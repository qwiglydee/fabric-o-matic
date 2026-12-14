import numpy as np
from numpy.typing import NDArray


def gridspace(xres: int, yres: int = 0):
    """Grid (yres × xres × 2) of spaced points with coords in range 0.0 to 1.0"""
    if not yres:
        yres = xres
    xspace = np.linspace(0.0, 1.0, xres, endpoint=True)
    yspace = np.linspace(0.0, 1.0, yres, endpoint=True)
    return np.dstack(np.meshgrid(xspace, yspace, indexing="xy"))  # (h×w×2)


def gridlattice(xres: int, yres: int = 0):
    """Grid (yres × xres × 2) of spaced points with coords in range 0.0 to 1.0 in centers of grid cells"""
    if not yres:
        yres = xres
    xmrg = 0.5 / xres
    ymrg = 0.5 / yres
    xspace = np.linspace(0.0, 1.0, xres, endpoint=False) + xmrg
    yspace = np.linspace(0.0, 1.0, yres, endpoint=False) + ymrg
    return np.dstack(np.meshgrid(xspace, yspace, indexing="xy"))  # (h×w×2)


def grid_ranges(grid: NDArray):
    """Recover xmin, xmax, ymin, ymax"""
    assert grid.shape[-1] == 2
    return (np.min(grid[..., 0]), np.max(grid[..., 0]), np.min(grid[..., 1]), np.max(grid[..., 1]))


def grid_spacing(grid: NDArray):
    """Recover spacing between grid points xspc, yspc"""
    xmin, xmax, ymin, ymax = grid_ranges(grid)
    xres, yres = grid.shape[:-1]
    return (xmax - xmin) / xres, (ymax - ymin) / yres
