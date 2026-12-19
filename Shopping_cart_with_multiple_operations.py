cart = {}

def add_product(name, price):
    cart[name] = price
    print(name, "added successfully")

def remove_product(name):
    if name in cart:
        del cart[name]
        print(name, "removed successfully")
    else:
        print("Product not found")

def calculate_bill():
    total = sum(cart.values())
    print("Total Bill:", total)

add_product("Laptop", 60000)
add_product("Mouse", 1000)
add_product("Keyboard", 2000)

remove_product("Mouse")

calculate_bill()