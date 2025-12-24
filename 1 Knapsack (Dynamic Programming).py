def knapsack(w, p, C):
    dp = [0]*(C+1)
    for i in range(len(w)):
        for c in range(C, w[i]-1, -1):
            dp[c] = max(dp[c], p[i] + dp[c-w[i]])
    return dp[C]
w = [10, 20, 30]
p = [60, 100, 120]
C = 50
print("Max Profit:", knapsack(w, p, C))