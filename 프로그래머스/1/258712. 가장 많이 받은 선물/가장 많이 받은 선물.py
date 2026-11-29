def solution(friends, gifts):
    changed_gifts = []

    gifts_index = []
    give =[]
    get = []
    temp1 = 0
    temp2 = 0

    new_gifts = []

    most = []
    temp3 = 0

    # changed_gifts, new_gifts 초기화
    for i in range(len(friends)):
        changed_gifts.append([0]*len(friends))
        new_gifts.append([0]*len(friends))
    # changed_gifts 값 넣기    
    for k in gifts:
        f, l = k.split()
        changed_gifts[friends.index(f)][friends.index(l)] += 1

    # 선물지수 배열 만들기
    for n in changed_gifts:
        for m in n:
            temp1 += m
        give.append(temp1)
        temp1 = 0

    for p in range(len(friends)):
        for q in range(len(friends)):
            temp2 += changed_gifts[q][p]
        get.append(temp2)
        temp2 = 0

    for A in range(len(give)):
        gifts_index.append(give[A] - get[A])

    # 선물 예측 배열 생성
    for c in range(0, len(friends)-1):
        for d in range(c+1, len(friends)):
            if changed_gifts[c][d] > changed_gifts[d][c]:
                new_gifts[d][c] += 1
            elif changed_gifts[c][d] < changed_gifts[d][c]:
                new_gifts[c][d] += 1
            elif changed_gifts[c][d] == changed_gifts[d][c]:
                if gifts_index[c] > gifts_index[d]:
                    new_gifts[d][c] += 1
                elif gifts_index[c] < gifts_index[d]:
                    new_gifts[c][d] += 1
                else:
                    pass


    # 리턴 값 계산
    for e in range(len(friends)):
        for f in range(len(friends)):
            temp3 += new_gifts[f][e]
        most.append(temp3)
        temp3 = 0
        
    print(changed_gifts)
    print(gifts_index)
    print(new_gifts)
    print(give)
    print(get)
    return max(most)
