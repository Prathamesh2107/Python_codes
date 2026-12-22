menu = {
    "Pizza": 350,
    "Burger": 120,
    "Pasta": 100,
    "Coffee":110
}

order = {
    "Pizza": 2,
    "Burger": 1,
    "Coffee": 2
}

total = 0

print("========== BILL ==========")

for item, quantity in order.items():

    if item in menu:

        price = menu[item] * quantity

        total += price

        print(item, "x", quantity, "=", price)

    else:
        print(item, "not available")

print("--------------------------")
print("Total Amount:", total)