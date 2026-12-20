import numpy as np
from numpy.typing import NDArray
import bpy


def save(image: bpy.types.Image, data: NDArray):
    assert len(data.shape) == 3, f"invalid data shape: {data.shape}"
    W, H, chn = data.shape
    assert 1 <= chn <= 4,  "invalid data dimension"
    assert tuple(image.size) == (W, H), "mismatched image size"
    
    fdata = data.astype(np.float16)
    finite = np.isfinite(data).sum(axis=-1, keepdims=True).astype(np.float16)
    if chn == 4:
        pixels = data
    elif chn == 3:
        pixels = np.concat((data, finite), -1)
    else:
        padding = np.zeros((H, W, 3-chn), dtype=np.float16)
        pixels = np.concat((data, padding, finite), -1)
    
    image.pixels = pixels.flatten()


def load(image: bpy.types.Image, chn: int=4) -> NDArray:
    W, H = image.size
    assert 1 <= chn <= 4,  f"invalid data dimension"
    pixels = np.array(image.pixels).reshape((H, W, 4))
    values = pixels[...,:chn]  # HxWxC    
    return values
