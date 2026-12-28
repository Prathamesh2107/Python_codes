def sum_digits(number):

    if number == 0:
        return 0

    return number % 10 + sum_digits(number // 10)


number = 1234567895567

print("Sum of Digits:", sum_digits(number))