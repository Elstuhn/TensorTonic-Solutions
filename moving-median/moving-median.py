def find_median(x):
    length = len(x)
    if length % 2:
        return x[(length - 1)//2]

    else:
        return (x[(length//2)-1]+x[length//2])/2

def moving_median(values: list, window_size: int) -> list:
    """
    Returns the median of every complete sliding window.
    """
    result = []
    for i in range(window_size-1, len(values)):
        window = values[i-(window_size-1):i+1]
        result.append(find_median(sorted(window)))
        
    return result
