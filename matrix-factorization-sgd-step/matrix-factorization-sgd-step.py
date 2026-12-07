import numpy as np

def matrix_factorization_sgd_step(U: list, V: list, r: float, lr: float, reg: float) -> list:
    """
    Returns the updated user and item vectors in a two-item list.
    """
    U = np.array(U)
    V = np.array(V)
    e = r - U @ V
    ui = [U[i] + lr * (e * V[i] - reg * U[i]) for i in range(len(U))]
    vi = [V[i] + lr * (e * U[i] - reg * V[i]) for i in range(len(V))]
    return [ui, vi]
