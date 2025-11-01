def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    # Check the type of value is in or float or not（int or float）
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1

    # Scheme - get the swap done by only using x and y, without additional variable
    x = x + y
    y = x - y
    x = x - y

    # Print the outcome
    print(x, y)

    # Return the value of x and y for future application
    return x, y


# Task 2
# Scenario 1：string and numeric number, and will return -1
print("Scenario 1:")
print(swap("Apple", 10))   # Print the outcome -1

# Scenario 2: two integers, and will be printed and return the list after swap
print("\nScenario 2:")
print(swap(9, 17))         # print 17 9, return is (17, 9)