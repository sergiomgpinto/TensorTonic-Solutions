import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a float.
    """
    x_arr, y_arr = np.asarray(x, np.float64), np.asarray(y, np.float64)

    return np.linalg.norm(x_arr - y_arr)