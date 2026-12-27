
s = input()
k = int(input())

n = len(s)
left = 0
maximum = 0
d = {}

for right in range(n):
    if s[right] in d:
        d[s[right]]+=1
    else:
        d[s[right]]=1
    while len(d)>k:
        d[s[left]]-=1
        if d[s[left]]==0:
            del d[s[left]]
        left+=1       
    length=right-left+1
    if length>maximum:
        maximum=length
print(maximum)             
