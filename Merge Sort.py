def merge_sort(a):
    if len(a) <= 1:
        return a
    m = len(a)//2
    l = merge_sort(a[:m])
    r = merge_sort(a[m:])
    return merge(l, r)
def merge(l, r):
    res = []
    while l and r:
        res.append(l.pop(0) if l[0] < r[0] else r.pop(0))
    return res + l + r
arr = [38, 27, 43, 3, 9, 82, 10]
print("Sorted list:", merge_sort(arr))