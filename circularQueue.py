
class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1
    # 1. Enqueue
    def enqueue(self, value):
        if (self.rear + 1) % self.size == self.front:
            print("Queue Overflow")
            return
        if self.front == -1:
            self.front = 0
        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = value
        print(value, "inserted into queue")
    # 2. Dequeue
    def dequeue(self):
        if self.front == -1:
            print("Queue Underflow")
            return
        print("Deleted element:", self.queue[self.front])
        self.queue[self.front] = None
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size
    # 3. Display
    def display(self):
        if self.front == -1:
            print("Queue is empty")
            return
        print("Queue:", end=" ")
        i = self.front
        while True:
            print(self.queue[i], end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.size
        print()
    # 4. Peek
    def peek(self):
        if self.front == -1:
            print("Queue is empty")
        else:
            print("Front element:", self.queue[self.front])
    # 5. Reverse Queue
    def reverse_queue(self):
        if self.front == -1:
            print("Queue is empty")
            return
        temp = []
        i = self.front
        while True:
            temp.append(self.queue[i])
            if i == self.rear:
                break
            i = (i + 1) % self.size
        temp.reverse()
        self.queue = [None] * self.size
        for i in range(len(temp)):
            self.queue[i] = temp[i]
        self.front = 0
        self.rear = len(temp) - 1
        print("Queue reversed:", temp)
    # 6. Check Empty
    def is_empty(self):
        if self.front == -1:
            print("Queue is empty")
        else:
            print("Queue is not empty")
    # 7. Check Full
    def is_full(self):
        if (self.rear + 1) % self.size == self.front:
            print("Queue is full")
        else:
            print("Queue is not full")
# Main Program
try:
    size = int(input("Enter size of queue: "))
    if size <= 0:
        print("Queue size must be positive")
    else:
        q = CircularQueue(size)
        while True:
            print("\n1.Enqueue  2.Dequeue  3.Display  4.Peek")
            print("5.Reverse  6.Is Empty  7.Is Full  8.Exit")
            try:
                choice = int(input("Enter choice: "))
                if choice == 1:
                    value = int(input("Enter element: "))
                    q.enqueue(value)
                elif choice == 2:
                    q.dequeue()
                elif choice == 3:
                    q.display()
                elif choice == 4:
                    q.peek()
                elif choice == 5:
                    q.reverse_queue()
                elif choice == 6:
                    q.is_empty()
                elif choice == 7:
                    q.is_full()
                elif choice == 8:
                    print("Exiting...")
                    break
                else:
                    print("Invalid choice")
            except ValueError:
                print("Please enter a valid number")
except ValueError:
    print("Please enter a valid queue size")
