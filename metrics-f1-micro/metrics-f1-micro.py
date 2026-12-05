def f1_micro(y_true: list[int], y_pred: list[int]) -> float:
    """
    Returns the micro-averaged F1 score as a Python float. Rounding to four decimals is optional.
    """
    length = len(y_true)
    tp = sum([1 if y_true[i] == y_pred[i] else 0 for i in range(length)])
    fp_fn = sum([1 if y_true[i] != y_pred[i] else 0 for i in range(length)])
    return (2*tp)/(2*tp + 2*fp_fn)