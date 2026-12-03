# Day 12 - Else and Finally

try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input! Please enter a number.")

else:
    print("You entered:", number)
    print("No errors occurred.")

finally:
    print("Program execution completed.")
