"""Assignment 3 - Question 32: Append five elements to an existing list."""

numbers = [1, 2, 3]
print("Existing list:", numbers)

for i in range(1, 6):
    val = int(input(f"Enter element {i} to append: "))
    numbers.append(val)

print("List after appending five elements:", numbers)
