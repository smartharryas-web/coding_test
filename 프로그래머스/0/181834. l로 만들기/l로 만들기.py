def solution(myString):
    answer = ''
    
    an_ls = list(myString)
    key = ord('l')
    
    for i in myString:
        if ord(i) < key:
            answer += 'l'
        else:
            answer += i
        
    
    return answer