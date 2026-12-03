"""Assignment 3 - Question 6: Count uppercase and lowercase characters in a string."""

text = input("Enter a string: ")
upper_count = 0
lower_count = 0

for ch in text:
    if ch.isupper():
        upper_count += 1
    elif ch.islower():
        lower_count += 1

print(f"Uppercase characters: {upper_count}")
print(f"Lowercase characters: {lower_count}")
