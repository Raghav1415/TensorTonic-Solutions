import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    x = np.asarray(x,dtype=float)
    y = np.asarray(y, dtype = float)
    result=0
    # just to try computation
    for i in range(len(x)):
        result += x[i]*y[i]

    return np.dot(x,y) # one can return float(result) as well using the loop above