n = int(input("Enter number of elements: "))
a = [int(input()) for _ in range(n)]
mid = n//2
mn1 = mx1 = a[0]
mn2 = mx2 = a[mid]
for i in range(mid):
    mn1 = min(mn1, a[i])
    mx1 = max(mx1, a[i])
for i in range(mid, n):
    mn2 = min(mn2, a[i])
    mx2 = max(mx2, a[i])
print("Minimum:", min(mn1, mn2))
print("Maximum:", max(mx1, mx2))