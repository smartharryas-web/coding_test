def solution(message, spoiler_ranges):
    message_list = message.split()
    spoiler_ranges_temp = []
    message_list_dict = {}
    message_set = set()
    important_words = set()
    

    # message_list_dict의 key-value 채워넣기
    word = ""
    indices = []
    for idx, ch in enumerate(message):
        if ch != " ":
            word += ch
            indices.append(idx)
        elif word:
            message_list_dict[tuple(indices)] = word
            word = ""
            indices = []
    if word:
        message_list_dict[tuple(indices)] = word

    # spoiler_ranges의 값을 풀어서 저장하기
    for l in spoiler_ranges:
        spoiler_ranges_temp.append([m for m in range(l[0], l[1]+1)])
    
    # message_set 만들기
    message_set
    for n in spoiler_ranges_temp:
        for a in n:
            # a가 message_list_dict의 key에 있다면 그 키를 가진 value값을 message_set에 추가.
            for b in message_list_dict:
                if a in b:
                    message_set.add(message_list_dict[b])
            
    
    
    spoiler_ranges_set = set()
    for e in spoiler_ranges_temp:
        for f in e:
            spoiler_ranges_set.add(f)
            
    normal_words = set()
    for g in message_list_dict:
        if any(h in spoiler_ranges_set for h in g):
            pass
        else:
            normal_words.add(message_list_dict[g])
    
    # 식별된 단어 순차적으로 검사하기
    # message_list에서 message_set의 단어가 2개 이상 나왔으면 걸러야 됨.
    for c in message_set:
        if c not in normal_words:
            important_words.add(c)
        
    return len(important_words) 
    
    
    
    
    
    
    
    
    
    # question
    # whats the method for appending components in list that already exists?
    # 이미 있는 리스트에 새로 값을 순차적으로 깔끔하게 할당하는 방법이 뭘까?