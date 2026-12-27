
n = int(input())
arr = list(map(int, input().split()))

left = 0
right = n - 1
maximum = 0

while left<right:
    height = min(arr[left], arr[right])
    width = right - left
    area = height * width
    if area > maximum:
        maximum = area
    if arr[left] < arr[right]:
        left += 1
    else:
        right -= 1
print(maximum)        
    

