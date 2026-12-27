
n = int(input())
arr = list(map(int, input().split()))
k = int(input())

left = 0
maximum = 0
zeros = 0

for right in range(n):
    if arr[right]==0:
        zeros+=1
    while zeros>k:
        if arr[left] == 0:
             zeros-= 1
        left += 1
    length=right-left+1
    if length>maximum:
            maximum=length
print(maximum)            

