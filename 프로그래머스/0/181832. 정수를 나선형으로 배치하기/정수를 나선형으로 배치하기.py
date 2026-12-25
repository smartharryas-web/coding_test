def solution(n):
    # answer 초기화
    answer = []
    for _ in range(n):
        answer.append([0]*n)
    
    # 첫줄 값 넣기
    for i in range(n):
        answer[0][i] = i+1
    
    # 변수 설정
    n_num = n - 1 # 몇개 넣어야 되는지 카운팅
    num = n + 1 # 들어갈 제곱수
    a = 0 # x좌표
    b = n-1 # y좌표
    
    # 나머지 값 넣기
    # 맨 바깥은 하나씩 증가하는 숫자, n*2까지 증가시킬 것.
    # 조건 충족시 초기화되는 숫자
    # 하고 싶은거
    # n부터 n*2까지의 숫자에 대하여
    # n_num이 0보다 큰 동안
    # n_num만큼 num을 더한다.
    # n, n-1, n-1, n-2, n-2, ... , 1, 1
    # n = 1 아니면 n = 2인 경우는 예외적으로 처리할 것
    while n_num > 0:
        for k in range(1, n_num+1):
            answer[a+k][b] = num
            num += 1
        a += n_num
        for k in range(1, n_num+1):
            answer[a][b-k] = num
            num += 1
        b -= n_num
        n_num -= 1

        if n_num == 0:
            break

        for k in range(1, n_num+1):
            answer[a-k][b] = num
            num += 1
        a -= n_num
        for k in range(1, n_num+1):
            answer[a][b+k] = num
            num += 1
        b += n_num
        n_num -= 1
        
    return answer