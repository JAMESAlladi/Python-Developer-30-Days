# Day 20 - Python Debugging Practice

import pdb


# 1. Creating a function
def calculate_total(price, quantity):

    total = price * quantity

    return total


# 2. Debugging a function
def calculate_discount(total, discount):

    pdb.set_trace()

    discount_amount = total * discount / 100

    final_price = total - discount_amount

    return final_price


# 3. Main program
price = 500
quantity = 3
discount = 10

# Calculate total
total = calculate_total(price, quantity)

print("Total Price:", total)

# Calculate discount
final_price = calculate_discount(total, discount)

print("Final Price:", final_price)
