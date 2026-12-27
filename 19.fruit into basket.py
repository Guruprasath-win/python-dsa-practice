
n = int(input())
arr = list(map(int, input().split()))

left = 0
maximum = 0
d = {}

for right in range(n):
    if arr[right] in d:
        d[arr[right]]+=1
    else:
        d[arr[right]]=1
    while len(d)>2:
        d[arr[left]]-=1
        if d[arr[left]]==0:
            del d[arr[left]]
        left+=1
    length=right-left+1
    if length>maximum:
        maximum=length
print(maximum)                    
                            

