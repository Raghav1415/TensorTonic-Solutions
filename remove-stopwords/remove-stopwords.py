def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """
    removed = []
    for token in tokens:
        if token not in stopwords:
            removed.append(token)

    return removed
        