
n = int(input())
arr = list(map(int, input().split()))
arr.sort()
a=arr[0]
for i in arr:
    if i<a:
        a=i
print(a)    


#another method

n = int(input())
arr = list(map(int, input().split()))

left = 0
right = n - 1

while left < right:
    mid = (left + right) // 2

    if arr[mid] > arr[right]:
        left = mid + 1
    else:
        right = mid

print(arr[left])

