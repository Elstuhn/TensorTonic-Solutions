def ema(t: int, x: list, alpha: float, result: list) -> float:
    if not t: 
        result.append(x[0])
        return x[0]
    
    value = alpha * x[t] + (1-alpha) * ema(t-1, x, alpha, result)
    result.append(value)
    return value
        
def exponential_moving_average(values: list, alpha: float) -> list:
    """
    Returns the exponential moving average at every position.
    """
    result = []
    ema(len(values)-1, values, alpha, result)

    return result