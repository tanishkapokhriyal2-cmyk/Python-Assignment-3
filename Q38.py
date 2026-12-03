"""Assignment 3 - Question 38: Remove duplicate elements from a list."""

numbers = [1, 2, 2, 3, 4, 4, 5, 1, 6, 3]
unique_list = []

for item in numbers:
    if item not in unique_list:
        unique_list.append(item)

print("Original list:", numbers)
print("List without duplicates:", unique_list)
