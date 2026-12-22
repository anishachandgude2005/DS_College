def Binary_Search(arr,key):
    low=0
    high=len(arr)-1

    found=False

    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            print("Element is Found at index",mid)
            found=True
            break

        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1

    if not found:
        print("Element not found")

    

n=int(input("How many elements do you have:"))
arr=[]
for i in range(n):
    num=int(input("\nEnter Element:"))
    arr.append(num)

num=int(input("Which Element do you want to search:"))
Binary_Search(arr,num)