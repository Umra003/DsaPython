# Quick Sort is a popular sorting algorithm that uses the Divide and Conquer technique to sort elements in an array or list.
# It works by selecting one element as a pivot, placing smaller elements before it and larger elements after it, and then recursively sorting the two resulting parts.
# Quick Sort follows three main steps:
# 1. Choose a pivot: Select an element from the array.
# 2. Partition: Rearrange the array so that:
#    - Elements smaller than the pivot come before it.
#    - Elements greater than the pivot come after it.
# 3. Recursion: Apply the same process to the left and right subarrays.



def partition(arr, low, high):

    pivot = arr[low]  # First element as pivot

    i = low + 1
    j = high

    while i <= j:

        while i <= high and arr[i] <= pivot: #visiting till we get an element greater than pivot
            i += 1

        while arr[j] > pivot: #visiting till we get an element smaller than pivot   
            j -= 1

        if i < j:
            arr[i], arr[j] = arr[j], arr[i] #swapping the elements at index i and j

    arr[low], arr[j] = arr[j], arr[low] # placing the pivot in its correct position

    return j # returning the index of the pivot


def quick_sort(arr, low, high):

    if low < high:

        pi = partition(arr, low, high)

        quick_sort(arr, low, pi - 1)  #This sorts the elements on the left side of the pivot.

        quick_sort(arr, pi + 1, high) #This sorts the elements on the right side of the pivot.


# Taking input from user

n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    arr.append(int(input(f"Enter element {i+1}: ")))

print("Original array:", arr)

quick_sort(arr, 0, n - 1)

print("Sorted array:", arr)
