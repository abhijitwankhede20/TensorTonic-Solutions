import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    A = np.array(A)
    rows = A.shape[0]
    sum = 0
    for i in range (rows):
        sum += A[i][i]
    return sum
    pass