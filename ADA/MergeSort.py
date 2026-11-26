arr = list(map(int, input("Enter numbers separated by spaces: ").split()))
n = len(arr)
width = 1

while width < n:
    for i in range(0, n, width * 2):
        left = arr[i: i + width]
        right = arr[i + width:i + 2 * width]
        result = []
        l = r = 0
        
        while l < len(left) and r < len(right):
            if left[l] < right[r]:
                result.append(left[l])
                l = l + 1
            else:
                result.append(right[r])
                r = r + 1 
        result += left[l:]
        result += right[r:]
        arr[i: i + 2 * width] = result
    width *= 2
print("Array sorted using merge sort:  ", arr)
        
        
     
        