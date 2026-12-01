import numpy as np
from collections import defaultdict

def bag_of_words_vector(tokens: list, vocab: list) -> np.ndarray:
    """
    Returns a NumPy array with length len(vocab).
    """
    countmap = defaultdict(int)
    for token in tokens:
        countmap[token] += 1

    for index, word in enumerate(vocab):
        vocab[index] = countmap[word]

    return vocab
    

