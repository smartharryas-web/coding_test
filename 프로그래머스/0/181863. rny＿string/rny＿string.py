def solution(rny_string):
    rny_list = list(rny_string)
    
    for idx, i in enumerate(rny_string):
        if i == 'm':
            rny_list[idx] = 'rn'
        
    return ''.join(rny_list)