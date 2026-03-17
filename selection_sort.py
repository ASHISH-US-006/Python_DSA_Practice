def Selection_sort(list1):
    n = len(list1)
    for i in range(n):
        mini = i
        for j in range(i+1,n):
            if list1[j] < list1[mini]:
                mini = j
        list1[i],list1[mini] = list1[mini],list1[i]
    return list1
l = [45,67,34,687,87,98,54,43,87,9,80,54,423,454]
print(Selection_sort(l))