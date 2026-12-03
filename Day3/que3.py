#3) Write a program that accepts a list from user and print the alternate element of list.

n = int(input("Enter the number of elements in the list:"))
user_list = []

for i in range(n):
    element = input(f"Enter element {i+1} : ")
    user_list.append(element)

print("\nOriginal list:",user_list)

print("Alternate elements:")
for i in range(0, len(user_list), 2): #range(start, stop, step)
    print(user_list[i])
