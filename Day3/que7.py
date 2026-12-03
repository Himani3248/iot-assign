#7) Find and display the largest number of a list without using built-in function max(). Your
#program should ask the user to input values in list from keyboard.

n = int(input("Enter the number of elements: "))
numbers = []

for i in range(n):
    num = float(input(f"Enter number {i+1}:"))
    numbers.append(num)

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("\nList:" , numbers)
print("Largest number:" , largest)