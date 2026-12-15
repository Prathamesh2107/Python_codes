words = ["abc", "bcd", "abcd"]

d = {}

for i in words[0]:
    d[i] = d.get(i, 0) + 1

for word in words[1:]:

    temp = {}

    for i in word:
        temp[i] = temp.get(i, 0) + 1

    for i in d:
        d[i] = min(d[i], temp.get(i, 0))

result = []

for i in d:
    for j in range(d[i]):
        result.append(i)

print(result)