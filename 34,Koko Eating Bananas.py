n = int(input())
arr = list(map(int, input().split()))
h = int(input())

left = 1
right = max(arr)
answer = right

while left <= right:
    mid = (left + right) // 2
    hours = 0

    for i in arr:
        hours += (i + mid - 1) // mid

    if hours <= h:
        answer = mid
        right = mid - 1
    else:
        left = mid + 1

print(answer)