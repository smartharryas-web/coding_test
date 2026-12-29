def solution(s):
    answer = True
    
    stack = []
    
    for i in s:
        stack.append(i)
        if len(stack) >= 2:
            if stack[-1] == ')' and stack[-2] == '(':
                stack.pop()
                stack.pop()
    
    return True if stack == [] else False