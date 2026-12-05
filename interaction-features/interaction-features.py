def interaction_features(X: list) -> list:
    """
    Returns original features followed by unique pairwise products.
    """
    result = []
    for k in range(len(X)):
        row = list(X[k])
        for i in range(len(X[k])):
            for j in range(len(X[k])):
                if(i<j):
                    row.append(X[k][i]*X[k][j])
        result.append(row)
    return result