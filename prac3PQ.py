
# Q. Hospital Patient Management Using Priority Queue
# Priority Levels:
# 1 - Critical (Highest Priority)
# 2 - Serious
# 3 - Normal
#
# Smaller priority number means higher importance.


class node:
    def __init__(self, pid, name, pr):
        self.pid = pid
        self.name = name
        self.priority = pr
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = self.rear = None

    # 1. Add Patient (enqueue)
    def enqueue(self, new_node):

        if self.front == None:
            self.front = self.rear = new_node
            return

        if new_node.priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node
            return

        temp = self.front

        while temp.next and temp.next.priority <= new_node.priority:
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node

        if new_node.next == None:
            self.rear = new_node

    # 2. Remove Patient after Treatment (dequeue)
    def dequeue(self):
        if self.front == None:
            print("No patients waiting!")
        else:
            temp = self.front
            print("Treated Patient -> ID:", temp.pid,
                  "| Name:", temp.name,
                  "| Priority:", temp.priority)

            self.front = self.front.next

            if self.front == None:
                self.rear = None

    # 3. Display Next Patient (display_next)
    def display_next(self):
        if self.front == None:
            print("No patients waiting!")
        else:
            print("Next Patient -> ID:", self.front.pid,
                  "| Name:", self.front.name,
                  "| Priority:", self.front.priority)

    # 4. Display All Patients (display_all)
    def display_all(self):
        if self.front == None:
            print("No patients waiting!")
            return

        temp = self.front
        print("Waiting Patients:")

        while temp:
            if temp.priority == 1:
                status = "Critical"
            elif temp.priority == 2:
                status = "Serious"
            else:
                status = "Normal"

            print("[ID:", temp.pid,
                  "| Name:", temp.name,
                  "| Priority:", status, "]")

            temp = temp.next

    # 5. Count Patients
    def count(self):
        temp = self.front
        total = 0

        while temp:
            total += 1
            temp = temp.next

        print("Total waiting patients:", total)


# Helper: Check whether patient ID already exists
    def exists(self, pid):
        temp = self.front

        while temp:
            if temp.pid == pid:
                return True
            temp = temp.next

        return False


# --- Menu Driven Program ---

pq = PriorityQueue()

while True:
    print("\n--- Hospital Patient Management ---")
    print("1. Add Patient")
    print("2. Treat Patient")
    print("3. Display Next Patient")
    print("4. Display All Patients")
    print("5. Count Patients")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        try:
            pid = int(input("Enter Patient ID: "))
            name = input("Enter Patient Name: ").strip()

            print("Priority: 1-Critical, 2-Serious, 3-Normal")
            pr = int(input("Enter Priority (1-3): "))

            if pr < 1 or pr > 3:
                print("Invalid priority! Choose 1 to 3.")

            elif pq.exists(pid):
                print("Patient ID already exists!")

            else:
                pq.enqueue(node(pid, name, pr))
                print("Patient added successfully!")

        except ValueError:
            print("Invalid input! ID and priority must be numbers.")

    elif choice == "2":
        pq.dequeue()

    elif choice == "3":
        pq.display_next()

    elif choice == "4":
        pq.display_all()

    elif choice == "5":
        pq.count()

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice! Try again.")
