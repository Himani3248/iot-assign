#4] Write a program to accept three integer numbers and find its average.

n1 = int(input("Enter the 1st num :"))
n2 = int(input("Enter the 2nd num :"))
n3 = int(input("Enter the 3rd num :"))

avg = lambda n1,n2,n3 : (n1+n2+n3)/3
print(f"The average of 3 numbers is = {avg(n1,n2,n3)}")
