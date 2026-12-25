def solution(arr):
    answer = [[]]
    
    max_length = []
    
    max_length.append(len(arr))
    
    for i in arr:
        max_length.append(len(i))
    
    max_len = max(max_length)
    
    
    while len(arr) < max_len:
        arr.append([0] * max_len)
    
    for i in arr:
        while len(i) < max_len:
            i.append(0)
    
    return arr