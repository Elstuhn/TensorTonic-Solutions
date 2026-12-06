def weighted_moving_average(values: list, weights: list) -> list:
    """
    Returns the weighted average of every complete window.
    """
    window_length = len(weights)
    weight_sum = sum(weights)
    return [sum([values[i+j]*weights[j] for j in range(window_length)])/weight_sum for i in range(len(values)-window_length+1)]