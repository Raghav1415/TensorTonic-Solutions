import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    matrix = np.asarray(matrix,dtype=float)
    eigen_values = np.sort(np.linalg.eigvals(matrix).real)
    return np.asarray(eigen_values,dtype=float)
    