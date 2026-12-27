
n = int(input())

result = [("", 0, 0)]

for i in range(2 * n):
    temp = []
    for s, opening, closing in result:
        if opening < n:
            temp.append((s + "(", opening + 1, closing))
        if closing < opening:
            temp.append((s + ")", opening, closing + 1))
    result=temp

for s, opening, closing in result:
    print(s)
