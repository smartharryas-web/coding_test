def solution(num_list):
    st_nm_ls = sorted(num_list)
    answer = []
    
    for i in range(5):
        answer.append(st_nm_ls[i])
    
    return sorted(answer)