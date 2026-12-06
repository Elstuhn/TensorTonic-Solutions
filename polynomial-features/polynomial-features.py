def polynomial_features(values: list, degree: int) -> list:
    """
    Returns powers from zero through degree for every value.
    """
    return [[value**i for i in range(degree+1)] for value in values]