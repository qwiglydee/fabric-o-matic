dots = lambda a1, a2: (a1 * a2).sum(axis=-1)
dot2 = lambda v: (v * v).sum(axis=-1)
crosz = lambda a, b: a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]  # (a × b)_z
norm = lambda v: np.linalg.norm(v, axis=-1, keepdims=True)
normalize = lambda v: v / norm(v)
un2d = lambda nd2d: np.concatenate((nd2d, np.zeros((*nd2d.shape[:-1], 1))), -1)  # append 0s to last dimension
rescl = lambda arr: arr[..., None]  # explicit 1 dimension (shape) -> (shape×1)
descl = lambda arr: arr[..., -1]  # remove explicit dim, expected to be 1
