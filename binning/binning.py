def binning(values: list, num_bins: int) -> list:
    """
    Returns the equal-width bin index of every value.
    """
    w = (max(values)-min(values))/num_bins
    
    if not w: return [0 for i in range(len(values))]
    minVal = min(values)
    return [min((i-minVal)//w, num_bins-1) for i in values]