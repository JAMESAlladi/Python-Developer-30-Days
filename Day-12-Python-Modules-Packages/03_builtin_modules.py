# Day 12 - Python Built-in Modules

# 1. Math module
import math

print("Square root:", math.sqrt(49))
print("Factorial:", math.factorial(5))
print("Maximum:", max(10, 20, 30))


# 2. Random module
import random

print("Random number:", random.randint(1, 100))

fruits = ["Apple", "Banana", "Mango"]
print("Random fruit:", random.choice(fruits))


# 3. Datetime module
import datetime

today = datetime.date.today()

print("Today's date:", today)
print("Current year:", today.year)


# 4. OS module
import os

print("Current directory:", os.getcwd())
print("Operating system:", os.name)


# 5. Calendar module
import calendar

print("Calendar for 2026:")
print(calendar.calendar(2026))
