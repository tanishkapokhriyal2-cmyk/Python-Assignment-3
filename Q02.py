"""Assignment 3 - Question 2: Count the number of vowels in a given string."""

text = input("Enter a string: ")
vowels = "aeiouAEIOU"
vowel_count = 0

for ch in text:
    if ch in vowels:
        vowel_count += 1

print(f"Number of vowels: {vowel_count}")
