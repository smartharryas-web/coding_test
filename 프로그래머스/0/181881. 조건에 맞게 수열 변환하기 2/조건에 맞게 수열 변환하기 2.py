def solution(arr):
    pre = arr
    post = arr.copy()
    answer = 0
    
    while 1:
        temp = 0
        for i in pre:
            if i >= 50 and i % 2 == 0:
                post[temp] = i // 2
            elif i < 50 and i % 2 == 1:
                post[temp] = i * 2 + 1
            else:
                post[temp] = i
            temp += 1
        if pre == post:
            break
        answer += 1
        pre = post.copy()
    
    return answer