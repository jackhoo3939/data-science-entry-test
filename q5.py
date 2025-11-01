def check_divisibility(num, divisor):
    """
    Task 1
    - Check if num is divisible by divisor.
    - Both num and divisor must be numeric (int or float).
    - Return True if divisible, False otherwise.
    """
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        raise TypeError("Both num and divisor must be numeric")
    if divisor == 0:
        return False  # division by zero is not possible
    return num % divisor == 0


# Task 2
print(check_divisibility(10, 2))  # Expected: True
print(check_divisibility(7, 3))   # Expected: False