def solution(arr, n):
    if len(arr) % 2 == 1:
        for idx, i in enumerate(arr):
            if idx % 2 == 0:
                arr[idx] += n
    else:
        for idx, i in enumerate(arr):
            if idx % 2 == 1:
                arr[idx] += n
                
    return arr