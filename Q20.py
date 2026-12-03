"""Assignment 3 - Question 20: Demonstrate string formatting using the format() method and f-strings."""

name = "Rohan"
subject = "Python"
marks = 94.5

using_format = "Student {} scored {:.1f} marks in {}.".format(name, marks, subject)
using_fstring = f"Student {name} scored {marks:.1f} marks in {subject}."

print("Using format():", using_format)
print("Using f-string:", using_fstring)
