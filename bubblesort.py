def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr = bubble_sort(arr)
print("Sorted array:", sorted_arr)

def mbubble_sort(arr):
    for i in range(0,len(arr)):
        f = False
        for j in range(0,len(arr)-i-1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                flag = True
            if not flag:
                break
    return arr
arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr = mbubble_sort(arr)
print("Sorted array:", sorted_arr)