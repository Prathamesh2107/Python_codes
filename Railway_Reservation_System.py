available_seats = 3

def book_ticket(name):

    global available_seats

    if available_seats > 0:
        available_seats -= 1
        print("Ticket booked for", name)
        print("Remaining Seats:", available_seats)

    else:
        print("Sorry! No seats available")


book_ticket("Rahul")
book_ticket("Amit")
book_ticket("Priya")
book_ticket("Vrushab")