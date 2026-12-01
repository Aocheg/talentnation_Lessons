def count_even_numbers(numbers):
    """
    Counts the number of even numbers in a list.

    Args:
        numbers (list): A list of integers.

    Returns:
        int: The count of even numbers in the list.
    """
    count = 0
    for number in numbers:
        if number % 2 == 0:
            count += 1
    return count 


# EXEPTION 

try:
    number = 10
    result = 10 / 0
    print(result)

except ZeroDivisionError:
    print("You cannot Divide by Zero")
print("Program Continue")

# when using try, except, else, and finally

try:
    number = 10
    result = number / 2
except ZeroDivisionError:
    print("Cannot divide y zero")
else:
    print("Result", result)
finally:
    print("Operation Completed.")