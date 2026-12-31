import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    mean_map = {j: [1, X[0][j]] for j in range(len(X[0]))}
    N = len(X)
    
    for row in X[1:]:
        for j, value in enumerate(row):
            mean_map[j][0] += 1
            mean_map[j][1] += value 

    for j in mean_map:
        mean_map[j] = mean_map[j][1]/mean_map[j][0]

    for row in X:
        for j, value in enumerate(row):
            mean = mean_map[j]
            row[j] -= mean 

    X = np.array(X)
    return (X.T @ X) / (N-1)
    