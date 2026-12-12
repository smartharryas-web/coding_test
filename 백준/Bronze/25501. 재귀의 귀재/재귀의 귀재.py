recursion_cnt = 0

def recursion(s, l, r):
    global recursion_cnt
    recursion_cnt += 1
    if l >= r: return 1
    elif s[l] != s[r]: return 0
    else: return recursion(s, l+1, r-1)

def isPalindrome(s):
    return recursion(s, 0, len(s)-1)

T = int(input())              # ① 첫 줄 "5" → 문자열 개수
for _ in range(T):            # ② 5번 반복
    S = input()               # ③ 문자열을 한 줄씩 읽기
    recursion_cnt = 0         # ④ 호출 횟수 초기화
    print(isPalindrome(S), recursion_cnt)
