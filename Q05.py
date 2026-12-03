"""Assignment 3 - Question 5: Check whether a given string is a palindrome."""

text = input("Enter a string: ")
cleaned = text.strip().lower()

if not cleaned:
    print("Empty string entered.")
elif cleaned == cleaned[::-1]:
    print(f"'{text}' is a Palindrome.")
else:
    print(f"'{text}' is NOT a Palindrome.")
