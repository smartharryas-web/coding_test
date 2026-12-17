def solution(arr, flag):
    answer = []
    
    for idx, i in enumerate(arr):
        if flag[idx] == True:
            for _ in range(2*i):
                answer.append(i)
        elif flag[idx] == False:
            for _ in range(i):
                answer.pop()    
    return answer