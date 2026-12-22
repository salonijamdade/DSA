
# Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]


def merge_sort(arr):
    mid=len(arr)//2   #this will find the middle element of the array
    if len(arr)>1:
        left_half=arr[:mid] #divide the left half from the the middle element
        right_half=arr[mid:] #divide the right half from the middle element
        left_half = merge_sort(left_half) #revusrsive functions
        right_half = merge_sort(right_half) #will be called until only 1 elemnt is remaining
        return merge(left_half,right_half)
    return arr

def merge(left,right):
        i=0  #this will be the pointer for left array
        j=0  #this will be the pointer for right array
        result=[]  #sorted array will be stored here
        while i<len(left)and j<len(right):  #will execute until the last element of the left and right array list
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