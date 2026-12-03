"""Assignment 3 - Question 42: Count the frequency of a given element in a list."""

numbers = [5, 2, 5, 8, 5, 1, 9, 2, 5]
print("List:", numbers)

target = int(input("Enter element to count: "))
frequency = numbers.count(target)

print(f"Frequency of {target} in the list: {frequency}")
