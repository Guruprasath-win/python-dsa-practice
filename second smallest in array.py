n = int(input())
arr = list(map(int, input().split()))

a = arr[0]

for i in arr:
    if i < a:
        a = i

b = None

for i in arr:
    if i != a:
        if b is None or i < b:
            b = i

if b is None:
    print(-1)
else:
    print(b)