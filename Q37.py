"""Assignment 3 - Question 37: Find the second-largest element in a list."""

numbers = [12, 45, 78, 78, 34, 56, 23]
unique_numbers = list(set(numbers))

print("List:", numbers)
if len(unique_numbers) < 2:
    print("Cannot find second-largest element (need at least 2 distinct numbers).")
else:
    unique_numbers.sort()
    print("Second-largest element:", unique_numbers[-2])
