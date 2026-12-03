#1) Write a function check_voter(name: str, age: int) that:
#Uses a lambda to check if age >= 18
#Returns True if eligible, otherwise False
#Prints the eligibility message
#Call the function for three people.

def check_voter(name: str,age: int)->bool:
    is_eligible = lambda a: a>= 18
    eligible = is_eligible(age)

    if eligible:
        print(f"{name} (Age {age}) is eligible to vote.")
    else:
        print(f"{name} (Age {age}) is NOT eligible to vote.")

    return eligible

for i in range(1,4):
    print(f"---Person {i} ---")
    user_name = input("Enter name: ")
    user_age = int(input("Enter age: "))
    check_voter(user_name,user_age)