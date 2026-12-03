"""Assignment 3 - Question 43: Find the index of a specified element in a list."""

languages = ["Python", "C", "Java", "Go", "Rust"]
print("List:", languages)

target = input("Enter language name to find its index: ").strip()

if target in languages:
    idx = languages.index(target)
    print(f"'{target}' is at index {idx}.")
else:
    print(f"'{target}' is not in the list.")
