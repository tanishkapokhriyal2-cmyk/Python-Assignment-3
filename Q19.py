"""Assignment 3 - Question 19: Count the frequency of each character in a string."""

text = input("Enter a string: ")
frequency = {}

for ch in text:
    frequency[ch] = frequency.get(ch, 0) + 1

print("Character frequencies:")
for ch, count in frequency.items():
    print(f"  {repr(ch)}: {count}")
