# 3. Write a program to accept array elements from user and perform following operations 
#           a. Create Bubble_Sort Function to sort given array 
#           b. Create Binary_Search  Function to search any elements in the data set


def bubble_sort(arr):
    if len(arr)<=1:
        return arr
    for i in range(len(arr)): #loop will work till length of array
        for j in range(0,len(arr)-i-1): #this will run from start to second last since last element is largest
            if arr[j]>arr[j+1]: #check if j and j next element is greater 
                arr[j],arr[j+1]=arr[j+1],arr[j] #if yes then swap them
    return arr

def binary_search(arr, target):
    low = 0
    high = len(arr)-1
    while low <= high:
        mid = (low + high)//2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target: #if the target is greater than the mid then shift the low by mid+1
            low = mid+1
        else:
            high = mid-1 #if the target is less than the mid then shift the high by mid-1
    return -1 



n=int(input("enter the lngth of the array"))
arr=[]
for i in range(n):
    s=int(input("enter element: "))
    arr.append(s)
arr=bubble_sort(arr)
print(arr)
x=int(input("enter which element you want to search"))
search=binary_search(arr,x)
print(search)