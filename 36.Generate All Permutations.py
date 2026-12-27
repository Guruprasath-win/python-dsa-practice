n = int(input())
arr = list(map(int, input().split()))

result = [[]]

for i in arr:
    temp = []

    for p in result:
        for j in range(len(p) + 1):
            temp.append(p[:j] + [i] + p[j:])

    result = temp

for i in result:
    print(i)