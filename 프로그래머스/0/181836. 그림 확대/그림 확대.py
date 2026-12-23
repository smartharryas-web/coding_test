def solution(picture, k):
    answer = []
    temp = ''
    
    for i in picture:
        for _ in range(k):
            for im in i:
                temp += im * k
            answer.append(temp)
            temp = ''
            
    return answer