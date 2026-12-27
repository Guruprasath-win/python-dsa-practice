
n = int(input())
arr = list(map(int, input().split()))
k = int(input())

left = 0
right = n - 1
found=False

while left<right:
    a = arr[left] + arr[right]
    if a == k:
        print(arr[left], arr[right])
        found=True
        break
    elif a < k:
        left += 1
    else:
        right -= 1
if found==False:
    print(-1)        
