from collections import defaultdict
def frequency_encoding(values: list) -> list:
    """
    Returns the relative frequency of every input value.
    """
    total = len(values)
    count = defaultdict(int)
    for val in values:
        count[val] += 1

    for val in count:
        count[val] /= total 

    return [count[val] for val in values]