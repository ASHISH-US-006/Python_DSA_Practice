def Insertion_sort(list1):
    for i in range(1, len(list1)):
        temp = list1[i]
        j = i - 1       
        while j >= 0 and temp < list1[j]:
            list1[j + 1] = list1[j]
            j -= 1       
        list1[j + 1] = temp
    return list1
l = [34,3,4,3,456,77568,678,545,45,4,34,33,23,556,777,345]
print(Insertion_sort(l))