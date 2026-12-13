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

add_contact("Rohit", "8382636287")
add_contact("Varad", "8927743992")

search_contact("Rohit")
delete_contact("Amit")

print(contacts)