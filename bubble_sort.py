
# Taking input from user

n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter number: "))
    arr.append(num)


# Bubble Sort

for i in range(n):

    for j in range(n-i-1):

        if arr[j] > arr[j+1]:

            temp = arr[j]
            arr[j] = arr[j+1]
            arr[j+1] = temp


print("Sorted list:", arr)
