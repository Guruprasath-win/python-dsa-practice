
n = int(input())
arr = list(map(int, input().split()))
k = int(input())

first = -1
last = -1

left = 0
right = n - 1

while left <= right:
    mid=(left+right)//2
    if arr[mid]==k:
        first=mid
        right=mid-1   
    elif arr[mid] < k:
        left = mid + 1
    else:
        right = mid - 1     


left = 0
right = n - 1

while left <= right:
    mid=(left+right)//2
    if arr[mid]==k:
        last=mid
        left=mid+1
    elif arr[mid] < k:
        left = mid + 1
    else:
        right = mid - 1     


print(first, last)
