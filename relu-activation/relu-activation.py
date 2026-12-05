import numpy as np

def apply(x):
    return max(0, x)

def relu(x) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    apply_fn = np.vectorize(apply, otypes=[float])
    return apply_fn(x)