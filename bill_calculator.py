
# Item Price Calculator
# This program calculates the total cost of items purchased.

# Ask the user for input
price = float(input("Enter the price of one item: "))
quantity = int(input("Enter the quantity you want: "))

# Calculate the total cost
total = price * quantity

# Display the purchase summary using an f-string
print(f"{quantity} items at {price:.2f} each = {total:.2f}")
