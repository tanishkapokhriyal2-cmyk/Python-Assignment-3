"""Assignment 3 - Question 18: Find the longest word in a given sentence using string operations."""

sentence = input("Enter a sentence: ").strip()
words = sentence.split()

if not words:
    print("No words found in the sentence.")
else:
    longest_word = words[0]
    for word in words[1:]:
        if len(word) > len(longest_word):
            longest_word = word
    print(f"Longest word: '{longest_word}' (length {len(longest_word)})")
