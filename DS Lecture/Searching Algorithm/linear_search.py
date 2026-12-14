arr=[54,26,89,36,29,9,3,21,67,45]
key=0
found=False
for i in range(len(arr)):
    if arr[i]==key:
        print("Element Found at index",i)
        found=True
        break

if not found:
    print("Element is not found")