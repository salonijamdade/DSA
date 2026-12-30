# def merge_sort(arr):
#     if len(arr)>1:
#         mid=len(arr)//2
#         left=arr[:mid]
#         right=arr[mid:]
#         left_half=merge_sort(left)
#         right_half=merge_sort(right)
#         return merge(left_half,right_half)
#     return arr
# def merge(left,right):
#     i=0
#     j=0
#     result=[]
#     while len(left)>i and len(right)>j:
#         if left[i]<right[j]:
#             result.append(left[i])
#             i+=1
#         else:
#             result.append(right[j])
#             j+=1
#     while len(left)>i:
#         result.append(left[i])
#         i+=1
#     while len(right)>j:
#         result.append(right[j])
#         j+=1
#     return result

arr=[-3,-10,5,29,11,66]
# print(merge_sort(arr))

# def quick_sort(arr):
#     if len(arr)<1:
#         return arr
#     pivote=arr[0]
#     left=[]
#     right=[]
#     for i in arr[1:]:
#         if i<pivote:
#             left.append(i)
#         else:
#             right.append(i)
#     return quick_sort(left)+[pivote]+quick_sort(right)


# print(quick_sort(arr))


def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(0,len(arr)-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]

    return arr

arr=bubble_sort(arr)
print(arr)