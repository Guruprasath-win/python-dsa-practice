
n = int(input())
arr = list(map(int, input().split()))
q = int(input())

prefix = []
total = 0

for i in arr:
    total+=i
    prefix.append(total)

for i in range(q):
    left, right = map(int, input().split())

    if left==0:
        answer=prefix[right]
    else:
        answer=prefix[right]-prefix[left-1]   
    print(answer)     

