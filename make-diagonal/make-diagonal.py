import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    v = np.array(v)
    N = len(v)
    res = np.zeros((N, N))
    for i in range(N):
        res[i][i] = v[i]
    return res
    pass