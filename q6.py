def find_first_negative(lst):
    """
    Task 1
    - Find the first negative number in a list (lst).
    - Return the number if found, otherwise return "No negatives".
    - Implementation must use a while loop.
    """
    if not isinstance(lst, list):
        return "No negatives"

    index = 0
    while index < len(lst):
        if isinstance(lst[index], (int, float)) and lst[index] < 0:
            return lst[index]
        index += 1
    return "No negatives"


# Task 2
print(find_first_negative([3, 5, -1, 7, -2, 8]))  # Expected: -1
print(find_first_negative([2, 10, 7, 0]))          # Expected: No negatives