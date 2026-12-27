
n = int(input())
arr = list(map(int, input().split()))
k = int(input())

total = 0
count = 0
d = {0: 1}

for i in arr:
    total += i
a = total - k
if a in d:
    count += d[a]
    if total in d:
        d[total] += 1
    else:
        d[total] = 1

print(count)
