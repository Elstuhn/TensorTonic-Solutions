def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """
    result = []
    for word in tokens:
        if word not in stopwords: result.append(word)
            
    return result