
class Node:
    def __init__(self, pid, name, pr):
        self.pid = pid
        self.name = name
        self.priority = pr
        self.next = None
class PriorityQueue:
    def __init__(self):
        self.front = self.rear = None
    # 1. Add Process (Enqueue)
    def enqueue(self, new_node):
        if self.front is None:
            self.front = self.rear = new_node
            return
        if new_node.priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node
            return
        temp = self.front
        while temp.next is not None and temp.next.priority <= new_node.priority:
            temp = temp.next
        new_node.next = temp.next
        temp.next = new_node
        if new_node.next is None:
            self.rear = new_node
    # Check duplicate Process ID
    def exists(self, pid):
        temp = self.front
        while temp:
            if temp.pid == pid:
                return True
            temp = temp.next
        return False
    # 2. Execute Process (Dequeue)
    def dequeue(self):
        if self.front is None:
            print("No pending processes in queue")
            return
        temp = self.front
        print("Executed Process:", temp.pid, temp.name, temp.priority)
        self.front = self.front.next
        if self.front is None:
            self.rear = None
    # 3. View Next Process
    def display_next(self):
        if self.front is None:
            print("No pending processes in queue")
            return
        print("Next Process:", self.front.pid, self.front.name, self.front.priority)
    # 4. Display All Processes
    def display_all(self):
        if self.front is None:
            print("No pending processes in queue")
            return
        temp = self.front
        print("Pending Processes:")
        while temp:
            print(f"ID: {temp.pid} | Name: {temp.name} | Priority: {temp.priority}")
            temp = temp.next
    # 5. Count Processes
    def count(self):
        temp = self.front
        total = 0
        while temp:
            total += 1
            temp = temp.next
        print("Total pending processes:", total)
# Main Program
pq = PriorityQueue()
while True:
    print("\n--- CPU Process Scheduler ---")
    print("1. Add Process")
    print("2. Execute Process")
    print("3. View Next Process")
    print("4. Display All Processes")
    print("5. Count Processes")
    print("6. Exit")
    choice = input("Enter choice: ").strip()
    if choice == "1":
        try:
            pid = int(input("Enter Process ID: "))
            name = input("Enter Process Name: ").strip()
            print("1-System  2-Interactive  3-Background  4-Low")
            pr = int(input("Enter Priority (1-4): "))
            if pr < 1 or pr > 4:
                print("Invalid priority! Choose 1 to 4.")
            elif pq.exists(pid):
                print("Process ID already exists!")
            else:
                pq.enqueue(Node(pid, name, pr))
                print("Process added successfully")
        except ValueError:
            print("ID and priority must be numbers")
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
        print("Invalid choice")
