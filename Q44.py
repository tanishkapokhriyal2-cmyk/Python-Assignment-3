"""Assignment 3 - Question 44: Copy one list into another and demonstrate the difference between copy() and direct assignment."""

original = [1, 2, 3, 4]
alias_ref = original
shallow_copy = original.copy()

original.append(99)

print("After original.append(99):")
print("original     :", original)
print("alias_ref    :", alias_ref, "(affected because it points to the same list)")
print("shallow_copy :", shallow_copy, "(unaffected because copy() created a new list)")
