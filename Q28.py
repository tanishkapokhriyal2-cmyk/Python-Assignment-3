"""Assignment 3 - Question 28: Find the largest and smallest elements in a list."""

numbers = [34, 12, 89, 5, 67, 23, 91, 18]

largest = numbers[0]
smallest = numbers[0]
for num in numbers[1:]:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

print("List:", numbers)
print("Largest element:", largest)
print("Smallest element:", smallest)
