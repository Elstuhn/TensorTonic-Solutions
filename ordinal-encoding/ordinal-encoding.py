def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    map_index = {key: value for value, key in enumerate(ordering)}
    return [map_index[inp] for inp in values]