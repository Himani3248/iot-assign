#Q3. Write a function student_result(name, marks) that accepts student name and marks and
#prints whether the student has passed. Consider marks ≥ 40 as passing.

def student_result(name,marks):
    print("\n---Student details:---\n")
    print("Student Name:",name)
    print("Student marks:",marks)

    if 40 <= marks <= 100:
        print("Status : Student is Passed\n")
    elif marks <= 40:
        print("Status : Student is Failed\n")
    else:
        print("Invalid marks because the max marks is 100")

user_name = input("Enter Student's name:")
user_marks = float(input("Enter Student's marks:"))

student_result(user_name,user_marks)
