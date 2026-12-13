contacts = {}

def add_contact(name, number):
    contacts[name] = number
    print("Contact Added")

def search_contact(name):
    if name in contacts:
        print(name, ":", contacts[name])
    else:
        print("Contact Not Found")

def delete_contact(name):
    if name in contacts:
        del contacts[name]
        print("Contact Deleted")
    else:
        print("Contact Not Found")

add_contact("Rahul", "9876543210")
add_contact("Amit", "9876501234")

search_contact("Rahul")
delete_contact("Amit")

print(contacts)