def catalog_coverage(recommendations: list, n_items: int) -> float:
    """
    Returns the fraction of catalog items that were recommended.
    """
    if not n_items: return 0.0
    return len({item for sublist in recommendations for item in sublist})/n_items