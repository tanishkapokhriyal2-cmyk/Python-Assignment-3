"""Assignment 3 - Question 13: Check whether a given string starts and ends with a particular character."""

text = input("Enter a string: ")
start_char = input("Enter starting character: ")
end_char = input("Enter ending character: ")

starts = text.startswith(start_char)
ends = text.endswith(end_char)

print(f"Starts with '{start_char}': {starts}")
print(f"Ends with '{end_char}': {ends}")
print(f"Starts with '{start_char}' AND ends with '{end_char}': {starts and ends}")
