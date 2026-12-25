def solution(arr):
    answer = 0
    n = len(arr[0])
    
    for i in range(1, n):
        for k in range(i):
            if arr[i][k] != arr[k][i]:
                return 0
    return 1