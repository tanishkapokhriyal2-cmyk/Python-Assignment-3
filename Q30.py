"""Assignment 3 - Question 30: Count the number of even and odd elements in a list."""

numbers = [11, 22, 33, 44, 55, 66, 77, 88]
even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("List:", numbers)
print("Even elements:", even_count)
print("Odd elements:", odd_count)
