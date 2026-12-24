import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    sample_count = len(x)
    mean = sum(x)/sample_count
    variance = 1/(sample_count-1) * sum([(x[i]-mean)**2 for i in range(sample_count)])
    std = variance**0.5

    return {"variance": variance, "standard_deviation": std}