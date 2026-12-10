import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    X = np.asarray(X)
    mean = np.mean(X,axis=0)
    centered = X - mean

    cov = (np.transpose(centered) @ centered)/(X.shape[0]-1)
    return cov