#3] Write a program to accept a 4 digit number and
#a. Display face value of each decimal digit
#b. Display place value of each decimal digit
#c. Display no in reverse order by changing decimal place values.

num = int(input("Enter a 4 digit number: "))

# Extract each digit
d1 = num // 1000          # Thousands place (9)
d2 = (num // 100) % 10    # Hundreds place (3)
d3 = (num // 10) % 10     # Tens place (6)
d4 = num % 10             # Ones place (1)

# a. Display face value of each decimal digit
print(f"a. {d1} {d2} {d3} {d4}")

# b. Display place value of each decimal digit
print(f"b. {num} = {d1 * 1000} + {d2 * 100} + {d3 * 10} + {d4 * 1}")

# c. Display number in reverse order by changing decimal place values
rev_num = (d4 * 1000) + (d3 * 100) + (d2 * 10) + (d1 * 1)
print(f"c. {rev_num}")
