def update_dictionary(dct, key, value):
    """
    Task 1
    - Update a dictionary (dct) with a new key-value pair.
    - If the key already exists, print the original value before updating.
    - Return the updated dictionary.
    """
    if key in dct:
        print(f"Original value of '{key}': {dct[key]}")
    dct[key] = value
    return dct


# Task 2
# Scenario 1: empty dictionary
print(update_dictionary({}, "name", "Alice"))
# Expected output: {'name': 'Alice'}

# Scenario 2: key already exists
print(update_dictionary({"age": 25}, "age", 26))
# Expected output: {'age': 26}
# Console should print: Original value of 'age': 25