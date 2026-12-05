def jaccard_similarity(set_a: list, set_b: list) -> float:
    """
    Returns the Jaccard similarity of the two item collections.
    """
    intersect = len(set(set_a) & set(set_b))
    set_a.extend(set_b)
    union = len(set(set_a))
    if not union: return 0.0
    return intersect/union