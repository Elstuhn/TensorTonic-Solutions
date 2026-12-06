import numpy as np

def gradient_descent_step(values: list, gradients: list, learning_rate: float) -> tuple[list, float]:
    """
    Returns a fresh list of updated values and the predicted objective change.
    """
    stepped = [values[i] - learning_rate * gradients[i] for i in range(len(values))]
    pred_change = sum([(stepped[i] - values[i]) * gradients[i] for i in range(len(values))])

    return (stepped, pred_change)
