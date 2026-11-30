import numpy as np

def apply(x, alpha):
    return x*alpha if x<0 else x

def leaky_relu(x: list | float, alpha: float = 0.01) -> np.ndarray:
    """
    Returns elementwise Leaky ReLU values as a NumPy array matching the input shape.
    """
    vec_func = np.vectorize(apply)
    return vec_func(x, alpha)