#10] The marks obtained by a student in 3 different subjects are input by the user. Your
#program should calculate the average of subjects and display the grade. The student
#gets a grade as per the following rules:
#Average Grade
#90-100 A
#80-89 B
#70-79 C
#60-69 D
#0-59 F

sub1 = float(input("Enter marks for Subject 1 : "))
sub2 = float(input("Enter marks for Subject 2 : "))
sub3 = float(input("Enter marks for Subject 3 : "))

average = (sub1+sub2+sub3) / 3

if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Average Marks: {average:.2f}")
print(f"GradeL: {grade}")