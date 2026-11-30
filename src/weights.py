import numpy as np

def long_only(raw):
    # clip negative weights to zero and rescale to sum to 1 (1/N if nothing is left)
    w = np.clip(raw, 0, None)
    if w.sum() == 0:
        return np.full(len(raw), 1 / len(raw))
    return w / w.sum()

    return w / w.sum()
def equal_weight(n: int) -> np.ndarray:
    # create a 1D np array of length n, with each element = 1/n
    return np.full(n, 1/n)

def min_variance(S: np.ndarray) -> np.ndarray: # S = covariance matrix
    return long_only(np.linalg.solve(S, np.ones(len(S))))

def max_sharpe(S: np.ndarray, mu: np.ndarray) -> np.ndarray:
    return long_only(np.linalg.solve(S, mu))

def shrink(S: np.ndarray, delta: float) -> np.ndarray:
    return delta * np.diag(np.diag(S)) + (1-delta) * S