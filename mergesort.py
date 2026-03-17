def mergesort(l1):
    if len(l1) > 1:
        mid = len(l1) // 2
        ll = l1[:mid]
        rl = l1[mid:]

        mergesort(ll)
        mergesort(rl)

        i = j = k = 0

        while i < len(ll) and j < len(rl):
            if ll[i] < rl[j]:
                l1[k] = ll[i]
                i += 1
            else:
                l1[k] = rl[j]
                j += 1
            k += 1

        while i < len(ll):
            l1[k] = ll[i]
            i += 1
            k += 1

        while j < len(rl):
            l1[k] = rl[j]
            j += 1
            k += 1

    return l1


my = [34, 54, 23, 13, 90, 67, 89, 65, 43, 57]
myl = mergesort(my)
print(myl)