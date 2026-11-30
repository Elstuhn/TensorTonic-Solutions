def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    intersect = sum([1 if i in relevant else 0 for i in recommended[:k]])
    return [intersect/k, intersect/len(relevant)]