"""Assignment 3 - Question 27: Access the first, last and middle elements of a list."""

numbers = [15, 25, 35, 45, 55, 65, 75]

if not numbers:
    print("The list is empty.")
else:
    first_elem = numbers[0]
    last_elem = numbers[-1]
    middle_index = len(numbers) // 2
    middle_elem = numbers[middle_index]

    print("List:", numbers)
    print("First element:", first_elem)
    print("Middle element:", middle_elem)
    print("Last element:", last_elem)
