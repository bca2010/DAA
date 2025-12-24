import itertools
d = [
    [0,16,11,6],
    [8,0,13,16],
    [4,7,0,9],
    [5,12,2,0]
]
n = len(d)
best, min_cost = None, float('inf')
for p in itertools.permutations(range(n)):
    cost = sum(d[p[i]][p[i+1]] for i in range(n-1)) + d[p[-1]][p[0]]
    if cost < min_cost:
        min_cost, best = cost, p
print("Optimal Path:", list(best)+[best[0]])
print("Minimum Cost:", min_cost)