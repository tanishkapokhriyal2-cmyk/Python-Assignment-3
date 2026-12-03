"""Assignment 3 - Question 34: Delete an element from a specified index using pop()."""

colors = ["red", "green", "blue", "yellow", "purple"]
print("Original list:", colors)

index = int(input(f"Enter index to pop (0 to {len(colors) - 1}): "))

if 0 <= index < len(colors):
    removed = colors.pop(index)
    print(f"Removed element: '{removed}'")
    print("Updated list:", colors)
else:
    print("Index out of range.")
