def merge_sort(arr):
    m=len(arr)//2
    if len(arr)<=1:
        return arr

    left_half=merge_sort(arr[:m])
    right_half=merge_sort(arr[m:])

    return merge(left_half,right_half)

def merge(left,right):
    i=j=0
    result=[]

    while (i<len(left) and j<len(right)):
        if left[i]<=right[j]:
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

arr=[28,17,44,5,10,81,11]
print("Original Array:",arr)
print("Sorted Array:",merge_sort(arr))