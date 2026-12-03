"""Assignment 3 - Question 29: Calculate the sum and average of all elements in a list."""

numbers = [12, 24, 36, 48, 60]

if not numbers:
    print("List is empty. Sum = 0, Average = 0")
else:
    total = sum(numbers)
    average = total / len(numbers)
    print("List:", numbers)
    print("Sum:", total)
    print(f"Average: {average:.2f}")
