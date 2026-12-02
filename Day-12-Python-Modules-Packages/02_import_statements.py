# Day 12 - Python Import Statements

# 1. Importing a complete module
import math

print("Square root:", math.sqrt(25))
print("Power:", math.pow(2, 3))
print("Pi value:", math.pi)


# 2. Importing specific functions
from math import factorial, sqrt

print("Factorial:", factorial(5))
print("Square root:", sqrt(64))


# 3. Importing with an alias
import math as m

print("Using alias:", m.ceil(4.3))


# 4. Importing multiple functions
from math import floor, ceil

print("Floor:", floor(4.8))
print("Ceil:", ceil(4.2))


# 5. Checking module information
print("Module name:", math.__name__)
