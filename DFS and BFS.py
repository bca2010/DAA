graph = {
    'A':['B','C'],
    'B':['C'],
    'C':['A','D'],
    'D':[]
}
def bfs(s):
    v, q = [], [s]
    while q:
        n = q.pop(0)
        if n not in v:
            v.append(n)
            q += graph[n]
    return v
def dfs(s):
    v, st = [], [s]
    while st:
        n = st.pop()
        if n not in v:
            v.append(n)
            st += graph[n]
    return v
print("BFS:", bfs('C'))
print("DFS:", dfs('C'))