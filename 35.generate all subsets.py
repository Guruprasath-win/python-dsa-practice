
n = int(input())
arr = list(map(int, input().split()))

result = [[]]

for i in arr:
    size = len(result)
    for j in range(size):
        result.append(result[j] + [i])

for i in result:
    print(i)
