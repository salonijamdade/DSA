# bubble

def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(0,len(arr)-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr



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
#     while i<len(left) and j<len(right):
#         if left[i]<right[j]:
#             result.append(left[i])
#             i+=1
#         else:
#             result.append(right[j])
#             j+=1
#     while i<len(left):
#         result.append(left[i])
#         i+=1
#     while j<len(right):
#         result.append(right[j])
#         j+=1

#     return result

# print(merge_sort(arr))




def binary_search(arr,target):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==target:
            return mid
        elif arr[mid]<target:
            low=mid+1
        else:
            high=mid-1
    return -1
arr=[22,55,66,77,33,44]
t=33
sorted=bubble_sort(arr)
print(sorted)
print(binary_search(sorted,t))