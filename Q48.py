"""Assignment 3 - Question 48: Demonstrate tuple concatenation, repetition and slicing."""

t1 = (1, 2, 3)
t2 = (4, 5, 6)

concatenated = t1 + t2
repeated = t1 * 3
sliced = concatenated[1:5]

print("t1:", t1)
print("t2:", t2)
print("Concatenation (t1 + t2):", concatenated)
print("Repetition (t1 * 3):", repeated)
print("Slicing (concatenated[1:5]):", sliced)
