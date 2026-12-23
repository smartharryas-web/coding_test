def solution(date1, date2):
    answer = 0
    
    for i in zip(date1, date2):
        if i[0] < i[1]:
            answer = 1
            break
        elif i[0] > i[1]:
            break
        
        
    return answer