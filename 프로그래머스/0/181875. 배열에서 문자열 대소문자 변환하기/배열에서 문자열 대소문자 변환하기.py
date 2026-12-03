def solution(strArr):
    answer = []
    index = 0
    for i in strArr:
        if index % 2 == 0:
            answer.append(i.lower())
        else:
            answer.append(i.upper())
        index += 1
    return answer