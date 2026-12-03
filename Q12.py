"""Assignment 3 - Question 12: Find the first and last occurrence of a character using string methods."""

text = input("Enter a string: ")
target = input("Enter a character to search: ")

if len(target) != 1:
    print("Please enter a single character.")
else:
    first_index = text.find(target)
    last_index = text.rfind(target)
    if first_index == -1:
        print(f"Character '{target}' not found in the string.")
    else:
        print(f"First occurrence index of '{target}': {first_index}")
        print(f"Last occurrence index of '{target}': {last_index}")
