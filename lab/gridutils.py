import numpy as np
from numpy.typing import NDArray


def gridspace(res: int, low:float=0.0, high: float=1.0):
    """Square array of (res×res×2) with coords of spaced points"""
    xspace = np.linspace(low, high, res, endpoint=True)
    yspace = np.linspace(low, high, res, endpoint=True)
    return np.dstack(np.meshgrid(xspace, yspace, indexing="xy"))  # (h×w×2)


def gridlattice(res: int, low:float=0.0, high: float=1.0):
    """Square array of (res×res×2) with coords of cell centers"""
    mrg = 0.5 * (high - low) / res
    xspace = np.linspace(low, high, res, endpoint=False) + mrg
    yspace = np.linspace(low, high, res, endpoint=False) + mrg
    return np.dstack(np.meshgrid(xspace, yspace, indexing="xy"))  # (h×w×2)


def grid_ranges(grid: NDArray):
    """Recover xmin, xmax, ymin, ymax"""
    assert grid.shape[-1] == 2
    return (np.min(grid[...,0]), np.max(grid[...,0]), np.min(grid[...,1]), np.max(grid[...,1]))


def grid_spacing(grid: NDArray):
    """Spacing between grid points xspc, yspc"""
    xmin, xmax, ymin, ymax = grid_ranges(grid)
    xres, yres = grid.shape[:-1]
    return (xmax - xmin) / xres, (ymax - ymin) / yres