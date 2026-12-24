import math
from collections import defaultdict

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    total = len(y)
    if not total: return 0.0

    col = defaultdict(int)
    for c in y:
        col[c] += 1

    entropy = 0.0
    for value in col.values():
        frac = value / total
        entropy -= (frac * math.log2(frac))

    return entropy