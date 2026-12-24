from collections import defaultdict
def mean_rating_imputation(ratings_matrix: list, mode: str) -> list:
    """
    Returns a copy with missing ratings replaced by user or item means.
    """
    result = []
    row_length = len(ratings_matrix[0])
    if mode == "user":
        for row in ratings_matrix:
            total = 0 
            count = 0 
            for rating in row:
                total += 1 if rating else 0 
                count += rating 

            mean = count/total if total else 0.0
            result.append([row[i] if row[i] else mean for i in range(row_length)])

    else:
        count = defaultdict(lambda: [0, 0])
        for row in ratings_matrix:
            for index, value in enumerate(row):
                count[index][0] += 1 if value else 0 
                count[index][1] += value 
                
        mean = defaultdict(int)
        for index in count:
            mean[index] = count[index][1]/count[index][0] if count[index][0] else 0.0
            
        for row in ratings_matrix:
            result.append([row[i] if row[i] else mean[i] for i in range(row_length)])

    return result
            