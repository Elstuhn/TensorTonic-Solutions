import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    result = []
    for i in range(len(A[0])):
        result.append([A[j][i] for j in range(len(A))])

    return result
