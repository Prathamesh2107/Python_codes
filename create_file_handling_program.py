employees = [
    "Rahul",
    "Pratham",
    "Priya",
    "Sneha",
    "Gaurav"
]

with open("employees.txt", "w") as file:

    for employee in employees:
        file.write(employee + "\n")

print("Employee Data Saved Successfully")

with open("employees.txt", "r") as file:

    print("\nEmployee Records:")

    for line in file:
        print(line.strip())