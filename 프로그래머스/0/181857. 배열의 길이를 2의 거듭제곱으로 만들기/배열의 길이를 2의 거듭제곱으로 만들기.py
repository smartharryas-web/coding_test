def solution(arr):
    length = len(arr)
    two = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
    
    if length in two:
        return arr
    else:
        for idx, i in enumerate(two):
            if length < i:
                # 여기서 이렇게 컴프리헨션 써도 되는지 모르겠다?
                arr.extend(0 for _ in range(i - length))
                break
    
    return arr
            