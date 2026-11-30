def top_k_recommendations(scores: list, rated_indices: list, k: int) -> list:
    """
    Returns the highest-scoring unrated item indices.
    """
    filtered = []
    for index, score in enumerate(scores):
        if index in rated_indices: continue 
        filtered.append((score, index))

    filtered_sorted = sorted(filtered, key=lambda x: (-x[0], x[1]))
    return [filtered_sorted[i][1] for i in range(k)]