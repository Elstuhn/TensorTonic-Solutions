import numpy as np

def huber_loss(y_true: list, y_pred: list, delta: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    samples = len(y_true)
    total = 0
    for i in range(samples):
        error = abs(y_true[i] - y_pred[i])
        if error <= delta: total += (0.5*(error**2))
        elif error > delta: total += (delta*error - 0.5*(delta**2))

    return total/samples