expenses = []

def add_expense(category, amount):
    expenses.append((category, amount))

def show_expenses():

    total = 0

    for category, amount in expenses:
        print(category, ":", amount)
        total += amount

    print("Total Expenses:", total)


add_expense("Food", 600)
add_expense("Travel", 700)
add_expense("Shopping", 1500)
add_expense("Room Rent", 3500)

show_expenses()