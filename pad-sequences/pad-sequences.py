import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    if not len(seqs): return np.empty((0, 0), dtype=int)

    if not max_len: max_len = max(len(x) for x in seqs)
        
    for index, seq in enumerate(seqs):
        if len(seq) > max_len: seqs[index] = seq[:max_len]
        elif len(seq) < max_len: seq.extend([pad_value]*(max_len-len(seq)))

    return seqs