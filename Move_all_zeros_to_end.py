numbers = [11, 10, 0, 20, 0, 30, 59, 46, 0, 40, 0, 50]

result = []

for num in numbers:
    if num != 0:
        result.append(num)

zero_count = numbers.count(0)

result.extend([0] * zero_count)

print(result)