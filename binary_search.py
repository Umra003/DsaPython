# Binary Search is a searching algorithm used to find a particular element in a sorted array.
# It works by repeatedly dividing the search range into two halves.
# Instead of checking every element one by one, it checks the middle element and eliminates half of the remaining elements in each step.

def binary_search(arr, key):

    low = 0
    high = len(arr) - 1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == key:
            return mid

        elif arr[mid] < key:
            low = mid + 1

        else:
            high = mid - 1

    return -1


# Taking input from user

n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)

# Sorting the array
arr.sort()

print("Sorted array:", arr)

key = int(input("Enter element to search: "))

result = binary_search(arr, key)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")
