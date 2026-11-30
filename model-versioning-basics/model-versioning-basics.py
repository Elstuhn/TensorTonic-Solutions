def compare_timestamp(time1: str, time2: str) -> bool:
    if int(time1[:4]) > int(time2[:4]): return True 
    elif int(time1[:4]) < int(time2[:4]): return False 

    if int(time1[5:7]) > int(time2[5:7]): return True 
    elif int(time1[5:7]) < int(time2[5:7]): return False  

    if int(time1[-2:]) > int(time2[-2:]): return True 
    elif int(time1[-2:]) < int(time2[-2:]): return False 
        
def promote_model(models: list) -> str:
    """
    Returns the model name as a string.
    """
    maxAcc = 0
    lowestLat = 0
    latestTime = 0 
    chosen = ""

    for model in models:
        if model["accuracy"] > maxAcc:
            maxAcc = model["accuracy"]
            lowestLat = model["latency"]
            latestTime = model["timestamp"]
            chosen = model["name"]
            continue 
        elif model["accuracy"] < maxAcc: continue 

        if model["latency"] < lowestLat:
            maxAcc = model["accuracy"]
            lowestLat = model["latency"]
            latestTime = model["timestamp"]
            chosen = model["name"]
            continue 
        elif model["latency"] > lowestLat: continue 

        if compare_timestamp(model["timestamp"], latestTime):
            maxAcc = model["accuracy"]
            lowestLat = model["latency"]
            latestTime = model["timestamp"]
            chosen = model["name"]

    return chosen
            