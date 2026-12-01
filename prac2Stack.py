# A railway reservation system maintains recently booked tickets using a stack. The latest booking is cancelled first.

# Requirements:



class RailwayTicketStack:
    def __init__(self):
        self.stack=[]


# 1. Push a ticket ID whenever a ticket is booked.
    def book_t(self,t_id):
        self.stack.append(t_id)
        print("Ticket booked successfully!")

# 2. Display all booked ticket IDs.
    def display_t(self):
        if len(self.stack)==0:
            print("No tickets booked yet!")
        else:
            print("Booked Ticket IDs:")
            # for t_id in reversed(self.stack):
            #     print(t_id)
            for i in range(len(self.stack)-1, -1, -1):
                print(self.stack[i])
            

# 3. Cancel the most recently booked ticket.
    def cancel_t(self):
        if len(self.stack)==0:
            print("No tickets to cancel!")
        else:
            cancelled = self.stack.pop()
            print("Most recent ticket cancelled!")
            return cancelled

# 4. Display the cancelled ticket ID.
    def display_cancelled_t(self,cancelled):
        if cancelled is None:
            print("No ticket has been cancelled yet!")
        else:
            print("Cancelled Ticket ID:", cancelled)

# 5. Search for a particular ticket ID.
    def search(self,t_id):
        if t_id in self.stack:
            print("Ticket ID found!")
        else:
            print("Ticket ID not found!")

# 6. Display the total number of booked tickets.
    def total_tickets(self):
        print("Total booked tickets:", len(self.stack))

railway_stack = RailwayTicketStack()

print("1. Book Ticket")
print("2. Display Booked Tickets")
print("3. Cancel Most Recent Ticket")
print("4. Display Cancelled Ticket")
print("5. Search Ticket ID")
print("6. Display Total Tickets")

while True:
    choice=int(input("enter choice::"))
    if choice==1:
        t_id=int(input("Enter Ticket ID:"))
        railway_stack.book_t(t_id)
    elif choice==2:
        railway_stack.display_t()
    elif choice==3:
        cancelled=railway_stack.cancel_t()
    elif choice==4:
        railway_stack.display_cancelled_t(cancelled)
    elif choice==5:
        t_id=int(input("Enter Ticket ID to search:"))
        railway_stack.search(t_id)
    elif choice==6:
        railway_stack.total_tickets()
    else:
        print("Invalid choice!")
