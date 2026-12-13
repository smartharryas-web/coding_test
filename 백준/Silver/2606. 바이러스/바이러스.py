# 첫째 줄은 컴퓨터의 수
# 둘째 줄은 네트워크의 개수

def dfs(graph, v, visited):
    visited[v] = True
    for i in graph[v]:
        if not visited[i]:
            dfs(graph, i, visited)


T = int(input())
P = int(input())

graph = []
visited = [False] * (T+1)
answer = 0

# graph 초기화
for _ in range(T+1):
    graph.append([])

# 양 방향 그래프는 하나씩 더 추가해줘야 함에 주의할 것.
for i in range(P):
    l, r = map(int, input().split())
    graph[l].append(r)
    graph[r].append(l)

dfs(graph, 1, visited)

for k in visited:
    if k == True:
        answer += 1

print(answer - 1)


# 또 다른 그래프의 형태
# for _ in range(T):
#     graph.append([0]*T)

# for k in range(P):
#     l, r = map(int, input().split())
#     graph[l-1][r-1] += 1
#     graph[r-1][l-1] += 1