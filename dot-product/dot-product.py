import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    return sum([x[i]*y[i] for i in range(len(x))])