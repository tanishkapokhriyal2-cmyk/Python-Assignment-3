"""Assignment 3 - Question 33: Delete an element from a list using the remove() method."""

fruits = ["apple", "banana", "cherry", "mango", "orange"]
print("Original list:", fruits)

target = input("Enter fruit name to remove: ").strip()

if target in fruits:
    fruits.remove(target)
    print("Updated list:", fruits)
else:
    print(f"'{target}' was not found in the list.")
