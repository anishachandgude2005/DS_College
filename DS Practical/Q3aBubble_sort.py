def Bubble_sort(arr):
    n=len(arr)

    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]

    return arr

n=int(input("How many elements do you have:"))
arr=[]
for i in range(n):
    num=int(input("\nEnter Element:"))
    arr.append(num)
    
print("Original Array:",arr)
print("Sorted Array:",Bubble_sort(arr))
