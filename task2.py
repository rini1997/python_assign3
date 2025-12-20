"""
Problem Statement: Write a Python program that:
1.   Asks the user for a number as input.
2.   Uses the math module to calculate the:
o   Square root of the number
o   Natural logarithm (log base e) of the number
o   Sine of the number (in radians)
3.   Displays the calculated results.

"""

import math
input_number = int(input("Enter a number: "))

print(f"Square root of {input_number} is : ",math.sqrt(input_number))
print(f"Natural logarithm of {input_number} is : ",math.log(input_number))
print(f"Sine of {input_number} is : ",math.sin(input_number))
