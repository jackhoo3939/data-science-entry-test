def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s[::-1]


# Task 2
# Scenario 1: "Hello World"
print(string_reverse("Hello World"))  # Expected: "dlroW olleH"

# Scenario 2: "Python"
print(string_reverse("Python"))       # Expected: "nohtyP"