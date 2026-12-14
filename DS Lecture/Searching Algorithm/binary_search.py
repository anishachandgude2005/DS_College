arr=[10,16,24,32,56,60,61,65,70,77]
key=24
low=0
high=len(arr)-1
found=False

while low<=high:
    mid=(low+high)//2
    if arr[mid]==key:
        print("Element found at index",mid)
        found=True
        break
    
    elif arr[mid]<key:
        low=mid+1
    else:
        high=mid-1

if not found:
    print("Element not found")