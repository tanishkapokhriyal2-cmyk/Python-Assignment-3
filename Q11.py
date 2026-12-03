"""Assignment 3 - Question 11: Count the occurrences of a particular character in a string."""

text = input("Enter a string: ")
target = input("Enter the character to count: ")

if len(target) != 1:
    print("Please enter a single character.")
else:
    count = text.count(target)
    print(f"Character '{target}' appears {count} time(s) in the string.")
