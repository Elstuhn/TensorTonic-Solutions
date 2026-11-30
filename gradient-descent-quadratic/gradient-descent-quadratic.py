def gradient(x, a, b):
    return 2*a*x + b

def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    for _ in range(steps):
        x0 = x0 - gradient(x0, a, b) * lr
        
    return x0
    