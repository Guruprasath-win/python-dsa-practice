
n = int(input())
arr = list(map(int, input().split()))
k = int(input())

window = 0


for i in range(k):
    window+=arr[i]
maximum=window
for i in range(k,n):
    window=window-arr[i-k]+arr[i]    
    if window>maximum:
        maximum=window
avearge=maximum/k
print(avearge)

