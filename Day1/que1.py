#  1] Write a Python Program find an area of a rectangle and perimeter of the rectangle.

len = int(input("Enter the length :"))
bdth = int(input("Enter the Breadth :"))

print("-"*80)

area_of_rect = lambda l,b : l * b
print(f"Area of rectangle = {area_of_rect(len,bdth)}")

print("-"*80)

peri_of_rect = lambda l,b : 2*(l + b)
print(f"Perimeter of rectangle = {peri_of_rect(len,bdth)}")