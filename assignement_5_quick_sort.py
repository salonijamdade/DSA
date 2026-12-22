# Write a program to accept array elements from user and write a quick sort function to sort the array elements

def quick_sort(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[0] 
    left=[] #store small elements
    right=[] #store big elements
    for i in arr[1:]: #since arr[0] is pivote so we skip it
        if i<pivot: #checks if i is less that pivate then append left array
            left.append(i)
        else:
            right.append(i) #checks if i is larger then pivote is appended to right array 

    return quick_sort(left)+[pivot]+quick_sort(right)

n=int(input("enter the length of the array"))
arr=[]
for i in range(n):
    s=int(input("enter elements"))
    arr.append(s)
    i+=1
arr=quick_sort(arr)
print(arr)