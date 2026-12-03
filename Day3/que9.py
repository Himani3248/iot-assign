#9) Write a program that will calculate the price for a quantity entered from the keyboard,
#given that the unit price is Rs 5 and there is a discount of 10 percent for quantities over 30
#and a 15 percent discount for quantities over 50.

quant = int(input("Enter the quantity: "))
unit_price = 5

total_cost = quant * unit_price

if quant > 50:
    discount = 0.15 * total_cost
elif quant > 30:
    discount = 0.10 * total_cost
else:
    discount = 0

final_price = total_cost - discount

print(f"\nTotal Cost : Rs {total_cost:.2f}")
print(f"Discount   : Rs {discount:.2f}")
print(f"Final Price: Rs {final_price:.2f}")
