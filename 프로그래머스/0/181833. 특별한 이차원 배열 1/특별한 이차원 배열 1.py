def solution(n):
    answer = []
    
    for i in range(n):
        answer.append([0 for _ in range(n)])
    
    for k in range(n):
        answer[k][k] = 1
    
    return answer