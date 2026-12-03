#5] Write a Python function to find the maximum of three numbers.
def find_max(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c

n1 = int(input("Enter the 1st num :"))
n2 = int(input("Enter the 2nd num :"))
n3 = int(input("Enter the 3rd num :"))

largest = find_max(n1,n2,n3)
print("The maximum number is:",largest)

