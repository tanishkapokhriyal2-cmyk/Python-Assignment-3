"""Assignment 3 - Question 16: Split a sentence into individual words using the split() method."""

sentence = input("Enter a sentence: ")
words = sentence.split()

print("List of words:", words)
for i, word in enumerate(words, start=1):
    print(f"Word {i}: {word}")
