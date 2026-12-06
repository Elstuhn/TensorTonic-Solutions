def ema(t: int, values: list, alpha: float, result: list):
    if not t: 
        result.append(values[0])
        return values[0]

    value = alpha * values[t] + (1-alpha) * ema(t-1, values, alpha, result)
    result.append(value)
    return value

def exponential_moving_average(values: list, alpha: float) -> list:
    """
    Returns the exponential moving average at every position.
    """
    result = []
    ema(len(values)-1, values, alpha, result)
    return result