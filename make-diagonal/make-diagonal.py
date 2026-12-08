import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    diag = [[0 for i in range(len(v))] for j in range(len(v))]
    
    for i in range(len(v)):
        diag[i][i] = v[i]

    return np.array(diag)