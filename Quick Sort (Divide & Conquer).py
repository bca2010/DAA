def quick_sort(a):
    if len(a) <= 1:
        return a
    p = a[0]
    return quick_sort([x for x in a[1:] if x <= p]) + [p] + quick_sort([x for x in a[1:] if x > p])
arr = [99, 11, 22, 66, 77, 44, 1, 88, 3]
print("Sorted list:", quick_sort(arr))