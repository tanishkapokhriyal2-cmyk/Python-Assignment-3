"""Assignment 3 - Question 35: Sort a list in ascending and descending order."""

numbers = [42, 15, 88, 7, 63, 29]
print("Original list:", numbers)

asc_list = numbers.copy()
asc_list.sort()
print("Ascending order:", asc_list)

desc_list = numbers.copy()
desc_list.sort(reverse=True)
print("Descending order:", desc_list)
