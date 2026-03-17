def Quicksort(l1):
    if len(l1)<=1:
        return l1
    else:
        pivot = l1[0]
        less = [x for x in l1[1:] if x <= pivot]
        greater = [x for x in l1[1:] if x > pivot]
        return Quicksort(less) + [pivot] + Quicksort(greater)
my = [45,23,12,56,87,51,24,98,53]
my = Quicksort(my)
print(my)
