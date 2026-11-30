import numpy as np

def percentiles(x: list, q: list) -> np.ndarray:
    """
    Returns a NumPy array of percentiles.
    """
    result = []
    for i in q:
        result.append(np.percentile(x, i))

    return np.array(result)