"""Assignment 3 - Question 4: Reverse a string without using built-in reverse functions."""

text = input("Enter a string: ")
reversed_text = ""

for index in range(len(text) - 1, -1, -1):
    reversed_text += text[index]

print("Original string:", text)
print("Reversed string:", reversed_text)
