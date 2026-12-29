def partition(arr,low,high):
    pivot=arr[low]
    i=low+1
    j=high

    while True:
        while i<high and arr[i]<pivot:
            i+=1

        while arr[j]>pivot:
            j-=1

        if i<j:
            arr[i],arr[j]=arr[j],arr[i]

        else:
            arr[low],arr[j]=arr[j],arr[low]
            return j

def quick_sort(arr,low,high):
    if low<high:
        p=partition(arr,low,high)
        quick_sort(arr,low,p-1)
        quick_sort(arr,p+1,high)

arr=[13,76,89,45,21,90]
quick_sort(arr,0,len(arr)-1)
print(arr)