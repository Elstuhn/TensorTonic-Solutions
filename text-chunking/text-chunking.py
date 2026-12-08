def text_chunking(tokens: list, chunk_size: int, overlap: int) -> list:
    """
    Returns fixed-size token chunks with the requested overlap.
    """
    if not len(tokens): return []
        
    if chunk_size > len(tokens):
        return [tokens]

    index = 0
    result = []
    while index + chunk_size <= len(tokens):
        result.append([tokens[index+i] for i in range(chunk_size)])
        index += (chunk_size - overlap)

    return result