
n = int(input())
arr = list(map(int, input().split()))
k = int(input())

left = 0
right = n - 1
answer = -1

while left <= right:
    mid=(left+right)//2
    if arr[mid]==k:
        answer=mid
        break
    elif arr[mid]<k:
        left=mid+1  
    else:
        right=mid-1
print(answer)                           
