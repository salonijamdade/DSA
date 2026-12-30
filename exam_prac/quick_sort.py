def quick_sort(arr):
    if len(arr)<=1:
        return arr
    pivote=arr[0]
    left=[]
    right=[]
    for i in arr[1:]:
        if i<pivote:
            left.append(i)
        else:
            right.append(i)
    return quick_sort(left)+[pivote]+quick_sort(right)

arr=[66,33,77,55,99,33,66]
print(quick_sort(arr))