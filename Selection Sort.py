n = int(input("How many numbers? "))
a = [int(input()) for _ in range(n)]
for i in range(n):
    m = i
    for j in range(i+1, n):
        if a[j] < a[m]:
            m = j
    a[i], a[m] = a[m], a[i]
print("Sorted List:", a)