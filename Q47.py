"""Assignment 3 - Question 47: Count the occurrences of a given element in a tuple using count()."""

scores = (10, 20, 10, 30, 10, 40, 20)
print("Tuple:", scores)

target = int(input("Enter element to count: "))
occurrences = scores.count(target)

print(f"{target} occurs {occurrences} time(s) in the tuple.")
