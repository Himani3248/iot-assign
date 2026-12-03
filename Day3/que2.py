#2) Using for loop, write and run a Python program to find factorial from 0 to 10.

factorial = 1

for num in range(0,11):
    if num > 0:
        factorial *= num
    print(f"{num}! = {factorial}")