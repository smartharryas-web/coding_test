def solution(arr, k):
    answer = []
    rep = 0
    
    for i in arr:
        if i not in answer:
            answer.append(i)
        if len(answer) == k:
            break
            
    if len(answer) < k:
        while len(answer) != k:
            answer.append(-1)
    
    return answer