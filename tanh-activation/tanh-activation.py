import numpy as np

def element_tanh(i: int) -> float:
    return (np.e**i - np.e**(-i))/(np.e**i + np.e**(-i))

def tanh(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    return element_tanh(np.array(x))