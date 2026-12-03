"""Assignment 3 - Question 31: Insert an element at a specified position in a list."""

items = [10, 20, 30, 40, 50]
print("Original list:", items)

element = int(input("Enter element to insert: "))
position = int(input(f"Enter index position (0 to {len(items)}): "))

if position < 0 or position > len(items):
    print("Invalid index position.")
else:
    items.insert(position, element)
    print("Updated list:", items)
