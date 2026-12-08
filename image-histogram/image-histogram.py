from collections import defaultdict

def image_histogram(image: list) -> list:
    """
    Returns a list of intensity and count pairs.
    """
    count_map = defaultdict(int)
    for row in image:
        for pixel in row:
            count_map[pixel] += 1

    
    result = sorted(count_map.items(), key=lambda item: item[0])
    return [list(i) for i in result]