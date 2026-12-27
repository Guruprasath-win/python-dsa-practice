
n = int(input())
arr = list(map(int, input().split()))
t = int(input())

left = 0
window = 0
minimum = n + 1

for right in range(n):
    window+=arr[right]
    while window>=t:
        length=right-left+1
        if length<minimum:
            minimum=length
        window-=arr[left]
        left+=1
if minimum==n+1:
    print(0)
else:
    print(minimum)                      
