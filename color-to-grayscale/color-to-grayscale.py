def color_to_grayscale(image: list) -> list:
    """
    Returns the luminance value of every RGB pixel.
    """
    result = []
    for i in image:
        transformed = []
        for j in i:
            transformed.append(j[0]*0.299+j[1]*0.587+j[2]*0.114)

        result.append(transformed)
    return result