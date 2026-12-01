
# Node class: Stores information about one product

class Node:
    def __init__(self, pid, name, quantity, price):
        self.pid = pid
        self.name = name
        self.quantity = quantity
        self.price = price
        self.next = None


# Linked List class: Manages all products

class ProductList:

    def __init__(self):
        self.head = None

    # 1. Add a new product
    def add_product(self, pid, name, quantity, price):

        new_node = Node(pid, name, quantity, price)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = new_node

        print("Product added successfully!")

    # 2. Search product using Product ID
    def search_product(self, pid):

        temp = self.head

        while temp is not None:

            if temp.pid == pid:
                print("Product Found!")
                print("ID:", temp.pid)
                print("Name:", temp.name)
                print("Quantity:", temp.quantity)
                print("Price:", temp.price)
                return

            temp = temp.next

        print("Product not found!")

    # 3. Update product quantity
    def update_quantity(self, pid, new_quantity):

        temp = self.head

        while temp is not None:

            if temp.pid == pid:
                temp.quantity = new_quantity
                print("Quantity updated successfully!")
                return

            temp = temp.next

        print("Product not found!")

    # 4. Delete discontinued product
    def delete_product(self, pid):

        temp = self.head
        prev = None

        while temp is not None:

            if temp.pid == pid:

                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next

                print("Product deleted successfully!")
                return

            prev = temp
            temp = temp.next

        print("Product not found!")

    # 5. Display all products
    def display_products(self):

        if self.head is None:
            print("No products available!")
            return

        temp = self.head

        print("\n--- Product List ---")

        while temp is not None:

            print("Product ID:", temp.pid)
            print("Product Name:", temp.name)
            print("Quantity:", temp.quantity)
            print("Price:", temp.price)
            print("-------------------")

            temp = temp.next

    # 6. Find product with highest price
    def highest_price(self):

        if self.head is None:
            print("No products available!")
            return

        temp = self.head
        expensive = self.head

        while temp is not None:

            if temp.price > expensive.price:
                expensive = temp

            temp = temp.next

        print("\nMost Expensive Product:")
        print("ID:", expensive.pid)
        print("Name:", expensive.name)
        print("Price:", expensive.price)

    # 7. Display products below specified quantity
    def low_stock(self, limit):

        temp = self.head
        found = False

        print("\n--- Low Stock Products ---")

        while temp is not None:

            if temp.quantity < limit:

                print("ID:", temp.pid)
                print("Name:", temp.name)
                print("Quantity:", temp.quantity)

                found = True

            temp = temp.next

        if not found:
            print("No low stock products found!")


# Main program

products = ProductList()

while True:

    print("\n===== SUPERMARKET MANAGEMENT =====")
    print("1. Add Product")
    print("2. Search Product")
    print("3. Update Quantity")
    print("4. Delete Product")
    print("5. Display All Products")
    print("6. Find Highest Priced Product")
    print("7. Display Low Stock Products")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        pid = int(input("Enter Product ID: "))
        name = input("Enter Product Name: ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))

        products.add_product(pid, name, quantity, price)

    elif choice == 2:

        pid = int(input("Enter Product ID to search: "))
        products.search_product(pid)

    elif choice == 3:

        pid = int(input("Enter Product ID: "))
        qty = int(input("Enter new quantity: "))

        products.update_quantity(pid, qty)

    elif choice == 4:

        pid = int(input("Enter Product ID to delete: "))
        products.delete_product(pid)

    elif choice == 5:

        products.display_products()

    elif choice == 6:

        products.highest_price()

    elif choice == 7:

        limit = int(input("Enter quantity limit: "))
        products.low_stock(limit)

    elif choice == 8:

        print("Thank you for using Supermarket Management!")
        break

    else:
        print("Invalid choice! Try again.")
