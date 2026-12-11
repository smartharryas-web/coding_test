def solution(myString):
    answer = []
    
    k = myString.split('x')
    
    for i in k:
        answer.append(len(i))
    
    return answer