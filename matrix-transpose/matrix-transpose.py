import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A = np.array(A)
    rows, cols = A.shape
    ans = np.zeros((cols, rows), dtype = int)
    for i in range(rows):
        for j in range(cols):
            ans[j][i] = A[i][j]

    return ans
    pass
