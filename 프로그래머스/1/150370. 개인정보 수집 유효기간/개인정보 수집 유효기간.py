def solution(today, terms, privacies):
    today_int = (int(today[0:4]) * 28 * 12) + (int(today[5:7]) * 28) + int(today[8:10])
    terms_dic = {}
    today_terms = []
    answer = []
    m = 1
    
    for i in terms:
        terms_dic[i[0]] = int(i[2:]) * 28
    
    
    for k in privacies:
        today_terms.append((int(k[0:4]) * 28 * 12) + (int(k[5:7]) * 28) + int(k[8:10]) + terms_dic[k[11]])
    
    for l in today_terms:
        if l <= today_int:
            answer.append(m)
        m += 1
    
    print(today_int)
    print(today_terms)
    
    return answer
