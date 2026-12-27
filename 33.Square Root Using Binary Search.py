
n = int(input())

left = 0
right = n
answer = 0
while left<=right:
    mid=(left+right)//2
    if mid*mid==n:
        answer=mid
        break
    elif mid * mid < n:
        answer = mid
        left = mid + 1     
    else:
        right=mid-1

print(answer)
