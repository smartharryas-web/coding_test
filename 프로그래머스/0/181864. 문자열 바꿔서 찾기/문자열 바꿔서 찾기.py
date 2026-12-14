def solution(myString, pat):
    myList = list(myString)
    for idx, i in enumerate(myList):
        if i == 'A':
            myList[idx] = 'B'
        elif i == 'B':
            myList[idx] = 'A'
    
    myString = ''.join(myList)
    
    print(myString)
    
    if pat in myString:
        return 1
    else:
        return 0