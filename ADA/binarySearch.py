arr = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
key = int(input("enter key: "))

low = 0
high = len(arr) - 1
found = False

while low <= high:
    mid = (high + low) // 2
    if arr[mid] == key:
        print("key found at: ", mid)
        found = True
        break
    elif arr[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
if found == False:
    print("not found")