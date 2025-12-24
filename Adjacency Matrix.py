n = int(input("Vertices: "))
adj = [[0]*n for _ in range(n)]

for _ in range(int(input("Edges: "))):
    u, v = map(int, input().split())
    adj[u][v] = adj[v][u] = 1

print("Adjacency Matrix:")
for r in adj: print(r)