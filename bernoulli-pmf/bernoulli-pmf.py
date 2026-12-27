import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    pmf = [1-p if not i else p for i in x]
    return {"pmf": pmf, "mean": p, "variance": p*(1-p)}