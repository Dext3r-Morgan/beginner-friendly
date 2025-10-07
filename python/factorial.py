# Program to calculate factorial of a number
# Author: Riki Hikmianto
# Hacktoberfest 2025 Contribution
# Description: This program takes an integer input from the user and calculates its factorial using recursion.

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# Get input from user
try:
    num = int(input("Enter a number: "))
    if num < 0:
        print("Sorry, factorial does not exist for negative numbers.")
    else:
        print(f"The factorial of {num} is {factorial(num)}")
except ValueError:
    print("Invalid input! Please enter an integer.")
