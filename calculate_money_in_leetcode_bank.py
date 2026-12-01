n=20
temp = 0

for i in range(n):
    week = i // 7
    day = i % 7

    temp = temp + week + day + 1

print(temp)