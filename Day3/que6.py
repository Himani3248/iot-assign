def overlapping(list1, list2):
    for item in list1:
        if item in list2:
            return True
    return False

# list1
n1 = int(input("Enter the number of elements in List 1: "))
list1 = []
for i in range(n1):
    element = input(f"Enter element {i + 1} for List 1: ")
    list1.append(element)

# list2
n2 = int(input("\nEnter the number of elements in List 2: "))
list2 = []
for i in range(n2):
    element = input(f"Enter element {i + 1} for List 2: ")
    list2.append(element)

print("\nList 1:", list1)
print("List 2:", list2)
print("Overlapping:", overlapping(list1, list2))
