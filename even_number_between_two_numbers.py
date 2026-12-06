low = 9
high = 8

count = 0

for i in range(low, high + 1):
    if i % 2 != 0:
        count += 1

print(count)