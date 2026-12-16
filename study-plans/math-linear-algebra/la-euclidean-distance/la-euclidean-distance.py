import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a float.
    """
    X, Y = np.asarray(x, np.float64), np.asarray(y, np.float64)

    return np.sqrt(np.sum((X - Y)**2))