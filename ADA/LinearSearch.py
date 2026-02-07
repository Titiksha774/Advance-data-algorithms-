arr = [5, 8, 9, 10, 23, 12, 0]
key = int(input("enter key: "))

found = False

for i in range(len(arr)):
    if arr[i] == key:
        found = True
        print("key found at index: ", i)
        break
else:
    print("key not found")