#Q1. Write a function show_details() that accepts name, age, and city as arguments.
#Display all details.
#If age is less than 18, print "Minor".
#If age is between 18 and 59, print "Adult".
#If age is 60 or above, print "Senior Citizen".
#Convert the city name to uppercase before displaying it.

def show_details(name,age,city):
    print("Name:",name)
    print("Age:",age)
    print("City:",city.upper())

    if age < 18:
        print("Category: Minor")
    elif 18<=age<=59:
        print("Category: Adult")
    else:
        print("Category: Senior Citzen")

user_name = input("Enter your name:")
user_age = int(input("Enter your age:"))
user_city = input("Enter your city:")


show_details(user_name , user_age ,user_city)