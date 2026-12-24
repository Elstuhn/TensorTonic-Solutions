from collections import defaultdict

def majority_classifier(y_train: list, X_test: list) -> np.ndarray:
    """
    Returns a one-dimensional NumPy array.
    """
    count = defaultdict(int)
    for label in y_train:
        count[label] += 1

    max_ = 0
    cur = 0
    for label in count:
        if count[label] > max_: 
            cur = label 
            max_ = count[label]

    return [cur] * len(X_test)