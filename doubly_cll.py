
class Node:
    def __init__(self, data):
        self.prev = None
        self.data = data
        self.next = None
class DoublyCircularLinkedList:
    def __init__(self):
        self.head = None
    # 1. Insert at beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node
        else:
            last = self.head.prev
            new_node.next = self.head
            new_node.prev = last
            last.next = new_node
            self.head.prev = new_node
            self.head = new_node
        print("Node inserted at beginning")
    # 2. Insert at end
    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node
        else:
            last = self.head.prev
            new_node.next = self.head
            new_node.prev = last
            last.next = new_node
            self.head.prev = new_node
        print("Node inserted at end")
    # 3. Insert at position
    def insert_position(self, data, pos):
        if pos < 1:
            print("Invalid position")
            return
        if pos == 1:
            self.insert_beginning(data)
            return
        if self.head is None:
            print("Invalid position")
            return
        temp = self.head
        for i in range(pos - 2):
            temp = temp.next
            if temp == self.head:
                print("Invalid position")
                return
        new_node = Node(data)
        new_node.next = temp.next
        new_node.prev = temp
        temp.next.prev = new_node
        temp.next = new_node
        print("Node inserted at position", pos)
    # 4. Delete from beginning
    def delete_beginning(self):
        if self.head is None:
            print("Linked List is empty")
            return
        temp = self.head
        print("Deleted node:", temp.data)
        if self.head.next == self.head:
            self.head = None
        else:
            last = self.head.prev
            self.head = self.head.next
            self.head.prev = last
            last.next = self.head
    # 5. Delete from end
    def delete_end(self):
        if self.head is None:
            print("Linked List is empty")
            return
        last = self.head.prev
        print("Deleted node:", last.data)
        if last == self.head:
            self.head = None
        else:
            second_last = last.prev
            second_last.next = self.head
            self.head.prev = second_last
    # 6. Delete from position
    def delete_position(self, pos):
        if self.head is None:
            print("Linked List is empty")
            return
        if pos < 1:
            print("Invalid position")
            return
        if pos == 1:
            self.delete_beginning()
            return
        temp = self.head
        for i in range(pos - 1):
            temp = temp.next
            if temp == self.head:
                print("Invalid position")
                return
        print("Deleted node:", temp.data)
        temp.prev.next = temp.next
        temp.next.prev = temp.prev
    # 7. Forward traversal
    def display_forward(self):
        if self.head is None:
            print("Linked List is empty")
            return
        temp = self.head
        print("Forward Traversal:")
        while True:
            print(temp.data, end=" <-> ")
            temp = temp.next
            if temp == self.head:
                break
        print("(Back to Head)")
    # 8. Backward traversal
    def display_backward(self):
        if self.head is None:
            print("Linked List is empty")
            return
        temp = self.head.prev
        last = temp
        print("Backward Traversal:")
        while True:
            print(temp.data, end=" <-> ")
            temp = temp.prev
            if temp == last:
                break
        print("(Back to Last)")
    # 9. Count nodes
    def count(self):
        if self.head is None:
            print("Total nodes: 0")
            return
        temp = self.head
        total = 0
        while True:
            total += 1
            temp = temp.next
            if temp == self.head:
                break
        print("Total nodes:", total)
# Main program
dcll = DoublyCircularLinkedList()
while True:
    print("\n----- DOUBLY CIRCULAR LINKED LIST -----")
    print("1.Insert Beginning  2.Insert End  3.Insert Position")
    print("4.Delete Beginning  5.Delete End  6.Delete Position")
    print("7.Forward  8.Backward  9.Count  10.Exit")
    try:
        choice = int(input("Enter choice: "))
        if choice == 1:
            data = int(input("Enter data: "))
            dcll.insert_beginning(data)
        elif choice == 2:
            data = int(input("Enter data: "))
            dcll.insert_end(data)
        elif choice == 3:
            data = int(input("Enter data: "))
            pos = int(input("Enter position: "))
            dcll.insert_position(data, pos)
        elif choice == 4:
            dcll.delete_beginning()
        elif choice == 5:
            dcll.delete_end()
        elif choice == 6:
            pos = int(input("Enter position: "))
            dcll.delete_position(pos)
        elif choice == 7:
            dcll.display_forward()
        elif choice == 8:
            dcll.display_backward()
        elif choice == 9:
            dcll.count()
        elif choice == 10:
            print("Exiting program...")
            break
        else:
            print("Invalid choice")
    except ValueError:
        print("Please enter a valid number")
