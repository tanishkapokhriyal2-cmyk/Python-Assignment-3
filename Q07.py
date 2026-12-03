"""Assignment 3 - Question 7: Count the number of digits, alphabets and special characters in a string."""

text = input("Enter a string: ")
digits = 0
alphabets = 0
special = 0

for ch in text:
    if ch.isdigit():
        digits += 1
    elif ch.isalpha():
        alphabets += 1
    else:
        special += 1

print(f"Alphabets: {alphabets}")
print(f"Digits: {digits}")
print(f"Special characters (including spaces): {special}")
