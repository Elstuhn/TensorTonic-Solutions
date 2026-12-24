import numpy as np

def geometric_pmf_mean(k: list, p: float) -> dict:
    """
    Returns a dictionary with pmf and mean.
    """
    pmf = []
    for i in k:
        pmf.append((1-p)**(i-1) * p)

    return {"pmf": pmf, "mean": 1/p}