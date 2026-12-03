#Q4. Employee Salary Calculator
#Write a function calculate_salary() without any parameters.
#Inside the function:
#Store basic salary, HRA, and DA in variables.
#Calculate:
#HRA = 20% of basic salary
#DA = 10% of basic salary
#Gross Salary = Basic + HRA + DA
#If gross salary is greater than ₹50,000, calculate a bonus of 5%.
#Otherwise, bonus is 2%.
#Print the basic salary, gross salary, bonus, and final salary.

def calculate_salary():
    basic_salary = float(input("Enter Basic Salary (Rs): "))

    hra = 0.20 * basic_salary
    da = 0.10 * basic_salary
    gross_salary = basic_salary + hra + da

    if gross_salary > 50000:
        bonus = 0.05 * gross_salary
    else:
        bonus = 0.02 * gross_salary

    final_salary = gross_salary + bonus

    print("\n--- Salary Details ---")
    print(f"Basic Salary : Rs{basic_salary:,.2f}")
    print(f"Gross Salary : Rs{gross_salary:,.2f}")
    print(f"Bonus Salary : Rs{bonus:,.2f}")
    print(f"Final Salary : Rs{final_salary:,.2f}")

calculate_salary()
