import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    matrix=np.asarray(A,dtype=float)
    size = matrix.shape[0]
    augumented = np.concatenate((matrix.copy(),np.eye(size)),axis=1)
    for column in range(size):
        pivot = column + np.argmax(np.abs(augumented[column:, column]))
        if(abs(augumented[pivot,column]))<1e-12:
            return None
        augumented[[column, pivot]] = augumented[[pivot, column]]
        augumented[column] /= augumented[column, column]
        for row in range(size):
            if row != column:
                augumented[row] -= augumented[row, column] * augumented[column]
    return augumented[:, size:]