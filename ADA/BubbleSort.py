arr = [90, 60, 50, 23, 81, 45, 33, 0, 12]
n = len(arr)

for i in range(n):
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
print("sorted array: ", arr)