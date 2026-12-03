# 2] Write a Python Program to Convert Celsius To Fahrenheit vice versa.
# fahrenheit = (celsius * 1.8) + 32

cel = float(input("Enter the temp in Celsius:"))
c2f = lambda cel : (cel * 1.8) + 32
print(f"Celcius to Fahrenheit Conversion = {c2f(cel)}")

print("-" * 80)

faren = float(input("Enter the temp in Fahrenheit:"))
f2c = lambda faren : (faren - 32) / 1.8
print(f"Fahrenhit to Celcius Conversion = {f2c(faren)}")

