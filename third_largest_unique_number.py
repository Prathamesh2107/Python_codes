numbers = [10, 45, 20, 89, 67, 89, 34, 45]

unique = list(set(numbers))
unique.sort(reverse=True)

if len(unique) >= 3:
    print("Third Largest:", unique[2])
else:
    print("Not enough unique numbers")