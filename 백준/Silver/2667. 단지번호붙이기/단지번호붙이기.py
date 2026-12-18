def search(graph, i, j):
    global h_temp
    global temp

    h_temp[i][j] = 1

    # 그리고 인덱스 삐져나가는 것 검사하기

    if i-1 > -1 and graph[i-1][j] == 1 and h_temp[i-1][j] == 0:
        h_temp[i-1][j] = 1
        temp += 1
        search(graph, i-1, j)
    if j-1 > -1 and graph[i][j-1] == 1 and h_temp[i][j-1] == 0:
        h_temp[i][j-1] = 1
        temp += 1
        search(graph, i, j-1)
    if i+1 < N and graph[i+1][j] == 1 and h_temp[i+1][j] == 0:
        h_temp[i+1][j] = 1
        temp += 1
        search(graph, i+1, j)
    if j+1 < N and graph[i][j+1] == 1 and h_temp[i][j+1] == 0:
        h_temp[i][j+1] = 1
        temp += 1
        search(graph, i, j+1)
    
    return temp







N = int(input())
graph = []
for _ in range(N):
    graph.append(list(map(int, input())))


h_nm = 0
h_cnt = []
h_temp = []
for _ in range(N):
    h_temp.append([0 for _ in range(N)])
temp = 1

for i in range(N):
    for j in range(N):
        if graph[i][j] == 1 and h_temp[i][j] == 0:
            h_nm += 1
            temp = 1
            h_cnt.append(search(graph, i, j))


h_cnt.sort()

print(h_nm)
for count in h_cnt:
    print(count)