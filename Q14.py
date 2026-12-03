"""Assignment 3 - Question 14: Remove leading and trailing spaces from a string."""

text = input("Enter a string with leading/trailing spaces: ")
trimmed = text.strip()

print("Original:", repr(text))
print("Trimmed :", repr(trimmed))
