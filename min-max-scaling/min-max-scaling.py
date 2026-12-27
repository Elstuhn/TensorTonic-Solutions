def min_max_scaling(data: list) -> list:
    """
    Returns each data column scaled to the range from 0 through 1.
    """
    minmax_hashmap = {j: [data[0][j], data[0][j]] for j in range(len(data[0]))}
    for row in data[1:]:
        for j, value in enumerate(row):
            min_, max_ = minmax_hashmap[j]
            if value < min_: minmax_hashmap[j][0] = value
            if value > max_: minmax_hashmap[j][1] = value 
    
    for row in data:
        for j in range(len(data[0])):
            min_, max_ = minmax_hashmap[j]
            if not (max_-min_):
                row[j] = 0
                continue 
                
            row[j] = (row[j]-min_)/(max_-min_)

    return data