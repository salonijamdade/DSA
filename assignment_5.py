
# Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]


def merge_sort(arr):
    mid=len(arr)//2
    if len(arr)>1:
        left_half=arr[:mid]
        right_half=arr[mid:]
        left_half = merge_sort(left_half)
        right_half = merge_sort(right_half)
        return merge(left_half,right_half)
    return arr

def merge(left,right):
        i=0
        j=0
        result=[]
        while i<len(left)and j<len(right):
            if left[i]<right[j]:
                result.append(left[i])
                i+=1
            else:
                result.append(right[j])
                j+=1
        while i<len(left):
            result.append(left[i])
            i+=1
        while j<len(right):
            result.append(right[j])
            j+=1
        return result
arr=[28, 17, 44, 5, 10, 81, 11]
arr=merge_sort(arr)
print(arr)