def search(target):
    arr=[1,4,6,3,8,9,2,10]
    arr.sort()
    left=0
    right=len(arr)-1
    while left<=right:
        mid=(left+right)//2
        
        if arr[mid]==target:
            return mid
        elif target> arr[mid]:
            left=mid+1
        elif target< arr[mid]:
            right=mid-1


out=search(6)
print(out)