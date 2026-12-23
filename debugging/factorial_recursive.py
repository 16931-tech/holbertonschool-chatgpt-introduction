#!/usr/bin/python3
import sys

def factorial(n):
    """
    Function description:
        Calculate the factorial of a given non-negative integer recursively.

    Parameters:
        n (int): The non-negative integer whose factorial is calculated.

    Returns:
        int: The factorial of the given integer.
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

f = factorial(int(sys.argv[1]))
print(f)