from collections import defaultdict
def word_count_dict(sentences: list) -> dict:
    """
    Returns a dictionary of token counts.
    """
    result = defaultdict(int)
    for sentence in sentences:
        for word in sentence: result[word] += 1

    return result