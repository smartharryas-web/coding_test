def solution(myString):
    
    answer = sorted(myString.split('x'))
    
    
    if "" in answer:
        while "" in answer:
            answer.remove("")
    
    return answer