"""Assignment 3 - Question 49: Demonstrate tuple immutability and create a modified tuple using concatenation."""

original_tuple = (10, 20, 30, 40)
print("Original tuple:", original_tuple)

# Demonstrating immutability safely with try/except
try:
    original_tuple[1] = 99  # type: ignore[index]
except TypeError as error:
    print("Immutability error caught:", error)

# Creating a modified tuple using slicing and concatenation
modified_tuple = original_tuple[:1] + (99,) + original_tuple[2:]
print("Modified tuple via concatenation:", modified_tuple)
