import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    N = len(X)
    D = len(X[0])
    mean = [0]*D

    for row in X:
        for j, value in enumerate(row):
            mean[j] += value 

    mean = [i / N for i in mean]

    for row in X:
        for j, value in enumerate(row):
            row[j] -= mean[j]

    X = np.array(X)
    return (X.T @ X) / (N-1)