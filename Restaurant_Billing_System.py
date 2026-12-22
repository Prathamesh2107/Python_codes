menu = {
    "Pizza": 350,
    "Burger": 120,
    "Pasta": 100,
    "Coffee":110
}

order = {
    "Pizza": 4,
    "Burger": 2,
    "Coffee": 4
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