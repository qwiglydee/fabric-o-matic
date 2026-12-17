"""Utilities to convert matplotlib colormaps for k3d"""
import numpy as np

CMEPS = 1.0/512 # unnoticeable gradient value


def k3dify_colmap(cmap):
    """K3Dify gradiental colormap, adding epsilon-0 for missing values"""
    colors = np.array(cmap.colors)
    colors = np.concat(([[0, 0, 0]], colors[:,:3]), 0)
    cspace = np.linspace(0.0, 1.0, len(colors)-1)
    cspace += CMEPS
    cspace = np.append([0], cspace)
    
    return np.concat((cspace[..., None], colors), -1)


def k3dify_catmap(cmap, N:int):
    """K3Dify discrente colormap for N categories [1..N], adding epsilon-0 for missing values"""
    colors = np.array(cmap.colors)
    colors = np.concat(([[0, 0, 0]], colors[:N,:3]))
    cspace = np.linspace(0.0, N+1, N+2)
    cspace=np.repeat(cspace, 2)[1:-1]
    cspace[1::2] -= CMEPS
    colors=np.repeat(colors, 2, 0) 
    return np.concat((cspace[..., None], colors), -1)


def k3dify_cycmap(cmap, M: int):
    """K3Dify cyclic colormap for M loops"""
    N = cmap.N
    colors = np.array(cmap.colors)
    colors = np.concat((np.tile(colors[:-1,:3], (M, 1)), [colors[-1,:3]]))
    cspace = np.concat((np.linspace(0.0, M, M*(N-1), endpoint=False) / M, [1.0]))
    return np.concat((cspace[..., None], colors), -1)