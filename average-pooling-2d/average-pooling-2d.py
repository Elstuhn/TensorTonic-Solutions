def average_pooling_2d(X: list, pool_size: int) -> list:
    """
    Returns non-overlapping average-pooled windows.
    """
    h = len(X)
    w = len(X[0])
    h_out = h//pool_size
    w_out = w//pool_size
    pooled_map = [[0]*w_out for i in range(h_out)]

    for i in range(h_out):
        for j in range(w_out):
            pooled_map[i][j] = 1/(pool_size**2) * sum([X[i*pool_size+a][j*pool_size+b] for a in range(pool_size) for b in range(pool_size)])

    return pooled_map