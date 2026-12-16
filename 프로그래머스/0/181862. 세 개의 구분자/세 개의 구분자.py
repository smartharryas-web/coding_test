def solution(myStr):
    answer = []
    
    temp = 0
    
    for idx, i in enumerate(myStr):
        if i in ('a', 'b', 'c'):
            if myStr[temp:idx] != "":
                answer.append(myStr[temp:idx])
            temp = idx + 1
        
        if idx == len(myStr)-1:
            if myStr[temp:idx+1] != "":
               answer.append(myStr[temp:idx+1])
    
    
    if answer == []:
        answer.append('EMPTY')
    
    return answer